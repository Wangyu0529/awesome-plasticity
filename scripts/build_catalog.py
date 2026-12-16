#!/usr/bin/env python3
"""Build aggregate catalog files from one JSON record per paper/resource."""
from pathlib import Path
import csv, json, re
from datetime import date

ROOT = Path(__file__).resolve().parents[1]
RECORDS = ROOT / "data" / "records"
OUT = ROOT / "data"

def sort_key(r):
    m = re.match(r"([A-Za-z]+)(\d+)$", r["review_id"])
    return (m.group(1), int(m.group(2))) if m else (r["review_id"], 0)

def clean(v):
    if isinstance(v, list):
        return "; ".join(str(x) for x in v)
    return str(v or "").replace("|", "／").replace("\n", " ")

def venue_en(value):
    return (str(value or "")
            .replace("（论文集发表于2025）", " (proceedings published in 2025)")
            .replace("伴随代码", " companion code"))

MAJOR_ORDER = [
    "Problem Definition",
    "Research Methods",
    "Application Scenarios",
    "Reviews",
    "Community and Tools",
]

MINOR_ORDER = {
    "Problem Definition": [
        "Definitions and Distinctions",
        "Metrics and Evaluation",
        "Mechanistic and Mathematical Accounts",
        "Biological Concepts of Plasticity",
        "Stability, Forgetting, and Memory",
    ],
    "Research Methods": [
        "Resets, Regeneration, and Active Forgetting",
        "Regularization and Optimization",
        "Local Learning and Credit Assignment",
        "Synaptic Rule Discovery",
        "Memory Architectures and Test-Time Learning",
        "Functional Geometry and Stabilization",
    ],
    "Application Scenarios": [
        "Continual Reinforcement Learning",
        "Continual Vision and Supervised Learning",
        "Spiking and Biological Systems",
        "Language Models and Post-Training",
        "Neural Operators",
        "Long-Context and Sequence Memory",
        "Multi-Agent and Embodied Learning",
    ],
    "Reviews": [
        "Research Commentary and Podcasts",
        "Author Explanations and Blog Posts",
    ],
    "Community and Tools": [
        "Continual-Learning Implementations",
        "Test-Time Learning Implementations",
    ],
}

def entry_type_en(value):
    return {
        "期刊论文": "Journal paper",
        "主会论文": "Conference paper",
        "领域会议论文": "Workshop / field-conference paper",
        "预印本": "Preprint",
        "解读/播客": "Commentary / podcast",
        "代码": "Code",
    }.get(value, str(value or ""))

def anchor(value):
    return re.sub(r"[^a-z0-9 -]", "", value.lower()).replace(" ", "-")

def paper_list_sections(records):
    groups = {}
    for r in records:
        for classification in r["classifications"]:
            key = (classification["major"], classification["minor"])
            groups.setdefault(key, []).append(r)
    lines = [
        "The lists below are generated from `data/records/*.json`. Cross-indexed papers may appear in more than one section.",
        "",
    ]
    for major in MAJOR_ORDER:
        major_rows = {r["review_id"]: r for r in records if any(c["major"] == major for c in r["classifications"])}
        if not major_rows:
            continue
        lines += [f"#### {major}", "", f"{len(major_rows)} unique records", ""]
        for minor in MINOR_ORDER[major]:
            rows = groups.get((major, minor), [])
            if not rows:
                continue
            lines += [f"##### {minor}", "", "| Paper or resource | Type | Year | Venue / source |", "|---|---|---:|---|"]
            for r in sorted(rows, key=sort_key):
                lines.append(f"| [{r['title']}]({r['url']}) | {entry_type_en(r.get('entry_type'))} | {r['year']} | {venue_en(r.get('venue'))} |")
            lines.append("")
    return "\n".join(lines).rstrip()

