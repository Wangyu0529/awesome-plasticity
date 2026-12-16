# 03　Information Theory · 信息论

[← Six perspectives · 六条主轴](../../README.md#axes)　·　[中文](#zh)　·　[Papers · 论文](#papers)

## A robot can read a sign without learning a new rule

Suppose a robot always follows the arrow at a fork. If left and right occur equally often and independently, the arrow removes one bit of uncertainty about the turn. The controller could be hard-coded. If the meaning of the arrows reverses, that robot might never adapt. This toy calculation uses ordinary mutual information for one decision.

[Abel et al.](#paper-e10) use generalized directed information to describe how observations influence an agent’s behavior over time. [Cheng et al.](#paper-a13) start from universal compression and define local redundancy for a family of nearby models. They estimate a **lower bound** with a synthetic memorization task and use it to rank checkpoints. The first quantity describes an observation–action process. The second aims to predict later training performance.

**A proposed test would reverse the meaning of the signs halfway through training.** The experiment would track dependence on the sign, accuracy and trials to recovery separately. If the robot keeps following the obsolete rule, mutual information between the sign and the turn stays at one bit even as accuracy falls to zero. A [learning curve](dynamics.md) would show whether accuracy recovers.

[Measurement](../comparisons.md#measurement)

<a name="zh"></a>

## 能读懂路标的机器人，也可能学不会新规则

假设岔路口的箭头独立出现，左右各占一半。机器人永远照箭头转，看到箭头就能消除对它转向的 **1 比特**不确定性。一个写死的程序也能做到。一旦箭头的含义反过来，机器人却可能永远学不会新规则。这个算例只用了单次决策的普通互信息。

[Abel 等](#paper-e10)用广义有向信息描述观测如何影响智能体随时间展开的行为。[Cheng 等](#paper-a13)从通用压缩理论出发，研究当前参数附近一族模型的局部冗余度。他们用合成记忆任务估计一个**下界**，再给模型检查点排序。前者描述观测和动作之间的信息流，后者希望预测下一次训练的表现。

**一项实验设想是在训练中途反转路标的含义。** 实验可分别记录动作对路标的依赖、转弯正确率和恢复达标所需的练习次数。在这个例子里，坚持旧规则的机器人每次都会转错，路标和转向之间的互信息却仍是 1 比特。此时，正确率的[学习曲线](dynamics.md#zh)能显示机器人是否逐渐学会了新规则。

[测量边界](../comparisons.zh.md#measurement)

<a name="papers"></a>

## Papers · 论文

<!-- BEGIN: GENERATED PAPERS -->

| Study · 论文 | Reading note · 导读 |
|---|---|
| <a name="paper-e10"></a>[Plasticity as the Mirror of Empowerment](https://openreview.net/forum?id=eOZFqyE9Ok)<br>NeurIPS 2025 Spotlight · [Record](../../data/records/E10.json) | Defines plasticity as information flowing from observations to agent behavior. This quantity can be defined without neural weights.<br>用广义有向信息衡量观测对智能体行为的影响，无需指定神经网络权重。 |
| <a name="paper-a13"></a>[Local Redundancy: An Information-Theoretic Measure of Plasticity from Synthetic Memorization](https://openreview.net/forum?id=ucbH88BgIk)<br>ICML 2026 Spotlight · [Record](../../data/records/A13.json) | Estimates a lower bound on local redundancy via synthetic targets to rank checkpoints for downstream use.<br>用合成记忆任务估计局部冗余度的下界，据此筛选适合下游任务的模型检查点。 |

<!-- END: GENERATED PAPERS -->

[Across perspectives · 跨主轴对读](README.md)　·　[Evidence · 按证据](../by-question.md)　·　[Statistical Learning Theory · 统计学习理论 →](statistics.md)
