# 06　Neuroscience & Metaplasticity · 神经科学与元可塑性

[← Six perspectives · 六条主轴](../../README.md#axes)　·　[中文](#zh)　·　[Papers · 论文](#papers)

## Past experience can change the response to a learning signal

A synapse grows stronger after a training signal. That is synaptic plasticity. Now give two synapses with matched initial strength the same stimulation. If their prior activity changes the threshold or size of the response, we have a candidate for **metaplasticity**. The key observation is a change in the conditions for subsequent change.

[Shen et al.](#paper-b06) use an outer learning process to shape local update rules. [Mehta et al.](#paper-e01) work backwards from trajectories to infer a rule. [Ye et al.](#paper-b07) find different rules that yield similar behavior. These studies motivate the distinction. Finding a useful rule alone leaves open whether earlier activity changes how a particular synapse will respond.

**My test.** Vary prior stimulation, then match starting weight, pre- and postsynaptic activity and reward timing. Sweep the stimulation strength and plot the weight change for each history. A reproducible shift in the threshold would merit a follow-up that resets the suspected [slow state](memory.md#paper-c06).

[Identifying a rule](../comparisons.md#reward)

<a name="zh"></a>

## 经验还可能改变突触对下一次学习信号的反应

给一次刺激，突触增强了，这是突触可塑性。现在让两个起始强度相同的突触接受同样的刺激。如果此前的活动改变了这次增强的门槛或幅度，就有了**元可塑性**的线索。关键是过去的经历改变了下一次发生变化的条件。

[Shen 等](#paper-b06)用外层学习过程塑造局部更新规则。[Mehta 等](#paper-e01)沿相反方向，从观测轨迹反推规则。[Ye 等](#paper-b07)又找到了形式不同、行为相近的规则。学到一条有效的规则之后，仍需单独检验一个具体突触对刺激的反应会不会随经历改变。

**我会比较两条反应曲线。** 先给两组突触不同的刺激历史，再匹配起始权重、突触前后活动和奖励时机。逐级改变测试刺激的强度，画出各组的权重变化。如果两组增强阈值稳定地错开，就试着重置可能保存历史的[慢变量](memory.md#paper-c06)，再看差异还在不在。

[识别更新规则](../comparisons.zh.md#reward)

<a name="papers"></a>

## Papers · 论文

<!-- BEGIN: GENERATED PAPERS -->

| Study · 论文 | Reading note · 导读 |
|---|---|
| <a name="paper-b02"></a>[Incorporating neuro-inspired adaptability for continual learning in artificial intelligence](https://www.nature.com/articles/s42256-023-00747-w)<br>Nature Machine Intelligence 2023 · [Record](../../data/records/B02.json) · [Code](https://doi.org/10.5281/zenodo.8293564) | A fly-inspired system weakens selected memories to adapt. Check what prior performance was sacrificed for that gain.<br>借鉴果蝇选择性弱化记忆的机制。比较适应收益时，也要复测原有能力。 |
| <a name="paper-b01"></a>[The combination of Hebbian and predictive plasticity learns invariant object representations in deep sensory networks](https://www.nature.com/articles/s41593-023-01460-y)<br>Nature Neuroscience 2023 · [Record](../../data/records/B01.json) | Combines Hebbian and predictive updates to learn invariant sensory features. The readout is representation formation.<br>组合 Hebbian 与预测型更新，学习不变表征。 |
| <a name="paper-b04"></a>[Learning efficient backprojections across cortical hierarchies in real time](https://www.nature.com/articles/s42256-024-00845-3)<br>Nature Machine Intelligence 2024 · [Record](../../data/records/B04.json) · [Code](https://zenodo.org/records/10405083) | Internal noise trains feedback connections for local credit assignment. Evaluate alignment separately from retention.<br>利用内源噪声学习反馈连接，研究局部信用分配。反馈对齐和记住旧任务需分别验证。 |
| <a name="paper-e01"></a>[Model Based Inference of Synaptic Plasticity Rules](https://openreview.net/forum?id=rI80PHlnFm)<br>NeurIPS 2024 poster · [Record](../../data/records/E01.json) | Fits candidate local updates to observed trajectories. Identification depends on the model and observations.<br>从活动和行为轨迹拟合候选突触规则，识别结果依赖模型假设和可观测量。 |
| <a name="paper-b06"></a>[Learning the Plasticity: Plasticity-Driven Learning Framework in Spiking Neural Networks](https://openreview.net/forum?id=fllsm01JWS)<br>NeurIPS 2025 poster · [Record](../../data/records/B06.json) | An outer learning process shapes synaptic rules for memory and adaptation in spiking networks.<br>在脉冲网络中，让外层学习过程塑造负责记忆和适应的突触更新规则。 |
| <a name="paper-e11"></a>[Spike-timing-dependent Hebbian learning as noisy gradient descent](https://openreview.net/forum?id=YTbLri0siT)<br>NeurIPS 2025 poster · [Record](../../data/records/E11.json) | Relates a particular spike-timing rule to noisy gradient descent under specific dynamical assumptions.<br>在给定假设下，将脉冲时序规则联系到带噪梯度下降。 |
| <a name="paper-b07"></a>[Discovering heterogeneous synaptic plasticity rules via large-scale neural evolution](https://openreview.net/forum?id=hJBPMSUNUG)<br>ICLR 2026 Poster · [Record](../../data/records/B07.json) | Evolution finds heterogeneous rules with similar behavior. Task scores alone can leave the learning rule ambiguous.<br>通过进化搜索找到行为相近、形式不同的更新规则。任务分数难以唯一确定规则。 |
| <a name="paper-b08"></a>[Intrinsic stabilization of synaptic plasticity improves learning and robustness in artificial neural networks](https://www.nature.com/articles/s41467-026-70920-3)<br>Nature Communications 2026 · [Record](../../data/records/B08.json) | A slowly varying output signal stabilizes synaptic updates. Robustness to noise and adaptation across task switches require different tests.<br>用变化较慢的输出信号稳定突触更新。抗噪声和跨任务适应需要不同的检验。 |
| <a name="paper-e20"></a>[Spike-based alignment learning solves the weight transport problem](https://www.nature.com/articles/s41467-026-74460-8)<br>Nature Communications 2026 · [Record](../../data/records/E20.json) | Local noise aligns feedback weights in spiking networks. Evaluate credit assignment separately from long-run adaptation.<br>利用局部噪声在脉冲网络中对齐反馈权重。长期适应仍需另测。 |
| <a name="paper-e21"></a>[Ubiquity of Emergent Hebbian Dynamics in Regularized Learning](https://openreview.net/forum?id=fSRmJOzMA1)<br>ICML 2026 regular · [Record](../../data/records/E21.json) | Near equilibrium, regularization can yield Hebbian-looking updates even when the underlying computation differs.<br>接近稳态时，正则化能让不同更新过程呈现相似的 Hebbian 信号。 |

<!-- END: GENERATED PAPERS -->

[Across perspectives · 跨主轴对读](README.md)　·　[Evidence · 按证据](../by-question.md)　·　[Learning Dynamics · 学习动力学 →](dynamics.md)
