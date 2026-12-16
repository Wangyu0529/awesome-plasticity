# ![Awesome Plasticity](assets/cover.svg)

[Six axes 六条主轴](#axes) · [Core 核心问题](#core) · [Open 开放问题](#open) · [Papers 论文](docs/by-question.md) · [Vote 投票](https://github.com/Wangyu0529/awesome-plasticity/issues/1)

A four-legged robot struggled to run in a simulation. Researchers gave a fresh copy its practice logs. The newcomer [soon outscored the original](https://proceedings.mlr.press/v162/nikishin22a/nikishin22a.pdf#page=3).

在仿真实验里，一只四足机器人练了很久，还是跑不好。研究者把它的训练记录交给另一只从零开始的同款机器人，[新手很快就超过了老手](https://proceedings.mlr.press/v162/nikishin22a/nikishin22a.pdf#page=3)。

> **I judge plasticity by the cost of learning the next task.** When scores tie, I favor the model that learns from fewer examples while retaining its old skills.
>
> **我评估可塑性，先看下一次学习的成本。** 今天得分相同，我更看好能用更少样本学会新任务、又能保住旧本领的模型。

<a name="axes"></a>

## Six perspectives · 六条研究主轴

**Imagine teaching that robot to turn.** I use *plasticity* to mean how well a learner can use new experience after prior training. The six perspectives below suggest different tests of that ability.

**现在，想象我们要教这只机器人转弯。** 我说的可塑性，是模型经历训练后，利用新经验继续学习的能力。同一次转弯练习，换一个研究视角，值得记录的东西就不一样了。

![Six perspectives on plasticity · 学习动力学、函数几何、信息论、统计学习理论、记忆与时间尺度、神经科学与元可塑性](assets/axes.svg)

<!-- BEGIN: GENERATED AXES -->

| Axis · 主轴 | Six tests · 六种检验 |
|---|---|
| **[01　Learning Dynamics](docs/axes/dynamics.md)**<br>[学习动力学](docs/axes/dynamics.md#zh) (21) | Compare trials to master a turn at two training stages.<br>比较早期和晚期的模型学转弯要练几次。 |
| **[02　Functional Geometry](docs/axes/geometry.md)**<br>[函数几何](docs/axes/geometry.md#zh) (12) | Improve the turn while preserving the straight gait.<br>寻找改善转弯又保住直行步态的更新方向。 |
| **[03　Information Theory](docs/axes/information.md)**<br>[信息论](docs/axes/information.md#zh) (2) | Measure how well a sign predicts the next action.<br>量化路标为预测转向提供了多少信息。 |
| **[04　Statistical Learning Theory](docs/axes/statistics.md)**<br>[统计学习理论](docs/axes/statistics.md#zh) (10) | Match practice scores, then try unfamiliar bends.<br>练习成绩相当时，换条陌生弯道再比。 |
| **[05　Memory & Timescales](docs/axes/memory.md)**<br>[记忆与时间尺度](docs/axes/memory.md#zh) (7) | Clear short-term state and retest the turn.<br>清空短期状态，复测转弯技巧保留了多少。 |
| **[06　Neuroscience & Metaplasticity](docs/axes/metaplasticity.md)**<br>[神经科学与元可塑性](docs/axes/metaplasticity.md#zh) (10) | Repeat the same stimulus after practice and compare synaptic changes.<br>练习前后给同样的刺激，比较突触的变化。 |

**62 papers** (including 3 preprints) · **6 companion resources**

<!-- END: GENERATED AXES -->

Each paper appears under one primary perspective. [Read across perspectives](docs/axes/README.md) to see what a tie on the track can hide.

每篇论文按选读的主张计入一条主轴。在[跨主轴对读](docs/axes/README.md#zh)里，我把六个视角两两配对，设想了三个实验，看看两台同时冲线的机器人究竟差在哪儿。

<a name="core"></a>

## Three questions · 三个核心问题

| Question · 问题 | My take & further reading · 判断与阅读 |
|---|---|
| **01　When does prior training get in the way?**<br>什么时候接着练反而不如从头练？ | Both models can ace the training set while the fresh one wins on unseen images.<br>训练集上都接近满分，换成新图片，从头练的模型仍可能领先。<br>[English](docs/comparisons.md#history) · [中文](docs/comparisons.zh.md#history) |
| **02　Can one score capture plasticity?**<br>一个分数能概括模型的可塑性吗？ | On the same four cards, switching from color to shape can reverse the ranking.<br>同样四张卡片，从按颜色分改成按形状分，模型排名就可能反转。<br>[English](docs/comparisons.md#measurement) · [中文](docs/comparisons.zh.md#measurement) |
| **03　Does better memory help a model keep learning?**<br>记得更牢，就能一直学下去吗？ | Remembering one language tells us little about the cost of learning the next.<br>记住了上一门语言，不能证明学下一门会更容易。<br>[English](docs/comparisons.md#persistence) · [中文](docs/comparisons.zh.md#persistence) |

<a name="open"></a>

## Open questions · 开放问题

| Question · 问题 | My working view · 我的初步判断 |
|---|---|
| **A　Can an LLM lose plasticity as pretraining loss falls?**<br>大模型的预训练损失在下降，学新任务却可能变慢吗？ | Eight languages can give a model a head start on a ninth. That advantage can shrink with more training.<br>学过八种语言，起初有助于学第九种。继续练下去，这份优势可能缩小。<br>[English](docs/open-questions.md#pretraining) · [中文](docs/open-questions.zh.md#pretraining) |
| **B　Does an accurate neural operator need zero plasticity?**<br>神经算子要准确映射两个无限维函数空间，就必须毫无可塑性吗？ | A fixed rule calls for zero drift. An exact model can still learn a new rule.<br>保持旧映射要求输出零漂移。换了目标，精确作答的模型仍可能一步学会新规则。<br>[English](docs/open-questions.md#operators) · [中文](docs/open-questions.zh.md#operators) |

## Reading collection · 文献库

[Six perspectives · 六条主轴](#axes) · [By evidence · 按证据](docs/by-question.md) · [Methods & code · 方法与代码](docs/index.md)

[English review](docs/comparisons.md) · [中文综述](docs/comparisons.zh.md) · [2026 中文调研存档](docs/review.md)

[Vote for a follow-up experiment · 选出你最想看的实验](https://github.com/Wangyu0529/awesome-plasticity/issues/1)　·　[Suggest a paper or correction · 补充与勘误](https://github.com/Wangyu0529/awesome-plasticity/issues/new)

[CSV](data/catalog.csv) · [JSON](data/records.json) · [BibTeX](references/plasticity.bib) · [Cite](CITATION.cff) · [Contribute](CONTRIBUTING.md) · [Changes](CHANGELOG.md)
