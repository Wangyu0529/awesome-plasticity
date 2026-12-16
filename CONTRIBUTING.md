# Contribute a comparison, paper or correction

[Open an issue](https://github.com/Wangyu0529/awesome-plasticity/issues/new) with a link and one sentence about the claim. A section, figure or counterexample helps. English and Chinese are welcome. No local build or internal ID is required to suggest a change.

To vote on the next experiment, give a 👍 to the relevant [proposal](https://github.com/Wangyu0529/awesome-plasticity/issues/1). One reaction per person per proposal. Multiple choices are welcome. Votes indicate interest only.

## What belongs here?

Include work that measures subsequent learning, examines a cause or diagnostic of change, or makes an explicit link to retention, sequence memory or synaptic updates. Explain what the comparison would add. Include null results and competing explanations. A paper on continual learning needs a stated connection to the question being indexed.

For each comparison, identify the source and version, the observation, the reference condition, the data and update budget when available, and a boundary on interpretation. Use third-person narration for experiments. Attribute findings to the researchers, distinguish the review’s interpretation from their results, and describe untested proposals in conditional terms. State whether the abstract or the relevant text and figures were checked.

实验叙述以研究者、模型或实验结果为主语，区分论文发现、综述判断与实验设想。确需说明编者的取舍时，中文使用“我们”。

## Choose a perspective and a piece of evidence

Pick one claim you want a reader to examine. Choose the [perspective](README.md#axes) that makes that claim most useful. Record its `axis` key. These perspectives overlap. Each paper gets one primary entry so counts stay comparable. Link to other guides when a comparison crosses boundaries.

| Key | Choose this perspective for… |
|---|---|
| [`dynamics`](docs/axes/dynamics.md) | Learning curves, training history and the effect of a sequence of updates |
| [`geometry`](docs/axes/geometry.md) | How allowable parameter changes affect outputs, gradients or protected functions |
| [`information`](docs/axes/information.md) | An explicit information measure, such as directed information or local redundancy |
| [`statistics`](docs/axes/statistics.md) | Generalization, sample efficiency and transfer to unseen data |
| [`memory`](docs/axes/memory.md) | Where state is stored and when it is written, retained or cleared |
| [`metaplasticity`](docs/axes/metaplasticity.md) | Synaptic mechanisms, local learning rules and how experience regulates future updates |

Then record one `question` key for the evidence that would settle the claim. The first five keys describe outcomes, the last two address explanations. Each paper has one row in the [evidence index](docs/by-question.md). For example, a gradient projection that protects previous skills can enter through `geometry` and report `retention`. A study of a synaptic rule can enter through `metaplasticity` without having established that the rule itself changes with experience.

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
3. Set `axis` and `question` for each paper. Write short notes in English (`reading_note`) and Chinese (`reading_note_zh`) on the same comparison. Fill the Chinese findings, setting and limitations. Distinguish unavailable details from results you have not yet checked.
4. Add as many method and setting tags as needed from `MINOR_ORDER` in [the builder](scripts/build_catalog.py). The first pair must match `major_category` and `minor_category`.
5. Run the commands below from the repository root. Include generated files with source changes.

```sh
python3 scripts/build_catalog.py
python3 -m unittest discover -s tests
git diff --check
git status --short
```

The builder refreshes the marked `AXES` block in README, the `PAPERS` block in each of the six guides, the evidence and methods indexes, CSV, aggregate JSON and BibTeX. Edit the guide introductions and comparisons outside those blocks. Use the same numbering and names in the [diagram](assets/axes.svg) and guides. Keep old section anchors usable for existing links and votes. Keep the original review’s search window intact.