# Each paper contributes one focal claim. Methods and settings are separate facets.
QUESTIONS = {
    "fit": ("Fitting a new target", "新任务拟合", "Training loss over updates or a probe learning curve"),
    "transfer": ("Generalization after adaptation", "适应后的泛化", "Test performance at a stated budget or matched fit"),
    "retention": ("Retention during adaptation", "旧能力保持", "Old-task performance alongside new-task gains"),
    "agent": ("Agent behavior", "智能体行为", "Return, action preferences or directed information"),
    "memory": ("Sequence memory", "序列记忆", "Recall, next-token prediction or memory after a boundary"),
    "diagnostic": ("Predictors and mechanisms", "预测与机制", "A prospective prediction, intervention or conditional result"),
    "rule": ("Synaptic update rules", "突触更新规则", "Weight dynamics, alignment or recovery of a learning rule"),
}
RESOURCES = {"解读/播客", "代码"}


def by_question(records):
    papers = [r for r in records if r["entry_type"] not in RESOURCES]
    groups = {q: [r for r in papers if r["question"] == q] for q in QUESTIONS}
    preprints = sum(r["entry_type"] == "预印本" for r in papers)
    overview = [
        f"**{len(papers)} papers** (including {preprints} preprints) · "
        f"**{len(records) - len(papers)} companion resources**",
        "",
    ]
    sections = [
        "# Paper index · 论文目录",
        "",
        "[Home](../README.md) · [English review](comparisons.md) · [中文综述](comparisons.zh.md) · [Methods and code](index.md)",
        "",
        "The [review](comparisons.md) develops three arguments. This index groups the papers by "
        "the evidence behind them. Each study appears once, under the claim selected for its reading note. "
        "Use the [cross-index](index.md) for overlapping methods and settings.",
        "",
        "综述围绕三个核心问题展开，下面的七类按证据内容整理。每篇论文按导读所选的主张归入一类，"
        "跨领域工作也可从[方法与应用场景](index.md)查找。",
        "",
    ]
    for q, (name, zh, _) in QUESTIONS.items():
        rows = groups[q]
        if not rows:
            continue
        sections.append(f"- [{name} · {zh}](#{anchor(name)}) ({len(rows)})")
    for label, keys in [
        ("Learning · 学习表现", ("fit", "transfer", "retention")),
        ("Behavior · 行为与记忆", ("agent", "memory")),
        ("Explanation · 机制", ("diagnostic", "rule")),
    ]:
        links = [
            f"[{QUESTIONS[key][0]}](docs/by-question.md#{anchor(QUESTIONS[key][0])}) ({len(groups[key])})"
            for key in keys if groups[key]
        ]
        if links:
            overview.append(f"- **{label}**　" + " · ".join(links))
    for q, (name, zh, measure) in QUESTIONS.items():
        if not groups[q]:
            continue
        sections += ["", f"## {name}", "",
                     f"**{zh}** · {measure}", "",
                     "| Study | What to look for |", "|---|---|"]
        for r in sorted(groups[q], key=lambda x: (x["year"], x["title"])):
            venue = venue_en(r["venue"])
            if str(r["year"]) not in venue:
                venue += " " + str(r["year"])
            if r["entry_type"] == "预印本":
                venue = f"Preprint · {venue}"
            code = r.get("code_url") or r.get("code")
            links = f"[Record](../data/records/{r['review_id']}.json)"
            if code:
                links += f" · [Code]({code})"
            sections.append(f"| [{clean(r['title'])}]({r['url']})<br>{clean(venue)} · {links} | {clean(r['reading_note'])} |")
    return "\n".join(overview), "\n".join(sections) + "\n"


def cross_index(records):
    lines = ["# Methods, settings and resources", "",
             "[Home](../README.md) · [One entry per paper](by-question.md) · [中文综述](review.md)", "",
             "Use these overlapping tags to find a particular method or setting. "
             "Reviews here are commentary, podcasts and author posts.", ""]
    used = {(c["major"], c["minor"]) for r in records for c in r["classifications"]}
    for major in MAJOR_ORDER:
        links = [f"[{minor}](#{anchor(minor)})" for minor in MINOR_ORDER[major] if (major, minor) in used]
        if links:
            lines.append(f"- **{major}** · " + " · ".join(links))
    return "\n".join(lines) + "\n\n" + paper_list_sections(records) + "\n"


