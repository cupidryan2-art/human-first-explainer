# Comparison: explain gradient descent

Both answers come from the same model (Claude Opus 5.5) and are reproduced unedited.

**Prompt:** explain gradient descent

## Ordinary explanation (without the skill)

> **Gradient descent** is an algorithm for finding the minimum of a function by repeatedly taking small steps in the direction that decreases it fastest. It's how most machine learning models, including neural networks, are trained.
>
> ## Intuition
>
> Imagine standing on a foggy hillside, trying to reach the valley. You can't see far, but you can feel the slope under your feet. So you take a step downhill, check the slope again, and repeat until the ground is flat.
>
> - **Your position** = the model's parameters
> - **Your altitude** = the loss (how wrong the model is)
> - **The slope** = the gradient
> - **Your step size** = the learning rate
>
> ## The update rule
>
> ```
> w_new = w_old − η · ∇L(w_old)
> ```
>
> - `w`: the parameters
> - `L(w)`: the loss function
> - `∇L(w)`: the gradient, which points in the direction of steepest *increase*
> - `η`: the learning rate
>
> The minus sign is there because you want to go down, opposite the gradient.
>
> ## A worked example
>
> Minimize `L(w) = (w − 3)²`. The minimum is at `w = 3`, and the gradient is `2(w − 3)`. Start at `w = 0` with `η = 0.1`:
>
> | Step | w | Loss | Gradient | Next w |
> |---|---|---|---|---|
> | 0 | 0 | 9.00 | −6.00 | 0 + 0.60 = 0.60 |
> | 1 | 0.60 | 5.76 | −4.80 | 0.60 + 0.48 = 1.08 |
> | 2 | 1.08 | 3.69 | −3.84 | 1.08 + 0.38 = 1.46 |
> | ... | → 3 | → 0 | → 0 | |
>
> The steps shrink as you approach the minimum because the gradient itself gets smaller.
>
> In code:
>
> ```python
> w = 0.0
> lr = 0.1
>
> for _ in range(50):
>     grad = 2 * (w - 3)
>     w -= lr * grad
>
> print(w)  # ≈ 3.0
> ```
>
> ## Choosing the learning rate
>
> - **Too small:** it converges, but very slowly.
> - **Too large:** it overshoots the minimum, and may bounce around or diverge.
> - **In practice:** people try several values and often decrease the rate during training.
>
> ## Common variants
>
> | Variant | Data used per step | Trade-off |
> |---|---|---|
> | Batch | Entire dataset | Exact gradient, but slow on large data |
> | Stochastic (SGD) | One example | Fast but noisy |
> | Mini-batch | A small group, e.g. 32–512 | A good balance, and the standard choice |
>
> Optimizers such as **momentum** and **Adam** build on this. Momentum accumulates past gradients to smooth out the path, and Adam also adapts the step size for each parameter.
>
> ## Limitations
>
> - **It only sees the local slope.** On a non-convex function, it can settle in a local minimum or slow down near a saddle point. For large neural networks, the solutions it finds are usually good enough anyway.
> - **It needs a usable gradient.** The function has to be differentiable, at least almost everywhere.
> - **It's sensitive to scale.** If features have very different ranges, convergence can be slow, so inputs are often normalized first.
>
> If you'd like to go further, I can explain how backpropagation computes these gradients in a neural network, or walk through fitting a linear regression with gradient descent.

## With this skill

> You're on a hillside in fog so thick that you can see only your own boots. You want to reach the bottom of the valley. So you feel which way the ground tilts, take a step that way, and feel again. You never see the valley, but you keep getting lower.
>
> Now swap the hill for a guess. You open a very simple map app (I made it up, with easy numbers), and it says the café is 2 minutes away. The walk takes you 10. The app was off by 8, and it should do better next time.
>
> First it scores its mistake: the miss times itself, so big misses count extra. 8 × 8 = 64. That score is how high up the hill it is, and the guess is where it's standing.
>
> Then it feels the ground. It tries a guess a hair higher, 2.1, and the score drops from 64 to about 62.4. That's a fall of 1.6 for a nudge of 0.1, or roughly 16 per minute. So downhill is towards bigger guesses, and it's steep here.
>
> It moves by a quarter of that steepness, 4 minutes, and lands on 6. Then it feels the ground again.
>
> ```
> score
>  64 |  A                                               .
>     |   ..                                           ..
>  48 |     ..                                       ..
>     |       ..                                   ..
>  32 |         ..                               ..
>     |           ..                           ..
>  16 |             .B.                     ...
>     |                ....C           .....
>   0 |                     ..D........
>     +------------------------------------------------------
>        2     4     6     8     10    12    14    16    18
>                      guess, in minutes
> ```
>
> | Stop | Guess | Score | Steepness | Next move (a quarter of it) |
> |---|---|---|---|---|
> | A | 2 | 64 | 16 | up 4 |
> | B | 6 | 16 | 8 | up 2 |
> | C | 8 | 4 | 4 | up 1 |
> | D | 9 | 1 | 2 | up 0.5 |
>
> Look at the gaps between the letters: they shrink by themselves. Nobody told the app to slow down. The ground gets flatter near the bottom, so a quarter of the steepness is a smaller move.
>
> That steepness, together with which way is uphill, is called the **gradient**.
>
> The app keeps stepping the opposite way, downhill, so the whole routine is **gradient descent**. In one line:
>
> new guess = old guess − a quarter of the gradient
>
> (The minus sign is what turns "uphill" into "downhill". The quarter was my choice.)
>
> The hill picture misleads in one way: feeling your way down gets you to the bottom of the dip you're in, and on bumpier ground there may be a deeper one elsewhere. My example is also simpler than real life. With a single number, the app could have jumped straight to 10. The method earns its keep when there are millions of numbers to adjust at once, as when training an AI model, and nobody can see where the bottom is.
>
> Try this: if the app had started with a guess of 14 minutes instead of 2, where would its next guess land?
>
> Tell me what you get, and then we can look at what goes wrong when the steps are too big, or stay on this hill a bit longer.

## What is different

The ordinary answer is accurate and works well as a reference. It also opens with a definition, maps four technical terms onto the hill in one list, and goes on to learning rates, three variants, two optimizers and three limitations.

With the skill, the reader first stands on the hill, then meets an app that got a walking time wrong. Every number in the table can be checked by hand, the figure shows the same four stops, and the word "gradient" arrives after the reader has used one. It also says where the hill picture misleads.

The cost is coverage. Learning rates, mini-batches and Adam wait until the reader asks for more. Someone revising for an exam tomorrow may prefer the first version.
