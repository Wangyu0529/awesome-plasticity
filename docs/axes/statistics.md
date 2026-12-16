# 04　Statistical Learning Theory · 统计学习理论

[← Six perspectives · 六条主轴](../../README.md#axes)　·　[中文](#zh)　·　[Papers · 论文](#papers)

## Matching training scores can expose a generalization gap

Two robots handle the practice bends equally well. On a new track, one consistently runs wide. Comparing their errors on **unseen bends at matched training error** reveals a generalization gap. Its cause still needs a separate experiment.

[Berariu et al.’s 2023 clarification](#paper-p057) draws attention to this warm-start gap. [Hare and Tortoise](#paper-a04) uses a slowly moving average to restart the fast learner. [DASH](#paper-a05) studies selective weight shrinkage when data arrive in batches from a stationary distribution. A changing world can make adaptation hard, but even a fixed distribution leaves room for a training history to matter.

**A proposed test would compare warm and fresh starts twice.** With the same example pool and tuning budget, the first comparison would match update counts and the second would match training error. If a test gap remained, a further comparison could measure examples to a common target, as in [cross-equation transfer](#paper-p067). This perspective includes empirical studies of generalization and sample efficiency alongside theoretical analyses.

[Warm starts](../comparisons.md#restart) · [Continual pretraining](../open-questions.md#pretraining)

<a name="zh"></a>

## 把训练成绩拉齐，才看得清泛化差距

两台机器人在练习弯道上的表现一样好，到了新赛道，有一台却总往外冲。**训练误差相近时，两台机器人在陌生弯道上的偏离程度之差，反映了泛化差距。** 差距的成因还需要另做实验来检验。

[Berariu 等在 2023 年的补注](#paper-p057)点明了热启动后的泛化问题。[龟兔网络](#paper-a04)用缓慢移动的参数平均值重启快速学习的网络。[DASH](#paper-a05)则研究从同一分布分批加入数据时，选择性收缩权重有什么作用。即使外界分布一直稳定，训练历史也可能影响泛化。

**一项可行的实验设计是将热启动与从头训练比较两次。** 两组共用相同的样本池和调参预算。第一次比较时，两组的更新次数相同。第二次比较时，两组的训练误差相近。若测试差距依旧，还可以像[跨方程迁移研究](#paper-p067)那样，比较达到同一测试目标各需多少个不同样本。这条主轴也收录泛化与样本效率的实证研究，只有部分工作给出理论分析。

[热启动](../comparisons.zh.md#restart) · [持续预训练](../open-questions.zh.md#pretraining)

<a name="papers"></a>

## Papers · 论文

<!-- BEGIN: GENERATED PAPERS -->

| Study · 论文 | Reading note · 导读 |
|---|---|
| <a name="paper-p060"></a>[Riemannian Walk for Incremental Learning: Understanding Forgetting and Intransigence](https://doi.org/10.1007/978-3-030-01252-6_33)<br>ECCV 2018 · [Record](../../data/records/P060.json) | Separates forgetting from intransigence. Each depends on the incremental protocol and the choice of reference.<br>用两个指标区分遗忘和学习新知识受阻。两者都依赖增量学习流程和参照模型。 |
| <a name="paper-p057"></a>[A study on the plasticity of neural networks](https://arxiv.org/abs/2106.00042)<br>Preprint · arXiv:2106.00042 2021 · [Record](../../data/records/P057.json) | A warm start can worsen held-out performance even with comparable training error. Read the authors’ 2023 clarification.<br>2023 年补注澄清，热启动和从头训练的误差相近时，热启动模型在留出数据上仍可能落后。 |
| <a name="paper-c01"></a>[Improving Language Plasticity via Pretraining with Active Forgetting](https://proceedings.neurips.cc/paper_files/paper/2023/hash/6450ea28ebbc8437bc38775157818172-Abstract-Conference.html)<br>NeurIPS 2023 · [Record](../../data/records/C01.json) · [Code](https://github.com/facebookresearch/language-model-plasticity) | Periodic embedding resets speed adaptation to new languages in masked language models. The tokenizer and objective matter.<br>周期性重置词嵌入能加快所测掩码语言模型学习新语言，结论受分词器和训练目标限制。 |
| <a name="paper-a03"></a>[PLASTIC: Improving Input and Label Plasticity for Sample Efficient Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2023/hash/c464fc4516aca4e68f2a14e67c6f0402-Abstract-Conference.html)<br>NeurIPS 2023 · [Record](../../data/records/A03.json) · [Code](https://github.com/dojeon-ai/PLASTIC) | Changing inputs and changing labels stress different components in the CIFAR controls. The combined RL intervention changes several at once.<br>在 CIFAR 对照中，改变输入与改变标签考验不同组件。强化学习中的组合干预同时改变了多项因素。 |
| <a name="paper-a05"></a>[DASH: Warm-Starting Neural Network Training in Stationary Settings without Loss of Plasticity](https://proceedings.neurips.cc/paper_files/paper/2024/hash/4c5ce1fc8895076f49935951a630be5c-Abstract-Conference.html)<br>NeurIPS 2024 · [Record](../../data/records/A05.json) | Even stationary data can expose a warm-start gap. DASH selectively shrinks weights to reduce memorization of sample noise.<br>即使数据分布平稳，热启动也可能影响泛化。DASH 选择性收缩权重，减轻对样本噪声的记忆。 |
| <a name="paper-p067"></a>[Poseidon: Efficient Foundation Models for PDEs](https://proceedings.neurips.cc/paper_files/paper/2024/hash/84e1b1ec17bb11c57234e96433022a9a-Abstract-Conference.html)<br>NeurIPS 2024 · [Record](../../data/records/P067.json) · [Code](https://github.com/camlab-ethz/poseidon) | Fine-tune on a new equation and compare samples to a common error target. This tests transfer across equations. Longitudinal plasticity would require multiple checkpoints.<br>在未见方程上微调，比较达到同一误差所需的样本数。判断学习能力是否随训练变化还需要多个检查点。 |
| <a name="paper-p066"></a>[Simple and Scalable Strategies to Continually Pre-train Large Language Models](https://openreview.net/forum?id=DimPeeCxKO)<br>Transactions on Machine Learning Research 2024 · [Record](../../data/records/P066.json) | At 10B, compare losses on the old and new English corpora separately. Five percent replay chiefly helps the old corpus. A third domain would test future adaptability.<br>10B 模型回放 5% 旧语料，主要改善旧语料的验证损失。再学一个新领域才能检验后续适应能力。 |
| <a name="paper-a04"></a>[Slow and Steady Wins the Race: Maintaining Plasticity with Hare and Tortoise Networks](https://proceedings.mlr.press/v235/lee24d.html)<br>ICML 2024 · [Record](../../data/records/A04.json) · [Code](https://github.com/dojeon-ai/Hare-Tortoise) | Restoring fit can leave a warm-start generalization gap. A slow moving average supplies weights for periodic restarts.<br>恢复拟合能力后，热启动模型仍可能存在泛化差距。慢网络为快网络提供周期性重启点。 |
| <a name="paper-p064"></a>[Overtrained Language Models Are Harder to Fine-Tune](https://proceedings.mlr.press/v267/springer25a.html)<br>ICML 2025 · [Record](../../data/records/P064.json) | Longer pretraining can hurt performance after instruction tuning. Separate target acquisition from damage to other skills.<br>延长预训练后，部分模型的指令微调成绩下降。需要分开看新技能获得和旧能力损伤。 |
| <a name="paper-c02"></a>[Weight Decay Improves Language Model Plasticity](https://openreview.net/forum?id=zMO9H4hLyR)<br>ICML 2026 · [Record](../../data/records/C02.json) | Higher pretraining weight decay can improve fine-tuning despite worse base loss. The proposed mechanistic links are correlational.<br>增大权重衰减可能让基座损失变差，却改善微调表现。机制解释仍以相关性为主。 |

<!-- END: GENERATED PAPERS -->

[Across perspectives · 跨主轴对读](README.md)　·　[Evidence · 按证据](../by-question.md)　·　[Memory & Timescales · 记忆与时间尺度 →](memory.md)
