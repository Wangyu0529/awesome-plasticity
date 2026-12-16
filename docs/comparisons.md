# The cost of learning the next task

[Home](../README.md)　·　[中文](comparisons.zh.md)　·　[Open questions](open-questions.md)　·　[Six perspectives](../README.md#axes) · [Evidence](by-question.md)　·　[Methods and code](index.md)

When I read a paper about plasticity, I’m most interested in what happens after the last point on the learning curve. Imagine two models that tie on today’s test. Tomorrow one picks up a new skill from a few dozen examples. The other needs a fresh start. Today’s leaderboard hides that difference.

I use **plasticity** to mean a model’s ability to keep learning from experience after prior training. This review looks at [the cost of training history](#history), [the limits of a single metric](#measurement) and [the trade-offs involved in keeping old skills](#persistence).

<a name="history"></a>

## 01　When does prior training get in the way?

**I would train a fresh model alongside the continuing model at every stage.** Scores can fall simply because the task gets harder. A reference that faces the same task reveals when a head start turns into a disadvantage.

<a name="replay"></a>
<a name="3-resets-and-experience"></a>

### Useful experience, a struggling learner

Two experiments by [Nikishin et al., ICML 2022, Figs. 1–2](https://proceedings.mlr.press/v162/nikishin22a/nikishin22a.pdf#page=3) make me wary of the instinct to collect more data. In a simulated running task, the researchers pushed early practice to an extreme. They gave an agent 100,000 updates on its first 100 interactions. Nearly a million new interactions later, it was still struggling. In a separate experiment, a fresh agent inherited a struggling agent’s stored experience. Its score rose rapidly.

The second experiment shows that the records were useful. But the new agent could also go out and act. Even a small change in behavior could change what it saw next. That is why I would hesitate to infer a recovery in learning ability from higher return alone.

<a name="restart"></a>
<a name="2-fitting-and-generalization"></a>

### A head start can disappear even with all the old data

[Dohare et al., Nature 2024, Fig. 2b](https://www.nature.com/articles/s41586-024-07711-7/figures/2) offer a cleaner comparison. They added five classes to CIFAR-100 at a time, keeping all previous examples available. One network carried its weights forward. The other started from scratch on the same set of classes.

![The incremental baseline leads early. Training from scratch on the same classes leads after 40 classes.](../assets/retrain.svg)

*Figure 1. Schematic of the baseline comparison in Fig. 2b. At 100 classes, the authors report 5% lower accuracy for the incremental network. The crossover point depends on the training method.*

A third line in the original figure changes how I interpret the result. Continual backpropagation (CBP) periodically replaces a small fraction of low-utility units and removes the late disadvantage in this experiment. I would investigate which parameters to free for the next task before throwing away an entire network’s accumulated knowledge.

### Two ways to fall behind

[Berariu et al.’s clarification](https://arxiv.org/pdf/2106.00042v2#page=1) and [Lee et al.’s experiments](https://raw.githubusercontent.com/mlresearch/v235/main/assets/lee24d/lee24d.pdf#page=4) add an important qualification. Warm-started and fresh models could both classify almost every training image correctly, yet the warm-started model still made more mistakes on unfamiliar images. Faster optimization may do little to close that gap.

| Observation | What I would check first |
|---|---|
| Higher training loss after equal updates on the new task | Measure time to a common loss threshold. Report the fraction of runs that never reach it. |
| Higher validation error even at matched training loss | Compare the features learned and the models’ reliance on noise in individual examples. |
| New skills improve while earlier ones deteriorate | Track old tasks separately to measure forgetting. |

**My conclusion.** Training history can impair later learning. I would plot new-task fit, generalization and old-task retention separately before deciding whether a reset is worth its cost.

Vote for a follow-up on [identical replay data](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761798031) or [generalization at matched training loss](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761797655).

<a name="measurement"></a>
<a name="labels"></a>
<a name="1-rank-and-targets"></a>

## 02　Can one score capture plasticity?

**I would use a score to pick a starting model for a particular task. I would hesitate to carry that ranking over to a different task or training budget.**

### Four cards, two winners

Give two models a red circle, a blue circle, a red square and a blue square. Model A responds more strongly to color, B to shape. Train them for one step to distinguish colors. Restore both to their starting weights and give them one step to distinguish shapes.

![Both models classify all four cards correctly. A has lower loss on color and B has lower loss on shape.](../assets/cards.svg)

*Figure 2. A worked example. The target scores are +1 and −1. A score of +0.25 and a score of +1 both get a positive example right, but one is closer to the target. [Calculation](#calculation)*

Accuracy calls both rounds a tie. Loss reduction picks a different winner in each round. **A meaningful claim about learning speed needs a target, an update budget and a criterion for success.**

### From inspecting a network to predicting its next update

[Lyle et al., ICML 2023](https://proceedings.mlr.press/v202/lyle23b.html) linked difficulty learning to changes in loss curvature, sometimes in the absence of saturated units. A [subsequent study](https://proceedings.mlr.press/v274/lyle25a.html) distinguished several mechanisms. Intervening on just one left other ways to fail.

This shifts my attention to the test of a prediction. [Wang et al., Theorems 3.4, 3.5 and 4.6 and Table 2](https://arxiv.org/pdf/2605.09044#page=5) give counterexamples where representation or neural tangent kernel rank alone can mislead. They use the strength and reliability of target gradients to bound one-step optimization gain under smoothness assumptions. They separately test rankings over several updates. The one-step result leaves longer horizons open to empirical testing.

I would label each diagnostic with **how much information it uses about the target task**. I might need to pick a base model before I have any labels. Once I have dozens of labeled examples, a short trial run becomes a useful baseline. A diagnostic that needs those same labels should pick the right model more often or cost less.

<a name="reward"></a>
<a name="5-identifying-a-rule"></a>

### A related problem in synaptic learning

[Mehta et al.](https://openreview.net/forum?id=rI80PHlnFm) infer candidate synaptic rules from neural activity and behavior. [Ye et al.](https://openreview.net/forum?id=hJBPMSUNUG) find mathematically different rules with similar behavioral results. Near equilibrium, [Koplow et al.](https://openreview.net/forum?id=fSRmJOzMA1) show that different update processes can even produce a similar Hebbian signal.

Here is how I would choose the next measurement. Imagine a button press leaves a brief trace of activity at a synapse. A reward strengthens the connection while that trace persists. In rule A the trace lasts less than a second. In rule B it lasts several seconds. Both predict strengthening if a treat arrives immediately. Delay the treat by two seconds and the predictions separate. The timing is illustrative.

**My conclusion.** I value a diagnostic most when it predicts what happens under a change of conditions. Several explanations can fit the same history.

Vote for a follow-up on [changing labels to test rankings](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761797285) or [delaying rewards to distinguish rules](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761798737).

<a name="persistence"></a>
<a name="memory"></a>
<a name="4-memory-and-fine-tuning"></a>

## 03　Does better memory help a model keep learning?

**I want to see how much prior skill survived alongside the time it took to acquire the next skill.** A frozen model can preserve every weight while giving up the ability to update those weights.

### What current methods protect

| Approach | Evidence so far | Cost or limit to check |
|---|---|---|
| [HLOP](https://openreview.net/forum?id=MeB86edZ1P) protects directions used by old tasks | Projected updates help reduce interference in spiking networks. | A later task may need some of those same directions. |
| [CBP](https://www.nature.com/articles/s41586-024-07711-7) and [ReDo](https://proceedings.mlr.press/v202/sokar23a/sokar23a.pdf#page=5) recycle selected units | Selective replacement can improve later performance in the continual learning and RL settings tested. | An infrequently active unit may support a rare but important skill. |
| [L2 Init](https://proceedings.mlr.press/v274/kumar25a.html) pulls parameters toward initialization | This mitigates plasticity loss across several nonstationary supervised tasks. | Measure the effect of the regularization strength on current fit and retention. |
| [TTT](https://arxiv.org/abs/2407.04620) writes to a fast state | A model can update its hidden state to use information it just read. | The backbone’s adaptability after clearing that state remains a separate test. |

I would retest these interventions whenever the learning environment changes. [Plasticity injection](https://proceedings.neurips.cc/paper_files/paper/2023/hash/75101364dc3aa7772d27528ea504472b-Abstract-Conference.html) helped on some Atari games. [Juliani and Ash, §5](https://proceedings.neurips.cc/paper_files/paper/2024/file/ce7984e36d58659211a8dc7d5457cd6f-Paper-Conference.pdf#page=8) found less consistent gains in PPO experiments. An algorithm change can alter both data collection and prediction targets.

### Three times to test a language model

**At the end of pretraining.** [Han et al.](https://arxiv.org/html/2602.11137v2) found that the weight decay setting favored by base validation loss could lose after fine-tuning. [Springer et al.](https://arxiv.org/pdf/2503.19206#page=1) reported that OLMo-1B trained on 3 trillion tokens trailed its 2.3-trillion-token counterpart on several benchmarks after instruction tuning. I would reserve a little compute for trial fine-tuning before choosing a base model.

**Throughout training.** [Hernandez-Garcia et al., preprint](https://arxiv.org/abs/2606.24752) repeatedly probed adaptation to held-out Vietnamese during multilingual training. Larger models showed a later decline within the tested range of 5M–314M non-embedding parameters. The result leaves open how much further that trend extends.

**After clearing context.** The comparison I most want to see starts with two matched models trained on the same material. Only one can use temporary memory during training. Clear the temporary state and teach both a new language with the same examples, compute and set of trainable parameters.

![Proposed test with and without temporary memory during training. Clear the state before comparing adaptation to a new language.](../assets/memory.svg)

*Figure 3. Proposed experiment. Check initial performance, then compare examples needed to reach a common target and re-evaluate earlier languages.*

**My conclusion.** Testing the language just learned after clearing memory measures what survived. Teaching another language can reveal whether learning itself got easier. With a fixed compute budget and a common limit on lost skills, I would favor the method that needs fewer examples for the next task.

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
