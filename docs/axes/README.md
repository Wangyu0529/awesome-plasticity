# Reading across perspectives · 跨主轴对读

[← Home · 首页](../../README.md#axes)　·　[中文](#zh)　·　[Evidence index · 按证据查论文](../by-question.md)

![Six perspectives on plasticity · 可塑性的六条研究主轴](../../assets/axes.svg)

**My starting point is a tie.** Two robots finish a new course in the same time. To find out what each has learned, I would change one thing at a time. These pairings connect results from different studies. The robot tests are my proposals.

### 01 × 04　Change the track

[Learning dynamics](dynamics.md) tracks how fast a model fits a new target. [Statistical learning theory](statistics.md) asks how well that fit travels. Read [Lyle et al.](dynamics.md#paper-p059) alongside [Hare and Tortoise](statistics.md#paper-a04). A learner can recover its training speed and still perform worse on new examples.

**I would plot two gaps.** Compare the robots after the same number of practice runs. Then let each reach the same training error and compare them on unfamiliar bends. A persistent gap on the second test would change my priority from accelerating updates to improving generalization.

### 02 × 05　Change what gets reset

[Functional geometry](geometry.md) and [memory](memory.md) expose two ways a parameter count can mislead. Along [functionally invariant paths](geometry.md#paper-c08), many weights can move with little change to a protected output. In [test-time training](memory.md#paper-c04), a changing hidden state can support adaptation while the shared backbone stays fixed.

**I would replay the same turn before and after clearing temporary state.** Record the steering commands as well as the score. If the improvement disappears, the next experiment should isolate which state carried it. Measuring how far the backbone moved would miss that dependency.

### 03 × 06　Change when feedback arrives

[Information theory](information.md) can describe the dependence between signs and actions. [Neuroscience and metaplasticity](metaplasticity.md) investigate how a learner responds to a teaching signal. Compare [Abel et al.](information.md#paper-e10) with [Ye et al.](metaplasticity.md#paper-b07). Similar behavior can arise from different synaptic rules.

**I would reverse the meaning of the signs and vary the reward delay.** If two robots respond equally well to signs before the reversal but only one relearns under delayed feedback, their original tie hid a difference in learning. Identifying the rule would still require direct measurements or interventions.

<a name="zh"></a>

## 从一次平局开始

**两台机器人在新赛道上同时冲线。** 我想知道这场平局掩盖了什么。下面三组论文各自研究了不同的系统，把它们放在一起，能设计出三个更有辨别力的实验。机器人实验都是我的设想。

### 01 × 04　换一条赛道

[学习动力学](dynamics.md#zh)追踪模型多快能拟合新目标，[统计学习理论](statistics.md#zh)关心这份表现能带到多远。把 [Lyle 等的工作](dynamics.md#paper-p059)和[龟兔网络](statistics.md#paper-a04)放在一起读，可以看到一个容易漏掉的结果。即使恢复训练速度，面对新样本的差距仍可能存在。

**我会画出两种差距。** 先比较练习次数相同时的成绩。再让两台机器人各自练到同样的训练误差，换到陌生弯道上比。若后一项仍有差距，我会把研究重点从加快更新转向改善泛化。

### 02 × 05　换一种重置方式

从[函数几何](geometry.md#zh)和[记忆与时间尺度](memory.md#zh)看，同一份参数记录容易让人做出两种误判。沿[函数不变路径](geometry.md#paper-c08)移动，许多权重变了，受保护的输出却几乎不动。[测试时训练](memory.md#paper-c04)则可以保持共享主干不变，靠更新隐藏状态完成适应。

**我会在清空临时状态前后，重放同一个转弯。** 除了得分，还要记录转向指令。如果清空后进步消失，下一步就该逐一检查承载这份进步的状态。只量主干参数移动了多远，很容易漏掉这条线索。

### 03 × 06　换一个给奖励的时机

[信息论](information.md#zh)能描述动作在多大程度上依赖路标，[神经科学与元可塑性](metaplasticity.md#zh)追踪学习信号如何改变突触。把 [Abel 等](information.md#paper-e10)和 [Ye 等](metaplasticity.md#paper-b07)的工作放在一起，可以看到相似行为背后仍可能有多种更新规则。

**我会先反转路标含义，再分组改变奖励延迟。** 如果两台机器人原来都能准确跟随路标，延迟奖励后却只有一台学会了新规则，原来的平局就掩盖了学习能力的差异。要锁定具体规则，还需要直接测量或干预。

[Three core questions](../comparisons.md) · [三个核心问题](../comparisons.zh.md) · [Vote · 投票](https://github.com/Wangyu0529/awesome-plasticity/issues/1)
