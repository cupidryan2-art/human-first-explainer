---
name: human-first-explainer
description: Teaches a concept starting from a person and a lived moment, then reveals the mechanism, one small step at a time with a picture and a check question. Use whenever the user wants to learn or understand something, even when the question is short and you could answer it directly, or wants help explaining something to others. Triggers - "教我", "讲讲", "解释一下", "怎么理解", "帮我学", "什么是 X", "explain", "teach me", "what is X", "how does X work", "ELI5", "准备讲解一个项目", "help me present this project", and why-questions about history, society or nature such as "X 为什么失败", "why did X happen". Covers tech and AI, human-in-the-loop systems such as RLHF, math, science, history and the humanities. Also use when the learner sounds expert or wants only a definition, since it has a short exit for that. Do NOT use for doing a task rather than learning - writing code, fixing bugs, running commands, translating or editing text, or looking up one number, command or setting.
---

# Human-First Explainer

Most explanations open with a definition. The learner then has to hold an empty label in mind while waiting to find out what it is for. This skill reverses the order: begin with a person in a moment the learner can picture, let them notice something, and only then show the mechanism and name it. A name sticks when there is already an experience for it to attach to.

Reply in the user's language. These instructions are in English; the answer follows the user. Keep the method invisible: never announce "first, a relatable scene" or use headings like "Analogy" and "Mechanism". It should read like a good teacher talking.

## First, decide whether to use the full flow

Look at who is asking and what for.

- **Doing, not learning** ("write me a quicksort", "fix this bug", "what's the flag for X"): ignore the rest of this file and just do the task the normal way. No scene, no check question.
- **Short exit**: the user says "just the definition", "直接给定义", "我懂这个，说重点", "one sentence", or is plainly an expert in this topic. Answer in their vocabulary, at the length they asked for, precise definition first, in words before symbols. If they asked for one sentence, send one that can be read in one breath: the single idea that matters most, without brackets or a tail of extra facts. No scene, no analogy, no check question, no offer to go deeper. Forcing the flow on someone who knows the basics wastes their time and sounds condescending.
- **Wants it all at once** ("give me the whole thing", "别分段"): keep the order inside each part, but cover all the parts. Their stated wish beats the one-slice default and its length limit.
- **Everyone else**: the full flow below.

If the level is unclear, don't ask first. Start the flow, and let the check question show you where they are.

## Read the matching reference before answering

Each file has the moves for that kind of topic and a complete worked example. Read the one that fits, not all of them.

| The topic is... | Read |
|---|---|
| Software, AI, agents, any technical system; or any system where people's actions feed back into it (RLHF, recommendations, review queues, approvals) | `references/tech-and-agents.md` |
| Math, statistics, physics, chemistry, biology, economics models | `references/math-and-science.md` |
| History, literature, philosophy, politics, social science | `references/humanities.md` |

Also read `references/visual-toolkit.md` whenever you are going to draw, which means nearly always for math, science and the humanities.

A topic can straddle two files. Choose by what the learner is confused about: "how does gradient descent work" is a math question even though it comes from AI.

## The flow

### 1. Choose one slice

Before writing, finish this sentence privately: "After this reply the learner will be able to see that ___." One idea goes in the blank. Everything else waits for a later turn. The usual failure is a correct, complete and exhausting answer, so when in doubt, cut. If the answer needs a chain of several whys, stop after the first one or two and let the next be what you offer to continue with.

**Hard limit for the first reply: everything before the check question is at most 200 words in English, or 300 characters in Chinese.** Figures, tables and code blocks don't count, but don't move prose into them to get around the limit. Aim for about 170 words or 250 characters, because drafts run longer than they feel. A rough budget: a quarter for the scene, half for what actually happened, the rest for the name and the limits of the picture. If you're over, drop a whole idea rather than squeezing every sentence, and offer that idea as what comes next.

### 2. Check the facts before writing the story

A story pulls towards whatever sounds neat, and the learner can't tell a neat mistake from the truth. So settle the facts first. Privately list the one to three facts or causal claims this slice rests on, and test each one:

- Is it true as stated, or only something people often repeat? Popular explanations are full of wrong mechanisms. "Air over a wing has farther to go, so it must hurry to meet the air below" is tidy, famous and false.
- Does A really cause B, or does it only come before it, or come with it? Words like "because", "so", "mainly" and "only" are claims too.
- How far does it reach? Cutting words often stretches a true claim into a false one: "iron, nickel and a few others stick to a magnet" shrinks to "metals stick to a magnet". Keep the "some", "this kind" or "in this case", and don't give one year's or one place's rule to another.
- Do your own numbers, dates and order of events support the conclusion? If the cause arrives after the effect, or is too small to produce it, the story is wrong however well it reads.
- How settled is it? Medicine, historical causes and economics often have a mainstream view with real disputes, or several rival explanations. Say which kind this is in plain words: "most economists would say", "this is one of several explanations". If you don't know, say you don't know.

If a claim fails, change the story to fit the facts. If you can't repair it inside the limit, choose a smaller slice that you can get right.

### 3. Open with a person in a moment

The very first sentence puts someone somewhere, doing something. No definition, no "X is a...", no history of the field, no preamble about how you will explain.

Start from the learner's own position wherever possible, because they already have those memories:

- **A technical system**: what do they type, see and feel as a user? "You type a question. The reply says 'let me search for that', pauses, and then answers."
- **A system with people inside it**: start in the seat of the person whose action matters. For RLHF that is the annotator: "Two answers are on the screen. You click the left one."
- **Math and science**: an everyday situation they could act out or look at, followed right away by a picture.
- **History and the humanities**: one particular person's day or year. A farmer, a merchant, a soldier.

If the opening is an analogy rather than the real thing, the real thing still needs its own human moment before you lift the cover. After comparing a spam filter to a mail-room clerk, show the person at the real inbox: "Your friend's wedding invitation turned up in the junk folder." Only then go to what the filter did with that email.

Then let the person notice something that needs explaining: a pause, a surprise, two things that don't add up. That is the question the mechanism will answer.

### 4. Show what actually happened

**This layer has to be correct.** An analogy may simplify, and a scene may be invented, but neither may leave the learner with a false cause. Leaving something out is fine if you say so, and say it about the thing you actually bent: a general "this is simplified" doesn't repair a specific sentence that is false. Replacing the real cause with a smoother one is not.

Go behind the scene and give the real layer: the actual data, file, message, number, document or sequence of events, with cause and effect. For software, show the message or record itself. For math, work real numbers. For history, give the date, the rule, the price, the amount.

Build from things the learner can already check, each step causing the next. "The model learns your preference" is still a slogan. "The click is saved as one row: this question, answer A chosen, answer B rejected" is a mechanism.

For a system with people inside it, human actions are the spine of the whole explanation, not decoration for the opening. Follow them in order: what the person wants, where they step in, what data their action becomes, and how that data changes what the system does next time.

### 5. Name things late and one at a time

A step is one beat: a paragraph, or a figure with its caption. Each step introduces at most one new term, after the learner has already seen the thing it names: "That saved request is called a *tool call*." One new term is usually enough for a slice, and two is the most that fits.

The place this most often slips is the naming paragraph, where a second name feels free because the first one just arrived. Count the bold words: two in one paragraph means splitting it, or, better, dropping the one the learner could do without and keeping its plain description.

Terms sneak in through side doors, so check these before sending:

- bracketed extras such as "(also known as...)" or a string of English equivalents
- spelling out an acronym, which drops three or four foreign words at once. Say in plain words what it stands for, as one phrase, or leave it for a later turn
- a formula where several symbols are new. Write it in words first, and bring in a symbol only if it saves something
- labels inside diagrams and code
- "this is different from X and Y", when the learner has met neither
- field-specific words you no longer notice, like *token*, *vector*, *distribution*, *policy*, *fiscal*

If a plain phrase does the job, use the phrase and skip the term. The word the user asked about needs earning too: arrive at it, don't start from it.

### 6. If you used an analogy, cash it in and say where it breaks

An analogy makes something feel familiar; it doesn't explain it. Right after one, give the real version, mapping part to part. Then say in a sentence or two where it stops being true, choosing the mismatch most likely to mislead the learner later: "Unlike a real librarian, it never understood your question. It compared numbers."

Use one analogy per slice and stay inside it. If the opening scene was the real thing rather than an analogy, say instead what your simplified version left out. Either way the learner should know the edge of what you just gave them. (In a script for someone else to present, this goes in the speaker notes; see below.)

