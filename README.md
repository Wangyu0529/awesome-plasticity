# Awesome Plasticity

**Can a neural network still learn after prolonged training?** A reading guide to plasticity in continual learning, reinforcement learning, language models and synaptic learning rules.

[中文对读](docs/comparisons.zh.md) · [中文综述](docs/review.md) · [Papers](docs/by-question.md) · [Methods & code](docs/index.md) · [BibTeX](references/plasticity.bib) · [Vote on open questions](https://github.com/Wangyu0529/awesome-plasticity/issues/1)

## Five comparisons

**A puzzle to start with.** Two networks have the same initial error and identical kernel eigenvalues. One fits a target in a single step. Change only the labels and the other network wins. [Work through the two-dimensional example](docs/comparisons.md#1-rank-and-targets).

| Read together | What changes the interpretation? |
|---|---|
| [Wang et al. × Lyle et al.](docs/comparisons.md#1-rank-and-targets) | A spectrum describes available directions. Which directions does the target require? |
| [Berariu et al. × Lee et al. × Dohare et al.](docs/comparisons.md#2-fitting-and-generalization) | Equal steps and equal training loss can give different answers about a warm start. |
| [Primacy bias × ReDo × Injection × PPO](docs/comparisons.md#3-resets-and-experience) | A reset can change both the learner and the data it will collect. |
| [Overtraining × Weight decay × Test-time training](docs/comparisons.md#4-memory-and-fine-tuning) | A gain can live in the base weights, the fine-tuning trajectory or a temporary state. |
| [Rule inference × Evolution × Hebbian dynamics](docs/comparisons.md#5-identifying-a-rule) | Different update rules can explain similar behavior. A change in reward timing may separate them. |

The comparisons distinguish reported findings, our interpretations and proposed tests. The collection is selective. A link to code indicates availability only.

## Find papers by what they test

<!-- BEGIN: GENERATED QUESTIONS -->

**59 papers** · 3 preprints included · 6 companion resources

| Focal claim | Question | Evidence to look for |
|---|---|---|
| [Fitting a new target](docs/by-question.md#fitting-a-new-target) (8) | How quickly can predictions change on the target data? | Training loss over updates or a probe learning curve |
| [Generalization after adaptation](docs/by-question.md#generalization-after-adaptation) (7) | Does the adapted model succeed on held-out examples? | Test performance at a stated budget or matched fit |
| [Retention during adaptation](docs/by-question.md#retention-during-adaptation) (6) | What survives while a new skill is acquired? | Old-task performance alongside new-task gains |
| [Agent behavior](docs/by-question.md#agent-behavior) (10) | Does experience change the agent’s behavior? | Return, action preferences or directed information |
| [Sequence memory](docs/by-question.md#sequence-memory) (7) | What can an evolving state write and retrieve? | Recall, next-token prediction or memory after a boundary |
| [Predictors and mechanisms](docs/by-question.md#predictors-and-mechanisms) (11) | What forecasts or explains a change in learnability? | A prospective prediction, intervention or conditional result |
| [Synaptic update rules](docs/by-question.md#synaptic-update-rules) (10) | Which signals change a connection? | Weight dynamics, alignment or recovery of a learning rule |

<!-- END: GENERATED QUESTIONS -->

Each paper has one home based on the claim selected for comparison. A second [index by method and setting](docs/index.md) lets a paper appear in several places. The [CSV](data/catalog.csv) and [JSON](data/records.json) include experimental settings and limitations.

## Which question should we investigate next?

Add a 👍 to any question below. Each person has one point per question. Votes set reading priorities and carry no scientific weight.

1. [Can changing only the labels reverse which model learns faster?](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761797285)
2. [Does the warm-start gap survive at equal training loss?](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761797655)
3. [Would a reset still help on identical replay data?](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761798031)
4. [After clearing fast memory, is the backbone easier to fine-tune?](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761798364)
5. [Can reward delays distinguish apparently equivalent synaptic rules?](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761798737)

欢迎给感兴趣的问题点 👍，可多选。也欢迎带着反例、原文图表或新的研究问题参与[讨论](https://github.com/Wangyu0529/awesome-plasticity/issues/1)。

[Suggest a paper or correction](https://github.com/Wangyu0529/awesome-plasticity/issues/new) · [How we classify papers](CONTRIBUTING.md) · [What changed](CHANGELOG.md) · [Cite the collection](CITATION.cff)