def replace_generated_block(text, name, content):
    begin = f"<!-- BEGIN: GENERATED {name} -->"
    end = f"<!-- END: GENERATED {name} -->"
    if begin not in text or end not in text:
        raise SystemExit(f"README is missing generated block: {name}")
    before, remainder = text.split(begin, 1)
    _, after = remainder.split(end, 1)
    return before + begin + "\n\n" + content + "\n\n" + end + after

def bib_escape(value):
    return str(value).replace("&", r"\&").replace("%", r"\%").replace("_", r"\_").replace("#", r"\#")

def build_bib(records):
    lines = [
        "% Generated by scripts/build_catalog.py.",
        "% Conference year and arXiv first-posting year are intentionally distinguished.",
        "",
    ]
    for r in records:
        entry_type = ("article" if r.get("entry_type") == "期刊论文" else
                      "inproceedings" if r.get("entry_type") in ("主会论文", "领域会议论文") else "misc")
        fields = [
            ("title", "{" + bib_escape(r["title"]) + "}"),
            ("author", " and ".join(bib_escape(a) for a in r["authors"])),
            ("year", r["year"]),
        ]
        if entry_type == "article":
            fields.append(("journal", bib_escape(r["venue"])))
        elif entry_type == "inproceedings":
            venue = re.sub(r"\s+(Poster|poster|Spotlight|spotlight|Oral|oral|Regular|regular)$", "", r["venue"])
            if "CoLLAs" in venue:
                venue = "Proceedings of the Third Conference on Lifelong Learning Agents"
            fields.append(("booktitle", bib_escape(venue)))
        else:
            fields.append(("howpublished", bib_escape(r["venue"])))
        for key in ("volume", "pages"):
            if r.get(key):
                value = str(r[key])
                if key == "pages":
                    value = re.sub(r"[-–]+", "--", value)
                fields.append((key, value))
        if r.get("doi"):
            fields.append(("doi", r["doi"]))
        fields.append(("url", r["url"]))
        arxiv = r.get("arxiv", "")
        if r.get("entry_type") == "预印本":
            arxiv = r["url"]
        if arxiv:
            fields += [("eprint", arxiv.rsplit("/", 1)[-1]), ("archivePrefix", "arXiv")]
        if "CoLLAs" in r.get("venue", ""):
            fields.append(("note", "CoLLAs 2024; proceedings published in 2025"))
        if entry_type == "misc" and r.get("accessed"):
            fields.append(("note", "Accessed " + r["accessed"]))
        lines.append("@" + entry_type + "{plasticity" + r["review_id"] + ",\n" +
                     ",\n".join("  " + k + " = {" + str(v) + "}" for k, v in fields) +
                     "\n}\n")
    (ROOT / "references" / "plasticity.bib").write_text("\n".join(lines), encoding="utf-8")