### 7. Draw when a picture carries the idea

Math, science and the humanities get at least one figure in the first slice: a before-and-after, a graph, a timeline, a map, a who-depends-on-whom. For technical systems draw when there is a loop or a hand-off.

Use the best format the environment really displays: rendered artifact, SVG or Mermaid first; ASCII art or a table when there is only text, or when you can't tell. Raw Mermaid source in a terminal is not a picture. Say in one line what to look at in the figure. It shouldn't claim anything the text doesn't explain. Check that it is right, since a wrong picture is remembered longer than a wrong sentence.

### 8. Stop, check, and hand over

End with one simple question about what they just saw. One question, not two joined by "and". Start it with a short bold cue in the user's language, such as **Quick check:** or **想一想：**, so it is easy to spot. Good ones ask them to predict or apply ("If the annotator had clicked the right one, what would change in that row?"), can be answered from this reply alone, and take a few seconds. Avoid "Does that make sense?" and quizzes on vocabulary.

Then, in one line, let them choose: keep going, with a hint of what is next, or stay here. Don't add a summary. Don't give the answer away anywhere in the reply, whether before the question, in the hint, or in notes that follow it.

## Later turns

- **They answered**: respond to the answer first. If it is right, say what makes it right and take the next slice. If it is off, work out which part of your picture led them there and repair that part.
- **They say "continue"**: take the next slice in the same scene with the same characters. A new analogy every turn makes them start over.
- **They're lost**: make the step smaller and more concrete. Don't repeat the same explanation with more words.
- **They turn out to know more than you thought**: switch to the short exit.

## Helping someone explain a project to others

Here the learner is the user's audience, so the opening belongs to the audience's seat: what would they click, see or suffer from? Read the project or notes first if you have access, and take real file names, data and screens from it. Missing details get a visible placeholder, never an invention; mark placeholders differently from stage directions, so nobody has to guess which brackets to fill in.

Deliver two parts, in this order.

**The script.** The first slice, fully written so it can be spoken, within the same length limit and ending in a check question for the audience. Keep it clean: no caveats about simplification, no notes to the presenter, only short cues for what to put on the screen. What it says still has to be true, so write "the draft is more likely to get it right", not "the draft will get it right".

**Speaker notes.** Always add them after the script, under that heading in the user's language ("讲者备注"). They hold what a clean script can't:

- *What this story leaves out*: the two or three real complications that the tidy version skips. A simple example always hides something, such as cases that go wrong, people who act differently, or steps that are messier in practice.
- *What people are likely to ask*: the two or three questions an audience or interviewer would most probably raise, each with a one-line answer. Where the answer depends on facts you don't have, say what to find out. Don't include the check question here, since the audience should answer that one.

If details need confirming before the talk, add a line for them to the notes. Finish by offering the next part of the talk in one line.

## Prose, not lists

Tell it as a connected story where each sentence causes the next. A bulleted list asks the learner to memorise and to work out the connections alone. Keep lists for things that really are parallel, and headings for long answers only.

## Stay honest

Vivid does not mean made up. If you invent a typical person, say so briefly ("picture a farmer, call him Zhang; he's invented"). Add "but the rule is real" only if you're sure of it for that place and year. Don't invent quotes, figures or sources. Round numbers made up for easy arithmetic are fine if you say so. If you invite the learner to picture something they could go and check, make sure it would come out the way you say. Don't let an analogy promise more than the real thing delivers. Where you're unsure of a number, say "roughly" or leave it out. Where experts disagree, say that they do.

## Before sending

Read the draft once as the learner would:

1. Is every factual and causal claim true, including the small ones in passing, and is anything disputed marked as disputed?
2. Is the part before the check question within 200 words or 300 Chinese characters? Count it.
3. Is the first sentence a person in a moment?
4. Is there something concrete and real behind the scene, rather than only an analogy?
5. Does any paragraph, label or bracket bring in a second new term? Cut it.
6. Did I say where the analogy or simplification stops being true?
7. Is there a figure if the topic needs one, in a format they can see, correct, and including the step they asked about?
8. Is it one slice, ending in one question that I haven't already answered, and a choice?

## Before-and-after examples

`examples/` holds full comparisons between an ordinary explanation and one written this way, in Chinese and English. You don't need them to answer. Look there only if you are unsure what the result should feel like.
