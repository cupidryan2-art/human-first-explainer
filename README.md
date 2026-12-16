# human-first-explainer

A skill for Claude that starts an explanation with a person in a moment, and only then gets to the concept.

[中文说明](README.zh-CN.md)

Ask an AI to teach you something and it usually opens with a definition. You then carry an empty label through four headings and a bullet list, waiting to find out what it is for. This skill turns the order around. You begin with something you can picture yourself doing, you notice something odd, and then you see what was really going on. The name comes last, when there is something for it to stick to.

## Before and after

The prompt was `explain gradient descent`. Both openings come from the same model and are shortened here; the [full comparison](skills/human-first-explainer/examples/gradient-descent.en.md) is unedited.

**Without the skill**

> **Gradient descent** is an algorithm for finding the minimum of a function by repeatedly taking small steps in the direction that decreases it fastest. It's how most machine learning models, including neural networks, are trained. [...]
>
> - **Your position** = the model's parameters
> - **Your altitude** = the loss (how wrong the model is)
> - **The slope** = the gradient
> - **Your step size** = the learning rate

**With the skill**

> You're on a hillside in fog so thick that you can see only your own boots. You want to reach the bottom of the valley. So you feel which way the ground tilts, take a step that way, and feel again. [...]
>
> Now swap the hill for a guess. You open a very simple map app (I made it up, with easy numbers), and it says the café is 2 minutes away. The walk takes you 10. The app was off by 8, and it should do better next time. [...]
>
> That steepness, together with which way is uphill, is called the **gradient**.

There are two more full comparisons, in Chinese: [RLHF](skills/human-first-explainer/examples/rlhf.zh-CN.md) and [eigenvectors](skills/human-first-explainer/examples/eigenvectors.zh-CN.md).

## What it does

- **Technical systems** start from what you type and see on the screen, then show the message or record behind it.
- **Systems with people inside them**, such as RLHF, recommendations or review queues, follow the human action: what the person wants, where they step in, what data their click becomes, and what that changes.
- **Math and science** start with an everyday situation and a picture, then real numbers, then the formula.
- **History and the humanities** start with one person's year, plus a timeline, map or diagram of who pressed on whom.

Every reply covers one small piece, says where its analogy or simplification stops being true, and ends with one check question. Then you decide whether to go on.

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

Thirteen prompts, each answered by a fresh sub-agent that saw only the skill. Two more sub-agents scored every answer against an [eight-item rubric](evals/rubric.md).

| | Items passed | Answers with no fail |
|---|---|---|
| Same model without the skill (5 prompts, one grader) | 4 of 31 | 0 of 5 |
| Round 1 | 61 of 64 | 10 of 13 |
| Round 2 | 63 of 64 | 12 of 13 |
| Round 3, released version | 63 of 64 | 12 of 13 |
| Three new prompts, written after the last edit | 18 of 18 | 3 of 3 |

Both graders gave the same totals in every round. In a separate test of whether Claude picks the skill by itself, 22 of 22 queries went the right way.

What these numbers don't show:

- The rubric describes this skill's style, so ordinary answers fail it by design. They can still be accurate and useful.
- Claude wrote the skill, the answers and the grades. No human learners were tested.
- The last failing item: when the skill writes a script for you to present, it tends not to say what its tidy story leaves out.
- A smooth story can outrun its facts. In round 3 a vaccine explanation passed every item, and both graders still flagged its main causal claim. Check anything that matters.

Every answer, score and grader comment is in [evals/results](evals/results).

## What's in the repository

```
skills/human-first-explainer/
  SKILL.md           the core flow
  references/        one file per kind of topic, plus a guide to figures, read only when needed
  examples/          full before-and-after comparisons
evals/               prompts, rubric, trigger queries, results of every round
scripts/validate.py  structure checks, also run on every push
.claude-plugin/      makes the repository installable as a plugin
```

If you change the skill, run `python3 scripts/validate.py`. It needs Python 3 and nothing else.

## License

[MIT](LICENSE)
