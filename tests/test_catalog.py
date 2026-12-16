"""Offline checks for the reading guide and its sources."""
import csv
import json
import re
import unittest
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from xml.etree import ElementTree

from scripts import build_catalog as catalog

ROOT = Path(__file__).resolve().parents[1]


class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = catalog.load()
        cls.papers = [r for r in cls.records if r["entry_type"] not in catalog.RESOURCES]

    def test_each_paper_has_one_axis(self):
        home = (ROOT / "README.md").read_text(encoding="utf-8")
        evidence = (ROOT / "docs/by-question.md").read_text(encoding="utf-8")
        self.assertEqual(len(catalog.AXES), 6)
        self.assertIn(catalog.by_axis(self.records), home)
        assigned = []
        for number, (key, (name, zh, _, _)) in enumerate(catalog.AXES.items(), 1):
            with self.subTest(axis=key):
                path = f"docs/axes/{key}.md"
                guide = (ROOT / path).read_text(encoding="utf-8")
                self.assertIn(f"# {number:02}　{name} · {zh}", guide)
                self.assertIn(f"[{number:02}　{name}]({path})", home)
                papers = [r for r in self.papers if r["axis"] == key]
                self.assertIn(f"[{zh}]({path}#zh) ({len(papers)})", home)
                ids = re.findall(r"\[Record\]\(\.\./\.\./data/records/(\w+)\.json\)", guide)
                self.assertCountEqual(ids, [r["review_id"] for r in papers])
                assigned.extend(ids)
                for r in papers:
                    fragment = "paper-" + r["review_id"].lower()
                    self.assertEqual(guide.count(f'<a name="{fragment}"></a>'), 1)
                    self.assertIn(f"(axes/{key}.md#{fragment})", evidence)
                    self.assertIn(catalog.clean(r["reading_note"]) + "<br>" +
                                  catalog.clean(r["reading_note_zh"]), guide)
        self.assertCountEqual(assigned, [r["review_id"] for r in self.papers])

    def test_each_paper_has_one_evidence_group(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        guide = (ROOT / "docs/by-question.md").read_text(encoding="utf-8")
        self.assertIn(f"**{len(self.papers)} papers**", readme)
        links = re.findall(r"\[Record\]\(\.\./data/records/(\w+)\.json\)", guide)
        self.assertCountEqual(links, [r["review_id"] for r in self.papers])
        counts = Counter(r["question"] for r in self.papers)
        for q, count in counts.items():
            name = catalog.QUESTIONS[q][0]
            self.assertIn(f"#{catalog.anchor(name)}) ({count})", guide)
            section = guide.split(f"## {name}\n", 1)[1].split("\n## ", 1)[0]
            self.assertEqual(section.count("[Record]("), count)

    def test_exports(self):
        self.assertEqual(self.records, json.loads((ROOT / "data/records.json").read_text(encoding="utf-8")))
        with (ROOT / "data/catalog.csv").open(encoding="utf-8-sig", newline="") as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual([r["内部键"] for r in rows], [r["review_id"] for r in self.records])
        for row, record in zip(rows, self.records):
            self.assertEqual(row["研究主轴"], record.get("axis", ""))
            self.assertEqual(row["中文导读"], record.get("reading_note_zh", ""))
        bib = (ROOT / "references/plasticity.bib").read_text(encoding="utf-8")
        for r in self.records:
            key = "plasticity" + r["review_id"] + ","
            self.assertEqual(bib.count(key), 1)
            entry = bib.split(key)[1].split("\n}")[0]
            if r["entry_type"] in catalog.RESOURCES | {"预印本"} and r.get("accessed"):
                self.assertIn("Accessed " + r["accessed"], entry)

    def test_bad_inputs(self):
        with TemporaryDirectory() as folder, patch.object(catalog, "RECORDS", Path(folder)):
            paper = self.papers[0].copy()
            source = Path(folder) / (paper["review_id"] + ".json")
            for changes, error in [
                ({"axis": "other"}, "research axis"),
                ({"axis": None}, "research axis"),
                ({"reading_note_zh": "  "}, "reading_note_zh"),
                ({"question": "other"}, "research question"),
                ({"reading_note": ""}, "reading_note"),
                ({"first_preprint_date": "2030-01-01", "accessed": "2026-10-08"}, "before first posting"),
            ]:
                with self.subTest(changes=changes):
                    source.write_text(json.dumps({**paper, **changes}), encoding="utf-8")
                    with self.assertRaisesRegex(SystemExit, error):
                        catalog.load()

    def test_local_links_and_sections(self):
        docs = list((ROOT / "docs").rglob("*.md")) + [
            ROOT / "README.md", ROOT / "CONTRIBUTING.md", ROOT / "data/README.md"
        ]
        for doc in docs:
            text = doc.read_text(encoding="utf-8")
            for link in re.findall(r"\]\(([^)]+)\)", text):
                if link.startswith(("https://", "http://", "mailto:")):
                    continue
                path, _, fragment = link.partition("#")
                target = (doc.parent / path).resolve() if path else doc
                self.assertTrue(target.exists(), f"{doc.name} links to {link}")
                if fragment:
                    page = target.read_text(encoding="utf-8")
                    headings = re.findall(r"^#+ (.+)$", page, re.M)
                    anchors = {catalog.anchor(x) for x in headings}
                    anchors.update(re.findall(r'<a name="([^"]+)"></a>', page))
                    self.assertIn(fragment, anchors, link)

    def test_three_questions_and_reviews(self):
        home = (ROOT / "README.md").read_text(encoding="utf-8")
        core, remainder = home.split("## Open questions · 开放问题")
        discussion, _ = remainder.split("## Reading collection · 文献库")
        core = core.split("## Three questions · 三个核心问题", 1)[1]
        self.check_bilingual_table(core, "comparisons", 3)
        self.check_bilingual_table(discussion, "open-questions", 2)

    def check_bilingual_table(self, block, stem, count):
        rows = [row for row in block.splitlines() if row.startswith("| **")]
        self.assertEqual(len(rows), count)
        en, zh = f"{stem}.md", f"{stem}.zh.md"
        headings = {en: [], zh: []}
        sections = []
        for row in rows:
            question, reading = row.strip("|").split("|")
            english, chinese = question.strip().split("<br>")
            english = english.strip("*")
            self.assertTrue(english.endswith("?"))
            self.assertTrue(chinese.endswith("？"))
            headings[en].append(english)
            headings[zh].append(english.split()[0] + "　" + chinese)
            links = re.findall(r"docs/([a-z-]+(?:\.zh)?\.md)#([a-z-]+)", reading)
            self.assertCountEqual([name for name, _ in links], headings.keys())
            self.assertEqual(links[0][1], links[1][1])
            sections.append(links[0][1])
        self.assertEqual(len(set(sections)), count)
        for name, questions in headings.items():
            doc = (ROOT / "docs" / name).read_text(encoding="utf-8")
            self.assertEqual(re.findall(r"^## (.+)$", doc, re.M), questions)
            for anchor in sections:
                self.assertIn(f'<a name="{anchor}"></a>', doc)

    def test_illustrated_axes_match_guides(self):
        home = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("](assets/axes.svg)", home)
        svg = ElementTree.parse(ROOT / "assets/axes.svg").getroot()
        ids = {node.get("id") for node in svg.iter() if node.get("id")}
        refs = [use.get("{http://www.w3.org/1999/xlink}href").lstrip("#")
                for use in svg.iter("{http://www.w3.org/2000/svg}use")]
        self.assertTrue(set(refs) <= ids)
        self.assertEqual([ref for ref in refs if ref in catalog.AXES], list(catalog.AXES))
        labels = [text.text for text in svg.iter("{http://www.w3.org/2000/svg}text")]
        for name, zh, _, _ in catalog.AXES.values():
            self.assertIn(name, labels)
            self.assertIn(zh, labels)

    def test_illustrations(self):
        for filename in ("README.md", "docs/axes/README.md", "docs/comparisons.md", "docs/comparisons.zh.md",
                         "docs/open-questions.md", "docs/open-questions.zh.md"):
            doc = ROOT / filename
            images = re.findall(r"!\[([^\]]+)\]\(([^)]+\.svg)\)", doc.read_text(encoding="utf-8"))
            self.assertTrue(images, filename)
            for alt, path in images:
                self.assertTrue(alt.strip())
                root = ElementTree.parse(doc.parent / path).getroot()
                self.assertIn("viewBox", root.attrib)
                self.assertIsNotNone(root.find("{http://www.w3.org/2000/svg}title"))

    def test_vote_links_match_across_languages(self):
        poll = "https://github.com/Wangyu0529/awesome-plasticity/issues/1"
        self.assertIn(poll, (ROOT / "README.md").read_text(encoding="utf-8"))
        votes = []
        for name in ("comparisons.md", "comparisons.zh.md"):
            text = (ROOT / "docs" / name).read_text(encoding="utf-8")
            ids = re.findall(re.escape(poll) + r"#issuecomment-(\d+)", text)
            self.assertEqual(len(ids), 5)
            self.assertEqual(len(set(ids)), len(ids))
            votes.append(ids)
        self.assertEqual(votes[0], votes[1])
