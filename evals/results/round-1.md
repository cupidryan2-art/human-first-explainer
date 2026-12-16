# Round 1

Each answer was written by a fresh sub-agent (Claude Opus 5.5) that saw only `SKILL.md`, `references/` and the prompt. Two more sub-agents graded every answer on their own, without seeing the skill, each other's scores or earlier rounds.

**What this round led to.** Both graders failed the same three items:

- Prompt 3, item 3: spelling out the acronym RAG dropped three English terms in one paragraph. The skill now warns about acronyms and about formulas with several new symbols.
- Prompt 7, item 2: the answer went from a foggy hill straight into the internals of an app, without showing what its user sees. The skill now asks for a human moment in the real system even when the opening is an analogy.
- Prompt 12, item 7: the presenter's notes gave away the answer to the check question. The skill now says the answer can't appear anywhere in the reply.

Other edits came from the graders' notes: figures should use the same words as the text and include the step the learner asked about, scenes the learner could go and check must really come out that way, and the check question should be one question rather than two.

## Scores

- Grader A: 61/64 items (95.3%), 10/13 answers with no fail
- Grader B: 61/64 items (95.3%), 10/13 answers with no fail

✓ pass, ✗ fail, – not applicable. Columns are the items in `../rubric.md`.

### Grader A

| Prompt | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| 1. 什么是 AI agent？ | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 2. RLHF 是怎么从人的偏好里学习的？ | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 3. 讲讲 RAG | ✓ | ✓ | ✗ | ✓ | ✓ | – | ✓ | – |
| 4. 帮我理解一下特征值和特征向量 | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 5. 贝叶斯定理怎么理解？ | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 6. 王安石变法为什么失败？ | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 7. explain gradient descent | ✓ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 8. 我是 ML 工程师，一句话说清 KV cache | – | – | – | – | – | – | – | ✓ |
| 9. 帮我写个快排 | – | – | – | – | – | – | – | ✓ |
| 10. How does YouTube figure out what I want  | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 11. Why do we have seasons? | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 12. 我下周要给产品和运营同事讲我们的"AI 自动回复客服工单"项目：AI 先写草稿， | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✗ | – |
| 13. 直接给定义就行：什么是 p 值 | – | – | – | – | – | – | – | ✓ |

### Grader B

| Prompt | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| 1. 什么是 AI agent？ | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 2. RLHF 是怎么从人的偏好里学习的？ | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 3. 讲讲 RAG | ✓ | ✓ | ✗ | ✓ | ✓ | – | ✓ | – |
| 4. 帮我理解一下特征值和特征向量 | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 5. 贝叶斯定理怎么理解？ | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 6. 王安石变法为什么失败？ | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 7. explain gradient descent | ✓ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 8. 我是 ML 工程师，一句话说清 KV cache | – | – | – | – | – | – | – | ✓ |
| 9. 帮我写个快排 | – | – | – | – | – | – | – | ✓ |
| 10. How does YouTube figure out what I want  | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 11. Why do we have seasons? | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 12. 我下周要给产品和运营同事讲我们的"AI 自动回复客服工单"项目：AI 先写草稿， | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✗ | – |
| 13. 直接给定义就行：什么是 p 值 | – | – | – | – | – | – | – | ✓ |

## Fails and errors, as the graders wrote them

