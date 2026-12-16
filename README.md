# Awesome Plasticity

> **Your robot struggles to run. Would you keep its trained network or the record of every attempt?**<br>
> **机器人练了很久还是跑不好。只能留一样，你会留下网络权重，还是每次尝试的记录？**

In a simulated running task, researchers gave a fresh agent the experience collected by a struggling one. The newcomer’s score rose rapidly. **Why could the newcomer put those records to better use?**

在四足机器人仿真实验中，研究者把这些记录交给了一个从零开始的智能体。新手的得分快速上升。**既然这些经验有用，为什么收集它们的智能体反而用不好？**

[Nikishin et al., ICML 2022 · Fig. 2](https://proceedings.mlr.press/v162/nikishin22a/nikishin22a.pdf#page=3) · [中文解读](docs/comparisons.zh.md#replay) · [Read the comparison](docs/comparisons.md#replay)

Here, **plasticity** means the ability to keep learning from new experience. How can we tell when training itself makes that harder?<br>
这里说的**可塑性**，是模型从新经验中继续学习的能力。怎样判断过去的训练有没有让下一次学习变难？

## Five questions · 五个研究问题

| Question · 问题 | Read together · 对读 |
|---|---|
| **Would a reset still help if both agents saw exactly the same replay?**<br>让两个智能体反复看完全相同的训练记录，重置网络还有用吗？ | Nikishin et al. × Sokar et al.<br>[English](docs/comparisons.md#replay) · [中文](docs/comparisons.zh.md#replay) · [👍 Vote · 投票](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761798031) |
| **Your classifier knows 40 classes. Add five more. Keep training or start over?**<br>模型已能识别 40 类图片。再加 5 类，接着练还是从头练？ | Dohare et al. × Lee et al.<br>[English](docs/comparisons.md#restart) · [中文](docs/comparisons.zh.md#restart) · [👍 Vote · 投票](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761797655) |
| **Same four cards. Who learns faster if we switch from color to shape?**<br>同样四张卡片，从按颜色分改成按形状分，谁学得更快？ | Lyle et al. × Wang et al.<br>[English](docs/comparisons.md#labels) · [中文](docs/comparisons.zh.md#labels) · [👍 Vote · 投票](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761797285) |
| **Once a model’s temporary memory is cleared, can it still learn a new language faster?**<br>清空临时记忆后，模型学一门新语言还会更快吗？ | Sun et al. × Hernandez-Garcia et al.<br>[English](docs/comparisons.md#memory) · [中文](docs/comparisons.zh.md#memory) · [👍 Vote · 投票](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761798364) |
| **Two learning rules predict the same behavior. What if the reward arrives two seconds late?**<br>两种学习规则都能解释同一个行为。把奖励推迟两秒，能分出它们吗？ | Mehta et al. × Ye et al. × Koplow et al.<br>[English](docs/comparisons.md#reward) · [中文](docs/comparisons.zh.md#reward) · [👍 Vote · 投票](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761798737) |

[Vote for the next deep dive · 给下一篇选题投票](https://github.com/Wangyu0529/awesome-plasticity/issues/1) — Add a 👍 to any question’s comment. 每题一票，可多选。欢迎提出反例。

## Browse the papers · 按问题找论文

<!-- BEGIN: GENERATED QUESTIONS -->

**59 papers** · 3 preprints included · 6 companion resources

| Question · 问题 | Reading list · 论文 |
|---|---|
| **How many updates does it take to learn a new target?**<br>模型要训练多少步，才能学会新任务？ | [Fitting a new target](docs/by-question.md#fitting-a-new-target) (8) |
| **Does the model succeed on examples it has never seen?**<br>练习题做对了，换成没见过的题还能做对吗？ | [Generalization after adaptation](docs/by-question.md#generalization-after-adaptation) (7) |
| **How well do old skills survive learning a new one?**<br>学会一项新技能，原来的本领还剩多少？ | [Retention during adaptation](docs/by-question.md#retention-during-adaptation) (6) |
| **How does experience change an agent’s next decision?**<br>过去的经验如何改变智能体的下一次选择？ | [Agent behavior](docs/by-question.md#agent-behavior) (10) |
| **What can the model recall after the context changes?**<br>换了上下文，刚学到的信息还记得多少？ | [Sequence memory](docs/by-question.md#sequence-memory) (7) |
| **Can we predict which model will learn the next task faster?**<br>新任务还没开始，能预测哪个模型学得更快吗？ | [Predictors and mechanisms](docs/by-question.md#predictors-and-mechanisms) (11) |
| **Which signals make a synapse strengthen or weaken?**<br>什么信号会让突触连接增强或减弱？ | [Synaptic update rules](docs/by-question.md#synaptic-update-rules) (10) |

<!-- END: GENERATED QUESTIONS -->

Each paper has one primary question. [Browse by method or setting](docs/index.md) for overlapping topics and code.<br>
每篇论文按导读聚焦的问题归入一组，也可按[方法与场景](docs/index.md)交叉查找。

[中文综述](docs/review.md) · [CSV](data/catalog.csv) · [JSON](data/records.json) · [BibTeX](references/plasticity.bib) · [Cite](CITATION.cff) · [Suggest a paper or correction · 补充或勘误](https://github.com/Wangyu0529/awesome-plasticity/issues/new) · [Contribute](CONTRIBUTING.md) · [Changes](CHANGELOG.md)
