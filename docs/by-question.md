# Paper index · 论文目录

[Home](../README.md) · [English review](comparisons.md) · [中文综述](comparisons.zh.md) · [Methods and code](index.md)

The [review](comparisons.md) develops three arguments. This index groups the papers by the evidence behind them. Each study appears once, under the claim selected for its reading note. Use the [cross-index](index.md) for overlapping methods and settings.

综述围绕三个核心问题展开，下面的七类按证据内容整理。每篇论文按导读所选的主张归入一类，跨领域工作也可从[方法与应用场景](index.md)查找。

- [Fitting a new target · 新任务拟合](#fitting-a-new-target) (8)
- [Generalization after adaptation · 适应后的泛化](#generalization-after-adaptation) (8)
- [Retention during adaptation · 旧能力保持](#retention-during-adaptation) (8)
- [Agent behavior · 智能体行为](#agent-behavior) (10)
- [Sequence memory · 序列记忆](#sequence-memory) (7)
- [Predictors and mechanisms · 预测与机制](#predictors-and-mechanisms) (11)
- [Synaptic update rules · 突触更新规则](#synaptic-update-rules) (10)

## Fitting a new target

**新任务拟合** · Training loss over updates or a probe learning curve

| Study | What to look for |
|---|---|
| [Understanding and Preventing Capacity Loss in Reinforcement Learning](https://arxiv.org/abs/2204.09560)<br>ICLR 2022 · [Record](../data/records/P058.json) | Sequential prediction targets can slow later updates. InFeR regularizes features toward their initial representations. |
| [PLASTIC: Improving Input and Label Plasticity for Sample Efficient Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2023/hash/c464fc4516aca4e68f2a14e67c6f0402-Abstract-Conference.html)<br>NeurIPS 2023 · [Record](../data/records/A03.json) · [Code](https://github.com/dojeon-ai/PLASTIC) | Changing inputs and changing labels stress different components in the CIFAR controls. The combined RL intervention changes several at once. |
| [Understanding Plasticity in Neural Networks](https://proceedings.mlr.press/v202/lyle23b.html)<br>ICML 2023 · [Record](../data/records/P059.json) | Studies how rapidly predictions can change. Reduced plasticity can occur even in the absence of saturated units. |
| [Activation by Interval-wise Dropout: A Simple Way to Prevent Neural Networks from Plasticity Loss](https://proceedings.mlr.press/v267/park25b.html)<br>ICML 2025 · [Record](../data/records/E05.json) | Applies dropout by activation interval and tracks learning across changing tasks. Ordinary dropout is a distinct control. |
| [Maintaining Plasticity in Continual Learning via Regenerative Regularization](https://proceedings.mlr.press/v274/kumar25a.html)<br>CoLLAs 2024 (proceedings published in 2025) · [Record](../data/records/E08.json) | Pulls parameters toward their initial values to preserve later learning. The reference point differs from ordinary L2 regularization. |
| [Self-Normalized Resets for Plasticity in Continual Learning](https://openreview.net/forum?id=G82uQztzxl)<br>ICLR 2025 Poster · [Record](../data/records/A07.json) | A statistical test triggers resets of inactive units. In the small Transformer experiments, attention also receives regularization. |
| [Activation Function Design Sustains Plasticity in Continual Learning](https://openreview.net/forum?id=XZf6wObHX4)<br>ICLR 2026 Poster · [Record](../data/records/E15.json) | Varies the negative branch of activations and measures continued adaptation across supervised and control tasks. |
| [Can Scale Save Us From Plasticity Loss in Large Language Models?](https://arxiv.org/abs/2606.24752)<br>Preprint · arXiv:2606.24752 2026 · [Record](../data/records/E16.json) | Repeatedly probes a held-out language during multilingual training. Larger models delay the observed decline within the tested range. |

## Generalization after adaptation

**适应后的泛化** · Test performance at a stated budget or matched fit

| Study | What to look for |
|---|---|
| [A study on the plasticity of neural networks](https://arxiv.org/abs/2106.00042)<br>Preprint · arXiv:2106.00042 2021 · [Record](../data/records/P057.json) | A warm start can worsen held-out performance even with comparable training error. Read the authors’ 2023 clarification. |
| [Improving Language Plasticity via Pretraining with Active Forgetting](https://proceedings.neurips.cc/paper_files/paper/2023/hash/6450ea28ebbc8437bc38775157818172-Abstract-Conference.html)<br>NeurIPS 2023 · [Record](../data/records/C01.json) · [Code](https://github.com/facebookresearch/language-model-plasticity) | Periodic embedding resets speed adaptation to new languages in masked language models. The tokenizer and objective matter. |
| [DASH: Warm-Starting Neural Network Training in Stationary Settings without Loss of Plasticity](https://proceedings.neurips.cc/paper_files/paper/2024/hash/4c5ce1fc8895076f49935951a630be5c-Abstract-Conference.html)<br>NeurIPS 2024 · [Record](../data/records/A05.json) | Even stationary data can expose a warm-start gap. DASH selectively shrinks weights to reduce memorization of sample noise. |
| [Loss of plasticity in deep continual learning](https://www.nature.com/articles/s41586-024-07711-7)<br>Nature 2024 · [Record](../data/records/A01.json) · [Code](https://github.com/shibhansh/loss-of-plasticity) | As CIFAR-100 grows, the incremental baseline falls behind retraining on the same classes. Old examples remain available (Fig. 2b). |
| [Poseidon: Efficient Foundation Models for PDEs](https://proceedings.neurips.cc/paper_files/paper/2024/hash/84e1b1ec17bb11c57234e96433022a9a-Abstract-Conference.html)<br>NeurIPS 2024 · [Record](../data/records/P067.json) · [Code](https://github.com/camlab-ethz/poseidon) | Fine-tune on a new equation and compare samples to a common error target. This tests transfer across equations. Longitudinal plasticity would require multiple checkpoints. |
| [Slow and Steady Wins the Race: Maintaining Plasticity with Hare and Tortoise Networks](https://proceedings.mlr.press/v235/lee24d.html)<br>ICML 2024 · [Record](../data/records/A04.json) · [Code](https://github.com/dojeon-ai/Hare-Tortoise) | Restoring fit can leave a warm-start generalization gap. A slow moving average supplies weights for periodic restarts. |
| [Overtrained Language Models Are Harder to Fine-Tune](https://proceedings.mlr.press/v267/springer25a.html)<br>ICML 2025 · [Record](../data/records/P064.json) | Longer pretraining can hurt performance after instruction tuning. Separate target acquisition from damage to other skills. |
| [Weight Decay Improves Language Model Plasticity](https://openreview.net/forum?id=zMO9H4hLyR)<br>ICML 2026 · [Record](../data/records/C02.json) | Higher pretraining weight decay can improve fine-tuning despite worse base loss. The proposed mechanistic links are correlational. |

## Retention during adaptation

**旧能力保持** · Old-task performance alongside new-task gains

| Study | What to look for |
|---|---|
| [Riemannian Walk for Incremental Learning: Understanding Forgetting and Intransigence](https://doi.org/10.1007/978-3-030-01252-6_33)<br>ECCV 2018 · [Record](../data/records/P060.json) | Separates forgetting from intransigence. Each depends on the incremental protocol and the choice of reference. |
| [Incorporating neuro-inspired adaptability for continual learning in artificial intelligence](https://www.nature.com/articles/s42256-023-00747-w)<br>Nature Machine Intelligence 2023 · [Record](../data/records/B02.json) · [Code](https://doi.org/10.5281/zenodo.8293564) | A fly-inspired system weakens selected memories to adapt. Check what prior performance was sacrificed for that gain. |
| [Engineering flexible machine learning systems by traversing functionally invariant paths](https://www.nature.com/articles/s42256-024-00902-x)<br>Nature Machine Intelligence 2024 · [Record](../data/records/C08.json) | Moves along an approximately function-preserving path while meeting new constraints. Check which functions were protected. |
| [Hebbian Learning based Orthogonal Projection for Continual Learning of Spiking Neural Networks](https://openreview.net/forum?id=MeB86edZ1P)<br>ICLR 2024 poster · [Record](../data/records/B03.json) · [Code](https://github.com/pkuxmq/HLOP-SNN) | A Hebbian estimate of an activity subspace guides projection to protect previous tasks in spiking networks. |
| [Simple and Scalable Strategies to Continually Pre-train Large Language Models](https://openreview.net/forum?id=DimPeeCxKO)<br>Transactions on Machine Learning Research 2024 · [Record](../data/records/P066.json) | At 10B, compare losses on the old and new English corpora separately. Five percent replay chiefly helps the old corpus. A third domain would test future adaptability. |
| [On the Plasticity and Stability for Post-Training Large Language Models](https://openreview.net/forum?id=lOR6zI5peb)<br>ICML 2026 · [Record](../data/records/C03.json) | Measures the trade-off between reasoning gains and retained abilities during GRPO post-training. |
| [Plasticity Activation via Polar Operator: A Plug-in Method for Balancing Stability and Plasticity](https://openreview.net/forum?id=b7P2WegaBY)<br>ICML 2026 · [Record](../data/records/E18.json) | Restores weak gradient directions under anti-forgetting constraints. Inspect both old and new scores. |
| [SLE-FNO: Single-layer extensions for task-agnostic continual learning in Fourier neural operators](https://doi.org/10.1088/1402-4896/ae6bdd)<br>Physica Scripta 2026 · [Record](../data/records/P068.json) | A frozen Fourier neural operator retains its original mapping while an extra layer adapts to a new flow regime. Track where new parameters enter before attributing plasticity to the backbone. |

## Agent behavior

**智能体行为** · Return, action preferences or directed information

| Study | What to look for |
|---|---|
| [The Primacy Bias in Deep Reinforcement Learning](https://proceedings.mlr.press/v162/nikishin22a.html)<br>ICML 2022 · [Record](../data/records/P062.json) | Overweighting early experience can hurt later control. Compare the effects of partial resets across replay ratios. |
| [Deep Reinforcement Learning with Plasticity Injection](https://proceedings.neurips.cc/paper_files/paper/2023/hash/75101364dc3aa7772d27528ea504472b-Abstract-Conference.html)<br>NeurIPS 2023 · [Record](../data/records/A02.json) | Injection preserves the prediction at the switch. Some Atari plateaus improve afterwards, at extra memory and compute cost. |
| [The Dormant Neuron Phenomenon in Deep Reinforcement Learning](https://proceedings.mlr.press/v202/sokar23a.html)<br>ICML 2023 · [Record](../data/records/P063.json) | ReDo recycles low-activity units. Compare dormancy and return separately to see what the intervention changes. |
| [A Study of Plasticity Loss in On-Policy Deep Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2024/hash/ce7984e36d58659211a8dc7d5457cd6f-Abstract-Conference.html)<br>NeurIPS 2024 · [Record](../data/records/A06.json) | In the tested PPO settings, injection and CReLU give less consistent gains than in prior off-policy studies. |
| [Overestimation, Overfitting, and Plasticity in Actor-Critic: the Bitter Lesson of Reinforcement Learning](https://proceedings.mlr.press/v235/nauman24a.html)<br>ICML 2024 · [Record](../data/records/E02.json) | In SAC, interventions change overestimation, overfitting and plasticity together. Return alone cannot separate them. |
| [Revisiting Plasticity in Visual Reinforcement Learning: Data, Modules and Training Stages](https://openreview.net/forum?id=0aR1s9YxoL)<br>ICLR 2024 poster · [Record](../data/records/E03.json) | In visual DrQ-v2 tasks, the critic and the timing of replay matter. The module comparison is specific to this training setup. |
| [The Dormant Neuron Phenomenon in Multi-Agent Reinforcement Learning Value Factorization](https://proceedings.neurips.cc/paper_files/paper/2024/hash/3eec5006051d9544e717067de3220198-Abstract-Conference.html)<br>NeurIPS 2024 · [Record](../data/records/E04.json) · [Code](https://github.com/xmu-rl-3dv/ReBorn) | ReBorn redistributes activity in value-factorization networks while protecting action preferences under stated assumptions. |
| [Plasticity as the Mirror of Empowerment](https://openreview.net/forum?id=eOZFqyE9Ok)<br>NeurIPS 2025 Spotlight · [Record](../data/records/E10.json) | Defines plasticity as information flowing from observations to agent behavior. This quantity can be defined without neural weights. |
| [Stay Hungry, Keep Learning: Sustainable Plasticity for Deep Reinforcement Learning](https://proceedings.mlr.press/v267/zhou25am.html)<br>ICML 2025 · [Record](../data/records/E12.json) | Combines reset and distillation in a PPO actor. Distillation can preserve knowledge while adding a training cost. |
| [Mitigating Plasticity Loss through Architectural Design in Continual Learning](https://openreview.net/forum?id=pAhGjPOlwy)<br>ICML 2026 · [Record](../data/records/E17.json) | Interpolates fixed and learned branches under several RL shifts. Bounds on output change depend on the architecture. |

## Sequence memory

**序列记忆** · Recall, next-token prediction or memory after a boundary

| Study | What to look for |
|---|---|
| [Learning Successor Features with Distributed Hebbian Temporal Memory](https://openreview.net/forum?id=wYJII5BRYU)<br>ICLR 2025 Poster · [Record](../data/records/E07.json) | Local Hebbian updates learn successor features in partially observable sequences. Inspect how long the learned transitions persist. |
| [Learning to (Learn at Test Time): RNNs with Expressive Hidden States](https://openreview.net/forum?id=wXfuOj9C7L)<br>ICML 2025 Spotlight · [Record](../data/records/C04.json) · [Code](https://github.com/test-time-training/ttt-lm-jax) | A learned hidden state updates by self-supervision inside a sequence. Track which weights survive a sequence boundary. |
| [Memory Mosaics](https://openreview.net/forum?id=IiagjrJNwF)<br>ICLR 2025 Poster · [Record](../data/records/E09.json) | Tests how associative memories support composition and in-context prediction. Compare with the later scaling study. |
| [Memory Mosaics at scale](https://openreview.net/forum?id=IfD2MKTmWv)<br>NeurIPS 2025 Oral · [Record](../data/records/C05.json) | Separately tests training knowledge, new memories and in-context learning at scale. |
| [Nested Learning: The Illusion of Deep Learning Architectures](https://openreview.net/forum?id=nbMeRvNb7A)<br>NeurIPS 2025 Poster · [Record](../data/records/C06.json) | Organizes learning across update frequencies. Distinguish the lifetime of each memory from that of the backbone. |
| [Titans: Learning to Memorize at Test Time](https://openreview.net/forum?id=8GjSf9Rh7Z)<br>NeurIPS 2025 Poster · [Record](../data/records/E14.json) | Writes to a neural memory at test time. Long-context retrieval depends on what information the memory retains. |
| [It's All Connected: A Journey Through Test-Time Memorization, Attentional Bias, Retention, and Online Optimization](https://openreview.net/forum?id=gZyEJ2kMow)<br>ICLR 2026 Poster · [Record](../data/records/C07.json) | Varies the internal objective and retention rule of associative memories, then tests recall and sequence modeling. |

## Predictors and mechanisms

**预测与机制** · A prospective prediction, intervention or conditional result

| Study | What to look for |
|---|---|
| [Disentangling the Causes of Plasticity Loss in Neural Networks](https://proceedings.mlr.press/v274/lyle25a.html)<br>CoLLAs 2024 (proceedings published in 2025) · [Record](../data/records/E06.json) | Separates several mechanisms in nonstationary settings and tests joint interventions. Single remedies leave failure modes uncovered. |
| [Mitigating Plasticity Loss in Continual Reinforcement Learning by Reducing Churn](https://proceedings.mlr.press/v267/tang25g.html)<br>ICML 2025 · [Record](../data/records/A08.json) · [Code](https://github.com/bluecontra/C-CHAIN) | Relates changes in network outputs per update to the neural tangent kernel (NTK) spectrum. C-CHAIN also changes the step size. |
| [The Dual Nature of Plasticity Loss in Deep Continual Learning: Dissection and Mitigation](https://openreview.net/forum?id=vvD0Bre3Dk)<br>NeurIPS 2025 · [Record](../data/records/E13.json) | Distinguishes failure to fit from unstable dynamics with degraded test performance using finite-time Lyapunov exponents. |
| [Barriers for Learning in an Evolving World:  Mathematical Understanding of Loss of Plasticity](https://openreview.net/forum?id=g6kof5fSba)<br>ICLR 2026 Poster · [Record](../data/records/A09.json) · [Code](https://github.com/ajoudaki/loss-of-plasticity) | Frozen and duplicated units can trap learning in the dynamical systems studied. The analysis depends on the stability of those sets. |
| [Learning Dynamics of Continual Learning: A Unified View of Data Attribution, Forgetting, and Plasticity Loss](https://arxiv.org/abs/2609.33620)<br>Preprint · arXiv:2609.33620 2026 · [Record](../data/records/P061.json) | Links update interactions to forgetting and future learnability. Evaluate predictions on fresh future tasks. |
| [Local Redundancy: An Information-Theoretic Measure of Plasticity from Synthetic Memorization](https://openreview.net/forum?id=ucbH88BgIk)<br>ICML 2026 Spotlight · [Record](../data/records/A13.json) | Estimates a lower bound on local redundancy via synthetic targets to rank checkpoints for downstream use. |
| [Predicting Plasticity in Deep Continual Learning: A Theoretical Perspective](https://openreview.net/forum?id=Z8JDztVnTJ)<br>NeurIPS 2026 Poster · [Record](../data/records/P065.json) | Rank alone can misorder checkpoints for a given target. Optimization readiness uses target gradients and bounds one-step gain under assumptions. |
| [Preserving Plasticity in Continual Learning via Dynamical Isometry](https://openreview.net/forum?id=vJCOWSkMuq)<br>ICML 2026 · [Record](../data/records/A11.json) | Uses layer Jacobian singular values to regulate signal propagation. Actual adaptation still needs a task-level test. |
| [SPHERE: Mitigating the Loss of Spectral Plasticity in Mixture-of-Experts for Deep Reinforcement Learning](https://openreview.net/forum?id=hXyv6xeHkO)<br>ICML 2026 · [Record](../data/records/E19.json) | Derives an expert-level spectral proxy for mixture-of-experts policies. The reported tests are in continuous control. |
| [Spectral Collapse Drives Loss of Plasticity in Deep Continual Learning](https://openreview.net/forum?id=O6rHSkpYJU)<br>ICML 2026 · [Record](../data/records/A12.json) | Examines Hessian spectral collapse at task switches. The theoretical conditions concern a linearized ReLU model. |
| [The Rank and Gradient Lost in Non-stationarity: Sample Weight Decay for Mitigating Plasticity Loss in Reinforcement Learning](https://openreview.net/forum?id=5DpzzTPnJZ)<br>ICLR 2026 Poster · [Record](../data/records/A10.json) | Separates shrinking gradients from NTK rank loss. Sample weight decay acts on replay samples, unlike parameter decay. |

## Synaptic update rules

**突触更新规则** · Weight dynamics, alignment or recovery of a learning rule

| Study | What to look for |
|---|---|
| [The combination of Hebbian and predictive plasticity learns invariant object representations in deep sensory networks](https://www.nature.com/articles/s41593-023-01460-y)<br>Nature Neuroscience 2023 · [Record](../data/records/B01.json) | Combines Hebbian and predictive updates to learn invariant sensory features. The readout is representation formation. |
| [Learning efficient backprojections across cortical hierarchies in real time](https://www.nature.com/articles/s42256-024-00845-3)<br>Nature Machine Intelligence 2024 · [Record](../data/records/B04.json) · [Code](https://zenodo.org/records/10405083) | Internal noise trains feedback connections for local credit assignment. Evaluate alignment separately from retention. |
| [Model Based Inference of Synaptic Plasticity Rules](https://openreview.net/forum?id=rI80PHlnFm)<br>NeurIPS 2024 poster · [Record](../data/records/E01.json) | Fits candidate local updates to observed trajectories. Identification depends on the model and observations. |
| [Synaptic Weight Distributions Depend on the Geometry of Plasticity](https://openreview.net/forum?id=x5txICnnjC)<br>ICLR 2024 spotlight · [Record](../data/records/B05.json) | Different geometries of synaptic updates predict different weight distributions. A matching distribution leaves alternative mechanisms open. |
| [Learning the Plasticity: Plasticity-Driven Learning Framework in Spiking Neural Networks](https://openreview.net/forum?id=fllsm01JWS)<br>NeurIPS 2025 poster · [Record](../data/records/B06.json) | An outer learning process shapes synaptic rules for memory and adaptation in spiking networks. |
| [Spike-timing-dependent Hebbian learning as noisy gradient descent](https://openreview.net/forum?id=YTbLri0siT)<br>NeurIPS 2025 poster · [Record](../data/records/E11.json) | Relates a particular spike-timing rule to noisy gradient descent under specific dynamical assumptions. |
| [Discovering heterogeneous synaptic plasticity rules via large-scale neural evolution](https://openreview.net/forum?id=hJBPMSUNUG)<br>ICLR 2026 Poster · [Record](../data/records/B07.json) | Evolution finds heterogeneous rules with similar behavior. Task scores alone can leave the learning rule ambiguous. |
| [Intrinsic stabilization of synaptic plasticity improves learning and robustness in artificial neural networks](https://www.nature.com/articles/s41467-026-70920-3)<br>Nature Communications 2026 · [Record](../data/records/B08.json) | A slowly varying output signal stabilizes synaptic updates. Robustness to noise and adaptation across task switches require different tests. |
| [Spike-based alignment learning solves the weight transport problem](https://www.nature.com/articles/s41467-026-74460-8)<br>Nature Communications 2026 · [Record](../data/records/E20.json) | Local noise aligns feedback weights in spiking networks. Evaluate credit assignment separately from long-run adaptation. |
| [Ubiquity of Emergent Hebbian Dynamics in Regularized Learning](https://openreview.net/forum?id=fSRmJOzMA1)<br>ICML 2026 regular · [Record](../data/records/E21.json) | Near equilibrium, regularization can yield Hebbian-looking updates even when the underlying computation differs. |
