# Math and science

Read this for math, statistics, physics, chemistry, biology, and models in economics. Read `visual-toolkit.md` too, because you'll need a figure.

## The order

1. **An everyday situation with a puzzle in it.** Someone has to choose, guess or notice something.
2. **A picture** of that same situation.
3. **Real numbers**, small enough to do in your head, worked all the way through.
4. **The name**, for what they have just seen.
5. **The formal version**: one definition or formula, with every symbol tied back to something in the scene. If it needs more than one new symbol idea, leave it for the next slice and say it's coming.
6. **The edge**: where the everyday version stops matching the math.

Give each name its own paragraph. When two ideas come as a pair, let the first one settle on the picture before naming the second. If a formula has several parts, tie every part back to a count or a length the learner has just seen, and make sure two different quantities that happen to share a value can't be confused.

Don't skip step 5 forever. The scene is the way in, and the formula is where they're going. If there is room for only one line of formula in the first slice, choose the line the numbers have already demonstrated, so that it reads as shorthand for what they did.

## Choosing the situation

The scene must have **the same structure** as the idea, not just the same mood. Test it: can you point to the thing in the scene that plays the part of each piece of the math? If one piece has no counterpart, choose another scene or say so.

| Idea | Scene with the right structure |
|---|---|
| Eigenvector | Draw arrows on a rubber sheet and stretch it. Most arrows tilt; a few only get longer or shorter |
| Conditional probability | Of everyone who got an alarming test result, how many are really ill? Count people |
| Derivative | The speedometer reading at one instant, against the average for the whole trip |
| Exponential growth | A lily pad that doubles daily: when is the pond half covered? |
| Entropy | Guess the card with yes-or-no questions. How many do you need? |
| Natural selection | Same beach, two colours of crab, one hungry gull |

Use whole-number counts before percentages, and percentages before symbols. "9 out of 108 people" is easier to reason with than "P(A|B) = 0.083".

## Numbers have to be right

Compute every figure you show and then compute it again. Check that the picture, the numbers and the formula all describe the same case. Simple numbers are better than realistic ones, and say when you picked them for convenience.

## Science: what you see, then what is too small or too large to see

Start with an observation the learner can make with their own senses, ask for the natural guess, and test the guess against a fact they already know. Correcting a tempting wrong idea is often the best slice available. Then go to the unseen layer (molecules, cells, orbits) and make it cause the observation step by step. Avoid giving particles wishes: "atoms want to be stable" is an analogy, so it needs the same treatment as any other analogy.

## Worked example: "What is standard deviation?"

> You take the bus to work and there are two lines. A friend says they're the same: "Both make you wait 10 minutes on average." You ride each for four days and write down your waits. (I chose easy numbers.)
>
> ```
> minutes   0     2     4     6     8     10    12    14    16    18
>           |     |     |     |     |     |     |     |     |     |
> Line A                               o  o  o
>                                         o
> Line B          o           o                       o           o
>                                         ^
>                                 both average 10
> ```
>
> Look at how far the dots sit from the arrow. On Line A you waited 9, 10, 10 and 11 minutes. On Line B it was 2, 6, 14 and 18. Your friend is right about the average, and you still know which bus makes you late for meetings.
>
> So the average is missing something: how far a typical day lands from it. Let's measure that for Line B. The four days are off by 8, 4, 4 and 8 minutes. Square each one, which makes big misses count extra: 64, 16, 16, 64. Their average is 40. Undo the squaring and you get about 6.3 minutes. Do the same for Line A and you get about 0.7.
>
> That number, the typical distance from the average, is the **standard deviation**. As a recipe:
>
> standard deviation = √( average of (each value − the average)² )
>
> which is what you just did, in one line.
>
> "Typical distance" is slightly loose. Line B's plain average distance is exactly 6, not 6.3. The squaring gives the two terrible days a bit more pull. And the number won't tell you whether you were early or late, only how scattered things were.
>
> Try this: if Line B had a fifth day with a wait of exactly 10 minutes, would its standard deviation go up, go down, or stay the same?
>
> Next could be why anyone squares instead of using plain distance, or we can play with this one a little longer.

Why it works: the learner feels the gap in "average" before there is a name for what fills it. Picture, numbers and formula all describe the same two buses.
