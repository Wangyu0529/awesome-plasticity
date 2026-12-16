# Open questions

[Home](../README.md) · [中文](open-questions.zh.md) · [Three core questions](comparisons.md) · [Six perspectives](../README.md#axes) · [Evidence](by-question.md)

**A model can get better at what it does today and slower at learning what comes next.** I want to know when these two abilities diverge, and whether we can preserve both.

<a name="pretraining"></a>

## A　Can an LLM lose plasticity as pretraining loss falls?

**Yes, under some conditions.** After a model has practiced eight languages, I would watch it learn a ninth. The interesting moment comes when it still beats a fresh start but falls behind an earlier version of itself.

### Hold out the ninth language

[Hernandez-Garcia et al., 2026 preprint, Figs. 1, 2 and 4](https://arxiv.org/pdf/2606.24752v1#page=3) trained models on eight languages in rotation. After each cycle, they trained a copy on five billion Vietnamese tokens. They then discarded the copy. The original model never received those updates.

![The main model continues cycling through eight languages. A copy from each cycle learns Vietnamese separately. Its updates never return to the main run.](../assets/language-probe.svg)

The authors measured area under the Vietnamese validation-loss curve. Lower is better. For the model with 83 million non-embedding parameters, extra cycles helped at first. After the seventh cycle, the measure began to worsen. The authors also observed a late decline in three smaller models trained on a fixed mixture of all eight languages.

**The advantage from learning other languages can shrink with more training.** I see this as a warning. A larger area can reflect a worse starting point, slower learning or both. The study did not isolate the effect of task count. The sequential runs covered 5M to 314M non-embedding parameters, far below frontier scale, and Vietnamese was a single probe.

### Two results that put the decline in perspective

| What the study tested | Observation | My reading |
|---|---|---|
| [Ibrahim et al., TMLR 2024, Table 4](https://arxiv.org/pdf/2403.08763v4#page=19) continued pretraining across two English corpora. | With learning rate rewarming and decay plus 5% replay, a 10B model reached an average validation loss of 1.89 across the corpora. Joint retraining reached 1.87. | This update went well. Learning a third domain remains a separate test. |
| [Springer et al., ICML 2025, Fig. 2 and §3.1](https://arxiv.org/pdf/2503.19206v2#page=2) compared checkpoints from the same training run. | OLMo-1B improved before fine-tuning while some scores after fine-tuning fell. The 7B models showed no consistent decline within the budgets tested. | Final scores reflect both new learning and damage to existing skills. The endpoint alone cannot tell us how much each contributed. |

### The test I would run

I would hold model size and total tokens fixed and vary the diversity of the training mix. At intervals I would make separate copies to learn a held-out language, a new programming syntax and a set of invented rules. I would reset optimizer state, match probe data and tuning budgets across checkpoints and include a fresh model.

I would record performance before any updates, tokens to a common validation target and scores on earlier tasks. **If the later model starts higher, improves less and still arrives sooner, I would pick it.** If it starts at a similar level and repeatedly needs more data to reach the target, I would take that as stronger evidence of reduced plasticity on those tasks.

[Language models and post-training](index.md#language-models-and-post-training) · [中文](open-questions.zh.md#pretraining)

<a name="operators"></a>

## B　Does an accurate neural operator need zero plasticity?

**If the old operator is exact everywhere and every old answer must stay correct, any permitted update must leave those outputs unchanged.** The constraint holds even for one protected input. Infinite dimensionality makes the guarantee harder to verify. The requirement to preserve every answer is what imposes the constraint.

I distinguish the target operator $G$ from the model $G_\theta$ that learns it. The first specifies the correct answers. The second, together with an update rule, determines how quickly learning can proceed. **A perfect fit leaves no error to correct. It tells us little about how the learner will respond to a new target.**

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

I would replace the ninth language in the first study with a held-out equation. At several checkpoints of one run, I would test a new grid with fixed weights, learn the new equation by updating the original weights, and separately learn it with only an extra layer. Counting examples to target, extra parameters and error on old equations would help locate the source of adaptability.

[Neural operators](index.md#neural-operators) · [中文](open-questions.zh.md#operators)

---

These are my interpretations of the cited results. The contrast example is a derivation for this essay. Both follow-up experiments are proposals. The published experiments have not been independently reproduced here.