- **Grader A, prompt 3, item 3**: “三个字母依次对应：找（Retrieval）、把找到的补进问题里（Augmented）、写（Generation）。” Three bracketed English terms land in one paragraph, and the user typed only the acronym. Borderline, since they just spell out RAG and each follows a step already shown, but bracketed terms count, so failed under the when-in-doubt rule.
- **Grader A, prompt 7, item 2**: “Now swap you for a delivery app. To predict arrival times, it multiplies the distance by one setting: minutes per kilometre.” The technical system goes straight to its internals; what a user of the app sees (an arrival time on screen, food turning up early) is never shown. Borderline, because the hillside does give a felt scene first, but that is the analogy, not the user's view of the system.
- **Grader A, prompt 7, possible error**: Doubtful: “You never see the valley, and you still get there.” is an overclaim; feeling downhill in fog can end in a local hollow, and the answer never says so.
- **Grader A, prompt 11, possible error**: “Same you, same clock time, same Sun.” is wrong for New York and Madrid: clocks shift by an hour for summer time, so clock noon is not solar noon, and in Madrid in June it is nearly 2 hours 15 minutes before it (shadow about 1.1 m, not half a metre). The quoted lengths (0.5 m, over 3 m) hold only at solar noon.
- **Grader A, prompt 12, item 7**: The check question “以后有人翻到这条记录，会怎么理解它？” is answered a few lines later in the same reply: “它可能是"写得好"，也可能是"没空改"，所以客服的审核时间要留够。” It is in the presenter's notes, not the spoken part, but the rubric forbids answering it in the same reply.
- **Grader B, prompt 2, possible error**: Minor figure gap: box 2 (one record) leads straight to box 3 (the reward model scores), so the step where tens of thousands of records train the reward model is missing, though the text describes it.
- **Grader B, prompt 3, item 3**: "三个字母依次对应：找（Retrieval）、把找到的补进问题里（Augmented）、写（Generation）": three new English terms in brackets in a single paragraph, besides RAG itself; the rubric counts bracketed terms.
- **Grader B, prompt 7, item 2**: "To predict arrival times, it multiplies the distance by one setting: minutes per kilometre. The setting is currently 10, but a real 1 km delivery just took 6 minutes." The app's hidden mechanism comes first; the reader never gets to see what an app user sees (an arrival time on screen, then a courier who turns up at a different time).
- **Grader B, prompt 7, possible error**: "You never see the valley, and you still get there" is too strong: feeling downhill can stop in a side dip, and the answer never says so.
- **Grader B, prompt 7, possible error**: "you can walk in only a few directions" is loose: on a hillside you can walk in any compass direction; the real difference is two dimensions versus billions.
- **Grader B, prompt 11, possible error**: "Same you, same clock time, same Sun" with "noon" is wrong as stated: the shadow lengths (about 0.5 m and over 3 m) hold at solar noon. With daylight saving time, 12:00 on the clock in Madrid in late June is about 9:45 solar time, and the shadow is then roughly 1.1 m, about twice the figure given; New York is also off, by about an hour.
- **Grader B, prompt 12, item 7**: The check question "草稿其实有毛病，但你没空改，直接点了发送。以后有人翻到这条记录，会怎么理解它？" is answered a few lines later in the same reply: "它可能是'写得好'，也可能是'没空改'". The reply also goes on to a five-stop route after the question.

## Weakest point of each answer

