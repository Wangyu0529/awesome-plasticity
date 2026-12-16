# When learning stalls, what should we check first?

[Home](../README.md) · [中文](comparisons.zh.md) · [All papers](by-question.md) · [Methods and settings](index.md)

[Swap the agent](#replay) · [Start over](#restart) · [Sort four cards](#labels) · [Clear memory](#memory) · [Delay a reward](#reward)

<a name="replay"></a>
<a name="3-resets-and-experience"></a>

## Why could a fresh agent learn more from the same experience?

**The struggling agent had already collected useful experience. Its training history may have made that experience harder to use.**

In a simulation where an agent learns to run on four legs, [Nikishin et al., Figs. 1 and 2](https://proceedings.mlr.press/v162/nikishin22a/nikishin22a.pdf#page=3) ran two revealing experiments.

- **What if you practice the first 100 interactions over and over?** After this early overtraining, the agent still struggled hundreds of thousands of interactions later.
- **Were the records of past attempts any good?** In a separate experiment, a fresh copy of the same kind of agent started with a struggling agent’s stored experience. Its score rose rapidly.

That second result makes it hard to blame the data alone. But the newcomer could still go out and act. A few better moves early on could give it better examples to learn from later.

**What does a reset change?** [ReDo, Fig. 9](https://proceedings.mlr.press/v202/sokar23a/sokar23a.pdf#page=5) shows that recycling rarely active neurons can reduce dormancy and improve game scores. [Plasticity injection](https://proceedings.neurips.cc/paper_files/paper/2023/hash/75101364dc3aa7772d27528ea504472b-Abstract-Conference.html) adds a trainable branch while preserving predictions at the instant of intervention. Scores still improved in some games. Yet even one subsequent update could send two agents down different paths. [Juliani and Ash, §5](https://proceedings.neurips.cc/paper_files/paper/2024/file/ce7984e36d58659211a8dc7d5457cd6f-Paper-Conference.pdf#page=8) found less consistent benefits from injection in their PPO experiments.

**Try turning off the simulator.** Clone a trained agent and reset part of one copy. Give both copies exactly the same recorded examples, in the same order, with fixed prediction targets. If the reset copy learns faster, an advantage can arise without new exploration. If the advantage only appears once the simulator is back on, check what new experiences each agent collects.

[👍 Vote for the identical-replay test](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761798031) · [中文](comparisons.zh.md#replay)

<a name="restart"></a>
<a name="2-fitting-and-generalization"></a>

## Your classifier knows 40 classes. Add five more. Keep training or start over?

**In one experiment, continuing had an early advantage. Beyond 40 classes, starting over pulled ahead. The old images were available the whole time.**

[Dohare et al., Fig. 2b](https://www.nature.com/articles/s41586-024-07711-7/figures/2) added five CIFAR-100 classes at a time. One network kept its previous weights. Another started from scratch on all classes available at that stage. Each round compared the two networks on exactly the same classes, even as the task grew harder. The crossover depended on the training method.

**Did the old network learn more slowly, or did it struggle with unfamiliar images?** [Berariu et al., p. 1](https://arxiv.org/pdf/2106.00042v2#page=1) spell out the distinction. [Lee et al., Fig. 2 and Appendix B](https://raw.githubusercontent.com/mlresearch/v235/main/assets/lee24d/lee24d.pdf#page=4) show why it matters. Warm-started and fresh models could both get nearly every training example right, yet the warm-started models made more mistakes on unseen examples.

| What decision are you making? | What should you compare? |
|---|---|
| I have one hour left. Which model should I use? | Compare performance on unseen images after equal compute. |
| Would the slower model catch up with more time? | Pick a training-loss threshold in advance. Record steps to reach it and validation error at that point. Count runs that never get there. |
| Has the model forgotten old classes? | Track performance on the same old classes over time. |

If a validation gap survives at matched training loss, faster optimization alone may leave it intact. And a tie at the end can hide the fact that one model needed twice as long.

[👍 Vote for the matched-loss comparison](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761797655) · [中文](comparisons.zh.md#restart)

<a name="labels"></a>
<a name="1-rank-and-targets"></a>

## Same four cards, different question. Can the slower learner win?

**Yes. Both models can even get every answer right while the winner changes.**

Imagine model A responds more strongly to color and model B to shape. Give each model one training step. Start both from their original weights for each question.

| Card | 🔴 Red circle | 🔵 Blue circle | 🟥 Red square | 🟦 Blue square |
|---|---:|---:|---:|---:|
| Is it red? | Yes | No | Yes | No |
| Is it round? | Yes | Yes | No | No |

The target score is +1 for yes and −1 for no. A correct sign earns a correct answer. Here are the exact scores in our toy example.

| After one step | Model A | Model B | Closer to the target scores |
|---|---|---|---|
| Color | +1, −1, +1, −1 | +0.25, −0.25, +0.25, −0.25 | A |
| Shape | +0.25, +0.25, −0.25, −0.25 | +1, +1, −1, −1 | B |

**Accuracy calls both rounds a tie, four out of four. Loss reduction picks a different winner in each round.** A claim that A is more plastic needs three details. What is it learning? How many steps does it get? What counts as success?

[Lyle et al.](https://proceedings.mlr.press/v202/lyle23b.html) connected learning difficulties to the curvature of the loss surface. [Wang et al., pp. 5–6](https://arxiv.org/pdf/2605.09044#page=5) give counterexamples to predicting trainability from representation or neural tangent kernel rank alone. The cards illustrate one reason. Knowing that a model can adjust in two independent directions tells you little about which direction the next question will demand.

[Where does 0.25 come from?](#calculation) · [👍 Vote to test how often rankings flip in real networks](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761797285) · [中文](comparisons.zh.md#labels)

<a name="memory"></a>
<a name="4-memory-and-fine-tuning"></a>

## After clearing temporary memory, can the model still learn a new language faster?

**We don’t know yet. Testing the same language after a reset measures what survived. Testing how quickly the model picks up another language asks whether learning itself got easier.**

Imagine a model reading a text in an unfamiliar language alongside its translation. The further it reads, the better it translates. What does that tell us about the next language?

| How would you test it? | What can you learn? |
|---|---|
| Keep the context and continue reading. | [Sun et al.’s TTT](https://arxiv.org/abs/2407.04620) updates a hidden state inside the sequence. The model can use information it just read. |
| Fine-tune earlier and later versions of one model. | [Springer et al., Figs. 1–2](https://arxiv.org/pdf/2503.19206#page=1) found that an extra 700 billion pretraining tokens left OLMo-1B worse off on several benchmarks after instruction tuning. |
| Test how quickly the model learns a held-out language at several training stages. | [Hernandez-Garcia et al., preprint](https://arxiv.org/abs/2606.24752) used Vietnamese as a probe. Within the sizes they tested, the decline in adaptability appeared later in larger models. |

**The missing comparison.** Train two matched models on the same material. Only one can use temporary memory during training. Clear that state, give both models the same examples in a new language, and allow updates to the same parameters. Measure progress from the first step to a fixed target and recheck earlier languages.

If the advantage disappears when the memory is cleared, the evidence points to a benefit while that memory was available. If the advantage survives across several fresh languages, we have a reason to investigate whether temporary memory protects longer-term learning capacity.

[👍 Vote for the fresh-language test](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761798364) · [中文](comparisons.zh.md#memory)

<a name="reward"></a>
<a name="5-identifying-a-rule"></a>

## Could a two-second delay tell us how an animal learned to press a button?

**If both rules make identical predictions for immediate rewards, a hundred more immediate rewards may tell us nothing about which rule is at work.**

Imagine a button press leaves a brief trace of activity at a synapse. When a treat arrives, a reward signal strengthens that connection according to how much of the trace remains. Our two hypothetical rules differ only in how long the trace lasts.

| When does the treat arrive? | Rule A, trace lasts under a second | Rule B, trace lasts several seconds |
|---|---|---|
| Immediately | Connection strengthens | Connection strengthens |
| Two seconds later | Trace gone, no strengthening | Trace present, connection strengthens |

[Mehta et al.](https://openreview.net/forum?id=rI80PHlnFm) infer synaptic rules from activity and behavior. [Ye et al.](https://openreview.net/forum?id=hJBPMSUNUG) find mathematically different rules with similar behavioral results. [Koplow et al.](https://openreview.net/forum?id=fSRmJOzMA1) go one step further. Near equilibrium, several update processes can produce a learning signal that looks Hebbian.

**Choose the next experiment where the candidate explanations disagree most.** Two seconds is illustrative. In a real study, use the fitted rules to choose a delay before running the test, then check predictions for both behavior and synaptic changes. Ruling out one candidate may still leave several compatible rules.

[👍 Vote for the reward-delay test](https://github.com/Wangyu0529/awesome-plasticity/issues/1#issuecomment-7761798737) · [中文](comparisons.zh.md#reward)

---

<a name="calculation"></a>

### Where does 0.25 come from?

Encode red and blue as $c=\pm1$ and round and square as $s=\pm1$. Model A predicts $w_1 c+w_2 s/2$. Model B predicts $w_1 c/2+w_2 s$. Start each round at zero weights and take one gradient step with learning rate 1 on half the mean squared error across the cards.

For color, $cs$ averages to zero, so only the color weight changes. A’s color weight becomes 1 and its score is $c$. B’s weight becomes $1/2$ and multiplies the input $c/2$, giving $c/4$. Loss drops from $1/2$ to 0 for A and $9/32$ for B. Shape swaps their roles. Both feature matrices have full column rank and identical singular values.

This construction shows that a target change can reverse rankings. It does not simulate prolonged training or estimate the frequency of reversals in real networks. [Back to the cards](#labels)

Study results are linked to their sources. The cards and delayed treat are teaching examples. The follow-up experiments are proposals. We have not independently reproduced these studies.
