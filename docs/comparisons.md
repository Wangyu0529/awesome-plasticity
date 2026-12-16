# What changed when plasticity fell?

[中文](comparisons.zh.md) · [Papers by question](by-question.md) · [Methods and settings](index.md) · [Vote](https://github.com/Wangyu0529/awesome-plasticity/issues/1)

Try completing this sentence for both papers before comparing their conclusions.

> After ___ training, updating ___ on ___ data for ___ steps changed ___ relative to ___.

A mismatch often explains why two findings appear to disagree. Each section separates reported results from our interpretation and a proposed test. We have not independently reproduced these studies.

## 1. Rank and targets

[Lyle et al.](https://proceedings.mlr.press/v202/lyle23b.html) link declining plasticity to changes in loss curvature, sometimes in the absence of saturated units. [Wang et al., preprint pp. 5–6](https://arxiv.org/pdf/2605.09044#page=5) give counterexamples to predictions based on representation or neural tangent kernel rank. Their optimization readiness measure uses target gradients and lower-bounds one-step gain under assumptions including smoothness. [Table 2](https://arxiv.org/pdf/2605.09044#page=8) separately tests checkpoint rankings across several budgets.

**A worked example.** Here is our own illustration of the role of direction. Consider two linear models $f(w)=Jw$ with fixed inputs, zero initial weights and loss $L=\frac12\lVert Jw-y\rVert^2$. Set $J_A=\mathrm{diag}(1,1/2)$ and $J_B=\mathrm{diag}(1/2,1)$. Both kernels $JJ^\top$ have full rank and eigenvalues 1 and 1/4.

One full-batch gradient step with learning rate 1 gives residual $(JJ^\top-I)y$. Initial loss is 1/2 in every cell.

| Target | Loss after one step, A | Loss after one step, B | Faster |
|---|---:|---:|---|
| (1, 0) | 0 | 9/32 | A |
| (0, 1) | 9/32 | 0 | B |

**Inference.** Even the full eigenvalue list misses the orientation of the target. The slower model has loss $\frac12(3/4)^{2K}$ after $K$ steps, so both models eventually approach zero loss. The example establishes a possible reversal. It says nothing about its frequency in trained networks or how training history produced either model.

**Next test.** Hold inputs and initial error fixed and vary targets across real checkpoints. Compare ranking accuracy and cost for diagnostics with zero, few or all target labels. Stable rankings across targets would help delimit where the example matters. [Vote for Q1](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761797285)

## 2. Fitting and generalization

| Source | What the comparison establishes |
|---|---|
| [Berariu et al., October 2023 clarification, p. 1](https://arxiv.org/pdf/2106.00042v2#page=1) | A warm start can hurt held-out performance even when training error falls just as far. |
| [Lee et al., ICML 2024](https://proceedings.mlr.press/v235/lee24d.html) | Several interventions that preserve trainability offer limited generalization benefits. Hare and Tortoise periodically restores fast weights from a slow average. |
| [Dohare et al., Nature 2024, Fig. 2b](https://www.nature.com/articles/s41586-024-07711-7/figures/2) | With five CIFAR-100 classes added at a time and old examples retained, the incremental baseline trails retraining on the same classes after 40 classes. The figure averages 30 runs. |

**Inference.** A test gap at a fixed step can mix two effects. Models may progress at different speeds and may generalize differently at the same degree of fit.

**Next test.** Read each learning curve twice. First compare training and validation losses after the same number of updates. Then compare steps required and validation loss at the first crossing of a prespecified training-loss threshold. Report how many runs never reach it. Dropping them silently selects for successful runs.

A residual gap at matched fit calls for an explanation beyond slower optimization. Compute at the crossing can differ, so this comparison alone cannot identify a mechanism. Use a separate curve for old-task retention. [Vote for Q2](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761797655)

## 3. Resets and experience

[Primacy bias, Figs. 1 and 4–6](https://proceedings.mlr.press/v162/nikishin22a/nikishin22a.pdf) examines early experience, replay ratios and partial resets. [ReDo, Figs. 2 and 9](https://proceedings.mlr.press/v202/sokar23a/sokar23a.pdf) selects units by activity and tracks dormancy alongside return.

[Plasticity injection](https://proceedings.neurips.cc/paper_files/paper/2023/hash/75101364dc3aa7772d27528ea504472b-Abstract-Conference.html) preserves predictions at the intervention and improves some Atari plateaus. [Juliani and Ash, §5](https://proceedings.neurips.cc/paper_files/paper/2024/file/ce7984e36d58659211a8dc7d5457cd6f-Paper-Conference.pdf#page=8) find less consistent effects for injection and CReLU in their on-policy experiments.

**Inference.** Preserving the first prediction still allows policies to diverge after the next update. The intervention may then change the examples the learner sees. The studies also differ in tasks, algorithms and cost, so the contrast cannot isolate PPO as the cause.

**Next test.** Fork the same checkpoint. Measure fit on identical batches with frozen targets and matched update order. Separately run live agents and track return, state coverage and compute. Gains confined to the live branch motivate a closer look at sampling and moving targets. Gains confined to the fixed-data branch raise a different question about how better fit reaches decisions. This diagnostic complements online PPO evaluation. [Vote for Q3](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761798031)

## 4. Memory and fine-tuning

| Study | What changes? | What does the result tell us? |
|---|---|---|
| [Springer et al., ICML 2025](https://proceedings.mlr.press/v267/springer25a.html) | Pretraining duration before instruction tuning | On several benchmarks, tuning OLMo-1B after 3T tokens gives worse results than after 2.3T. |
| [Han et al., Appendix A](https://arxiv.org/html/2602.11137v2) | Pretraining weight decay before downstream tuning | Base validation loss and downstream performance can favor different settings. Proposed mechanisms are correlational. |
| [Hernandez-Garcia et al., preprint](https://arxiv.org/abs/2606.24752) | Repeated Vietnamese probes during multilingual training | Increasing scale delays the observed decline within the tested range of 5M–314M non-embedding parameters. |
| [Sun et al., TTT](https://arxiv.org/abs/2407.04620) | An inner model changes its state within the sequence | Context can be written to a fast state. Persistence depends on what crosses the sequence boundary. |

**Inference.** Comparing fine-tuned scores helps select a base model. Detecting decay over a training history requires comparable probes at multiple checkpoints. A claim that fast memory protects slow weights calls for an additional control.

**Next test.** Compare matched systems trained with and without fast memory. Clear the fast state before adapting to a new domain with the same parameter subset, examples and budget. Recheck old skills. Include frozen-backbone and retained-state controls. A benefit that vanishes on clearing provides little evidence of lasting protection for the backbone. [Vote for Q4](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761798364)

## 5. Identifying a rule

[Mehta et al.](https://openreview.net/forum?id=rI80PHlnFm) infer candidate synaptic rules from activity and behavior. [Ye et al.](https://openreview.net/forum?id=hJBPMSUNUG) find diverse high-performing rules with similar behaviors through evolution. [Koplow et al.](https://openreview.net/forum?id=fSRmJOzMA1) show how, near stationarity, L2 decay can align the learning signal of several update rules with a Hebbian direction.

**Inference.** There are two opportunities for ambiguity. Similar behaviors can hide different weight trajectories. Even similar update directions can hide different computations. A useful predictive fit can therefore leave the mechanism unresolved.

**Next test.** For reward-modulated candidates, select rules that fit the original learning curves but disagree about delayed reward. Freeze rule parameters and predict both behavior and weight changes before varying the delay. If the predictions remain indistinguishable, report the compatible set of rules. [Vote for Q5](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761798737)

---

**What should survive a change in conditions?** Vary the target to test a diagnostic, the budget to test speed, the available data to examine an intervention, the state boundary to test memory and reward timing to distinguish rules. [Suggest a counterexample](https://github.com/Wangyu0529/awesome-plasticity/issues/1).
