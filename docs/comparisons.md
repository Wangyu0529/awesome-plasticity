# The cost of learning the next task

[Home](../README.md)　·　[中文](comparisons.zh.md)　·　[Open questions](open-questions.md)　·　[Six perspectives](../README.md#axes) · [Evidence](by-question.md)　·　[Methods and code](index.md)

Two models can tie on today’s test. On a new task tomorrow, one might learn from a few dozen examples while the other needs a fresh start. Today’s leaderboard hides that difference.

Here, **plasticity** refers to a model’s ability to keep learning from experience after prior training. This review looks at [the cost of training history](#history), [the limits of a single metric](#measurement) and [the trade-offs involved in keeping old skills](#persistence).

<a name="history"></a>

## 01　When does prior training get in the way?

**A head start from earlier training can turn into a disadvantage.** Scores can fall simply because the task gets harder. Training a fresh model on the same task at each stage reveals when the continuing model falls behind.

<a name="replay"></a>
<a name="3-resets-and-experience"></a>

### Useful experience, a struggling learner

[Nikishin et al., ICML 2022, Figs. 1–2](https://proceedings.mlr.press/v162/nikishin22a/nikishin22a.pdf#page=3) examined the effects of early experience in two experiments. In a simulated running task, they gave an agent 100,000 updates on its first 100 interactions. Nearly a million new interactions later, it was still struggling. In a separate experiment, a fresh agent inherited a struggling agent’s stored experience. Its score rose rapidly.

The second experiment shows that the struggling agent had collected useful experience. The new agent could also explore, so the two agents might soon collect different data. Higher return after a reset leaves open how much the learner recovered and how much the change in sampling contributed.

<a name="restart"></a>
<a name="2-fitting-and-generalization"></a>

### A head start can disappear even with all the old data

[Dohare et al., Nature 2024, Fig. 2b](https://www.nature.com/articles/s41586-024-07711-7/figures/2) offer a cleaner comparison. They added five classes to CIFAR-100 at a time, keeping all previous examples available. One network carried its weights forward. The other started from scratch on the same set of classes.

![The incremental baseline leads early. Training from scratch on the same classes leads after 40 classes.](../assets/retrain.svg)

*Figure 1. Schematic of the baseline comparison in Fig. 2b. At 100 classes, the authors report 5% lower accuracy for the incremental network. The crossover point depends on the training method.*

A third curve in the original Fig. 2b shows what happened when the researchers used continual backpropagation (CBP) to replace a small fraction of low-utility units periodically. **Selective replacement eliminated the late disadvantage in this experiment.** Identifying which earlier skills survived would require testing them individually.

### Two ways to fall behind

[Berariu et al.’s clarification](https://arxiv.org/pdf/2106.00042v2#page=1) and [Lee et al.’s experiments](https://raw.githubusercontent.com/mlresearch/v235/main/assets/lee24d/lee24d.pdf#page=4) add an important qualification. Warm-started and fresh models could both classify almost every training image correctly, yet the warm-started model still made more mistakes on unfamiliar images. Faster optimization may do little to close that gap.

| Observation | Follow-up measurements |
|---|---|
| Higher training loss after equal updates on the new task | Measure time to a common loss threshold. Report the fraction of runs that never reach it. |
| Higher validation error even at matched training loss | Compare the features learned and the models’ reliance on noise in individual examples. |
| New skills improve while earlier ones deteriorate | Track old tasks separately to measure forgetting. |

**The point at which a model falls behind helps locate the cost of prior training.** Training loss tracks how well the model fits the new task, validation performance measures generalization, and earlier task scores track retention. Reporting the three separately helps identify which problem a reset addresses.

Vote for a follow-up on [identical replay data](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761798031) or [generalization at matched training loss](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761797655).

<a name="measurement"></a>
<a name="labels"></a>
<a name="1-rank-and-targets"></a>

## 02　Can one score capture plasticity?

**A score can help select a starting model for a particular task. Changing the target or the update budget can change the ranking.**

### Four cards, two winners

In this worked example, two models receive the same four cards, a red circle, a blue circle, a red square and a blue square. Model A responds more strongly to color and model B to shape. Each takes one training step to classify by color. Both then return to their initial weights and take one step to classify by shape.

![Both models classify all four cards correctly. A has lower loss on color and B has lower loss on shape.](../assets/cards.svg)

*Figure 2. A worked example. The target scores are +1 and −1. A score of +0.25 and a score of +1 both get a positive example right, but one is closer to the target. [Calculation](#calculation)*

Accuracy calls both rounds a tie. Loss reduction picks a different winner in each round. **A meaningful claim about learning speed needs a target, an update budget and a criterion for success.**

### From inspecting a network to predicting its next update

[Lyle et al., ICML 2023](https://proceedings.mlr.press/v202/lyle23b.html) linked difficulty learning to changes in loss curvature, sometimes in the absence of saturated units. A [subsequent study](https://proceedings.mlr.press/v274/lyle25a.html) distinguished several mechanisms. Intervening on just one left other ways to fail.

[Wang et al., Theorems 3.4, 3.5 and 4.6 and Table 2](https://arxiv.org/pdf/2605.09044#page=5) give counterexamples where representation or neural tangent kernel rank alone can mislead. They use the strength and reliability of target gradients to bound one-step optimization gain under smoothness assumptions. They separately test rankings over several updates. The one-step result leaves longer horizons open to empirical testing.

A fair comparison accounts for **how much target-task information each diagnostic uses**. Researchers choosing a base model in advance may have no labels for the new task. Once a few dozen labeled examples are available, a short trial run provides a useful baseline. A diagnostic that uses the same labels can be compared with the trial on selection accuracy and computational cost.

<a name="reward"></a>
<a name="5-identifying-a-rule"></a>

### A related problem in synaptic learning

[Mehta et al.](https://openreview.net/forum?id=rI80PHlnFm) infer candidate synaptic rules from neural activity and behavior. [Ye et al.](https://openreview.net/forum?id=hJBPMSUNUG) find mathematically different rules with similar behavioral results. Near equilibrium, [Koplow et al.](https://openreview.net/forum?id=fSRmJOzMA1) show that different update processes can even produce a similar Hebbian signal.

**A thought experiment.** Suppose a button press leaves a brief trace of activity at a synapse. A reward strengthens the connection only while that trace persists. Under rule A the trace lasts less than a second. Under rule B it lasts several seconds. Both rules predict strengthening if a treat arrives immediately. With a two-second delay, only rule B predicts strengthening. The timing is illustrative.

**Changing the conditions tests a diagnostic’s predictive value.** A change of labels can reverse a ranking. A reward delay can separate rules that fit the same earlier behavior.

Vote for a follow-up on [changing labels to test rankings](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761797285) or [delaying rewards to distinguish rules](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761798737).

<a name="persistence"></a>
<a name="memory"></a>
<a name="4-memory-and-fine-tuning"></a>

## 03　Does better memory help a model keep learning?

**Retention and the cost of learning a new skill need separate measurements.** A frozen model can preserve every weight while giving up the ability to update those weights. Evaluating continued learning also requires measuring the time or examples needed to reach a new target.

### What current methods protect

| Approach | Evidence so far | Cost or limit to check |
|---|---|---|
| [HLOP](https://openreview.net/forum?id=MeB86edZ1P) protects directions used by old tasks | Projected updates help reduce interference in spiking networks. | A later task may need some of those same directions. |
| [CBP](https://www.nature.com/articles/s41586-024-07711-7) and [ReDo](https://proceedings.mlr.press/v202/sokar23a/sokar23a.pdf#page=5) recycle selected units | Selective replacement can improve later performance in the continual learning and RL settings tested. | An infrequently active unit may support a rare but important skill. |
| [L2 Init](https://proceedings.mlr.press/v274/kumar25a.html) pulls parameters toward initialization | This mitigates plasticity loss across several nonstationary supervised tasks. | Measure the effect of the regularization strength on current fit and retention. |
| [TTT](https://arxiv.org/abs/2407.04620) writes to a fast state | A model can update its hidden state to use information it just read. | The backbone’s adaptability after clearing that state remains a separate test. |

The effect of an intervention can depend on the learning algorithm. [Plasticity injection](https://proceedings.neurips.cc/paper_files/paper/2023/hash/75101364dc3aa7772d27528ea504472b-Abstract-Conference.html) helped on some Atari games. [Juliani and Ash, §5](https://proceedings.neurips.cc/paper_files/paper/2024/file/ce7984e36d58659211a8dc7d5457cd6f-Paper-Conference.pdf#page=8) found less consistent gains in PPO experiments. An algorithm change can alter both data collection and prediction targets.

### Three times to test a language model

**At the end of pretraining.** [Han et al.](https://arxiv.org/html/2602.11137v2) found that the weight decay setting favored by base validation loss could lose after fine-tuning. [Springer et al.](https://arxiv.org/pdf/2503.19206#page=1) reported that OLMo-1B trained on 3 trillion tokens trailed its 2.3-trillion-token counterpart on several benchmarks after instruction tuning. A small fine-tuning trial can provide additional evidence for selecting a base model.

**Throughout training.** [Hernandez-Garcia et al., preprint](https://arxiv.org/abs/2606.24752) repeatedly probed adaptation to held-out Vietnamese during multilingual training. Larger models showed a later decline within the tested range of 5M–314M non-embedding parameters. The result leaves open how much further that trend extends.

**After clearing context.** A proposed experiment would train two groups of models on the same material. Only one group would have access to temporary memory. After a reset of that memory, both groups would learn a new language with the same examples, compute budget and set of trainable parameters.

![Proposed test with and without temporary memory during training. Clear the state before comparing adaptation to a new language.](../assets/memory.svg)

*Figure 3. Proposed experiment. After an initial assessment, the comparison would track examples to a common target and scores on earlier languages.*

**Retesting the same language after a memory reset measures what survived. Teaching another language probes the capacity to keep learning.** For a fixed compute budget and a common limit on losses to earlier skills, the method that reaches the new target with fewer examples is more sample-efficient on that task.

[👍 Vote for the fresh-language test](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761798364)　·　[All proposals](https://github.com/Wangyu0529/awesome-plasticity/issues/1)

---

<a name="calculation"></a>

<details>
<summary>Appendix · The four-card calculation</summary>

Encode red and blue as $c=\pm1$ and round and square as $s=\pm1$. Model A predicts $w_1 c+w_2 s/2$. Model B predicts $w_1 c/2+w_2 s$. Start each round at zero weights and take one gradient step with learning rate 1 on half the mean squared error across the cards.

For color, $cs$ averages to zero, so only the color weight changes. A’s color weight becomes 1 and its score is $c$. B’s weight becomes $1/2$ and multiplies the input $c/2$, giving $c/4$. Loss drops from $1/2$ to 0 for A and $9/32$ for B. Shape swaps their roles. Both feature matrices have full column rank and identical singular values.

This construction establishes a possible reversal. It does not simulate prolonged training or estimate how often rankings flip in real networks.

</details>

This selective review draws on the [paper index](by-question.md). The interpretations, teaching examples and proposed tests are editorial contributions. The reported experiments have not been independently reproduced here.