def load():
    records = []
    for path in sorted(RECORDS.glob("*.json")):
        if path.name.startswith("_"):
            continue
        with path.open(encoding="utf-8") as f:
            record = json.load(f)
            if record.get("review_id") != path.stem:
                raise SystemExit(f"{path.name}: ID must match filename")
            records.append(record)
    records.sort(key=sort_key)
    ids = [r["review_id"] for r in records]
    titles = [r["title"].strip().lower() for r in records]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate review_id")
    if len(titles) != len(set(titles)):
        raise SystemExit("duplicate title")
    required = ("review_id", "title", "authors", "year", "venue", "url", "major_category", "minor_category", "classifications")
    for r in records:
        missing = [key for key in required if not r.get(key)]
        if missing:
            raise SystemExit(f"{r.get('review_id', '?')}: missing {', '.join(missing)}")
        if r["major_category"] not in MAJOR_ORDER:
            raise SystemExit(f"{r['review_id']}: unknown major_category {r['major_category']}")
        if r["minor_category"] not in MINOR_ORDER.get(r["major_category"], []):
            raise SystemExit(f"{r['review_id']}: unknown minor_category {r['minor_category']}")
        if not r["classifications"]:
            raise SystemExit(f"{r['review_id']}: classifications cannot be empty")
        for classification in r["classifications"]:
            major = classification.get("major")
            minor = classification.get("minor")
            if major not in MAJOR_ORDER or minor not in MINOR_ORDER.get(major, []):
                raise SystemExit(f"{r['review_id']}: unknown classification {major} / {minor}")
        if r["classifications"][0] != {"major": r["major_category"], "minor": r["minor_category"]}:
            raise SystemExit(f"{r['review_id']}: first classification must match primary tags")
        if not r.get("entry_type"):
            raise SystemExit(f"{r['review_id']}: missing entry type")
        if r["entry_type"] not in RESOURCES:
            if r.get("question") not in QUESTIONS:
                raise SystemExit(f"{r['review_id']}: unknown research question")
            for key in ("reading_note", "tasks", "key_findings", "limitations"):
                if not str(r.get(key) or "").strip():
                    raise SystemExit(f"{r['review_id']}: missing {key}")
        posted = r.get("first_preprint_date")
        if r["entry_type"] == "预印本":
            posted = posted or r.get("date")
        if posted and r.get("accessed") and date.fromisoformat(posted) > date.fromisoformat(r["accessed"]):
            raise SystemExit(f"{r['review_id']}: accessed before first posting")
    for field in ("doi", "arxiv"):
        keys = set()
        for r in records:
            value = str(r.get(field) or "").strip().lower()
            if field == "arxiv":
                value = re.sub(r"v[0-9]+$", "", value.rsplit("/", 1)[-1])
            if value and value in keys:
                raise SystemExit(f"{r['review_id']}: duplicate {field} {value}")
            keys.add(value)
    return records

def build(records):
    (OUT / "records.json").write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    columns = [
        ("review_id", "内部键"), ("major_category", "主大类"), ("minor_category", "主小类"),
        ("classifications", "全部分类（大类 > 小类）"),
        ("priority", "优先级"), ("entry_type", "类型"),
        ("title", "标题"), ("authors", "作者"), ("year", "年份"),
        ("venue", "发表场所/来源"), ("status", "状态"), ("url", "原文链接"),
        ("doi", "DOI"), ("category", "主题"), ("key_findings", "核心发现"),
        ("tasks", "实验设置"), ("limitations", "阅读边界"), ("code_url", "代码"),
        ("accessed", "核验日期"), ("question", "主问题"), ("reading_note", "英文导读")]
    with (OUT / "catalog.csv").open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow([label for _, label in columns])
        for r in records:
            row = []
            for key, _ in columns:
                value = r.get(key, "")
                if key == "authors":
                    value = "; ".join(value)
                if key == "classifications":
                    value = "; ".join(f"{c['major']} > {c['minor']}" for c in value)
                if key == "code_url" and not value:
                    value = r.get("code", "")
                row.append(value or "")
            writer.writerow(row)
    overview, paper_table = by_question(records)
    readme = ROOT / "README.md"
    text = replace_generated_block(readme.read_text(encoding="utf-8"), "QUESTIONS", overview)
    readme.write_text(text, encoding="utf-8")
    (ROOT / "docs" / "by-question.md").write_text(paper_table, encoding="utf-8")
    (ROOT / "docs" / "index.md").write_text(cross_index(records), encoding="utf-8")
    build_bib(records)

if __name__ == "__main__":
    records = load()
    build(records)
    print(f"built {len(records)} records")
