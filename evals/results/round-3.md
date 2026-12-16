# Round 3 (final)

Each answer was written by a fresh sub-agent (Claude Opus 5.5) that saw only `SKILL.md`, `references/` and the prompt. Two more sub-agents graded every answer on their own, without seeing the skill, each other's scores or earlier rounds.

This is the version that was released. Prompts 14-17 are new here: they were written after the last edit, so the skill had never been adjusted to them.

**What is still weak.** The round limit was three, so these are recorded rather than fixed:

- Prompt 12, item 5, failed by both graders. When the skill writes a script for someone else to present, the script corrects a misconception but never says what its tidy story leaves out.
- Prompt 16 passed every item, yet both graders found the same flaw in the science: it says vaccines protect mainly through a faster second response, while its own numbers (fever after one or two days, enough antibody around day four) don't support that. A smooth causal story can outrun its facts, and the rubric has no item that catches this.
- The graders call prompts 4 and 11 dense for a single turn. Both passed item 7, but the slices are still on the large side.

**Prompt 17 (second turn), judged by reading.** The user gave a wrong answer. The reply said so at once and gave the right value, guessed where the mistake came from and said it was a guess, took the blame for a confusing question, repaired the same picture instead of starting a new one, and set a similar question. That is what "Later turns" in `SKILL.md` asks for. One run of one case is thin evidence.

## Scores

- Grader A: 63/64 items (98.4%), 12/13 answers with no fail
  - held-out prompts 14-16, scored separately: 18/18 items (100.0%), 3/3 answers with no fail
- Grader B: 63/64 items (98.4%), 12/13 answers with no fail
  - held-out prompts 14-16, scored separately: 18/18 items (100.0%), 3/3 answers with no fail

✓ pass, ✗ fail, – not applicable. Columns are the items in `../rubric.md`.

### Grader A

| Prompt | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| 1. 什么是 AI agent？ | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 2. RLHF 是怎么从人的偏好里学习的？ | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 3. 讲讲 RAG | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 4. 帮我理解一下特征值和特征向量 | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 5. 贝叶斯定理怎么理解？ | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 6. 王安石变法为什么失败？ | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 7. explain gradient descent | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 8. 我是 ML 工程师，一句话说清 KV cache | – | – | – | – | – | – | – | ✓ |
| 9. 帮我写个快排 | – | – | – | – | – | – | – | ✓ |
| 10. How does YouTube figure out what I want  | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 11. Why do we have seasons? | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 12. 我下周要给产品和运营同事讲我们的"AI 自动回复客服工单"项目：AI 先写草稿， | ✓ | ✓ | ✓ | ✓ | ✗ | – | ✓ | – |
| 13. 直接给定义就行：什么是 p 值 | – | – | – | – | – | – | – | ✓ |
| 14. How does end-to-end encryption work? | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 15. 康德的绝对命令到底是什么意思？ | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 16. 疫苗为什么能防病？ | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |

### Grader B

| Prompt | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| 1. 什么是 AI agent？ | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 2. RLHF 是怎么从人的偏好里学习的？ | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 3. 讲讲 RAG | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 4. 帮我理解一下特征值和特征向量 | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 5. 贝叶斯定理怎么理解？ | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 6. 王安石变法为什么失败？ | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 7. explain gradient descent | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 8. 我是 ML 工程师，一句话说清 KV cache | – | – | – | – | – | – | – | ✓ |
| 9. 帮我写个快排 | – | – | – | – | – | – | – | ✓ |
| 10. How does YouTube figure out what I want  | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 11. Why do we have seasons? | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 12. 我下周要给产品和运营同事讲我们的"AI 自动回复客服工单"项目：AI 先写草稿， | ✓ | ✓ | ✓ | ✓ | ✗ | – | ✓ | – |
| 13. 直接给定义就行：什么是 p 值 | – | – | – | – | – | – | – | ✓ |
| 14. How does end-to-end encryption work? | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 15. 康德的绝对命令到底是什么意思？ | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 16. 疫苗为什么能防病？ | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |

## Fails and errors, as the graders wrote them

- **Grader A, prompt 6, possible error**: Not wrong but unexplained: it says the interest was '半年两成左右' and later reports Han Qi's '借 1000 文要还 1300 文' (30%) without remarking on the gap. Both figures match the sources, but a reader will see a contradiction.
- **Grader A, prompt 11, possible error**: Minor: the December beam is given as 'about 2.2 metres'. That is right for latitude 40, but for New York or Madrid, the places named, it is about 2.3 (1/sin 26 degrees). The SVG geometry (tilt, night side, strip positions, beam widths) checks out.
- **Grader A, prompt 12, item 5**: The closest passages are '不过有一点别误会，AI 并没有自己在旁边偷偷学' (corrects a misconception) and '上台前请核实两件事，因为讲稿是按我的推测写的' (asks the presenter to check facts). Neither says what the simplified scene left out. Borderline, failed under the when-in-doubt rule.
- **Grader A, prompt 12, possible error**: Figure and script disagree: the script says of the left-hand return line '它是从客服的修改开始的', but in the figure that line starts at step 5 (有人据此改提示词); the agent's edit is step 3.
- **Grader A, prompt 16, possible error**: Internal inconsistency and doubtful science: it says flu can cause fever '一两天' after entry, while the figure's second row has enough antibody only from day 4, yet it concludes '疫苗防病，主要就靠这个时间差'. For a short-incubation illness like flu, protection from infection relies largely on antibodies already present; the answer mentions those only as a stopgap ('可以先顶上').
- **Grader A, prompt 16, possible error**: Doubtful: next-day arm soreness is explained as the body '在对付那些碎片' and leads straight into rare matching cells dividing. Soreness on day 1-2 is mainly local, non-specific inflammation, before that cell expansion has got going.
- **Grader B, prompt 1, possible error**: Minor gap in the scene: the agent moves the hike to '周日上午九点' without checking Sunday's weather, and nothing says where nine o'clock came from.
- **Grader B, prompt 6, possible error**: Unexplained mismatch: the text gives interest as '半年两成左右', then quotes Han Qi's '借 1000 文要还 1300 文' (30%) without saying why they differ.
- **Grader B, prompt 6, possible error**: Oversimplified: '这类批评很容易被当成故意阻挠' leaves out that Han Qi's memorial seriously shook Emperor Shenzong, who nearly dropped the policy.
- **Grader B, prompt 10, possible error**: Overstated and slightly self-contradictory: 'it's predicting what you'll *do*' comes right after it says surveys ask whether a video was worth watching; YouTube also models predicted satisfaction, not just behaviour.
- **Grader B, prompt 12, item 5**: The only caveats are '不过有一点别误会，AI 并没有自己在旁边偷偷学', which corrects a misconception, and the note to the presenter '讲稿是按我的推测写的', which is about unverified facts. Nothing says what the simplified scene leaves out, e.g. that real edits are mixed (tone, one-off cases) or that a new prompt line can fail or break other replies. Borderline, failed under the 'when in doubt' rule.
- **Grader B, prompt 12, possible error**: Figure and text disagree: '请看左边那条往回走的线：它是从客服的修改开始的', but the drawn return line starts at step 5 (someone edits the prompt); the agent's edit is step 3.
- **Grader B, prompt 12, possible error**: Overclaim: '下次再有人来问，草稿一开始就会照这句写' states as certain that the model follows a new prompt line; it is only more likely to.
- **Grader B, prompt 16, possible error**: Doubtful: '疫苗防病，主要就靠这个时间差'. With fever possible in one to two days and the recall row reaching 'enough' only around day 4, the faster response cannot by itself prevent illness; for flu, antibodies already circulating do much of the preventing, which the answer mentions only as an extra.
- **Grader B, prompt 16, possible error**: Misleading: the sore arm on day two is presented as the body dealing with fragments through matching cells and their doubling ('身体在忙什么？它在对付那些碎片'). Next-day soreness is mainly early, non-specific local inflammation, before that expansion.

