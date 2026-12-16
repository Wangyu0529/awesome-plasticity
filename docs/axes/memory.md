# 05　Memory & Timescales · 记忆与时间尺度

[← Six perspectives · 六条主轴](../../README.md#axes)　·　[中文](#zh)　·　[Papers · 论文](#papers)

## The lifetime of a memory changes the claim

A robot learns one tricky bend. It handles the next lap perfectly, loses the trick after a restart, then relearns it in two trials instead of twenty. In this thought experiment, the first lap after restart measures retention. **The second learning curve reveals savings that a single score misses.**

[TTT](#paper-c04) trains a hidden state inside the sequence. [Titans](#paper-e14) writes to a neural memory at test time. [Nested Learning](#paper-c06) organizes updates by frequency. These designs make it important to name the state that changes and the boundary it survives. Frequent updates can still leave a durable memory.

**A proposed test would compare three copies of the same model.** The first would retain the full context, the second would lose the context, and the third would also lose its writable test-time memory. Backbone weights would remain identical during the reset. Each copy would face three tests, covering immediate recall, relearning the same bend and learning a new one. The last comparison parallels [repeated probes on a held-out language](dynamics.md#paper-e16).

[Retention and memory](../comparisons.md#persistence) · [Language probes](../open-questions.md#pretraining)

<a name="zh"></a>

## 重启后忘了动作，再学却可能快得多

设想机器人第一次练一个急弯用了 20 次，下一圈跑得很顺。重启后第一圈又失败了，这回却只练 2 次就学会。重启后的第一圈测的是保留了多少。**再画一条学习曲线，才看得见第一次练习省下了多少工夫。**

[TTT](#paper-c04)在序列内部训练隐藏状态，[Titans](#paper-e14)在测试时向神经记忆写入信息，[嵌套学习](#paper-c06)按不同频率组织更新。比较这些机制时，需要区分哪一份状态发生了更新，以及它在序列结束后能否保留。更新频繁的记忆也可能保留很久。

**一项实验设想是比较同一模型的三份副本。** 第一份保留上下文，第二份清空上下文，第三份同时清空上下文和测试时可写的记忆。复位时，三份副本的主干参数保持一致。随后分别测量立即回忆、重学同一个弯道和学习新弯道的表现。最后一项与[反复试学留出语言的实验](dynamics.md#paper-e16)考察的是同一类能力。

[记忆与保持](../comparisons.zh.md#persistence) · [语言试学](../open-questions.zh.md#pretraining)

<a name="papers"></a>

## Papers · 论文

<!-- BEGIN: GENERATED PAPERS -->

| Study · 论文 | Reading note · 导读 |
|---|---|
| <a name="paper-e07"></a>[Learning Successor Features with Distributed Hebbian Temporal Memory](https://openreview.net/forum?id=wYJII5BRYU)<br>ICLR 2025 Poster · [Record](../../data/records/E07.json) | Local Hebbian updates learn successor features in partially observable sequences. Inspect how long the learned transitions persist.<br>用局部 Hebbian 更新学习后继特征，关注序列转移信息能保留多久。 |
| <a name="paper-c04"></a>[Learning to (Learn at Test Time): RNNs with Expressive Hidden States](https://openreview.net/forum?id=wXfuOj9C7L)<br>ICML 2025 Spotlight · [Record](../../data/records/C04.json) · [Code](https://github.com/test-time-training/ttt-lm-jax) | A learned hidden state updates by self-supervision inside a sequence. Track which weights survive a sequence boundary.<br>在序列内通过自监督学习更新隐藏状态。读实验时要追踪哪些权重能跨序列保留。 |
| <a name="paper-e09"></a>[Memory Mosaics](https://openreview.net/forum?id=IiagjrJNwF)<br>ICLR 2025 Poster · [Record](../../data/records/E09.json) | Tests how associative memories support composition and in-context prediction. Compare with the later scaling study.<br>研究关联记忆如何支持组合和上下文预测，可与后续扩大规模的工作对读。 |
| <a name="paper-c05"></a>[Memory Mosaics at scale](https://openreview.net/forum?id=IfD2MKTmWv)<br>NeurIPS 2025 Oral · [Record](../../data/records/C05.json) | Separately tests training knowledge, new memories and in-context learning at scale.<br>扩大模型和训练规模后，分别测量预训练知识、新记忆和上下文学习。 |
| <a name="paper-c06"></a>[Nested Learning: The Illusion of Deep Learning Architectures](https://openreview.net/forum?id=nbMeRvNb7A)<br>NeurIPS 2025 Poster · [Record](../../data/records/C06.json) | Organizes learning across update frequencies. Distinguish the lifetime of each memory from that of the backbone.<br>按更新频率组织学习过程，区分各类记忆和主干参数各自保留多久。 |
| <a name="paper-e14"></a>[Titans: Learning to Memorize at Test Time](https://openreview.net/forum?id=8GjSf9Rh7Z)<br>NeurIPS 2025 Poster · [Record](../../data/records/E14.json) | Writes to a neural memory at test time. Long-context retrieval depends on what information the memory retains.<br>在测试时向神经记忆写入新内容，长上下文检索取决于哪些信息得到保留。 |
| <a name="paper-c07"></a>[It's All Connected: A Journey Through Test-Time Memorization, Attentional Bias, Retention, and Online Optimization](https://openreview.net/forum?id=gZyEJ2kMow)<br>ICLR 2026 Poster · [Record](../../data/records/C07.json) | Varies the internal objective and retention rule of associative memories, then tests recall and sequence modeling.<br>改变关联记忆的内部目标与保持规则，分别评估召回和序列建模。 |

<!-- END: GENERATED PAPERS -->

[Across perspectives · 跨主轴对读](README.md)　·　[Evidence · 按证据](../by-question.md)　·　[Neuroscience & Metaplasticity · 神经科学与元可塑性 →](metaplasticity.md)
