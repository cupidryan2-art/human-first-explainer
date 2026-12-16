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

The length limit usually pushes step 5 into the second turn, and that is fine as long as you offer it. The scene is the way in, and the formula is where they're going. If one line of formula does fit in the first slice, choose the line the numbers have already demonstrated, so that it reads as shorthand for what they did.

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

Start with an observation the learner can make with their own senses, ask for the natural guess, and test the guess against a fact they already know. Correcting a tempting wrong idea is often the best slice available. Then go to the unseen layer (molecules, cells, orbits) and make it cause the observation step by step. Science questions attract textbook myths, so check the mechanism itself, not only the conclusion: a right answer reached through a wrong cause still teaches something false. Make sure the cause you describe is the one doing most of the work, and that its timing and size fit the effect. In medicine, say what the evidence supports and don't turn an average into a promise.

Avoid giving particles wishes: "atoms want to be stable" is an analogy, so it needs the same treatment as any other analogy.

## Worked example: "What is standard deviation?"

> Two bus lines go to your office. A friend says they're the same: "Both make you wait 10 minutes on average." You ride each for four days and write down your waits. (I chose easy numbers.)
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
> Look at how far the dots sit from the arrow. Your friend is right about the average, and you still know which bus makes you late.
>
> So let's measure the scatter. Line B's days miss the average by 8, 4, 4 and 8 minutes. Square each miss: 64, 16, 16, 64. Average those: 40. Undo the squaring and you get about 6.3 minutes. Line A gives about 0.7.
>
> That number, roughly how far a typical day lands from the average, is the **standard deviation**.
>
> "Typical" is slightly loose. Line B's plain average miss is 6, not 6.3, because squaring gives the big misses extra pull.
>
> **Quick check:** if Line B had a fifth day with a wait of exactly 10 minutes, would its standard deviation go up, go down, or stay the same?
>
> Next could be writing this as a formula, or why anyone squares in the first place. Or we can play with these buses a little longer.

Why it works: the learner feels the gap in "average" before there is a name for what fills it. Picture and numbers describe the same two buses, and the formula waits for its own turn.