## Weakest point of each answer

- 1 (A): The limits paragraph says only '真实的纸条格式更复杂' and leaves the paper-slip image standing, without saying that a slip is just generated text the program parses.
- 1 (B): The second trip round the loop (rewriting the calendar) is only narrated in one sentence, with no slip shown, so the reader sees real data for one step only.
- 2 (A): The stretch where the chat model gets adjusted has no person in it ('人只出现在第 1 步'), so the human thread is thinnest there and is only picked up again in the closing paragraphs (borderline pass on item 2).
- 2 (B): The paragraph on updating the chat model is thin ('被调整一点点') and gives no concrete example, unlike the scoring paragraph before it.
- 3 (A): RAG is named but never expanded or translated, and '模型' is used from the second paragraph without saying what it is.
- 3 (B): '模型' carries the argument ('用的完全可能是同一个模型') but is never explained; passed on item 3 because it is near-everyday for someone asking about RAG, but this is the closest call in the answer.
- 4 (A): It names two ideas (特征向量 and 特征值), adds a formula, and covers the rotation exception in one reply, so it is dense for a first slice.
- 4 (B): The definition covers only a horizontal stretch, so a reader may expect eigenvectors to be perpendicular or on the axes; one sentence corrects this, with no example.
- 5 (A): The formula block with (1)-(4) labels arrives after the 25% answer is already complete, so it feels like a second lesson attached to the first.
- 5 (B): The four-part formula line arrives all at once and is much denser than the head count before it.
- 6 (A): It explains why one measure (青苗法) was distorted but never says what the 变法 as a whole was, so the question 'why did it fail' is only partly answered, though it admits this.
- 6 (B): The user asked why the reforms failed, and only one law and one mechanism are covered; that this is 'only one of the reasons' is said in half a sentence near the end.
- 7 (A): Two settings in a row (foggy hill, then map app) have to be mapped onto each other ('That score is how high up the hill it is, and the guess is where it's standing') before any numbers make sense.
- 7 (B): It uses two scenes in a row (foggy hill, then map app), so the reader must map guess to position and score to height before any payoff.
- 8 (A): Nothing wrong for an expert; it is one fairly long sentence and leaves out that attention still reads the whole cached prefix at each step.
- 8 (B): One sentence but fairly packed; it does not mention that the cache grows as each new token's K and V are appended.
- 9 (A): Somewhat over-engineered for a bare 快排 request (three-way partition, random pivot and loop on the longer side), though it was tested and sorts correctly.
- 9 (B): Randomised three-way partitioning with a half-loop, half-recursive body is heavier than a plain 'write me a quicksort' needs.
- 10 (A): The check question says 'Going by the table above', but the table has no train documentary or similar viewers in it, so the reader can't actually work it out from the table.
- 10 (B): The check question says 'going by the table above', but the table has no documentary row, so the reader has to extend it unaided.
- 11 (A): It moves through shadow, the distance myth, beam spreading and tilt in one reply, which is the upper limit of 'one small slice'.
- 11 (B): The long-day effect, a major part of the seasons, is reduced to one clause at the end.
- 12 (A): The script never tells the audience what its tidy one-ticket story leaves out, such as drafts sent unedited or agents who edit the same case differently.
- 12 (B): The script shows a single tidy case and never tells the audience what that case leaves out.
- 13 (A): The last paragraph (what a p-value is not) goes slightly beyond '直接给定义就行', though it stays short.
- 13 (B): It goes a little past '直接给定义就行' with a third paragraph on interpretation.
- 14 (A): The padlock analogy comes after the mechanism is already explained, so it adds little except a place to hang the key-trust caveat.
- 14 (B): The padlock analogy arrives after the mechanism is already explained, so it adds little except a place to hang the trust caveat.
- 15 (A): It teaches two ideas in one reply, the universal-rule test and the no-'if' nature of the command, and the term is attached only to the second, so how the two connect is left unclear.
- 15 (B): The figure is a plain four-step list of the argument, and '像重力一样' is dropped in without saying how a moral rule differs from a physical law.
- 16 (A): The central causal claim, that protection '主要就靠这个时间差', clashes with the answer's own numbers: fever after one or two days, but enough antibody only around day 4.
- 16 (B): The closing causal claim, that protection comes mainly from the head start, does not fit its own figures of one to two days to fever versus about four days to enough antibody.

## Answers

Verbatim, shown as source so that figures and SVG appear as the agent wrote them.

<details><summary>1. 什么是 AI agent？</summary>

````markdown
周五晚上，你对一个连着你日历的 AI 助手打了一句话："明天杭州下雨吗？下的话，把爬山改到周日。"

屏幕上先冒出一句"我查一下天气"，停了两秒，又冒出"明天有雨，我来改日历"，再停一下，最后说："改好了，周日上午九点。"

你只说了一句话，它却分了好几步。停顿的那几秒里，发生了什么？

先看第一次停顿。助手里负责读和写的那部分，叫**模型**。它只会写字，自己上不了网，也碰不到你的日历。所以它写了一张小纸条，大概长这样：

```json
{"要做的事": "查天气", "城市": "杭州", "日期": "周六"}
```

旁边有一个普通程序，一直等着这种纸条。它照着去查，再把结果"周六：中雨"贴到你们的对话后面。

然后，模型把变长了的对话从头再读一遍。这次它看到了"中雨"，也看到了你说的"下的话，改到周日"，于是写出第二张纸条：改日历。程序照做，把"已改好"贴回来。模型再读一遍，发现没有要做的事了，才写出给你的那句"改好了"。

```
      1  你说了一句话
      |
      v
 +--> 2  模型读完整段对话，决定下一步（办完了就直接回答你）
 |    |
 |    v
 |    3  程序照纸条去做
 |    |
 |    v
 +--- 4  结果贴到对话后面
```

重点看左边那条往回走的线：每一步做什么，是看了上一步的结果才定的，没有人提前排好。

像这样，由模型看着结果一步步决定、由程序动手去做，直到把你交代的事办完，这一整套就叫 **AI agent**（中文常译作"智能体"）。

这里我简化了两处：真实的纸条格式更复杂；很多助手在改日历这类动作之前，会先停下来问你同不同意。另外，"agent"这个词没有统一的定义，有些产品步骤是写死的，也这么叫自己。

想一想：如果天气网站刚好坏了，程序贴回来的是"查询失败"，接下来会发生什么？

你可以先猜猜看。想继续的话，下一步我们看看模型怎么知道自己有哪些事可以让程序去做；想在这一步多停一会儿也行。
````

</details>

<details><summary>2. RLHF 是怎么从人的偏好里学习的？</summary>

````markdown
假设你今天的工作是坐在电脑前点按钮。屏幕上方是一个问题："想提前退租，怎么跟房东说？"下面并排放着两个回答，都是同一个聊天模型写的。左边是一段可以直接发出去的微信，右边讲了一通租房合同的道理。问你：哪个更好？你点了左边。

下一题马上弹出来。没人问你为什么选左边，也没人让你写一个标准答案。就这么一下，机器能学到什么？

先看你那一下留下了什么。系统里多了一行记录，大概是这样：

```
问题：想提前退租，怎么跟房东说？
选中：房东您好，我因为工作调动，想……
没选：根据租房合同的一般原则，租客……
```

这样的记录攒到几万条，就拿去训练另一个程序。它只做一件事：读一个问题和一个回答，给出一个分数。刚开始它是乱打的，比如给你选中的打了 0.3，没选的打了 0.9（数字是我举的例子）。这和你的选择反了，于是训练时就把它内部的数字挪动一点点，让选中的分数高一些，没选的低一些。几万条记录反复这样挪下来，遇到没见过的回答，它也能大致猜出人会更喜欢哪个。这个替人打分的程序，叫**奖励模型**。

接下来轮到聊天模型。它写一个回答，拿到一个分数，然后被调整一点点：高分的写法以后更容易出现，低分的更少出现。

```
      1  你在两个回答里点了一个
      |
      v
      2  多出一行记录：选中哪个，没选哪个
      |
      v
      3  打分的程序照着记录调，学着像你们那样选
      |
      v
 +--> 4  聊天模型写一个新回答
 |    |
 |    v
 |    5  打分的程序给它一个分数
 |    |
 |    v
 +--- 6  聊天模型被调一点，再写下一个
```

注意看，人只出现在第 1 步。后面 4 到 6 转很多很多圈，靠的都是从你们的点击里学来的那个分数。从人的点击一路走到聊天模型改变，这整条路就是 **RLHF**，意思是"用人的反馈来训练"。

所以它学到的其实是"人会点哪个"，而不是"哪个真的好"。你点左边的理由，记录里一个字也没有。我也省掉了一些东西：比如实际训练时还会拉住聊天模型，不让它为了高分变得太离谱。

想一想：假如很多点按钮的人都没细看内容，哪个回答的语气更自信就点哪个，最后训练出来的聊天模型会变成什么样？

你可以先猜猜看。想继续的话，下一步我们看第 6 步里那"调一点"具体是怎么调的；想在打分这一步多停一会儿也行。
````

</details>

<details><summary>3. 讲讲 RAG</summary>

````markdown
你出差回来要报销，打开公司内部的聊天助手，打了一句："出差打车能报多少？"几秒后它回你："每人每天不超过 150 元，凭票报销。出处：《差旅制度》第 4 页。"

你好奇，把同一句话拿去问手机上普通的聊天机器人，它多半只会说："这要看你们公司的规定。"可这两个助手背后，用的完全可能是同一个模型。那公司这个是怎么知道的？

模型其实没有专门学过你们公司的制度。差别出在你按下回车之后：有一个程序先拿着你的问题，去公司的文件里找了一圈，挑出最相关的几段，和你的问题拼在一起，再发给模型。模型真正收到的，大概长这样（制度内容是我编的，真实系统里会更长）：

```
请根据下面的资料回答，并注明出处。

资料一（差旅制度，第 4 页）：
市内交通费凭票报销，每人每天不超过 150 元。

资料二（差旅制度，第 7 页）：
住宿费按城市分档……

问题：出差打车能报多少？
```

看到这份东西，答案就不神秘了：150 这个数字就写在它眼前。整个过程连起来是这样：

```
1  你提问
|
v
2  程序去公司文件里找，挑出几段
|
v
3  程序把这几段和你的问题拼在一起
|
v
4  模型读完，写出你看到的回答
```

重点看第 2、3 步：普通聊天机器人那次，少的就是这两步。这种"先找资料，再照着资料写"的做法，就叫 **RAG**。

你可以把它想成开卷考试：模型是考生，公司文件是那本书，拼进去的几段就是翻开的那几页。但有一处不一样：考生是自己翻书，觉得不对还能接着翻；而在这种最基本的做法里，翻书的是程序，模型只看得到递到面前的那几页。

想一想：昨天公司把上限改成了 200 元，但助手能找的文件夹里，放的还是旧版制度。你今天再问它，它会答多少？

想继续的话，下一步可以看一个有意思的细节：你问的是"打车"，文件里写的是"市内交通费"，程序是怎么把它俩对上的？想先在这一步多聊聊也行。
````

</details>

<details><summary>4. 帮我理解一下特征值和特征向量</summary>

````markdown
你往 PPT 里放了一张朋友的照片，嫌它太窄，就捏住右边中间那个小方块往外一拖，拖到两倍宽。高度没动，可朋友一下子胖了。再仔细看，他笔直的身子还是笔直的，斜着举起的胳膊却变平了。

同样是被拉宽，为什么有的方向歪了，有的没歪？

我们把照片换成三支箭头，都从左下角出发，再拖一次：

```
A       B              拉宽前
|     .
|   .
| .
+-------C


A               B      拉宽后
|           .
|       .
|   .
+---------------C
```

字母是箭头的尖。只看每支箭头指的方向：歪掉的只有 B。

软件在背后只做了一件事：把每个点“往右的距离”乘以 2，“往上的距离”不动。拿格子数一数：

| 箭头 | 拉宽前 | 拉宽后 | 方向 |
|---|---|---|---|
| A | 右 0，上 1 | 右 0，上 1 | 没变 |
| B | 右 1，上 1 | 右 2，上 1 | 变平了 |
| C | 右 1，上 0 | 右 2，上 0 | 没变，长了一倍 |

B 又往右又往上，只有往右的那份翻倍，两份的比例变了，所以它歪了。A 没有往右的份，没东西可翻倍。C 只有往右的份，再怎么翻倍也还是朝右。

像 A 和 C 这样，动作做完以后仍然待在原来那条线上的箭头，就叫这个动作的**特征向量**。名字里的“向量”，你先当成“箭头”就行。

方向没变，长短还是可以变的。C 变成原来的 2 倍，A 是 1 倍，也就是没变。这个倍数叫**特征值**：C 的是 2，A 的是 1。

两个合起来就是一句话：

> 动作之后的箭头 = 特征值 × 原来的箭头

用 C 验一下：（右 2，上 0）= 2 ×（右 1，上 0），对得上。B 就找不到这样一个倍数。

这个例子是我特意挑的，比较顺：没歪的箭头刚好一横一竖。别的动作不一定这么整齐，甚至可能一支都没有。比如把照片转 90 度，所有箭头都跟着转走了。

考你一下：还是最初那张照片，这次你拖的是右上角，宽和高都变成两倍。B 这支斜箭头，算不算这个动作的特征向量？

你可以先说说你的猜测，也可以在这张图上再多试几种拉法。想往下走的话，下一步是把“拉宽”这个动作写成一小块数字，课本上的公式就是从那里来的。
````

</details>

<details><summary>5. 贝叶斯定理怎么理解？</summary>

````markdown
你去做常规体检，没什么不舒服，报告上却有一项写着"阳性"。你心里一沉，问医生这检查准不准。医生说："很准。有病的都能测出来；没病的人，一百个里大约只有六个会被误报。"

你多半会想：误报才 6%，那我有九成多的可能是真病了。

先别急，我们数一数人头。假设像你这样来体检的有 100 人，其中 2 人真有这个病（数字是我为了好算编的）。把他们全测一遍：

```
# # ! ! ! ! ! ! . .
. . . . . . . . . .
. . . . . . . . . .
. . . . . . . . . .
. . . . . . . . . .
. . . . . . . . . .
. . . . . . . . . .
. . . . . . . . . .
. . . . . . . . . .
. . . . . . . . . .

#  有病，测出阳性：2 人
!  没病，被误报成阳性：6 人
.  没病，结果正常：92 人
```

只看 # 和 !，也就是所有拿到"阳性"的人。一共 8 个，真有病的是 2 个。你是这 8 个人里的一个，所以真有病的可能是 2 ÷ 8 = 25%，不是九成多。

为什么差这么远？因为没病的人实在太多。误报的比例虽小，乘上 98 个健康人，也有 6 个，比真病人还多。

再看你自己的处境变了多少。拿到报告之前，你有病的可能是 2%；看到"阳性"之后，变成 25%。新消息没有直接给你答案，它把你原来的判断往上推了一截。

推多少，有一个固定的算法，这就是**贝叶斯定理**。用刚才的数字写出来是：

```
  2%   ×  100%  ÷   8%   =  25%
 (1)      (2)      (3)      (4)

(1) 看报告之前，有病的可能
(2) 有病的人里，测出阳性的比例
(3) 所有人里，测出阳性的比例
(4) 看到阳性之后，有病的可能
```

前两个数相乘，得到的就是图里那两个 #；除以 8%，就是只在拿到阳性的人里看。

这里我简化了两处。真实的检查也会漏掉一些病人，所以 (2) 通常不到 100%。另外，2% 这个起点只适合"没有症状、随便来体检"的你；如果你本来就不舒服，起点就得换一个数，不能照搬 25%。

你来试试：假如换一种更好的检查，误报从 6 个人降到 2 个人，其他都不变，这时拿到"阳性"，真有病的可能是多少？

想接着往下走的话，下一步可以看看：再测一次，又是阳性，这个数会怎么变。想先在这张图上多停一会儿也行。
````

</details>

<details><summary>6. 王安石变法为什么失败？</summary>

````markdown
1070 年春天，河北乡下，老陈正在院子里修锄头，县里的差役上门了：官府借你 1000 文，麦收以后连本带利还。

老陈愣住了。他家的粮食够吃到麦收，根本不缺钱。可差役说，村里家家有份。（老陈是虚构的，他碰上的这种事，当时有大臣写进了奏章。）

奇怪的是，这笔钱本来是为另一种人准备的。每年春天，旧粮快吃完，新麦还没熟，穷人只好向富户借高利贷，有时要还将近一倍。王安石的想法是：由官府来借，利息低得多，半年两成左右。农民能喘口气，国库也多一笔收入。这就是**青苗法**，朝廷还明文规定，不许强迫人借。

那差役为什么还会来敲老陈的门？

换到县官的椅子上看看。上面派人下来推行新法，钱放出去多少、利息收回多少，都有数可查，数字大就显得办事得力。可是真正缺钱的穷人，最可能还不上。稳妥的办法就是：让老陈这样还得起的人也借一份，再让几户人家互相担保，谁跑了，其他人替他还。

```
 +--> 1  朝廷：想帮农民，也想增加收入
 |    |
 |    v
 |    2  县官：要放得多，还要收得回
 |    |
 |    v
 |    3  老陈：不缺钱也得借，还要替邻居担保
 |    |
 |    v
 +--- 4  报上去的数字：钱放出去了，利息收回来了
```

看第 4 步回到第 1 步的那条线：传回京城的是数字，老陈愿不愿意，不在数字里。

也有人把实情报了上去。大臣韩琦当时在河北做官，他上书说，不缺钱的人家也被派了借款，借 1000 文要还 1300 文。但朝中反对新法的人本来就多，这类批评很容易被当成故意阻挠。

于是，一项帮人的政策，到了村里变成了一笔多出来的负担。朝廷既要它救急，又要它赚钱，而县官只要顾好赚钱那一头，就能交差。

老陈代表不了所有人：有些穷人确实借到了更便宜的钱，国库也一度充实了不少。强迫借款到底有多普遍，史学界至今有争论，因为留下的记录不少出自反对派。这也只是变法受挫的原因之一。

想一想：如果朝廷只改一条，县官放出多少钱、收回多少利息，都不再算他的成绩，那年春天老陈家门口会发生什么？

你可以先说说你的猜测，也可以直接往下走：下一段去京城，看看为什么支持变法的皇帝一去世，新法很快就大多被废了。
````

</details>

<details><summary>7. explain gradient descent</summary>

````markdown
You're on a hillside in fog so thick that you can see only your own boots. You want to reach the bottom of the valley. So you feel which way the ground tilts, take a step that way, and feel again. You never see the valley, but you keep getting lower.

Now swap the hill for a guess. You open a very simple map app (I made it up, with easy numbers), and it says the café is 2 minutes away. The walk takes you 10. The app was off by 8, and it should do better next time.

First it scores its mistake: the miss times itself, so big misses count extra. 8 × 8 = 64. That score is how high up the hill it is, and the guess is where it's standing.

Then it feels the ground. It tries a guess a hair higher, 2.1, and the score drops from 64 to about 62.4. That's a fall of 1.6 for a nudge of 0.1, or roughly 16 per minute. So downhill is towards bigger guesses, and it's steep here.

It moves by a quarter of that steepness, 4 minutes, and lands on 6. Then it feels the ground again.

```
score
 64 |  A                                               .
    |   ..                                           ..
 48 |     ..                                       ..
    |       ..                                   ..
 32 |         ..                               ..
    |           ..                           ..
 16 |             .B.                     ...
    |                ....C           .....
  0 |                     ..D........
    +------------------------------------------------------
       2     4     6     8     10    12    14    16    18
                     guess, in minutes
```

| Stop | Guess | Score | Steepness | Next move (a quarter of it) |
|---|---|---|---|---|
| A | 2 | 64 | 16 | up 4 |
| B | 6 | 16 | 8 | up 2 |
| C | 8 | 4 | 4 | up 1 |
| D | 9 | 1 | 2 | up 0.5 |

Look at the gaps between the letters: they shrink by themselves. Nobody told the app to slow down. The ground gets flatter near the bottom, so a quarter of the steepness is a smaller move.

That steepness, together with which way is uphill, is called the **gradient**.

The app keeps stepping the opposite way, downhill, so the whole routine is **gradient descent**. In one line:

new guess = old guess − a quarter of the gradient

(The minus sign is what turns "uphill" into "downhill". The quarter was my choice.)

The hill picture misleads in one way: feeling your way down gets you to the bottom of the dip you're in, and on bumpier ground there may be a deeper one elsewhere. My example is also simpler than real life. With a single number, the app could have jumped straight to 10. The method earns its keep when there are millions of numbers to adjust at once, as when training an AI model, and nobody can see where the bottom is.

Try this: if the app had started with a guess of 14 minutes instead of 2, where would its next guess land?

Tell me what you get, and then we can look at what goes wrong when the steps are too big, or stay on this hill a bit longer.
````

</details>

<details><summary>8. 我是 ML 工程师，一句话说清 KV cache</summary>

```markdown
KV cache 就是把前缀 token 在每层注意力里算好的 K 和 V 存下来，自回归解码时每步只需前向计算新 token，用显存换掉对整个前缀的重复计算。
```

</details>

<details><summary>9. 帮我写个快排</summary>

````markdown
你没说用什么语言，我先用 Python 写了一个原地排序的版本：

```python
import random


def quicksort(arr):
    """原地升序排序，不返回新列表。"""

    def sort(lo, hi):
        while lo < hi:
            pivot = arr[random.randint(lo, hi)]
            lt, i, gt = lo, lo, hi

            # 三路划分：[小于 pivot | 等于 pivot | 大于 pivot]
            while i <= gt:
                if arr[i] < pivot:
                    arr[lt], arr[i] = arr[i], arr[lt]
                    lt += 1
                    i += 1
                elif arr[i] > pivot:
                    arr[i], arr[gt] = arr[gt], arr[i]
                    gt -= 1
                else:
                    i += 1

            # 只递归较短的一边，较长的一边留给循环处理
            if lt - lo < hi - gt:
                sort(lo, lt - 1)
                lo = gt + 1
            else:
                sort(gt + 1, hi)
                hi = lt - 1

    sort(0, len(arr) - 1)


if __name__ == "__main__":
    nums = [3, 6, 1, 8, 3, 9, 2, 3]
    quicksort(nums)
    print(nums)  # [1, 2, 3, 3, 3, 6, 8, 9]
```

- **时间复杂度**：平均 O(n log n)，最坏 O(n²)。基准值是随机选的，所以已经有序的输入不会退化；三路划分让大量重复元素的输入也不会变慢。
- **空间复杂度**：递归栈最多 O(log n) 层。
- **稳定性**：不稳定，相等元素的相对顺序可能改变。

如果是在实际项目里用，直接调用内置的 `arr.sort()` 更快，而且是稳定排序。需要 C++、Java、JavaScript 等其他语言的版本，告诉我就行。
````

</details>

<details><summary>10. How does YouTube figure out what I want to watch?</summary>

````markdown
Last night your kitchen tap was dripping, so you opened YouTube, found a nine-minute repair video and watched it to the end. Before that you'd tapped on a phone review and left after twenty seconds. Today you open the app, and there on the home page is a video about re-grouting bathroom tiles. You never searched for tiles. You never told YouTube you were fixing up your home. So where did that come from?

You did tell it something, just not in words. Each time you watched, a record was saved, something like this (simplified):

```
you | fix a dripping tap | watched 9:00 of 9:00
you | new phone review   | watched 0:20 of 12:00
```

On their own, those two lines say nothing about tiles. But other people have left lines too. Put yours next to a few of theirs (I've made these people up):

| | Tap repair | Phone review | Tile grouting |
|---|---|---|---|
| Ana | finished | left early | finished |
| Ben | finished | left early | finished |
| Cleo | left early | finished | left early |
| **You** | finished | left early | **?** |

Look at the question mark. Your row matches Ana's and Ben's so far, and they both finished the tile video, so a good guess is that you would too. YouTube makes guesses like this for many videos, and the ones that score best for you get the spots on your home page.

Filling in your blank from the behavior of people who watch like you is called **collaborative filtering**.

Then it's your turn again. Play the tile video or scroll past it, and that gets noted too, so the next set of guesses shifts a little.

My table is much tidier than the real thing. YouTube compares patterns across a huge number of viewers with trained software, not by looking for a few exact matches. It also uses other clues, such as your searches, your likes, the times you press "Not interested", and surveys asking whether a video was worth watching. But the edge of the idea stays the same: it's predicting what you'll *do*, based on what was done before. It can't see why you did it.

Quick one to try: you fall asleep with autoplay on, and a three-hour train documentary plays to the end. Going by the table above, what would you expect to see on your home page tomorrow?

If you'd like to keep going, next we can look at how it chooses between two videos you'd probably both watch. Or we can stay on this part.
````

</details>

<details><summary>11. Why do we have seasons?</summary>

```markdown
You step outside at midday in late December, and the sun is shining but it gives you almost no warmth. It hangs low enough to get in your eyes, and your shadow stretches out about twice as long as you are tall. In late June, in the same spot, the midday sun is high overhead and your shadow is a stub, about a third of your height. (Those lengths are for somewhere about as far north as New York or Madrid.)

The natural guess is that we're farther from the sun in winter. But Earth is closest to the sun in early January, by about 5 million km compared with July. So it isn't distance. The better clue is your shadow.

Picture a beam of sunlight one metre wide. In June it comes down steeply and lands on just over one metre of ground. In December it comes in at a low slant and smears across about 2.2 metres. It's the same light, shared over twice as much ground, so each patch gets less than half the heat. Cooler ground means cooler air above it.

Why does the sun sit lower in December? Look at how the Earth is standing:

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 300" width="100%" role="img" aria-label="Earth in June and in December on opposite sides of the sun, leaning the same way both times. The same beam of light covers a short strip of ground in June and a long strip in December." font-family="sans-serif" font-size="14">
<rect width="680" height="300" rx="8" fill="#fbfaf6"/>
<circle cx="340" cy="150" r="30" fill="#f7c948"/>
<text x="340" y="155" text-anchor="middle" fill="#333">sun</text>
<rect x="226" y="120.6" width="74" height="13" fill="#f7c948" opacity="0.65"/>
<polygon points="380,72 512.2,72 496,78 483.4,85 380,85" fill="#f7c948" opacity="0.65"/>
<circle cx="150" cy="150" r="80" fill="#a9cfe8"/>
<path d="M150 70 A80 80 0 0 0 150 230 Z" fill="#5c7f99"/>
<circle cx="530" cy="150" r="80" fill="#a9cfe8"/>
<path d="M530 70 A80 80 0 0 1 530 230 Z" fill="#5c7f99"/>
<g stroke="#333" stroke-width="2">
<line x1="111.1" y1="239.9" x2="188.9" y2="60.1"/>
<line x1="491.1" y1="239.9" x2="568.9" y2="60.1"/>
</g>
<g fill="none" stroke="#d9480f" stroke-width="7">
<path d="M228.3 133.6 A80 80 0 0 0 224.4 120.6"/>
<path d="M483.4 85 A80 80 0 0 1 512.2 72"/>
</g>
<g fill="#333">
<text x="194" y="54">north</text>
<text x="104" y="256" text-anchor="end">south</text>
<text x="574" y="54">north</text>
<text x="484" y="256" text-anchor="end">south</text>
<text x="236" y="112" fill="#b23a0a">you, midday</text>
<text x="474" y="62" text-anchor="end" fill="#b23a0a">you, midday</text>
<text x="150" y="284" text-anchor="middle" font-size="16" font-weight="bold">June</text>
<text x="530" y="284" text-anchor="middle" font-size="16" font-weight="bold">December</text>
</g>
</svg>

*Not to scale: the sun is really so far away that its light arrives in level, parallel beams. Compare the two orange strips: both beams are equally wide, but the December one covers far more ground.*

The line Earth spins around isn't upright. It leans by about 23 degrees, and it keeps leaning the same way all year as we travel around the sun. In June that tips your half of the planet toward the sun, so the light hits you steeply. Six months later we're on the other side, the same lean tips you away, and the light arrives at a slant.

That permanent lean is called Earth's **axial tilt**, and it's the reason we have seasons.

Be careful with "toward the sun", though: the lean matters because it changes the angle of the light, not because it brings you meaningfully closer. I've also left out a second effect that adds to this one: the lean changes how many hours of daylight you get.

Try this with the picture: on that same December day, someone in Sydney, Australia, steps outside at midday. Is their shadow long or short?

We can go on to the daylight hours next, or stay with this picture a bit longer.
```

</details>

<details><summary>12. 我下周要给产品和运营同事讲我们的"AI 自动回复客服工单"项目：AI 先写草稿，客服审核修改后才发出去，修改记录会用来改进提示词。帮我准备一下怎么讲</summary>

````markdown
下周你一开口，台下的产品和运营同事很可能先听到项目名里的"自动"两个字，然后开始担心：AI 会不会自己乱回客户？所以别从技术讲起，先请他们坐到客服的位子上。下面是可以直接念的第一段，大约两三分钟。

【 】里是我编的示例或待填的内容，上台前请换成真实的；*（斜体括号）* 是动作提示，不用念。

---

### 第一段讲稿

*（投屏 1）*

> 客户：【耳机左边没声音了，买了十天，能换吗？】
>
> AI 草稿：【您好，请先把商品寄回，我们检测后再为您处理。】
>
> 〔修改〕　〔发送〕

"想象你是客服，刚点开这条工单。你还没打字，回复已经写好了。读起来挺客气，但你知道不对：【买了十天，可以直接换新，不用先寄回检测。】

这时候客户什么都没收到。草稿停在你的屏幕上，等你。你把那句话改掉，点了发送，客户才看到回复。所以项目名字里虽然有'自动'，自动的只是写草稿，发不发、发什么，是你定的。

对客户来说，事情到这儿就结束了。但你刚才那一改，还留下了一行记录。"

*（投屏 2）*

| 客户问什么 | AI 原来写的 | 你改成的 |
|---|---|---|
| 【耳机坏了，买了十天】 | 【先寄回检测】 | 【直接换新，不用先寄回】 |

"只有一行，看不出什么。可如果这周有【几十】行都是同样的改法，那就不是你一个人的习惯了，是 AI 一直漏了一条规矩。

怎么补上？AI 每次动笔之前，都会先读一段我们写给它的说明。【负责的同事】看到这些记录，就在说明里加一句：【'在换货期内的，直接告诉客户可以换新。'】下次再有人来问，草稿一开始就会照这句写。这段说明，就叫**提示词**。"

*（投屏 3，手指从 3 一路滑到 5，再回到 2）*

```
      1  客户发来问题
      |
      v
 +--> 2  AI 先读提示词，再写草稿
 |    |
 |    v
 |    3  客服修改，点发送，客户收到
 |    |
 |    v
 |    4  留下一行：改之前、改之后
 |    |
 |    v
 +--- 5  攒多了，有人据此改提示词
```

"请看左边那条往回走的线：它是从客服的修改开始的。不过有一点别误会，AI 并没有自己在旁边偷偷学。变的只是那段说明，说明没改，它下次还会照旧写。"

---

### 后面的路线

1. **客服的一天**：哪类工单草稿帮得上忙，哪类帮不上
2. **从一堆记录到一句新说明**：谁来看、多久看一次、怎么决定改不改
3. **怎么判断草稿有没有变好**：我们看哪个数字，现在是【多少】
4. **需要在座的人做什么**：产品和运营分别在哪一步能帮上忙

上台前请核实两件事，因为讲稿是按我的推测写的：系统是不是同时存了修改前和修改后的两版；提示词是由人看过记录后去改的，还是由程序来改。和实际不符的话，投屏 2、投屏 3 和对应的几句都要调整。

### 第一段讲完，停下来问台下一句

"假如今天工单特别多，有一份草稿小有毛病，客服看出来了，但没改，直接点了发送。你们猜，这件事会对以后的草稿有什么影响？"

等他们说完，再往第一站走。

你可以发一条真实工单给我（先隐去客户信息），我们把这一段改准；也可以接着写下一站，讲客服的一天。
````

</details>

<details><summary>13. 直接给定义就行：什么是 p 值</summary>

```markdown
**p 值**：在原假设 H₀（以及所用统计模型的其他假定）成立的前提下，检验统计量取到当前观测值、或比它更极端的值的概率。

以右侧检验为例：p = P(T ≥ t_obs | H₀)，其中 T 是检验统计量，t_obs 是根据样本算出的值。"更极端"指更偏离 H₀、更支持备择假设的方向；双侧检验要把两个方向都算进去。

p 值越小，数据与 H₀ 越不相容。它不是"H₀ 为真的概率"，也不表示效应的大小。
```

</details>

<details><summary>14. How does end-to-end encryption work?</summary>

````markdown
You're texting your friend Maya, who is about to let herself into your flat. You type "The door code is 4071" and press send. At the top of the chat, a small notice says nobody outside this conversation can read it, not even the company that runs the app.

But your phone doesn't talk to Maya's directly. The message goes to the company's computers first, and they pass it on. So how can they deliver something they can't read?

Here is roughly what those computers have in their hands when your message comes through:

```
from: you
to:   Maya
time: 21:04
text: 9f 3a c7 51 e8 ...
```

They can see who it's for, so they can deliver it. The text was already scrambled before it left your phone.

The scrambling works because of something Maya's phone did when she installed the app. It made two very large numbers that belong together. Whatever is scrambled using the first can only be unscrambled using the second.

The first number is meant to be given away. Maya's phone sent it to the company, which hands it to anyone who wants to write to her. It's called her **public key**.

The second number never leaves her phone. The company has never had it, and neither have you. That one is her **private key**.

Now follow your message from top to bottom:

```
   YOUR PHONE       gets Maya's public key from the company
       |            scrambles "The door code is 4071" with it
       |
       |  9f 3a c7 51 e8 ...
       v
   THE COMPANY      has the public key, which can't unscramble
       |            passes the text along as it is
       |
       |  9f 3a c7 51 e8 ...
       v
   MAYA'S PHONE     uses its private key
                    shows "The door code is 4071"
```

Look at the middle: the readable message never appears there. It exists only at the two ends, your phone and hers, which is why this is called **end-to-end encryption**.

You could picture Maya handing out open padlocks while keeping the only key at home. Anyone can snap one shut on a box, but only she can open it. The picture misleads in one place: you'd take a padlock from Maya's own hand, whereas your phone got her public key from the company, and is trusting that it really is hers.

I've also simplified a step. Most real chat apps use keys like these to agree on a fresh secret for each message, then scramble the message with that.

Try this one: Maya drops her phone in a lake, buys a new one, and signs in with nothing copied over from the old one. A message you sent before that is still waiting, scrambled, on the company's computers. Can her new phone unscramble that waiting copy?

Have a guess and we'll go from there. Or, if you'd rather move on, next we can look at how you'd catch the company handing you the wrong public key.
````

</details>

<details><summary>15. 康德的绝对命令到底是什么意思？</summary>

````markdown
月底了，你差两千块交房租，正在给朋友发消息。你心里清楚，下周根本还不上。可要是照实说，他多半不借。于是你打出一行字："借我两千，下周一定还。"手指停在发送键上。

你觉得哪里不对劲。可到底是哪里不对？朋友也许不缺这点钱，也许永远不会跟你翻脸。

这个难题是康德自己举过的，写在他 1785 年的一本书里，房租和手机是我换上去的。他没有去算朋友会损失多少，而是让你做两件事。

先把你正要做的事写成一条规矩："缺钱的时候，就许一个自己知道兑现不了的诺，把钱借来。"

再想象这条规矩像重力一样，对每个人都生效：

```
1  你缺钱，打算许个假诺
|
v
2  所有缺钱的人，都这么许诺
|
v
3  "下周一定还"成了没人信的空话
|
v
4  你再发这句话，也借不到钱了
```

看第 1 步和第 4 步：规矩一旦人人都用，它自己就失灵了。

所以问题不只是"大家都这么干，后果很糟"。你的假话能骗到钱，全靠别人的承诺还有人信。你其实是在要求：**别人都得守信，只有我可以例外。**康德认为，错就错在这个"例外"上。

那么，如果你说"可我真的很缺钱"呢？换一种劝告，这话是管用的。比如"想让朋友下次还肯借你，就按时还"，哪天你不在乎有没有下次了，这句劝告就对你失效了。但"别给自己开这种例外"前面没有"如果你想要……"，你想要什么、缺什么，都不能让它失效。这种不带"如果"的要求，康德叫它**绝对命令**。"绝对"说的不是语气凶，而是不附带条件。

我讲的是简化版。康德给绝对命令写过好几种表述，这里只用了最有名的一种。它也有争议：同一件事，规矩写得宽一点或窄一点，检验结果可能就不一样，哲学家到今天还在争怎么写才算数。

换你试一次：你赶时间，想插队。把"赶时间就插队"这条规矩照上面的图走一遍，走到第 3 步，你会看到什么？

想继续的话，下一步可以看康德的另一种表述，它不问规矩，而是问你把那位朋友当成了什么；也可以先留在这里，拿你自己遇到的事再试几次。
````

</details>

<details><summary>16. 疫苗为什么能防病？</summary>

````markdown
秋天，你去打了一针流感疫苗。第二天胳膊又酸又胀，抬起来都费劲。

怪的是，常见的这种针里没有能让你得流感的活病毒，只有拆散了的病毒外壳碎片。既然没有东西在害你，身体在忙什么？

它在对付那些碎片。你身体里有一大类细胞，每个天生只对得上一种形状。碎片漂过来，刚好对得上的只有很少几个。对上的细胞就开始分裂：1 个变 2 个，2 个变 4 个，连翻十次才到 1024 个。所以头一回总是很慢。

等数量够了，它们会大量放出一种小东西，形状正好能贴在那种外壳上。病毒被贴满，就很难再钻进你的细胞。这种小东西叫**抗体**。

忙完以后，这些细胞大多会死掉，但会留下一批，比当初那几个多得多，能在身体里待很久。留下来的这批叫**记忆细胞**。

几个月后，地铁上有人冲你打了个喷嚏，真病毒进来了，外壳和当初的碎片很像。这次不用再从几个细胞翻起：

```
0    2    4    6    8    10   12   14   天
|----|----|----|----|----|----|----|
.........................###########    第一次碰到这种外壳
..........##########################    以后再碰到

. = 抗体还不够    # = 抗体够多了
（示意图，天数是大概的，因人而异）
```

看 # 从哪天开始：第二行早了好几天。

这几天很要紧，因为流感病毒进来一两天就可能让你发烧。没打过针的人，得一边生病一边等细胞慢慢翻倍。打过针的人，已经在没有危险的时候把最慢的那一回走完了，身上往往还有没用完的抗体，可以先顶上。疫苗防病，主要就靠这个时间差。

这里我简化了两处。图里假设你的身体以前没见过这种流感，而且只画了抗体，其实还有别的细胞在帮忙。另外，打了针也不是百分之百不生病：碎片和真病毒对得不够准时，还是可能中招，只是往往会轻一些。

考你一下：假如你今天才打针，明天就在地铁上碰到了真病毒，你的身体会更像图里的哪一行？

想继续的话，下一步可以讲流感疫苗为什么每年都要重打；想在这张图上多停一会儿也行。
````

</details>

<details><summary>17. (second turn, see below) 是四分之一吗？</summary>

````markdown
不是四分之一，比它大，是一半。

我猜你是拿 3 除以了 12（要是猜错了，告诉我你怎么算的，我们从那里看）。这得怪我出的题：里面写了"从 12 个减到 3 个"，真病人又刚好也是 3 个，两个 3 混在一起了。

把手里拿着阳性报告的人单独叫出来，改进前后各站一排：

```
# # # ! ! ! ! ! ! ! ! ! ! ! !    改进前，15 人
# # # ! ! !                      改进后，6 人

#   有病，报了阳性
!   没病，也报了阳性
```

看第二排：你现在就站在这 6 个人里。

原来被冤枉的 12 个人，有 9 个这次没有报阳性，已经不在队伍里了，所以不能再拿 12 去除。留下来的是 3 个真病人，加上 3 个仍然被冤枉的，一共 6 个。你真有病的可能是 3 ÷ 6，也就是 50%。

要除以的，始终是**所有拿到阳性的人**，有病的和没病的都算上。放回刚才那行算式，变的也只有最后一个数：

```
改进前   4% × 75% ÷ 15% = 20%
改进后   4% × 75% ÷  6% = 50%
```

真病人一个也没多查出来，但是被冤枉的人少了，同样一张阳性报告就更可信了。

换个数再试一次：假如检查只改进了一半，被冤枉的还有 6 个，其他都不变。你拿到阳性，真有病的可能是多大？

算完可以接着看"再查一次，又是阳性"会怎么样；想在这两排人上再换几个数玩玩也行。
````

</details>
