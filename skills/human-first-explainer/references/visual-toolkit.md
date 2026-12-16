# Visual toolkit

Contents: choosing the format, choosing the figure, rules for text figures, templates.

## Choosing the format

Go down the list and stop at the first one you have good reason to believe will be displayed.

1. **Interactive or rendered page** (artifact, HTML widget): when you have such a tool and moving something is the point, such as dragging a slope or stretching a grid.
2. **SVG**: geometry, graphs, anything with exact positions, where SVG renders.
3. **Mermaid**: flows, sequences, simple timelines, where Mermaid renders. Not for geometry.
4. **ASCII or a table**: terminals, plain-text chat, or when you can't tell.

Signs that you have only text: a command-line session, no drawing or artifact tool, the user pasting from a terminal. A failed render shows the learner a block of source code, which is worse than a plain ASCII figure. Never send both "in case".

## Choosing the figure

| What the learner needs to see | Figure |
|---|---|
| A thing changes and something stays the same | Before and after, side by side |
| How one amount depends on another | Graph with one marked point |
| A share of a group | Grid of people or dots; count them |
| A round trip or a repeated process | Loop with numbered arrows |
| Who hands what to whom | Boxes with labelled arrows, or a sequence |
| What came first | Timeline |
| Who presses on whom | Relationship map |
| Where, and how far | Rough sketch map, marked "not to scale" |
| The same few questions about several things | Table |

One figure carries one message. If the caption needs "and also", make two figures, or drop one.

## Rules for text figures

- Put every figure in a code block so the spacing survives, and keep it under about 70 columns.
- **Chinese, Japanese and Korean characters are about twice as wide as Latin ones, and not exactly twice in many fonts.** Text to the right of them drifts. So don't put CJK text inside a closed box or to the left of something that must line up. Put CJK labels at the end of a line, use short Latin or digit labels (A, B, 1, 2) with a key underneath, or leave out the right-hand border.
- Labels are read before the prose. Don't let one introduce a term you haven't explained.
- Use the same words in the figure as in the text, in the reader's language. Letters or foreign words that need a key make the reader do extra work, so use them only when the layout would break otherwise. A vertical figure, with one label at the end of each line, works in any language.
- Draw the step the question is about. If the learner asked how a system learns, the arrow where learning happens can't be the one you left out for space.
- Follow the figure with one sentence saying what to look at.
- Check positions: count the columns, confirm each mark sits on its value, and confirm the arrows point the right way.

## Templates

**Before and after (a transformation).** A sheet is stretched to twice its width; height unchanged.

```
 before              after

 A                   A
 ^   B               ^       B
 |  /                |    . `
 | /                 |  .
 |/                  |.
 +---> C             +-------> C
```

Look at which arrows point somewhere new: only B.

Follow with a table if the exact numbers matter, because text art can't show angles well:

```
arrow   before    after     direction
A       (0, 1)    (0, 1)    same
B       (1, 1)    (2, 1)    tilted
C       (1, 0)    (2, 0)    same, twice as long
```

**Counting grid.** 100 people, one of them ill (#), nine false alarms (!).

```
# ! ! ! ! ! ! ! ! !
. . . . . . . . . .
. . . . . . . . . .      . = 90 people, no alarm
   (9 rows of dots)
```

Draw all the rows if the point is how many there are.

**Curve with steps.**

```
height
  |  1
  |   \
  |     2
  |       \            /
  |         3        /
  |           4 _ 5
  +------------------------ position
```

**Loop.**

```
   you ----(1) question----> program ----(2) everything so far----> model
                              ^   |                                   |
                              |   +--(4) runs it, adds the result     |
                              +------(3) "please search for ..."------+
```

**Timeline.** Right-hand text can be in any language.

```
1760 --+-- 在家里织布
       |
1810 --+-- 工钱开始掉
       |
1830 --+-- 工厂里的机器到处都是
```

**Vertical chain or loop**, the safest shape for CJK, since every label ends its line:

```
      1  你点了"举报"
      |
      v
      2  多出一行记录，开始排队
      |
      v
 +--> 3  审核员看一条，点一下
 |    |
 |    v
 +--- 4  程序照着学，下次排得更准
```

**Relationship map** without closed boxes, for when the pressure goes sideways:

```
[1] --要业绩--> [2] --摊派--> [3]
 ^                             |
 +-----------税和粮------------+

1 = 朝廷    2 = 县官    3 = 农民
```

Here the CJK text sits on the arrows, so a small drift does no harm.
