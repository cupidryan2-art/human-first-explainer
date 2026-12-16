# Technical systems and systems with people inside

Read this for software, AI, agents, infrastructure, and for anything that learns from or waits for a human.

## First, which kind is it?

Ask: **if every human vanished from the running system, would it still do its job?**

- Yes, people only use it (a search engine index, a cache, a file format): use **screen first, then behind the screen**.
- No, a person's choice is an ingredient (RLHF, recommendations, moderation, approval gates, labelled data): use **follow the human action**.

## Pattern A: screen first, then behind the screen

1. **What you do and see.** Use the product from the learner's side. Quote what appears on the screen.
2. **The odd thing.** Point to one detail on that screen that needs explaining.
3. **Lift the cover.** Show what is really passed around at that moment: the message, the JSON, the file, the row.
4. **What the program does with it**, as cause and effect, and how that produces exactly what the learner saw in step 1.
5. **Name it**, then the edge of the picture.

Short version for "what is an agent": you type a sentence, and the assistant says "let me search for that". Behind it, the model wrote a small piece of JSON asking for a search; an ordinary program read the JSON, ran the search, and pasted the result back into the conversation; the model was then run again with that longer conversation and carried on writing. The model never touched the internet. It asked.

### Finding the scene when the topic is invisible

Infrastructure has no screen of its own, so find the nearest place where a person feels it:

| Topic | Where a person feels it |
|---|---|
| Cache | The page is slow the first time and instant the second |
| Load balancer | Sale night, everyone presses "buy", the site stays up |
| Database transaction | The transfer failed halfway. Where is the money? |
| Version control | `report_final_v3_REAL.docx` |
| Embeddings | You search "how to fix a leaky tap" and get a page titled "dripping faucet repair" |

### When the topic is a method, not a product

Training methods, algorithms and protocols have no screen either. An analogy helps the learner feel the idea, but they also need to meet the system it runs in. Put a person in front of a product that uses the method and let something go slightly wrong for them: a spam message that got through, a photo filed under the wrong name. That miss is what the method works on, so it leads straight into the mechanism.

### Showing the real thing

- Cut data down to the two or three fields that matter, and mark the rest with `...`.
- Use believable values, not `foo` and `bar`.
- Explain the sample in plain words just before or after it. A field name is a term too, so don't let five arrive together.
- If you simplified a format, say so ("real systems have more fields").
- Keep who-does-what straight. "The model searched the web" hides the thing being taught. "The model wrote a request; the program searched" shows it.

## Pattern B: follow the human action

The spine is four beats, always in this order:

| Beat | Question to answer | RLHF as an example |
|---|---|---|
| Want | What is this person trying to get or do? | The annotator wants the answer they would rather receive |
| Step in | At which exact moment do they act, and what does the act look like? | Two answers on the screen; they click the left one |
| Becomes data | What gets stored because of that act? | One row: question, chosen answer, rejected answer |
| Changes the system | What does the system do differently next time, and by what route? | Many rows train a scorer; the scorer's marks push the model toward answers people pick |

Use the table to plan. Write the answer as a story, and name each machine part only after its beat.

Things worth saying in this pattern, because they follow from the human being the source:

- The system learns **what the person did**, not what they meant. A tired click counts the same as a careful one.
- Someone decided who sits in that seat and what the instructions say. That shapes the result.
- It matters whether the person acts **before** something happens (approval), **after** (a report, a correction), or **without knowing it** (watch time).

Keep the person in view once the machinery starts. After each machine step, tie it back to the act that fed it ("the score goes up because people like you clicked answers like this one"), or the human becomes an opening anecdote.

Within the length limit, one slice can show beats one to three and touch the fourth in a sentence. Its details are the natural next turn.

## Worked example A: "Why does a chatbot forget what I said earlier?"

> You're an hour into planning a trip with a chatbot. Early on, you told it you're allergic to shellfish. Now it suggests a lobster place. Scroll up and your message is still there. So why did it act as if it had never read it?
>
> The model itself keeps nothing between messages. Each time you press Enter, it is given the conversation again, with your new line at the end:
>
> ```
> you: I'm allergic to shellfish
> bot: Noted!
> ...
> you: Where should we eat tonight?
> ```
>
> It seems to remember because it has just reread the transcript. But there is a limit to how much it can be given at once. After a very long chat something has to go, and some apps drop the oldest lines first. Yours was one of them. That limit is called the **context window**.
>
> A human helper would still half-remember you. Here, a line that isn't handed over doesn't exist. (Other apps summarise old messages or keep separate notes. And a model can also overlook a line it was given.)
>
> **Quick check:** what could you type now so that it takes your allergy into account again?
>
> Next could be how apps that "remember you" for months do it. Or we can stay here.

Why it works: the scene is an irritation the learner has had, and the oddity (it's on my screen!) is what the mechanism resolves. One term, named after the thing it names. The last bracket matters: the same symptom can have another cause, and the learner should know that.

## Worked example B: "举报按钮按下去之后发生了什么？" (a human review system)

> 你刷到一条卖假药的视频，点了"举报"。屏幕上说"感谢反馈"，视频却还在。这按钮是不是摆设？
>
> 你那一下留下了一行记录：
>
> ```
> 视频 8841 | 理由：虚假信息 | 21:04 | 状态：等人看
> ```
>
> 视频还在，是因为举报只说明"有人觉得不对"，也有人举报只是看博主不顺眼。所以这一行先去排队。
>
> 队伍另一头坐着小林（人是虚构的，流程很常见）。她看了二十秒，点了"下架"，视频这才消失。这种由人来拍板的安排，叫**人工审核**。
>
> 她那一下也成了数据：这条视频，答案是"违规"。攒够很多条，就可以拿去训练程序，让它更早认出类似的视频。
>
> 我讲简单了：很多平台会先让程序筛一遍，有些视频不经过人就下架了。
>
> **想一想：**如果小林太累，把一条正常的视频误点成"下架"，除了这条视频，后面还会影响什么？
>
> 想接着看程序怎么从她的点击里学，还是先聊聊这一步？

Why it works: two human clicks carry the story. Each becomes a visible record, and the check question makes the learner trace a human act through to the system.
