# 02　Functional Geometry · 函数几何

[← Six perspectives · 六条主轴](../../README.md#axes)　·　[中文](#zh)　·　[Papers · 论文](#papers)

## Identical predictions can hide different next steps

Two models can agree on **every input** and change by different amounts after one update. This worked example uses the operator $G_{a,b}(u)=ab u$ on square-integrable functions. Both $(1,1)$ and $(2,1/2)$ give the identity. For a unit-norm input and a new target $2u$, the half squared error is $L=(ab-2)^2/2$.

One simultaneous gradient step of size 0.1 adds $(0.1b,0.1a)$ at either starting point. The first pair becomes $(1.1,1.1)$ and gives **1.21u**. The second becomes $(2.05,0.7)$ and gives **1.435u**. The two models have the same starting error, yet the same optimizer sees different gradients.

[Functionally invariant paths](#paper-c08) move parameters while approximately preserving selected outputs. [SLE-FNO](#paper-p068) freezes an operator and lets a new layer adapt. In a proposed robot experiment, researchers could track **which parameters change, how much the robot’s straight gait drifts and how far its turning error falls**. The distinction also matters for [one-step predictions from rank and gradients](dynamics.md#paper-p065).

[Four cards](../comparisons.md#labels) · [Neural operators](../open-questions.md#operators)

<a name="zh"></a>

## 今天处处答得一样，下一步却可以走得不同

这个教学算例在平方可积函数空间上定义算子 $G_{a,b}(u)=ab u$。两组参数 $(1,1)$ 和 $(2,1/2)$ 都能对**任意输入**精确实现恒等映射。现在取单位范数的输入，把目标换成 $2u$，平方误差的一半为 $L=(ab-2)^2/2$。

用 0.1 的学习率同步更新两个参数。在这两个起点，增量都是 $(0.1b,0.1a)$。第一组变成 $(1.1,1.1)$，输出 **1.21u**。第二组变成 $(2.05,0.7)$，输出 **1.435u**。两组参数落在同一条等值线上，起始误差相同，在这两点算出的梯度却不同。

[函数不变路径](#paper-c08)允许参数移动，同时近似保护选定的旧输出。[SLE-FNO](#paper-p068)冻结原算子，把学习交给新增的一层。在机器人学习转弯的实验设想中，研究者可以同时记录**哪些参数动了、直行动作偏了多少、转弯误差降了多少**。其中，转弯误差在第一次更新后下降了多少，可以用来检验[秩和目标梯度对单步进展的预测](dynamics.md#paper-p065)。

[四张卡片](../comparisons.zh.md#labels) · [神经算子](../open-questions.zh.md#operators)

<a name="papers"></a>

## Papers · 论文

<!-- BEGIN: GENERATED PAPERS -->

| Study · 论文 | Reading note · 导读 |
|---|---|
| <a name="paper-c08"></a>[Engineering flexible machine learning systems by traversing functionally invariant paths](https://www.nature.com/articles/s42256-024-00902-x)<br>Nature Machine Intelligence 2024 · [Record](../../data/records/C08.json) | Moves along an approximately function-preserving path while meeting new constraints. Check which functions were protected.<br>沿近似保持旧功能的路径调整参数，满足新约束。需查清具体保护了哪些输出。 |
| <a name="paper-b03"></a>[Hebbian Learning based Orthogonal Projection for Continual Learning of Spiking Neural Networks](https://openreview.net/forum?id=MeB86edZ1P)<br>ICLR 2024 poster · [Record](../../data/records/B03.json) · [Code](https://github.com/pkuxmq/HLOP-SNN) | A Hebbian estimate of an activity subspace guides projection to protect previous tasks in spiking networks.<br>学习旧活动子空间，用投影减少对旧任务的干扰。 |
| <a name="paper-b05"></a>[Synaptic Weight Distributions Depend on the Geometry of Plasticity](https://openreview.net/forum?id=x5txICnnjC)<br>ICLR 2024 spotlight · [Record](../../data/records/B05.json) | Different geometries of synaptic updates predict different weight distributions. A matching distribution leaves alternative mechanisms open.<br>不同突触更新几何可预测不同的权重分布，分布吻合仍可能有多种解释。 |
| <a name="paper-a08"></a>[Mitigating Plasticity Loss in Continual Reinforcement Learning by Reducing Churn](https://proceedings.mlr.press/v267/tang25g.html)<br>ICML 2025 · [Record](../../data/records/A08.json) · [Code](https://github.com/bluecontra/C-CHAIN) | Relates changes in network outputs per update to the neural tangent kernel (NTK) spectrum. C-CHAIN also changes the step size.<br>把每步输出漂移与神经切线核的谱联系起来。C-CHAIN 也改变了步长。 |
| <a name="paper-a09"></a>[Barriers for Learning in an Evolving World:  Mathematical Understanding of Loss of Plasticity](https://openreview.net/forum?id=g6kof5fSba)<br>ICLR 2026 Poster · [Record](../../data/records/A09.json) · [Code](https://github.com/ajoudaki/loss-of-plasticity) | Frozen and duplicated units can trap learning in the dynamical systems studied. The analysis depends on the stability of those sets.<br>分析冻结或重复单元在何种条件下使训练受困。 |
| <a name="paper-e17"></a>[Mitigating Plasticity Loss through Architectural Design in Continual Learning](https://openreview.net/forum?id=pAhGjPOlwy)<br>ICML 2026 · [Record](../../data/records/E17.json) | Interpolates fixed and learned branches under several RL shifts. Bounds on output change depend on the architecture.<br>在强化学习中混合固定分支与可训练分支，输出变化的上界依赖具体架构。 |
| <a name="paper-c03"></a>[On the Plasticity and Stability for Post-Training Large Language Models](https://openreview.net/forum?id=lOR6zI5peb)<br>ICML 2026 · [Record](../../data/records/C03.json) | Measures the trade-off between reasoning gains and retained abilities during GRPO post-training.<br>在 GRPO 后训练中用软投影缓解梯度冲突，同时评估推理增益与旧能力保留。 |
| <a name="paper-e18"></a>[Plasticity Activation via Polar Operator: A Plug-in Method for Balancing Stability and Plasticity](https://openreview.net/forum?id=b7P2WegaBY)<br>ICML 2026 · [Record](../../data/records/E18.json) | Restores weak gradient directions under anti-forgetting constraints. Inspect both old and new scores.<br>恢复防遗忘约束下受抑制的梯度方向，对照新旧任务的得分。 |
| <a name="paper-a11"></a>[Preserving Plasticity in Continual Learning via Dynamical Isometry](https://openreview.net/forum?id=vJCOWSkMuq)<br>ICML 2026 · [Record](../../data/records/A11.json) | Uses layer Jacobian singular values to regulate signal propagation. Actual adaptation still needs a task-level test.<br>用各层雅可比矩阵的奇异值调节信号传播，再通过新任务检验适应效果。 |
| <a name="paper-p068"></a>[SLE-FNO: Single-layer extensions for task-agnostic continual learning in Fourier neural operators](https://doi.org/10.1088/1402-4896/ae6bdd)<br>Physica Scripta 2026 · [Record](../../data/records/P068.json) | A frozen Fourier neural operator retains its original mapping while an extra layer adapts to a new flow regime. Track where new parameters enter before attributing plasticity to the backbone.<br>冻结傅里叶神经算子，增加一层学习新的流动状态。新任务成绩反映了扩展后系统的能力。 |
| <a name="paper-e19"></a>[SPHERE: Mitigating the Loss of Spectral Plasticity in Mixture-of-Experts for Deep Reinforcement Learning](https://openreview.net/forum?id=hXyv6xeHkO)<br>ICML 2026 · [Record](../../data/records/E19.json) | Derives an expert-level spectral proxy for mixture-of-experts policies. The reported tests are in continuous control.<br>对混合专家策略中的每位专家分别估计谱指标。目前的检验集中在连续控制。 |
| <a name="paper-a12"></a>[Spectral Collapse Drives Loss of Plasticity in Deep Continual Learning](https://openreview.net/forum?id=O6rHSkpYJU)<br>ICML 2026 · [Record](../../data/records/A12.json) | Examines Hessian spectral collapse at task switches. The theoretical conditions concern a linearized ReLU model.<br>分析任务切换时 Hessian 矩阵的谱坍缩，理论条件针对线性化的 ReLU 模型。 |

<!-- END: GENERATED PAPERS -->

[Across perspectives · 跨主轴对读](README.md)　·　[Evidence · 按证据](../by-question.md)　·　[Information Theory · 信息论 →](information.md)
