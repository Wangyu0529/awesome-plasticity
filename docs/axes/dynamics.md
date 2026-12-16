# 01　Learning Dynamics · 学习动力学

[← Six perspectives · 六条主轴](../../README.md#axes)　·　[中文](#zh)　·　[Papers · 论文](#papers)

## Transfer can stay positive as learning slows

In a worked example, three robots learn the same turn. A fresh model needs **100 trials** to reach a fixed score. A copy taken early in straight-line training needs **40**. A later copy needs **60**. The late copy saves 40 trials over a fresh start, yet needs 50% more practice than the early one. A comparison with the fresh model alone would miss that decline.

[Lyle et al. (2022)](#paper-p058) studied how a succession of prediction targets makes later targets harder to fit. [Their 2023 study](#paper-p059) found that learning can slow even without saturated units. The [follow-up on multiple causes](#paper-e06) helps explain why a single remedy can fail. In language models, [Hernandez-Garcia et al. (preprint)](#paper-e16) repeatedly tested copies on a held-out language, making the timing of a decline visible.

**A proposed test would track the whole learning curve.** Each copy would receive the same examples, optimizer initialization and update budget. Recording both the initial error and trials to criterion matters because a worse start alone can delay success. If the training curves match but the later copy struggles on unfamiliar bends, the gap concerns [generalization](statistics.md#paper-a04).

[Training history](../comparisons.md#history) · [Continual pretraining](../open-questions.md#pretraining)

<a name="zh"></a>

## 继续练仍然有用，学习优势却在缩小

在这个教学算例中，三台机器人学习同一个转弯动作。从零训练的模型要练 **100 次**才能达标。刚练过一段时间直行的模型只需 **40 次**，继续练了很久直行的模型则要 **60 次**。晚期模型比从头学省了 40 次，却比早期模型多花了 50%。只和从零训练的模型比较，就会漏掉后半段的下降。

[Lyle 等在 2022 年](#paper-p058)研究了接连更换预测目标后，模型为什么越来越难拟合新目标。[2023 年的工作](#paper-p059)发现，即使没有饱和单元，学习也可能变慢。[后续研究](#paper-e06)进一步拆开多种失效机制，解释了单一干预为什么容易失灵。[多语言训练的预印本](#paper-e16)则在多个时间点复制模型，反复试学一门留出的语言，让下降何时出现变得可见。

**拟议的对照实验会记录完整的学习曲线。** 各副本使用相同的样本、优化器初始状态和更新预算。起始误差越大，达标所需的练习次数就可能越多，因此两项都要记录。若训练曲线重合，晚期模型只在陌生弯道上落后，差异就体现在[泛化表现](statistics.md#paper-a04)上。

[训练历史](../comparisons.zh.md#history) · [持续预训练](../open-questions.zh.md#pretraining)

<a name="papers"></a>

## Papers · 论文

<!-- BEGIN: GENERATED PAPERS -->

| Study · 论文 | Reading note · 导读 |
|---|---|
| <a name="paper-p062"></a>[The Primacy Bias in Deep Reinforcement Learning](https://proceedings.mlr.press/v162/nikishin22a.html)<br>ICML 2022 · [Record](../../data/records/P062.json) | Overweighting early experience can hurt later control. Compare the effects of partial resets across replay ratios.<br>过度训练早期数据会妨碍智能体利用后续经验。 |
| <a name="paper-p058"></a>[Understanding and Preventing Capacity Loss in Reinforcement Learning](https://arxiv.org/abs/2204.09560)<br>ICLR 2022 · [Record](../../data/records/P058.json) | Sequential prediction targets can slow later updates. InFeR regularizes features toward their initial representations.<br>连续切换预测目标会拖慢后续学习。InFeR 将特征拉回初始表征附近。 |
| <a name="paper-a02"></a>[Deep Reinforcement Learning with Plasticity Injection](https://proceedings.neurips.cc/paper_files/paper/2023/hash/75101364dc3aa7772d27528ea504472b-Abstract-Conference.html)<br>NeurIPS 2023 · [Record](../../data/records/A02.json) | Injection preserves the prediction at the switch. Some Atari plateaus improve afterwards, at extra memory and compute cost.<br>注入新分支的瞬间预测不变，随后部分 Atari 任务突破平台期，代价是额外计算和存储。 |
| <a name="paper-p063"></a>[The Dormant Neuron Phenomenon in Deep Reinforcement Learning](https://proceedings.mlr.press/v202/sokar23a.html)<br>ICML 2023 · [Record](../../data/records/P063.json) | ReDo recycles low-activity units. Compare dormancy and return separately to see what the intervention changes.<br>ReDo 回收低活跃单元。分别追踪休眠比例和回报，才能看清干预改变了什么。 |
| <a name="paper-p059"></a>[Understanding Plasticity in Neural Networks](https://proceedings.mlr.press/v202/lyle23b.html)<br>ICML 2023 · [Record](../../data/records/P059.json) | Studies how rapidly predictions can change. Reduced plasticity can occur even in the absence of saturated units.<br>以预测改变的速度度量学习能力。即使没有饱和单元，学习仍可能变慢。 |
| <a name="paper-a06"></a>[A Study of Plasticity Loss in On-Policy Deep Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2024/hash/ce7984e36d58659211a8dc7d5457cd6f-Abstract-Conference.html)<br>NeurIPS 2024 · [Record](../../data/records/A06.json) | In the tested PPO settings, injection and CReLU give less consistent gains than in prior off-policy studies.<br>在所测 PPO 任务中，注入和 CReLU 的收益没有此前离策略实验中稳定。 |
| <a name="paper-a01"></a>[Loss of plasticity in deep continual learning](https://www.nature.com/articles/s41586-024-07711-7)<br>Nature 2024 · [Record](../../data/records/A01.json) · [Code](https://github.com/shibhansh/loss-of-plasticity) | As CIFAR-100 grows, the incremental baseline falls behind retraining on the same classes. Old examples remain available (Fig. 2b).<br>CIFAR-100 逐批增加类别时，即使保留全部旧样本，接着练的模型也会落后于从头重训的模型（图 2b）。 |
| <a name="paper-e02"></a>[Overestimation, Overfitting, and Plasticity in Actor-Critic: the Bitter Lesson of Reinforcement Learning](https://proceedings.mlr.press/v235/nauman24a.html)<br>ICML 2024 · [Record](../../data/records/E02.json) | In SAC, interventions change overestimation, overfitting and plasticity together. Return alone cannot separate them.<br>在 SAC 中，干预同时改变过估计、过拟合与可塑性。只看回报很难区分三者。 |
| <a name="paper-e03"></a>[Revisiting Plasticity in Visual Reinforcement Learning: Data, Modules and Training Stages](https://openreview.net/forum?id=0aR1s9YxoL)<br>ICLR 2024 poster · [Record](../../data/records/E03.json) | In visual DrQ-v2 tasks, the critic and the timing of replay matter. The module comparison is specific to this training setup.<br>在 DrQ-v2 视觉任务中，价值网络和经验回放的时机都会影响表现。 |
| <a name="paper-e04"></a>[The Dormant Neuron Phenomenon in Multi-Agent Reinforcement Learning Value Factorization](https://proceedings.neurips.cc/paper_files/paper/2024/hash/3eec5006051d9544e717067de3220198-Abstract-Conference.html)<br>NeurIPS 2024 · [Record](../../data/records/E04.json) · [Code](https://github.com/xmu-rl-3dv/ReBorn) | ReBorn redistributes activity in value-factorization networks while protecting action preferences under stated assumptions.<br>ReBorn 在价值分解网络中重新分配神经元活动，在给定假设下保留动作偏好。 |
| <a name="paper-e05"></a>[Activation by Interval-wise Dropout: A Simple Way to Prevent Neural Networks from Plasticity Loss](https://proceedings.mlr.press/v267/park25b.html)<br>ICML 2025 · [Record](../../data/records/E05.json) | Applies dropout by activation interval and tracks learning across changing tasks. Ordinary dropout is a distinct control.<br>按激活值区间施加随机失活，用普通随机失活作对照，跟踪任务变化后的表现。 |
| <a name="paper-e06"></a>[Disentangling the Causes of Plasticity Loss in Neural Networks](https://proceedings.mlr.press/v274/lyle25a.html)<br>CoLLAs 2024 (proceedings published in 2025) · [Record](../../data/records/E06.json) | Separates several mechanisms in nonstationary settings and tests joint interventions. Single remedies leave failure modes uncovered.<br>分开检验多种失效机制，发现只针对一种机制的干预会漏掉其他情形。 |
| <a name="paper-e08"></a>[Maintaining Plasticity in Continual Learning via Regenerative Regularization](https://proceedings.mlr.press/v274/kumar25a.html)<br>CoLLAs 2024 (proceedings published in 2025) · [Record](../../data/records/E08.json) | Pulls parameters toward their initial values to preserve later learning. The reference point differs from ordinary L2 regularization.<br>将参数拉回初始值以维持后续学习能力。普通 L2 正则化的参照点是零。 |
| <a name="paper-a07"></a>[Self-Normalized Resets for Plasticity in Continual Learning](https://openreview.net/forum?id=G82uQztzxl)<br>ICLR 2025 Poster · [Record](../../data/records/A07.json) | A statistical test triggers resets of inactive units. In the small Transformer experiments, attention also receives regularization.<br>通过统计检验决定何时重置低活跃单元。小型 Transformer 实验还加入了注意力正则化。 |
| <a name="paper-e12"></a>[Stay Hungry, Keep Learning: Sustainable Plasticity for Deep Reinforcement Learning](https://proceedings.mlr.press/v267/zhou25am.html)<br>ICML 2025 · [Record](../../data/records/E12.json) | Combines reset and distillation in a PPO actor. Distillation can preserve knowledge while adding a training cost.<br>在 PPO 策略网络中结合重置与蒸馏。保留旧行为需要额外训练。 |
| <a name="paper-e13"></a>[The Dual Nature of Plasticity Loss in Deep Continual Learning: Dissection and Mitigation](https://openreview.net/forum?id=vvD0Bre3Dk)<br>NeurIPS 2025 · [Record](../../data/records/E13.json) | Distinguishes failure to fit from unstable dynamics with degraded test performance using finite-time Lyapunov exponents.<br>用有限时间李雅普诺夫指数区分拟合困难与训练不稳定伴随的测试表现下降。 |
| <a name="paper-e15"></a>[Activation Function Design Sustains Plasticity in Continual Learning](https://openreview.net/forum?id=XZf6wObHX4)<br>ICLR 2026 Poster · [Record](../../data/records/E15.json) | Varies the negative branch of activations and measures continued adaptation across supervised and control tasks.<br>改变激活函数的负半轴，研究持续适应能力。 |
| <a name="paper-e16"></a>[Can Scale Save Us From Plasticity Loss in Large Language Models?](https://arxiv.org/abs/2606.24752)<br>Preprint · arXiv:2606.24752 2026 · [Record](../../data/records/E16.json) | Repeatedly probes a held-out language during multilingual training. Larger models delay the observed decline within the tested range.<br>在多语言训练中反复试学越南语。所测范围内，较大模型的试学表现较晚开始下降。 |
| <a name="paper-p061"></a>[Learning Dynamics of Continual Learning: A Unified View of Data Attribution, Forgetting, and Plasticity Loss](https://arxiv.org/abs/2609.33620)<br>Preprint · arXiv:2609.33620 2026 · [Record](../../data/records/P061.json) | Links update interactions to forgetting and future learnability. Evaluate predictions on fresh future tasks.<br>用更新间的相互作用联系遗忘与未来可学习性，预测还需在未见任务上检验。 |
| <a name="paper-p065"></a>[Predicting Plasticity in Deep Continual Learning: A Theoretical Perspective](https://openreview.net/forum?id=Z8JDztVnTJ)<br>NeurIPS 2026 Poster · [Record](../../data/records/P065.json) | Rank alone can misorder checkpoints for a given target. Optimization readiness uses target gradients and bounds one-step gain under assumptions.<br>秩可能给出错误排序。作者引入目标梯度，在特定假设下给出单步优化增益的下界。 |
| <a name="paper-a10"></a>[The Rank and Gradient Lost in Non-stationarity: Sample Weight Decay for Mitigating Plasticity Loss in Reinforcement Learning](https://openreview.net/forum?id=5DpzzTPnJZ)<br>ICLR 2026 Poster · [Record](../../data/records/A10.json) | Separates shrinking gradients from NTK rank loss. Sample weight decay acts on replay samples, unlike parameter decay.<br>将梯度变小与神经切线核降秩分开。这里衰减的是回放样本的权重。 |

<!-- END: GENERATED PAPERS -->

[Across perspectives · 跨主轴对读](README.md)　·　[Evidence · 按证据](../by-question.md)　·　[Functional Geometry · 函数几何 →](geometry.md)
