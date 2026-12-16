# human-first-explainer

A skill for Claude that starts an explanation with a person in a moment, and only then gets to the concept.

[中文说明](README.zh-CN.md)

Ask an AI to teach you something and it usually opens with a definition. You then carry an empty label through four headings and a bullet list, waiting to find out what it is for. This skill turns the order around. You begin with something you can picture yourself doing, you notice something odd, and then you see what was really going on. The name comes last, when there is something for it to stick to.

## Before and after

The prompt was `explain gradient descent`. Both openings come from the same model and are shortened here; the [full comparison](skills/human-first-explainer/examples/gradient-descent.en.md) is unedited.

**Without the skill**

> Gradient descent is a method for finding the input that makes a function as small as possible. It's how most machine learning models are trained: the function measures how wrong the model is, and gradient descent adjusts the model's parameters to make it less wrong. [...]
>
> - **θ**: the parameters you're adjusting
> - **L**: the loss, or how wrong you are
> - **∇L**: the gradient, which points in the direction of steepest *increase*, so you subtract it to go down
> - **η**: the learning rate, which controls step size

**With the skill**

> You're on a hillside in thick fog and want to reach the valley floor. You can't see it, but you can feel which way the ground tilts. So you step downhill, feel again, and step again.
>
> Now the real version. You run a delivery app that predicts arrival times, and it needs one number: minutes per kilometre. A 1 km trip took 3 minutes, but the app's starting guess is 7. (I picked easy numbers.) [...]
>
> Repeating "find the slope, step downhill" is called **gradient descent**.

There are two more full comparisons, in Chinese: [RLHF](skills/human-first-explainer/examples/rlhf.zh-CN.md) and [eigenvectors](skills/human-first-explainer/examples/eigenvectors.zh-CN.md).

## What it does

- **Technical systems** start from what you type and see on the screen, then show the message or record behind it.
- **Systems with people inside them**, such as RLHF, recommendations or review queues, follow the human action: what the person wants, where they step in, what data their click becomes, and what that changes.
- **Math and science** start with an everyday situation and a picture, then real numbers, then the formula.
- **History and the humanities** start with one person's year, plus a timeline, map or diagram of who pressed on whom.

The first reply covers one small piece: at most about 200 words in English or 300 characters in Chinese, plus a figure. It says where its analogy or simplification stops being true and ends with one check question. Then you decide whether to go on.

Before writing, Claude is told to check the few facts and causes the story rests on, and to say so when an explanation is disputed.

If you ask for help presenting something, you get a clean script followed by speaker notes: what the simple story leaves out, and the questions you are likely to be asked, with a one-line answer to each.

If you already know the field or only want a definition, say so ("just the definition", "I'm an ML engineer, one sentence") and you get a short, direct answer. Requests to write code, fix bugs or look something up aren't meant to trigger the skill at all.

It answers in whatever language you write in.

## Install

**Claude Code, as a plugin**

```
/plugin marketplace add cupidryan2-art/human-first-explainer
/plugin install human-first-explainer@human-first-explainer
```

**Claude Code, by hand**

```bash
git clone https://github.com/cupidryan2-art/human-first-explainer.git
mkdir -p ~/.claude/skills
cp -r human-first-explainer/skills/human-first-explainer ~/.claude/skills/
```

**Claude on the web or desktop**

