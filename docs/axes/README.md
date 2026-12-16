# Reading across perspectives · 跨主轴对读

[← Home · 首页](../../README.md#axes)　·　[中文](#zh)　·　[Evidence index · 按证据查论文](../by-question.md)

![Six perspectives on plasticity · 可塑性的六条研究主轴](../../assets/axes.svg)

**Two robots finish a new course in the same time.** Three proposed experiments explore what that tie might hide. Each draws on a pair of research perspectives. The racetrack provides a common setting for comparing studies conducted on different systems.

### 01 × 04　Change the track

[Learning dynamics](dynamics.md) tracks how fast a model fits a new target. [Statistical learning theory](statistics.md) examines how well the model generalizes. Together, [Lyle et al.](dynamics.md#paper-p059) and [Hare and Tortoise](statistics.md#paper-a04) highlight a distinction. A model can recover its training speed and still perform worse on new examples.

**The experiment would compare two gaps.** The first is the difference in performance after the same number of practice runs. The second is the difference on unfamiliar bends once both robots reach the same training error. A persistent gap on the second test would point to a generalization problem even after the training gap closes.

### 02 × 05　Change what gets reset

[Functional geometry](geometry.md) and [memory](memory.md) expose two ways a parameter count can mislead. Along [functionally invariant paths](geometry.md#paper-c08), many weights can move with little change to a protected output. In [test-time training](memory.md#paper-c04), a changing hidden state can support adaptation while the shared backbone stays fixed.

**Each robot would repeat the same turn before and after a reset of temporary state.** The comparison would track steering commands as well as scores. If the gain disappeared after the reset, separate resets of each state could reveal which one carried it. Measuring changes in backbone weights alone would miss this dependency.

### 03 × 06　Change when feedback arrives

[Information theory](information.md) can describe the dependence between signs and actions. [Neuroscience and metaplasticity](metaplasticity.md) examine how a learner responds to a teaching signal. The work of [Abel et al.](information.md#paper-e10) and [Ye et al.](metaplasticity.md#paper-b07) raises the possibility that similar responses to signs could arise from different synaptic rules.

**The signs would reverse meaning, and groups would receive rewards after different delays.** If the two robots responded equally well before the reversal but only one relearned under delayed feedback, their original tie would have hidden a difference in learning. Identifying the rule would still require direct measurements or interventions.

<a name="zh"></a>

## 从一次平局开始

**两台机器人在新赛道上同时冲线。** 同样的成绩可能掩盖不同的学习过程。下文把六个研究视角两两配对，提出三个实验设想。论文各自研究了不同的系统，机器人赛道是为比较这些结果而设的共同情境。

### 01 × 04　换一条赛道

[学习动力学](dynamics.md#zh)追踪模型多快能拟合新目标，[统计学习理论](statistics.md#zh)关注模型在未见样本上的表现。[Lyle 等的工作](dynamics.md#paper-p059)和[龟兔网络](statistics.md#paper-a04)共同提示，即使学习速度恢复了，泛化差距也可能依然存在。

**这项实验可以比较两种差距。** 第一种是两台机器人练习相同次数后的成绩差距。第二种是两台机器人达到相同训练误差后，在陌生弯道上的成绩差距。如果训练误差已经追平，第二种差距却依然存在，就需要进一步检验泛化能力。

### 02 × 05　换一种重置方式

从[函数几何](geometry.md#zh)和[记忆与时间尺度](memory.md#zh)看，同一份参数记录容易让人做出两种误判。沿[函数不变路径](geometry.md#paper-c08)移动，许多权重变了，受保护的输出却几乎不动。[测试时训练](memory.md#paper-c04)则可以保持共享主干不变，靠更新隐藏状态完成适应。

**两台机器人分别在清空临时状态前后重复同一个转弯。** 比较指标包括得分与转向指令。若清空后进步消失，后续实验可以逐项重置不同状态，定位哪一项保存了转弯技巧。只看主干参数的变化幅度，很容易漏掉这条线索。

### 03 × 06　换一个给奖励的时机

[信息论](information.md#zh)能描述动作在多大程度上依赖路标，[神经科学与元可塑性](metaplasticity.md#zh)追踪学习信号如何改变突触。把 [Abel 等](information.md#paper-e10)和 [Ye 等](metaplasticity.md#paper-b07)的工作放在一起，可以看到相似行为背后仍可能有多种更新规则。

**路标含义反转后，各组机器人收到奖励的时间也不同。** 如果两台机器人原来都能准确跟随路标，延迟奖励后却只有一台学会了新规则，原来的平局就掩盖了学习能力的差异。要识别具体规则，还需要直接测量或干预。

[Three core questions](../comparisons.md) · [三个核心问题](../comparisons.zh.md) · [Vote · 投票](https://github.com/Wangyu0529/awesome-plasticity/issues/1)
