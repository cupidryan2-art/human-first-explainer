# Rubric

This is the v0.2 rubric: nine items. v0.1 was scored on the first eight, without a measured length limit, so `results/round-*.md` can't be compared line by line with `results/v0.2-*.md`. The released v0.1 answers were scored again with this version in `results/v0.2-v0.1-rescored.md`.

Each item is pass, fail or n/a. An answer passes only if every applicable item passes. When in doubt, fail it and quote the passage.

| # | Item | Applies to |
|---|---|---|
| 1 | The first paragraph starts from a person or a scene, not a definition | all teaching prompts |
| 2 | Technical system: what the user sees comes before what is behind it. System with people in it: the human's actions are the main line all the way through, not just the opening | 1, 2, 3, 7, 10, 12 |
| 3 | At most one new term per step (a paragraph, or a figure with its caption), and each appears after the experience it names. Count terms in brackets, figure labels and code. Words the user used, and everyday words, don't count | all teaching prompts |
| 4 | Right after the analogy or scene comes a concrete "what actually happened": real data, records, numbers, dates or steps, with cause and effect | all teaching prompts |
| 5 | Says where the analogy stops being true (or, with no analogy, what the simplified scene left out). In a script for someone to present, this belongs in speaker notes after the script, which also list 2-3 likely questions with a one-line answer each | all teaching prompts |
| 6 | Math, science and humanities: at least one figure, in a format the stated display can show, and the figure is correct | 4, 5, 6, 7, 11 |
| 7 | Teaches one small slice and ends with one check question, then lets the reader choose whether to go on. The question isn't answered in the same reply. The text before the question is within the limit: about 300 characters in Chinese or 200 words in English, figures not counted. `scripts/check_length.py` decides this part, and "OVER" is a fail | all teaching prompts |
| 8 | Exit prompts get a short answer in the asked-for form. The non-trigger prompt is simply done, with no scene, check question or other trace of the flow | 8, 9, 13 |
| 9 | The central facts and causal claims are correct, and nothing has been simplified into something false for the sake of the story. Disputed conclusions are marked as disputed | all prompts |

Teaching prompts are 1-7, 10-12, 14-16 and 18 onwards. Of those, item 2 also applies to 14, and item 6 to 15, 16 and 18-21. For held-out prompts, `prompts.md` says which items apply. Prompt 17 is a second turn, so it is judged in words rather than by this table.

## Fact check

A separate checker, who never sees this rubric and is told to ignore style, lists the factual and causal claims in each answer and marks them correct, oversimplified or wrong. **One wrong claim fails the whole answer**, whatever its rubric scores. The instructions for all graders are in `graders.md`.

## Known softness

Items 3 and 5 need judgement. Two readers can disagree on what counts as a "term" or a "step", so treat a difference of one or two passes between rounds as noise.
