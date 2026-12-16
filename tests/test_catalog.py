"""Offline checks for the reading guide and its sources."""
import csv
import json
import re
import unittest
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from scripts import build_catalog as catalog

ROOT = Path(__file__).resolve().parents[1]


class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = catalog.load()
        cls.papers = [r for r in cls.records if r["entry_type"] not in catalog.RESOURCES]

    def test_each_paper_has_one_home(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        guide = (ROOT / "docs/by-question.md").read_text(encoding="utf-8")
        self.assertIn(f"**{len(self.papers)} papers**", readme)
        links = re.findall(r"\[Record\]\(\.\./data/records/(\w+)\.json\)", guide)
        self.assertCountEqual(links, [r["review_id"] for r in self.papers])
        counts = Counter(r["question"] for r in self.papers)
        for q, count in counts.items():
            name = catalog.QUESTIONS[q][0]
            self.assertIn(f"#{catalog.anchor(name)}) ({count})", readme)
            section = guide.split(f"## {name}\n", 1)[1].split("\n## ", 1)[0]
            self.assertEqual(section.count("[Record]("), count)

    def test_exports(self):
        self.assertEqual(self.records, json.loads((ROOT / "data/records.json").read_text(encoding="utf-8")))
        with (ROOT / "data/catalog.csv").open(encoding="utf-8-sig", newline="") as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual([r["内部键"] for r in rows], [r["review_id"] for r in self.records])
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
                ({"question": "other"}, "research question"),
                ({"reading_note": ""}, "reading_note"),
                ({"first_preprint_date": "2030-01-01", "accessed": "2026-10-08"}, "before first posting"),
            ]:
                with self.subTest(changes=changes):
                    source.write_text(json.dumps({**paper, **changes}), encoding="utf-8")
                    with self.assertRaisesRegex(SystemExit, error):
                        catalog.load()

    def test_local_links_and_sections(self):
        docs = list((ROOT / "docs").glob("*.md")) + [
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

    def test_homepage_questions_lead_to_readings(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        tables = re.findall(r"^\| Question .+\n\|---\|---\|\n((?:\| .+\n)+)", text, re.M)
        self.assertEqual(len(tables), 2)
        for table in tables:
            for row in table.splitlines():
                question, reading = row.strip("|").split("|")
                self.assertIn("?", question)
                self.assertIn("？", question)
                self.assertIn("](docs/", reading)
        for row in tables[0].splitlines():
            sections = re.findall(r"docs/comparisons(?:\.zh)?\.md#([a-z-]+)", row)
            self.assertEqual(len(sections), 2)
            self.assertEqual(sections[0], sections[1])
        self.assertEqual(len(tables[1].splitlines()), len({r["question"] for r in self.papers}))

    def test_vote_links_match_across_languages(self):
        files = ["README.md", "docs/comparisons.md", "docs/comparisons.zh.md"]
        ids = [re.findall(r"issues/\d+#issuecomment-\d+", (ROOT / f).read_text(encoding="utf-8"))
               for f in files]
        self.assertGreater(len(ids[0]), 0)
        self.assertEqual(len(ids[0]), len(set(ids[0])))
        self.assertEqual(ids[0], ids[1])
        self.assertEqual(ids[0], ids[2])
