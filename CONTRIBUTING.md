# Contribute a comparison, paper or correction

[Open an issue](https://github.com/Wangyu0529/awesome-plasticity/issues/new) with a link and one sentence about the claim. A section, figure or counterexample helps. English and Chinese are welcome. No local build or internal ID is required to suggest a change.

To vote on the next experiment, give a 👍 to the relevant [proposal](https://github.com/Wangyu0529/awesome-plasticity/issues/1). One reaction per person per proposal. Multiple choices are welcome. Votes indicate interest only.

## What belongs here?

Include work that measures subsequent learning, examines a cause or diagnostic of change, or makes an explicit link to retention, sequence memory or synaptic updates. Explain what the comparison would add. Include null results and competing explanations. A paper on continual learning needs a stated connection to the question being indexed.

For each comparison, identify the source and version, the observation, the reference condition, the data and update budget when available, and a boundary on interpretation. Separate the paper’s result from our inference and a potential test. State whether the abstract or the relevant text and figures were checked. Label a proposed experiment as such.

## Choose one focal claim

The unit of classification is the claim selected for the reading note. Choose the quantity that would settle it and record one `question` key. The first five keys describe outcomes. The last two address explanations. This choice gives each paper a single row in [the reading guide](docs/by-question.md).

| Key | Use when the comparison turns on… |
|---|---|
| `fit` | Optimization progress or an adaptation probe under a stated budget |
| `transfer` | Generalization or downstream scores after adaptation |
| `retention` | What happens to previous abilities while learning something new |
| `agent` | An agent’s return, choices or response to observations |
| `memory` | Writing or retrieving information in a sequence or internal state |
| `diagnostic` | Prediction or explanation of a change in later learning |
| `rule` | How a weight or feedback pathway changes, or how that rule is inferred |

For example, a controlled prediction-loss probe on an RL network goes under `fit`. A return comparison goes under `agent`. A test of whether an earlier statistic predicts probe loss goes under `diagnostic`. For a mixed paper, make the deciding measurement explicit in its note and put other contributions in `classifications`. Two papers with the same key may still differ in target, budget and reference.

## Change the data

1. Copy [the template](data/records/_template.json) to an unused filename in `data/records/`. Match `review_id` to the filename stem. Keep that key stable for updates.
2. Use one record per work. Prefer the formal version, retaining preprint identifiers and dates. Check DOI and arXiv IDs before adding a duplicate. Keep preprints, commentary and code distinct.
3. Set `question` and a short English `reading_note` for papers. Fill the Chinese findings, setting and limitations. Distinguish unavailable details from results you have not yet checked.
4. Add as many method and setting tags as needed from `MINOR_ORDER` in [the builder](scripts/build_catalog.py). The first pair must match `major_category` and `minor_category`.
5. Run the commands below from the repository root. Include generated files with source changes.

```sh
python3 scripts/build_catalog.py
python3 -m unittest discover -s tests
git diff --check
git status --short
```

The builder updates only the marked paper counts and index links in README, both paper indexes, CSV, aggregate JSON and BibTeX. The three bilingual review sections group related research claims. Edit them and the surrounding README by hand. Keep old section anchors usable for existing links and votes. Keep the original review’s search window intact.
