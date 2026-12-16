# ![Awesome Plasticity](assets/cover.svg)

[中文综述](docs/comparisons.zh.md) · [English](docs/comparisons.md) · [Papers 论文](docs/by-question.md) · [Vote 投票](https://github.com/Wangyu0529/awesome-plasticity/issues/1)

A four-legged robot struggled to run in a simulation. Researchers gave a fresh copy its practice logs. The newcomer [soon outscored the original](https://proceedings.mlr.press/v162/nikishin22a/nikishin22a.pdf#page=3).

在仿真实验里，一只四足机器人练了很久，还是跑不好。研究者把它的训练记录交给另一只从零开始的同款机器人，[新手很快就超过了老手](https://proceedings.mlr.press/v162/nikishin22a/nikishin22a.pdf#page=3)。

> **I judge plasticity by the cost of learning the next task.** When scores tie, I favor the model that learns from fewer examples while retaining its old skills.
>
> **我评估可塑性，先看下一次学习的成本。** 今天得分相同，我更看好能用更少样本学会新任务、又能保住旧本领的模型。

## Three questions · 三个核心问题

| Question · 问题 | My take & further reading · 判断与阅读 |
|---|---|
| **01　When does prior training get in the way?**<br>什么时候接着练反而不如从头练？ | Both models can ace the training set while the fresh one wins on unseen images.<br>训练集上都接近满分，换成新图片，从头练的模型仍可能领先。<br>[English](docs/comparisons.md#history) · [中文](docs/comparisons.zh.md#history) |
| **02　Can one score capture plasticity?**<br>一个分数能概括模型的可塑性吗？ | On the same four cards, switching from color to shape can reverse the ranking.<br>同样四张卡片，从按颜色分改成按形状分，模型排名就可能反转。<br>[English](docs/comparisons.md#measurement) · [中文](docs/comparisons.zh.md#measurement) |
| **03　Does better memory help a model keep learning?**<br>记得更牢，就能一直学下去吗？ | Remembering one language tells us little about the cost of learning the next.<br>记住了上一门语言，不能证明学下一门会更容易。<br>[English](docs/comparisons.md#persistence) · [中文](docs/comparisons.zh.md#persistence) |

## Reading collection · 文献库

<!-- BEGIN: GENERATED QUESTIONS -->

**59 papers** (including 3 preprints) · **6 companion resources**

- **Learning · 学习表现**　[Fitting a new target](docs/by-question.md#fitting-a-new-target) (8) · [Generalization after adaptation](docs/by-question.md#generalization-after-adaptation) (7) · [Retention during adaptation](docs/by-question.md#retention-during-adaptation) (6)
- **Behavior · 行为与记忆**　[Agent behavior](docs/by-question.md#agent-behavior) (10) · [Sequence memory](docs/by-question.md#sequence-memory) (7)
- **Explanation · 机制**　[Predictors and mechanisms](docs/by-question.md#predictors-and-mechanisms) (11) · [Synaptic update rules](docs/by-question.md#synaptic-update-rules) (10)

<!-- END: GENERATED QUESTIONS -->

[Vote for a follow-up experiment · 选出你最想看的实验](https://github.com/Wangyu0529/awesome-plasticity/issues/1)　·　[Suggest a paper or correction · 补充与勘误](https://github.com/Wangyu0529/awesome-plasticity/issues/new)

[Methods & code](docs/index.md) · [2026 中文调研存档](docs/review.md) · [CSV](data/catalog.csv) · [JSON](data/records.json) · [BibTeX](references/plasticity.bib) · [Cite](CITATION.cff) · [Contribute](CONTRIBUTING.md) · [Changes](CHANGELOG.md)