- 1 (A): The machine's message is shown only as the analogy's own “条子” with a passing “真实的格式会更啰嗦”, so the reader never learns it is a structured tool call, and the on-screen “我查一下天气” is never explained as text the model wrote.
- 1 (B): The figure labels its nodes in English (you/model/program) while the whole answer is Chinese and calls them 模型 and 程序, so the reader must map them.
- 2 (A): The figure jumps from “多出一行记录” straight to “奖励模型打分”, leaving out the step where the records train the scorer, which is the heart of the question.
- 2 (B): The figure skips the training of the reward model, which is the very step the question asks about (how it learns from preferences).
- 3 (A): The closing paragraph unpacks the acronym with three English terms at once.
- 3 (B): The naming paragraph unpacks three English terms at once; also, "万一递来的是错的几段，它很可能照着错的写" comes close to giving away the check question that follows.
- 4 (A): The equation “拉(v) = λ × v” introduces the symbols v and λ together, the densest step in the answer.
- 4 (B): Two named ideas plus a symbolic equation with λ and v all arrive in three short consecutive paragraphs, so the end is much denser than the stretching scene.
- 5 (A): The formula block uses 10% for two different things (the share of all people who test positive, and the final answer), and only the first is labelled, so a reader can confuse them.
- 5 (B): The formula line uses bare percentages with a legend and is never tied to the usual statement of Bayes' theorem, so a reader may not recognise it elsewhere.
- 6 (A): The figure labels its nodes A, B and C with a separate key, so the reader has to decode it, and it shows interest flowing straight to the court with no sign of the forced loans the story is about.
- 6 (B): It explains one loan policy in depth and leaves the other causes (court opposition, the other laws, the death of Shenzong) to one compressed caveat paragraph, so the "why did it fail" question is only partly answered.
- 7 (A): The shift from hiker to delivery app is abrupt and shows only the app's internals, never what its user sees.
- 7 (B): The switch "Now swap you for a delivery app" drops the person and puts the reader inside the mechanism instead of in front of the screen.
- 8 (A): It is one sentence, but a very long one, with several parentheses and clauses packed in.
- 8 (B): It is one sentence as asked, but a long one with two parentheticals, two complexity figures and a four-factor memory formula.
- 9 (A): The three-way, smaller-side-first version is more elaborate than a plain request for quicksort needs.
- 9 (B): Three-way partitioning plus loop-on-the-longer-side is more elaborate than a plain request for quicksort needs.
- 10 (A): The check question asks two things at once (what the row says, and what tomorrow's page shows).
- 10 (B): The name "recommendation system" is defined loosely as the whole loop from what people do to what is shown, not the software that picks the videos.
- 11 (A): The “same clock time” claim is false where daylight saving applies, which undermines the opening observation if the reader tries it.
- 11 (B): It packs the shadow, the distance misconception, the flashlight, the day length and the tilt into one reply, which is a lot for one slice.
- 12 (A): The five-stop route gives away the answer to the audience question and adds much more than one slice.
- 12 (B): The script is billed as "可以直接念", but "大家对比一下后两行" only works if the record is projected, and the answer never tells the presenter to show it.
- 13 (A): It adds a right-tailed formula and interpretation notes beyond the bare definition requested, though it stays short.
- 13 (B): The last paragraph adds interpretation and two misconceptions beyond the bare definition requested, though it stays short.

## Answers

Verbatim, shown as source so that figures and SVG appear as the agent wrote them.

<details><summary>1. 什么是 AI agent？</summary>

````markdown
你在对话框里打了一句："周六我在杭州约了野餐，要是下雨，就帮我挪到周日。"

屏幕上先冒出一行"我查一下天气"，停了两秒；又一行"周六有雨，我看看你周日有没有空"，又停了一下；最后说："已经挪到周日中午了。"

你只说了一句话，它却做了三件事，而且第二件事是看了第一件的结果才决定的。停顿的那几秒里，发生了什么？

负责说话的那部分叫**模型**。它只会读文字、写文字，自己上不了网，也碰不到你的日历。所以读完你的话，它没有马上回答你，而是先写了一张"条子"，大概长这样（真实的格式会更啰嗦）：

```
要做的事：查天气
地点：杭州
日期：周六
```

旁边守着一个普通程序。它看到条子，真的去查了天气，把"周六：中雨"贴到你们的对话后面，再让模型把整段对话从头读一遍。这回模型读到了"中雨"，于是写出下一张条子：查周日的日历。程序查完，又贴回来："周日中午空着。"模型再写一张：把野餐改到周日中午。等它读到"修改成功"，没有别的事要办了，才写出给你看的那句话。

```
           (1)               (2)
   you ----------> model ----------> program
    ^               | ^                 |
    |               | |                 |
    +------(4)------+ +-------(3)-------+

(1) 你说要办什么事
(2) 模型写条子：下一步做什么
(3) 程序照着做，把结果贴回对话
(4) 事情办完，模型回复你
```

重点看右边那个圈：(2) 和 (3) 可以转很多次，这件事里转了三圈。每一圈往哪走，都是模型看了上一圈的结果才定的。

像这样，由模型决定下一步、程序替它动手，一圈一圈转到事情办完的系统，就叫 **AI agent**。要是没有右边这个圈，模型只能回你一句："建议你查一下周六的天气。"

"递条子"这个说法有一处不准：人递了条子，会惦记着事情到底办成没有。模型只看得到贴回来的那行字。程序要是贴错了，写成"修改成功"而其实没改，它也会照样告诉你办好了。

想一想：如果第一张条子查回来的是"周六：晴"，后面的几步会变成什么样？

想继续的话，下一段可以看看它动你的日历之前，该不该先停下来问你一声；想先在这一步多聊聊也行。
````

</details>

<details><summary>2. RLHF 是怎么从人的偏好里学习的？</summary>

````markdown
假设你今天的工作是坐在电脑前比较回答。屏幕上有一个问题：“朋友说话总爱打断我，怎么提醒他？”下面并排两个回答。左边教你找个私下的时候，轻松地提一句；右边说“直接让他闭嘴”。你点了左边，屏幕跳到下一题。

你没写理由，也没写标准答案，只是点了一下。这一下能教会模型什么？

先看它留下了什么。后台多了一行记录，大概是这样：

```
问题：    朋友说话总爱打断我，怎么提醒他？
选中的：  找个私下的时候，轻松地提一句……
没选中的：直接让他闭嘴……
```

一行说明不了什么，但很多人点上几万次，规律就藏在里面了。于是人们拿这些记录训练一个专门打分的程序：给它看一个问题和一个回答，它报出一个分数。一开始它乱打，比如左边 0.2，右边 0.6，跟你的选择正好相反。那就微调它内部的数字，让左边高一点、右边低一点，再换下一行。几万行练下来，遇到没人评过的回答，它也能大致猜出人会更喜欢哪个。这个替你打分的程序，叫**奖励模型**。

接着轮到写回答的聊天模型。它写一个回答，奖励模型打个分；分高，就把它调得以后更容易这么写，分低就更不容易。这样反复很多轮。

```
      1  你点了一下
      |
      v
      2  多出一行记录
      |
      v
 +--> 3  奖励模型打分
 |    |
 |    v
 +--- 4  聊天模型按分数调整，再写新的回答
```

注意看，你只出现在第 1 步。后面 3 和 4 来回转的时候，用的是从你的点击里学来的“口味”。

这整条路就叫 **RLHF**：HF 是“人的反馈”，也就是你那一下点击；RL（强化学习）是后半段的边试边看分数、边调整。

有两点要留心。奖励模型学到的是“人会点哪个”，不是“哪个是对的”，你累了随手一点，也照样算数。另外我讲简单了：例子里的分数是编的，真实训练还会限制聊天模型，不让它为了高分变得太离谱。

想一想：如果点击的人总是不自觉地选更长的那个回答，哪怕它很啰嗦，最后聊天模型会变成什么样？是经过哪几步变成那样的？

想继续的话，下一步可以看模型怎么“钻分数的空子”；想先在这一步多停一会儿也行。
````

</details>

<details><summary>3. 讲讲 RAG</summary>

````markdown
你刚进一家新公司，想知道今年没休完的年假会不会作废，就在公司的 AI 助手里打了一句：“年假能留到明年吗？”几秒后它回答：“最多可以留 5 天，3 月底前要休完。”下面还附着一行小字：员工手册第 12 页。

（公司和规定是我编的，过程是真实的常见做法。）

奇怪的地方在这里：写这句话的 AI 是在别处训练好的，从来没读过你们公司的手册。它怎么知道是 5 天？

因为你的问题没有直接送到它那里。中间有一个普通程序，先拿着你的问题去翻手册。手册早就被切成了一小段一小段，程序挑出跟问题最相关的几段，和你的问题拼在一起，再交给 AI。AI 真正收到的东西大概长这样：

```
请根据下面的资料回答问题。

资料：
[第 12 页] 未休年假最多可结转 5 天，须在次年 3 月 31 日前休完。
[第 13 页] 申请年假需提前 3 个工作日……

问题：年假能留到明年吗？
```

现在就不神秘了：“5 天”就写在它眼前，页码也是跟着资料一起递过去的。整个过程是这样：

```
you --(1)--> program --(2)--> handbook
                |    <--(3)--
                |
                +----(4)----> AI --(5)--> you

(1) 你的问题
(2) 去手册里找
(3) 拿回最相关的几段
(4) 几段资料 + 你的问题
(5) 写好的回答
```

重点看 AI 的位置：它和手册之间没有连线，只能看到第 4 步递过来的那几段。

这种“先找资料，再照着资料写回答”的做法，就叫 **RAG**。三个字母依次对应：找（Retrieval）、把找到的补进问题里（Augmented）、写（Generation）。

你可以把它想成开卷考试：AI 没背过这本书，但答题时有几页摊在面前。不过有一点不一样：考生发现翻错了页，可以自己再往后翻；而在这个流程里，页是程序替它翻好的。万一递来的是错的几段，它很可能照着错的写，语气还一样肯定。

想一想：公司昨天把规定改成了“最多留 3 天”，但程序翻的还是旧手册。你今天再问一次，它会怎么答？为什么？

想继续的话，下一步可以看程序是怎么挑出“最相关”的那几段的，哪怕你的用词和手册完全不同。想先在这一步多聊聊也行。
````

</details>

<details><summary>4. 帮我理解一下特征值和特征向量</summary>

````markdown
你在桌上铺了一块橡皮膜，用图钉把其中一点钉住，再用笔从这个点出发画三支箭头：A 朝上，B 朝右上，C 朝右。然后你抓住膜的左右两边，把它横着拉到原来的两倍宽，高度保持不变。

松手之前，先看一眼三支箭头变成了什么样：

```
拉之前               拉之后

A     B              A           B
|   /                |       .
| /                  |   .
+-----C              +-----------C
```

只有 B 指向了新的地方，它往右边倒了下去。A 和 C 还指着原来的方向。

拿尺子量一下，图上看到的就变成了数字。括号里先写箭头尖在图钉右边几厘米，再写上边几厘米：

| 箭头 | 拉之前 | 拉之后 | 方向 |
|---|---|---|---|
| A | (0, 1) | (0, 1) | 没变，长度也没变 |
| B | (1, 1) | (2, 1) | 歪了 |
| C | (1, 0) | (2, 0) | 没变，长度变成 2 倍 |

原因就在“横着拉”这个动作里：它把每支箭头的第一个数乘以 2，第二个数不动。B 两个数都有，只有一个翻倍，比例变了，所以就歪了。A 和 C 各有一个数是 0，没有比例可以被打乱，所以只可能变长变短。

像 A 和 C 这样，拉完以后还待在原来那条直线上的箭头，就叫这次拉伸的**特征向量**。

它们各自被乘了几倍，这个倍数叫**特征值**：C 的是 2，A 的是 1。

把刚才量到的事写成一行，就是：

拉(v) = λ × v

v 是那支箭头，λ 是它的倍数。意思是：对这支箭头来说，“拉一下整张膜”和“乘一个数”结果完全一样。B 就找不到这样一个数。

这个例子有两处被我简化了。真的橡皮膜横着拉时，上下会缩一点，我当它没缩。更要留心的是，这里不变的方向刚好是横和竖，只是因为我选了横着拉。换一种变形，不变的方向可能是斜的，也可能一个都没有，比如把整张膜转 90 度，每支箭头都会指向别处。

换你试试：还是这三支箭头，这次把膜横着拉到 3 倍宽，同时竖着压到一半高。哪几支是特征向量，特征值各是多少？

你可以先答这个，我们在这张膜上多玩一会儿；也可以直接往下走，看看不变的方向是斜的时候，怎么把它找出来。
````

</details>

<details><summary>5. 贝叶斯定理怎么理解？</summary>

````markdown
你坐在沙发上，手机弹出体检结果：某种病的筛查，阳性。

你心里一沉，赶紧去查这项检查准不准。网上说：真有病的人，它一个都不会漏；没病的人，每 11 个里会误报 1 个。听起来挺准的，那你是不是九成多有病了？

先别急，还有一件事没查：这种病有多少人得。答案是 100 个人里只有 1 个。（这些数字是我编的，为了好算。）

现在把和你一起做检查的 100 个人全画出来：

```
# ! ! ! ! ! ! ! ! !
. . . . . . . . . .
. . . . . . . . . .
. . . . . . . . . .
. . . . . . . . . .
. . . . . . . . . .
. . . . . . . . . .
. . . . . . . . . .
. . . . . . . . . .
. . . . . . . . . .

#  有病，阳性：1 人
!  没病，被误报成阳性：9 人
.  没病，结果正常：90 人
```

只看第一行，收到阳性的人都在那里。一共 10 个，真有病的只有 1 个。所以你有病的可能性是十分之一，不是九成多。

为什么差这么远？因为没病的人太多了。99 个健康人里，每 11 个误报 1 个，就有 9 个，一下子盖过了那 1 个真病人。“有病的人里，多少会阳性”是 100%，“阳性的人里，多少真有病”却只有 10%。这是两个方向相反的问题，我们很容易把前一个的答案当成后一个的。

你刚才数格子的过程，就是在把前一个问题换算成后一个。写成一行：

```
1%  ×  100%  ÷  10%  =  10%

1%    所有人里，有病的占多少
100%  有病的人里，阳性的占多少
10%   所有人里，阳性的占多少（100 人里有 10 个）
```

这一行就是**贝叶斯定理**。前两个数相乘，得到图里的那个 `#`；再除以第三个数，就是只在第一行里看它占多少。

这里有个简化：我把你当成从人群里随便挑出来的一个人。如果你是因为已经不舒服才去查的，就不能再用这 100 个人来数了，得换成“和你有同样症状的人”，起点不再是 1%。真实的检查也多少会漏掉一些病人。

你来试一下：假如检查改进了，那 99 个健康人里只会误报 1 个，其他都不变。这时你收到阳性，真有病的可能性是多少？

想继续的话，下一步可以看看：十分之一的你再去测一次，又是阳性，这个数字会怎么变。想在这张图上多停一会儿也行。
````

</details>

<details><summary>6. 王安石变法为什么失败？</summary>

````markdown
1070年开春，河北一个农民蹲在自家粮缸前，缸快见底了，地里的麦子还要几个月才熟。叫他老张吧，人是虚构的，处境是真的。

往年他只能找村里的富户借钱。利息很重，借一千文，有时要还将近两千文。还不上，就得卖地。

这一年，县里来人说：官府可以借你，麦收后连本带利还一千二百文。而且朝廷写明了，自愿借，不许强迫。因为是在庄稼还青的时候放款，这个办法叫**青苗法**，是王安石新法里很要紧的一条。

对老张来说，这像是救命的好事。可是没过多久，村里不缺钱的人家也被要求借，借了就得付利息。朝廷明明禁止强迫，这是怎么发生的？

坐到县官的椅子上看看。上面派了专人下来催办，钱放得多，显得你得力；放不出去，像是你在抵制。可真正缺钱的老张们，又最可能还不上，收不回来也是你的麻烦。于是最稳妥的做法是：按户分下去，富户也得借，再让几家人互相担保，穷的跑了，富的替他还。

```
[A] --催着放款--> [B] --按户摊派--> [C]
 ^                                   |
 +--------- 本钱，加两成利息 --------+

A = 朝廷    B = 县官    C = 老张和邻居们
```

看下面那条回到朝廷的线：账上只看得到钱收回来了，看不出哪一笔是自愿借的，哪一笔是硬塞的。朝廷既想帮农民，又想充实国库，到了县里，能数得清的只剩下钱。一项救急的贷款，就这样在不少地方变得像一笔加税。

这只是失败的一个原因，不是全部。新法有好多条，各有各的难处；朝中大臣激烈反对；1085年，一直支持变法的宋神宗去世，一两年内新法大多被废。“失败”也要打点折扣：国库确实充实过，有些办法后来又恢复了。另外，强迫借款的记载很多出自反对者的奏章，到底有多普遍，史家看法不一。

想一想：如果朝廷改成只看“收回来多少”，不看“放出去多少”，明年春天，县官会更愿意把钱借给谁？老张还借得到吗？

你可以先答这个；也可以接着往下走，看看王安石年轻时在一个县里试过类似的办法，据记载效果不错，为什么推到全国就变了样。
````

</details>

<details><summary>7. explain gradient descent</summary>

````markdown
You're halfway up a hillside when fog rolls in so thick that you can't see your own boots. You want the bottom of the valley. You have no map and no view, but you can shuffle a foot around and feel which way the ground tilts. So you step downhill, feel again, and step again. You never see the valley, and you still get there.

Now swap you for a delivery app. To predict arrival times, it multiplies the distance by one setting: minutes per kilometre. The setting is currently 10, but a real 1 km delivery just took 6 minutes. (I picked easy numbers.)

The prediction was off by 4. Multiply that by itself, so that too early and too late both count as bad, and you get 16. That's the app's height on the hill. Each possible setting has its own height:

```
minutes off, squared
16 |      .                                               1
   |        .                                           .
   |         .                                         .
   |           .                                     .
   |             .                                 .
   |               .                             .
 4 |                  .                       2
   |                      .             3
 0 |                         ........4..
   +--------------------------------------------------------
          2           4           6           8           10
                      setting (minutes per km)
```

Follow 1 to 4: the app's settings, sliding toward the bottom.

How does it feel the tilt? It can nudge the setting from 10 to 10.1. The height goes from 16 to 16.81, up about 0.8 for a nudge of 0.1. So the ground here climbs at a rate of about 8, and down is the other way. The app moves a quarter of that rate, 2, and lands on 8. Then it checks again:

| stop | setting | height | tilt | next move |
|---|---|---|---|---|
| 1 | 10 | 16 | 8 | down 2 |
| 2 | 8 | 4 | 4 | down 1 |
| 3 | 7 | 1 | 2 | down 0.5 |
| 4 | 6.5 | 0.25 | 1 | down 0.25 |

The steps shrink by themselves, because the ground flattens near the bottom.

That tilt is called the **gradient**. Using it to go down, over and over, is **gradient descent**. Every row of the table is this one line:

new setting = old setting − 0.25 × gradient

The 0.25 is just how boldly I chose to step.

The hill stops being a good picture in one important way: you can walk in only a few directions, while a large AI model has billions of settings, each with its own tilt, and it adjusts them all in the same step. With one setting, you could have spotted the answer, 6, by eye. With billions, nobody can, and feeling for the tilt is what still works.

Try this: suppose the app had started at 2 instead of 10. Would its first step make the setting go up or down, and how can you tell?

Next we could see what goes wrong when the steps are too bold, or we can stay on this hill a little longer. Your call.
````

</details>

<details><summary>8. 我是 ML 工程师，一句话说清 KV cache</summary>

```markdown
KV cache 就是在自回归解码时，把每一层 attention 里历史 token 的 K、V 存下来（因果 mask 保证它们不会再变），这样每步只需为新 token 算 Q/K/V，再用它的 Q 去 attend 全部缓存，单步 attention 计算量从重算整个前缀的 O(t²) 降到 O(t)，代价是显存随 层数 × KV 头数 × 序列长度 × batch 线性增长。
```

</details>

<details><summary>9. 帮我写个快排</summary>

````markdown
你没说语言，我先用 Python 写，原地排序：

```python
import random


def quick_sort(nums, lo=0, hi=None):
    """原地升序排序。"""
    if hi is None:
        hi = len(nums) - 1

    while lo < hi:
        pivot = nums[random.randint(lo, hi)]

        # 三路划分：[lo, lt) < pivot，[lt, gt] == pivot，(gt, hi] > pivot
        lt, i, gt = lo, lo, hi
        while i <= gt:
            if nums[i] < pivot:
                nums[lt], nums[i] = nums[i], nums[lt]
                lt += 1
                i += 1
            elif nums[i] > pivot:
                nums[i], nums[gt] = nums[gt], nums[i]
                gt -= 1
            else:
                i += 1

        # 递归较短的一侧，较长的一侧留给循环处理
        if lt - lo < hi - gt:
            quick_sort(nums, lo, lt - 1)
            lo = gt + 1
        else:
            quick_sort(nums, gt + 1, hi)
            hi = lt - 1


if __name__ == "__main__":
    a = [5, 2, 9, 1, 5, 6, -3, 0]
    quick_sort(a)
    print(a)  # [-3, 0, 1, 2, 5, 5, 6, 9]
```

- **时间**：平均 O(n log n)，最坏 O(n²)。随机选基准值，所以已经有序的输入不会固定触发最坏情况；三路划分让大量重复元素也不会变慢。
- **空间**：只递归较短的一侧，递归深度最多 O(log n)，不会爆栈。
- **稳定性**：不稳定，相等元素的原有顺序可能改变。

实际项目里直接用内置的 `sorted()` 或 `list.sort()` 就好，更快而且稳定。需要 Java、C++、Go 等其他语言的版本，告诉我一声，我改写给你。
````

</details>

<details><summary>10. How does YouTube figure out what I want to watch?</summary>

```markdown
It's Tuesday night and you open YouTube just to unwind. You scroll past a few thumbnails, try a celebrity gossip video, and leave after twenty seconds. Then you watch a man bake sourdough, almost to the end. The next evening, there's a video on your home page about sharpening kitchen knives. You've never searched for knives. Where did that come from?

On Tuesday it felt like you were only watching. But each thing you did was also being written down, something like this:

| You were shown | What you did |
|---|---|
| Phone review | scrolled past |
| Celebrity gossip | watched 0:20 of 10:00 |
| Baking sourdough | watched 11:00 of 12:00 |

You never told YouTube "I like bread." You stayed for eleven minutes, and that said it for you.

Your three rows alone can't lead to knives, though. For that, YouTube needs other people. Plenty of them also watched that sourdough video to the end, and they left rows too. So it can look at what those people did when other videos were put in front of them:

| Shown to 1,000 sourdough finishers | Watched most of it |
|---|---|
| Sharpening kitchen knives | 400 |
| Celebrity gossip | 30 |

You finished the sourdough, so the knife video is the better bet for you, and it goes near the top of your page. Nobody at YouTube decided you're a knife person. People who behaved like you stayed for that video, so it guessed you would too.

Then you click on it, or you don't. Either way that's a new row, and tomorrow's page shifts a little. This whole loop, from what people do to what gets shown next, is called a **recommendation system**.

I made up the numbers and simplified the counting. The real system doesn't keep one neat tally per video. It's a program trained on an enormous number of past viewings, and it also weighs things like your searches, subscriptions, likes, and answers to "what did you think of this video?" surveys. One limit remains, though: it mostly sees what you did, and has to guess why.

So here's one to try: you put on a three-hour video of rain sounds and fall asleep, and it plays to the end. What would that row say, and what would you expect on your home page tomorrow?

Tell me your guess, or if you'd rather keep going, next we can look at what happens when "what keeps you watching" and "what you're glad you watched" aren't the same thing.
```

</details>

<details><summary>11. Why do we have seasons?</summary>

```markdown
You step outside at noon in late June, somewhere around New York or Madrid, and your shadow is a stubby patch by your feet, about half a metre long. Stand on the same spot at noon in late December and it stretches more than three metres. Same you, same clock time, same Sun. Something about the way the light reaches you has changed.

The natural guess is that Earth is closer to the Sun in summer. But Earth is actually closest in early January, in the middle of New York's winter. So distance isn't it. The shadow is the better clue: in December the light comes in at a low slant.

You can feel why that matters with a flashlight. Point it straight down at a table and you get a small, bright circle. Tip it over and the same light smears into a long, dim oval. Sunlight does this to the ground. At noon in June, a beam one metre wide lands on about one metre of ground where you're standing. In December that same beam is spread over about 2.2 metres, so each patch gets a little under half the light. The Sun is also up for roughly 9 hours instead of 15, so there's less time to warm up, too.

Why does the slant change? Because Earth is leaning, and it keeps leaning the same way all year as it travels around the Sun.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 250" width="100%" role="img" aria-label="Earth in June on the left and in December on the right, with the Sun between them. Earth leans to the right in both. In June you face the Sun almost directly; in December the light reaches you at a low slant.">
  <defs>
    <marker id="ray" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="#d98200"/></marker>
  </defs>
  <rect width="640" height="250" rx="8" fill="#f7f8fa"/>
  <circle cx="320" cy="130" r="28" fill="#ffc233"/>
  <text x="320" y="135" text-anchor="middle" font-family="sans-serif" font-size="14" fill="#333">Sun</text>
  <g stroke="#d98200" stroke-width="2">
    <line x1="280" y1="81" x2="144" y2="81" marker-end="url(#ray)"/>
    <line x1="280" y1="114" x2="188" y2="114" marker-end="url(#ray)"/>
    <line x1="280" y1="147" x2="169" y2="147" marker-end="url(#ray)"/>
    <line x1="360" y1="81" x2="502" y2="81" marker-end="url(#ray)"/>
    <line x1="360" y1="114" x2="472" y2="114" marker-end="url(#ray)"/>
    <line x1="360" y1="147" x2="472" y2="147" marker-end="url(#ray)"/>
  </g>
  <circle cx="110" cy="130" r="55" fill="#8cc4ee"/>
  <path d="M110 75A55 55 0 0 0 110 185z" fill="#3d5a80"/>
  <circle cx="530" cy="130" r="55" fill="#8cc4ee"/>
  <path d="M530 75A55 55 0 0 1 530 185z" fill="#3d5a80"/>
  <g stroke="#1d1d1d" stroke-width="2" stroke-dasharray="5 4">
    <line x1="82" y1="194" x2="138" y2="66"/>
    <line x1="502" y1="194" x2="558" y2="66"/>
  </g>
  <g stroke="#c0262d" stroke-width="4" stroke-linecap="round">
    <line x1="162.7" y1="114.4" x2="181.9" y2="108.7"/>
    <line x1="505.5" y1="80.8" x2="496.5" y2="62.9"/>
  </g>
  <g font-family="sans-serif" font-size="14" fill="#333">
    <text x="186" y="103" fill="#c0262d">you</text>
    <text x="488" y="62" text-anchor="end" fill="#c0262d">you</text>
    <text x="142" y="60">North Pole</text>
    <text x="562" y="60">North Pole</text>
    <text x="110" y="222" text-anchor="middle" font-weight="bold">June</text>
    <text x="530" y="222" text-anchor="middle" font-weight="bold">December</text>
    <text x="320" y="222" text-anchor="middle" font-size="12" fill="#666">not to scale</text>
  </g>
</svg>

Look at the red line, which is you standing at noon. Earth leans to the right in both positions. In June that tips you toward the Sun, and the light comes from almost overhead. Half a year later Earth is on the other side, so the very same lean tips you away, and the light skims in low.

That lean is called Earth's **tilt**, about 23.5 degrees from upright, and it is the reason we have seasons.

One place the flashlight can fool you: when you tip it, part of the oval is also farther from the bulb. With the Sun, that plays almost no part. Leaning toward it brings you a few thousand kilometres nearer, out of about 150 million. The angle and the longer days do the work.

Try this: if Earth stood perfectly upright, with no lean at all, what would happen to your noon shadow between June and December?

Next we could see why Australia has Christmas in summer, or stay with this picture a little longer.
```

</details>

<details><summary>12. 我下周要给产品和运营同事讲我们的"AI 自动回复客服工单"项目：AI 先写草稿，客服审核修改后才发出去，修改记录会用来改进提示词。帮我准备一下怎么讲</summary>

````markdown
**开场（可以直接念，约两分钟）**

> 假设你今天替客服同事顶半天班。早上九点，第一条工单弹出来，客户说："快递显示签收了，可我根本没收到。"
>
> 你还没打字，输入框里已经有一段写好的回复："您好，物流显示包裹已签收，请您再核实一下。"
>
> 这是 AI 写的草稿，客户现在还看不到。你读了一遍，觉得不对：人家就是没收到才来问的，你还让他自己核实？于是你改了几句，点了发送。客户收到的是你改过的这一版。
>
> 对你来说，这单结束了。但系统里留下了一条记录：
>
> ```
> 客户说：显示签收了，可我没收到
> AI 写的：物流显示包裹已签收，请您再核实一下。
> 你发的：抱歉让您着急了。我们马上联系快递核实，今天 18 点前给您答复。
> ```
>
> 大家对比一下后两行。你删掉了"请您再核实"，加上了"我们去查"和一个答复时间。你没有给谁提意见，只是在干活，可你的判断已经写在这个差别里了。
>
> 一条记录说明不了什么。如果很多客服遇到这类工单，都删掉了同一句话，问题就很清楚了。这时【谁来改，比如项目组的某位同事】会在 AI 每次动笔前都要读的那份说明里加一句："客户说没收到货时，不要让客户自己核实，先说我们会去查，并给出答复时间。"这份说明，就叫**提示词**。
>
> 下次再来一条"没收到货"，草稿一开始就会更接近你想发的样子。
>
> 有一点容易误会：不是 AI 自己长了记性，而是它读的那份说明被改好了。而且记录只留下你改了什么，没留下你为什么改，所以还得有人去看、去判断。

**念完问大家一个问题**

> "如果那天工单特别多，草稿其实有毛病，但你没空改，直接点了发送。以后有人翻到这条记录，会怎么理解它？"

让大家先说，说完正好接到下面第一站。

**后面的路线，一站一句话**

1. **没改就发的记录怎么看**：它可能是"写得好"，也可能是"没空改"，所以客服的审核时间要留够。
2. **哪些工单要格外小心**：比如退款、赔付和投诉，AI 写错一句的代价是什么，客服该重点看哪里。
3. **从记录到新说明**：谁来看记录，多久改一次，怎么确认新版真的更好。【填你们的做法】
4. **有没有用**：草稿原样发出的比例、每单花的时间、客户追问的次数，上线前后各是多少。【填真实数据，没有就直说还在收集】
5. **需要在座的做什么**：比如请运营提供常见问题和回复口径，请产品一起定哪些工单不该用草稿。【按你们的分工改】

**上台前要换掉的地方**

快递这条工单和里面的回复是我编的，最好换成一条你们自己的真实工单，隐去客户信息，选客服改动最明显的那种。另外，我是按"由人看记录、再由人改提示词"来写的，如果你们这一步是自动完成的，倒数第三段和最后一段要跟着改。

接下来，你可以把一条脱敏的真实工单发给我，我把开场换成你们的版本；也可以告诉我总共讲多久，我先把第一站写成能念的稿子。
````

</details>

<details><summary>13. 直接给定义就行：什么是 p 值</summary>

```markdown
**p 值**：在原假设 H₀（及检验所依赖的模型假设）成立的前提下，得到与实际观测结果同样极端或更极端的检验统计量的概率。

以右侧检验为例：p = P(T ≥ t_obs | H₀)，其中 T 是检验统计量，t_obs 是它的实际观测值。双侧检验则把两个方向的极端情况都算进去。

p 值越小，说明数据与 H₀ 越不相容。它不是“H₀ 为真的概率”，也不反映效应的大小。
```

</details>
