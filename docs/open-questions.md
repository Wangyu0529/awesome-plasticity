# Open questions

[Home](../README.md) · [中文](open-questions.zh.md) · [Three core questions](comparisons.md) · [Six perspectives](../README.md#axes) · [Evidence](by-question.md)

**A model can get better at what it does today and slower at learning what comes next.** Continual pretraining offers a way to track this divergence over time. The neural operator example illustrates why accuracy on a familiar mapping and speed of adaptation to a new rule need separate tests.

<a name="pretraining"></a>

## A　Can an LLM lose plasticity as pretraining loss falls?

**Prior training on eight languages can help a model learn a ninth, yet that advantage can shrink as training continues.** In multilingual experiments, a model may still outperform a fresh start on the ninth language while falling behind an earlier version of itself.

### Hold out the ninth language

[Hernandez-Garcia et al., 2026 preprint, Figs. 1, 2 and 4](https://arxiv.org/pdf/2606.24752v1#page=3) trained models on eight languages in rotation. After each cycle, they trained a copy on five billion Vietnamese tokens. They then discarded the copy. The original model never received those updates.

![The main model continues cycling through eight languages. A copy from each cycle learns Vietnamese separately. Its updates never return to the main run.](../assets/language-probe.svg)

The authors measured area under the Vietnamese validation-loss curve. Lower is better. For the model with 83 million non-embedding parameters, extra cycles helped at first. After the seventh cycle, the measure began to worsen. The authors also observed a late decline in three smaller models trained on a fixed mixture of all eight languages.

**A larger area can reflect a worse starting point, slower learning or both.** The area alone cannot separate these effects. The study used Vietnamese as its only held-out language and did not isolate the effect of task count. The sequential runs covered 5M to 314M non-embedding parameters. How far the result extends to larger models remains open.

### Two results that put the decline in perspective

| What the study tested | Observation | Scope of the finding |
|---|---|---|
| [Ibrahim et al., TMLR 2024, Table 4](https://arxiv.org/pdf/2403.08763v4#page=19) continued pretraining across two English corpora. | With learning rate rewarming and decay plus 5% replay, a 10B model reached an average validation loss of 1.89 across the corpora. Joint retraining reached 1.87. | The two approaches reached similar average losses on these corpora. The cost of learning a third domain remains unmeasured. |
| [Springer et al., ICML 2025, Fig. 2 and §3.1](https://arxiv.org/pdf/2503.19206v2#page=2) compared checkpoints from the same training run. | OLMo-1B improved before fine-tuning while some scores after fine-tuning fell. The 7B models showed no consistent decline within the budgets tested. | Final scores reflect both new learning and damage to existing skills. The endpoint alone cannot separate their contributions. |

<a name="the-test-i-would-run"></a>

### A proposed test across training stages

The experiment would hold model size and total tokens fixed while varying the diversity of the training mix. At each checkpoint, separate copies would learn a held-out language, a new programming syntax and a set of invented rules. Each trial would start with fresh optimizer state, matched data and tuning budgets, and a model trained from scratch as a control.

The comparison would track performance before any updates, tokens to a common validation target and scores on earlier tasks. **A later model that starts higher and reaches the target sooner needs fewer tokens for the new task, even if it improves less.** A later model that starts at a similar level and repeatedly needs more data would provide stronger evidence of reduced plasticity on those tasks.

[Language models and post-training](index.md#language-models-and-post-training) · [中文](open-questions.zh.md#pretraining)

<a name="operators"></a>

## B　Does an accurate neural operator need zero plasticity?

**If the old operator is exact everywhere and every old answer must stay correct, any permitted update must leave those outputs unchanged.** The constraint holds even for one protected input. Infinite dimensionality makes the guarantee harder to verify. The requirement to preserve every answer is what imposes the constraint.

The target operator $G$ specifies the correct output for each input. How the model $G_\theta$ approaches that target depends on its parameterization and update rule. **Zero error on the old task leaves the speed of learning a new target undetermined.**

Imagine predicting the temperature along a rod one minute after observing its initial temperature profile. The rod can be just a meter long. The space of possible profiles is infinite-dimensional. [Kovachki et al., JMLR 2023, §2.2](https://www.jmlr.org/papers/volume24/21-1524/21-1524.pdf#page=7) use finitely many parameters to approximate a map between function spaces. [Theorem 11](https://www.jmlr.org/papers/volume24/21-1524/21-1524.pdf#page=56) gives a uniform approximation result on compact sets under stated assumptions. It guarantees neither exactness everywhere for a trained model nor any particular rate of future learning.

### An exact operator that learns a new rule in one step

Treat an image as a brightness function $u$ on the unit square. Both inputs and outputs belong to the infinite-dimensional space $L^2([0,1]^2)$. Move each value toward the image mean $\bar u$, keeping a fraction $a$ of the original contrast.

$$
G_a(u)=\bar u+a(u-\bar u).
$$

![The same image at original, half and three-quarter contrast. All three have the same mean brightness.](../assets/contrast.svg)

This linear operator layer combines a pointwise operation with a global integral. It has one trainable coefficient. Suppose the rule is to retain half the contrast. Setting $a=1/2$ is exact for every square-integrable image. Now change the rule to three-quarter contrast. One nonconstant example and one gradient step on the normalized loss below suffice to learn the new rule for **every image**.

<details>
<summary>The one-step update and a lower bound for conflicting targets</summary>

For a nonconstant image $u$ and target $y=G_{3/4}(u)$, use

$L(a)=\frac{\lVert G_a(u)-y\rVert_2^2}{2\lVert u-\bar u\rVert_2^2}=\frac12(a-3/4)^2.$

With learning rate 1, the update gives $a'=a-(a-3/4)=3/4$. One-step learning depends on this operator family and loss. A constant image makes the denominator zero and carries no information about the required contrast.

If both rules must hold for the same nonconstant input, the two targets are $\lVert u-\bar u\rVert_2/4$ apart. By the triangle inequality, any single prediction must incur an error of at least $\lVert u-\bar u\rVert_2/8$ on one of them.

</details>

**Three tasks are hiding in this example.** A new image under the same rule tests generalization. Updating to learn a replacement rule tests plasticity. Supporting both answers for the same image requires some way to specify the active rule. Providing contrast as an input lets a fixed map handle both. This example gives no reason to expect a large neural operator to learn new physics in one step.

### Where the learning happens in practice

[Poseidon, NeurIPS 2024, Table 1](https://arxiv.org/pdf/2405.19101v2#page=8) demonstrates transfer across equations. After pretraining on fluid dynamics, fine-tuning on problems such as the wave equation can require far fewer examples than training a Fourier neural operator from scratch. This comparison changes architecture and training history together. It leaves open how adaptability evolves within a single run.

[SLE-FNO, Physica Scripta 2026, Table 2](https://doi.org/10.1088/1402-4896/ae6bdd) freezes the original Fourier neural operator and adds a layer for the new task. After learning B, the score on A held at 0.985 and B scored 0.898. Ordinary fine-tuning scored 0.663 and 0.910 respectively. These scores are transformations of relative error. **The backbone stayed fixed while the system learned.**

**A proposed experiment would replace the ninth language with a held-out equation.** At several checkpoints in a single run, one copy would keep its weights fixed and face a new grid. A second would update the original weights to learn a new equation. A third would freeze the backbone and train only an added layer. The first condition tests generalization. Comparing examples to target, extra parameters and error on old equations in the other two would help locate the source of adaptability.

[Neural operators](index.md#neural-operators) · [中文](open-questions.zh.md#operators)

---

These interpretations draw on the cited studies. The contrast example is a derivation for this essay. Both follow-up experiments are proposals. The published experiments have not been independently reproduced here.