Download `human-first-explainer.zip` from the [latest release](https://github.com/cupidryan2-art/human-first-explainer/releases/latest) and upload it in the Skills section of your settings.

Then ask something like "teach me how RLHF works". You can also call it by name: `/human-first-explainer`, or `/human-first-explainer:human-first-explainer` if you installed the plugin.

## How it was tested

Version 0.2 was tested on 17 prompts: the 13 from v0.1 and four "fact traps", questions with a popular explanation that sounds good and is wrong, or that presents a disputed answer as settled. Each was answered in a fresh session that saw only the skill. Two graders scored the [nine-item rubric](evals/rubric.md), and a separate [fact checker](evals/graders.md), who ignores style, marked every claim. The released v0.1 was scored again in the same way.

| 17 prompts | v0.1 | v0.2, released |
|---|---|---|
| Rubric items passed, by each grader | 88 and 87 of 105 | 101 of 105 and 104 of 106 |
| Answers with no failed item and no wrong claim | 3 and 3 of 17 | 13 and 15 of 17 |
| Claims marked wrong | 2, both in one answer | 0 |
| Within the length limit | 0 of 14 | 14 of 14 |

Most of that gap is the length limit, which v0.1 was never given. Leave it out and the two versions are about level: 14 and 13 answers with no failed item for v0.1, 13 and 15 for v0.2.

**Blind comparison.** The judges saw two unlabelled answers and were asked which one would make a complete beginner really understand without saying anything wrong. There were two judges per pair.

| Win / tie / loss | Judge 1 | Judge 2 |
|---|---|---|
| v0.2 against no skill, 13 main prompts | 11 / 0 / 2 | 11 / 0 / 2 |
| v0.1 against no skill, 13 main prompts | 11 / 0 / 2 | 11 / 1 / 1 |
| **v0.2 against v0.1, 17 prompts** | **2 / 0 / 15** | **3 / 0 / 14** |

So the skill beats ordinary answers, and **v0.2 loses to v0.1**. The reasons repeat: v0.1 carries one example all the way through, while the shorter v0.2 often states the step that v0.1 shows. The two losses against no skill are the prompts where the skill holds back on purpose, a request for code and a request for just the definition.

**Held-out.** Three new prompts, written after the last edit and run once: no claim marked wrong, 16 and 17 of 18 rubric items, and 1 and 2 of 3 answers with no failed item.

Whether Claude picks the skill by itself was last tested in v0.1 (22 of 22 queries went the right way). The description it decides by hasn't changed.

## Limitations

- **Short replies cost depth.** See the blind comparison above. v0.2 is built for a conversation where you say "continue", and only single replies were compared. If you want the whole thing, ask for it ("give me the whole thing") and the limit is dropped.
- **Better facts, on thin evidence.** Only one of v0.1's 17 answers contained wrong claims, so the drop from 2 to 0 rests on a single question. The fact checker is also a Claude model, with web search. Check anything that matters.
- **Stories can still be too tidy.** In the held-out test, an answer on the First World War described "a month of quiet" before the fighting and skipped the ultimatum to Serbia. The fact checker called it oversimplified; one grader failed it.
- **Caveats bring in new names.** The sentence that says what was left out often mentions people or terms the reader hasn't met. This was the most common failure in the final round and the held-out test.
- **Text figures can be wrong in small ways.** One hill was drawn with a constant slope next to a text about it flattening.
- The rubric describes this skill's style, so ordinary answers fail it by design. That is why v0.2 compares against them with blind judging instead.
- Claude wrote the skill, the answers, the grades and the verdicts. No human learners were tested.

Every answer, score and verdict is in [evals/results](evals/results). Files starting with `v0.2-` and [blind-pairwise.md](evals/results/blind-pairwise.md) belong to this version; the others are from v0.1.

## What's in the repository

```
skills/human-first-explainer/
  SKILL.md           the core flow
  references/        one file per kind of topic, plus a guide to figures, read only when needed
  examples/          full before-and-after comparisons
evals/               prompts, rubric, grader instructions, trigger queries, all results
scripts/
  validate.py        structure checks, also run on every push
  check_length.py    counts the text before the check question in each answer
.claude-plugin/      makes the repository installable as a plugin
```

If you change the skill, run `python3 scripts/validate.py`. To measure answers, run `python3 scripts/check_length.py` on a results file, one answer, or a folder of them. Both need Python 3 and nothing else.

## License

[MIT](LICENSE)
