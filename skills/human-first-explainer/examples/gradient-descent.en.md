# Comparison: explain gradient descent

Both answers come from the same model (Claude Opus 5.5) during the v0.2 tests and are reproduced unedited. The second one is from round 1. The round 2 answer has a figure that draws the slope with constant steepness, which a grader caught; both are in the test results.

**Prompt:** explain gradient descent

## Ordinary explanation (without the skill)

> Gradient descent is a method for finding the input that makes a function as small as possible. It's how most machine learning models are trained: the function measures how wrong the model is, and gradient descent adjusts the model's parameters to make it less wrong.
>
> ## The intuition
>
> Imagine standing on a foggy hillside, trying to reach the valley. You can't see far, but you can feel which way the ground slopes. So you take a step downhill, check the slope again, and repeat until the ground is flat.
>
> ## The update rule
>
> $$\theta_{\text{new}} = \theta_{\text{old}} - \eta \, \nabla L(\theta_{\text{old}})$$
>
> In plain terms: `new = old - learning_rate * gradient`
>
> - **θ**: the parameters you're adjusting
> - **L**: the loss, or how wrong you are
> - **∇L**: the gradient, which points in the direction of steepest *increase*, so you subtract it to go down
> - **η**: the learning rate, which controls step size
>
> ## A worked example
>
> Minimize `L(x) = (x - 3)²`. The minimum is at x = 3, and the gradient is `2(x - 3)`. Start at x = 0 with a learning rate of 0.1:
>
> | Step | x | Gradient | Next x |
> |---|---|---|---|
> | 1 | 0 | -6 | 0.6 |
> | 2 | 0.6 | -4.8 | 1.08 |
> | 3 | 1.08 | -3.84 | 1.464 |
>
> The steps shrink as x approaches 3 because the slope flattens, even though the learning rate never changes.
>
> ```python
> x = 0.0
> lr = 0.1
>
> for _ in range(50):
>     grad = 2 * (x - 3)
>     x -= lr * grad
>
> print(x)  # very close to 3
> ```
>
> ## Choosing the learning rate
>
> - **Too small:** progress is very slow.
> - **Too large:** you overshoot the minimum and may bounce around or diverge. In the example above, any rate over 1.0 moves x further from 3 at each step.
>
> ## Common variants
>
> - **Batch:** uses the whole dataset for each step. This is accurate but slow on large datasets.
> - **Stochastic (SGD):** uses one example per step. This is fast but noisy.
> - **Mini-batch:** uses a small group of examples per step, and is the standard choice in deep learning.
> - **Momentum and Adam:** use past gradients to smooth the path. Adam also adapts the step size for each parameter.
>
> ## The main limitation
>
> Gradient descent only sees the local slope. On a bowl-shaped (convex) function, a suitable learning rate leads to the global minimum. On more complex functions, such as neural network losses, it can settle in a local minimum or slow down near flat regions and saddle points. In practice, large neural networks still usually reach solutions that work well.

## With this skill

> You're on a hillside in thick fog and want to reach the valley floor. You can't see it, but you can feel which way the ground tilts. So you step downhill, feel again, and step again.
>
> Now the real version. You run a delivery app that predicts arrival times, and it needs one number: minutes per kilometre. A 1 km trip took 3 minutes, but the app's starting guess is 7. (I picked easy numbers.)
>
> Score each guess by its miss, squared: 7 misses by 4, so its error is 16. That error is your height on the hill.
>
> ```
> error
>  16 |                                          1
>     |                                        .
>     |                                       .
>     |                                     .
>     | .                                 .
>     |   .                             .
>   4 |      .                       2
>     |          .               .
>   1 |            .           3
>   0 |                  .
>     +------------------+-----+-----+-----------+--
>                        3     4     5           7   guess
> ```
>
> Follow 1, 2, 3: the steps shrink as the ground flattens.
>
> At each point, the app calculates the slope: how fast the error rises as the guess goes up. Then it moves the opposite way, here by a quarter of the slope.
>
> | guess | error | slope | move |
> |---|---|---|---|
> | 7 | 16 | 8 | down 2 |
> | 5 | 4 | 4 | down 1 |
> | 4 | 1 | 2 | down 0.5 |
>
> Repeating "find the slope, step downhill" is called **gradient descent**.
>
> The hill is simplified: this one has a single valley. Real ones can have several, and the method may settle in one that isn't the deepest.
>
> **Quick check:** if the app had started with a guess of 1 instead of 7, which way would its first step go?
>
> Next could be what happens when the steps are too big, or we can stay on this hill a little longer.

## What is different

The ordinary answer is accurate and works well as a reference. It opens with a definition and goes on to the update rule, learning rates and variants.

With the skill, the reader first stands on the hill, then meets an app with one number to learn. Every figure in the table can be checked by hand, the graph shows the same stops, and the name arrives after the reader has followed the steps. It also says where the hill picture misleads.

The cost is coverage. There are fewer than 200 words before the check question, so learning rates and variants wait until the reader asks for more. Someone revising for an exam tomorrow may prefer the first version.
