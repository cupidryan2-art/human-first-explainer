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

One slice usually covers beats one to three. The fourth beat can be a single sentence, with the details left for the next turn.

## Worked example A: "Why does a chatbot forget what I said earlier?"

> You're an hour into planning a trip with a chatbot. At the start you told it you're allergic to shellfish. Now it recommends a lobster place. Scroll up and your message is still there on the screen. So why did it act as if it had never read it?
>
> Here is what happens each time you press Enter. The model keeps nothing between messages. Your app gathers the conversation so far, adds your new line, and sends the whole bundle again, as if for the first time:
>
> ```json
> [
>   {"from": "you", "text": "I'm allergic to shellfish"},
>   {"from": "bot", "text": "Noted!"},
>   ...
>   {"from": "you", "text": "Where should we eat tonight?"}
> ]
> ```
>
> Every reply is written by something that has just read this bundle from the top and knows nothing else about you. It seems to remember because the app keeps handing it the transcript.
>
> The bundle has a size limit. When an hour of chat goes past it, something has to go, and many apps drop the oldest lines first. Your allergy was in the first line. It's still on your screen, but it's no longer in what gets sent. That limit on how much can be sent at once is called the **context window**.
>
> You could picture a helper who reads your file before each meeting, where the file only holds so many pages. The picture fails in one place: a human helper would still half-remember you from last time. Here there is no half. If the line isn't in the bundle, it doesn't exist. (Some apps summarise old messages instead of dropping them, or save notes separately. I've left that out.)
>
> Quick check: you notice it has forgotten the allergy. What is the simplest thing you could type to fix it, and why would that work?
>
> If you like, next we can look at how apps that "remember you" for months do it. Or we can stay here.

Why it works: the scene is an irritation the learner has had. The oddity (it's on my screen!) is exactly what the mechanism resolves. One term, named after the thing it names.

## Worked example B: "举报按钮按下去之后发生了什么？" (a human review system)

> 你刷到一条卖假药的视频，很生气，点了"举报"，选了"虚假信息"。屏幕上说"感谢反馈"，然后视频还在那儿。你会想：这按钮是不是摆设？
>
> 其实你那一下留下了一行记录，大概长这样：
>
> ```
> 视频 8841 | 举报理由：虚假信息 | 时间 21:04 | 状态：等人看
> ```
>
> 这时候什么都还没被删，因为你的点击只表达了"有人觉得不对"。同一分钟里，也有人举报只是因为不喜欢那个博主。所以这一行先去排队，举报的人越多、内容越危险，排得越靠前。
>
> 队伍另一头坐着一个人，我们叫她小林（人是虚构的，流程是常见的做法）。她的屏幕上是这条视频、你选的理由，还有两个按钮：保留，下架。她看了二十秒，点了"下架"。视频现在才消失。这种机器先排队、由人来拍板的安排，就叫**人工审核**。
>
> 她那一下也变成了数据：这条视频，加上一个答案"违规"。攒够几万条这样的答案，平台就能让程序学着认类似的视频，下次可能没等你举报，它就已经排到小林面前了。
>
> 可以把你想成按门铃的人，小林是来开门的人。不过这个比方有个地方不对：门铃谁按都一样响，而有的平台会看你以前举报得准不准，给你的举报不同的分量。
>
> 想一想：如果小林那天很累，把一条正常的视频误点成了"下架"，除了这条视频消失，后面还会有什么受影响？
>
> 想接着看程序怎么从小林的点击里学，还是先聊聊这一步？

Why it works: two human clicks carry the story. Each becomes a visible record, and the check question makes the learner trace a human act through to the system.
