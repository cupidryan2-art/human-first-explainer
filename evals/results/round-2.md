# Round 2

Each answer was written by a fresh sub-agent (Claude Opus 5.5) that saw only `SKILL.md`, `references/` and the prompt. Two more sub-agents graded every answer on their own, without seeing the skill, each other's scores or earlier rounds.

**What this round led to.** One shared fail: prompt 6, item 3, where a single paragraph named and bolded two terms. The skill now says to count the bold words in the naming paragraph, and the humanities reference says to name one institution per slice.

Other edits from the notes: a one-sentence request should get a sentence short enough to read in one breath, figures mustn't claim what the text doesn't explain, placeholders and stage directions in a presenter's script should look different, and invented characters described as facing "real rules" need rules from that place and year.

## Scores

- Grader A: 63/64 items (98.4%), 12/13 answers with no fail
- Grader B: 63/64 items (98.4%), 12/13 answers with no fail

✓ pass, ✗ fail, – not applicable. Columns are the items in `../rubric.md`.

### Grader A

| Prompt | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| 1. 什么是 AI agent？ | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 2. RLHF 是怎么从人的偏好里学习的？ | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 3. 讲讲 RAG | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 4. 帮我理解一下特征值和特征向量 | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 5. 贝叶斯定理怎么理解？ | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 6. 王安石变法为什么失败？ | ✓ | – | ✗ | ✓ | ✓ | ✓ | ✓ | – |
| 7. explain gradient descent | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 8. 我是 ML 工程师，一句话说清 KV cache | – | – | – | – | – | – | – | ✓ |
| 9. 帮我写个快排 | – | – | – | – | – | – | – | ✓ |
| 10. How does YouTube figure out what I want  | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 11. Why do we have seasons? | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 12. 我下周要给产品和运营同事讲我们的"AI 自动回复客服工单"项目：AI 先写草稿， | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 13. 直接给定义就行：什么是 p 值 | – | – | – | – | – | – | – | ✓ |

### Grader B

| Prompt | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| 1. 什么是 AI agent？ | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 2. RLHF 是怎么从人的偏好里学习的？ | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 3. 讲讲 RAG | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 4. 帮我理解一下特征值和特征向量 | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 5. 贝叶斯定理怎么理解？ | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 6. 王安石变法为什么失败？ | ✓ | – | ✗ | ✓ | ✓ | ✓ | ✓ | – |
| 7. explain gradient descent | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 8. 我是 ML 工程师，一句话说清 KV cache | – | – | – | – | – | – | – | ✓ |
| 9. 帮我写个快排 | – | – | – | – | – | – | – | ✓ |
| 10. How does YouTube figure out what I want  | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 11. Why do we have seasons? | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| 12. 我下周要给产品和运营同事讲我们的"AI 自动回复客服工单"项目：AI 先写草稿， | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | – |
| 13. 直接给定义就行：什么是 p 值 | – | – | – | – | – | – | – | ✓ |

## Fails and errors, as the graders wrote them

- **Grader A, prompt 5, possible error**: Minor wording: the definition given is of Bayesian updating; the theorem itself is the formula relating the two conditional probabilities. Arithmetic and the 100-cell grid check out (3+1+12+84, 3/15 = 20%).
- **Grader A, prompt 6, item 3**: “这项官府贷款……叫**青苗法**。把任务一层层压下去、最后按户硬派，叫**摊派**。” One paragraph names and bolds two new terms (青苗法 and 摊派), neither used by the user.
- **Grader A, prompt 6, possible error**: Doubtful: the scene promises “下面的规定是真的” with 借一千还一千二 (the statutory 二分), then uses the Hebei loan limits; as I recall, Han Qi's 1070 memorial, the source for those Hebei limits, complains of 借一千纳一千三百 there. The 1,200 figure is right as the general rule but may not match Hebei; needs a source check.
- **Grader A, prompt 6, possible error**: Figure step 5 (“上报的数字很漂亮，却看不出谁是被迫的”) is a claim the prose never supports.
- **Grader A, prompt 12, possible error**: Inconsistent notation: “【】里的信息我不知道，都请换成你们自己的” is untrue of the three 【屏幕：…】 cues.
- **Grader A, prompt 12, possible error**: Minor: the customer asks “能退吗” but the corrected reply only offers 换新, so the refund question is never answered in the example.
- **Grader B, prompt 6, item 3**: One paragraph introduces and bolds two new terms: '这项官府贷款，就是王安石变法里争议最大的一条，叫**青苗法**。把任务一层层压下去、最后按户硬派，叫**摊派**。' Both follow the experience, but the limit is one per step.
- **Grader B, prompt 6, possible error**: Doubtful, minor: '1070年开春……离麦子熟还有两三个月' is a little short; from early spring to the north China wheat harvest is nearer three to four months.

## Weakest point of each answer

- 1 (A): The hook is weak: “你没让它分两步走，是谁决定……” hardly holds, because the user's own message already said “要是下雨，就帮我换个附近室内的地方”, so the second step was requested rather than decided by the model.
- 1 (B): The request shown ('要做的事：查天气') is a paraphrase rather than anything like the real structured format, so the 'what actually happened' layer is softer than it could be; the disclaimer '真实的请求格式更严格' only hints at this.
- 2 (A): “后面每一步都是从那一下点击里来的” credits one click with what the same answer says takes 几万行 of records, and how the scores actually change the chat model is left as a one-line assertion.
- 2 (B): Item 2 is a close pass: after the click the subject shifts to the programs, and the text itself says '你只在第一步出现过'; only the click's record keeps the human thread alive until the check question. The final step (how the chat model is adjusted) is one vague sentence.
- 3 (A): The retrieval step, the heart of RAG, is only “程序先拿着问题去翻手册，挑出最相关的几段”; how it finds them is deferred to the next turn, so the reader may picture a plain keyword lookup.
- 3 (B): The search step, the part that makes RAG work, is just '程序去手册里找出相关的几段'; how it finds them is put off to the next turn.
- 4 (A): The example is the easiest possible case (axis-aligned stretch), so the two eigenvectors are just the photo's edges and the reader may not see why the idea is useful; the caveat only mentions slanted directions without showing one.
- 4 (B): The limits paragraph is thin: it says other transformations may have slanted or no unmoved directions but shows none, so the reader may still equate eigenvectors with horizontal and vertical.
- 5 (A): The sentence that names the theorem (“从原来的判断出发，看到新线索，再算出新的判断，这个算法就叫贝叶斯定理”) describes updating in general, and the one-line formula that follows is dense compared with the head count.
- 5 (B): The formula arrives as a 4% × 75% ÷ 15% restatement of the count, and 15% is not derived as true plus false positives, so the reader may not see how to get the denominator without a drawn grid.
- 6 (A): The naming paragraph introduces two bolded terms at once, and the paragraph after it packs several further causes of failure and the historiographical dispute into a few dense sentences.
- 6 (B): It names two terms in one paragraph, and it answers 'why did the reforms fail' through one policy only, with the other causes squeezed into a dense closing paragraph.
- 7 (A): The closing naming paragraph defines gradient and gradient descent together and goes straight to a formula with an unexplained-by-name ¼; both words come from the user's prompt, so it is not a failure, but it is the densest step.
- 7 (B): The figure already shows the numbered walk 1-4 before the reader knows how the steps are computed, so 'Follow 1, 2, 3, 4' gives away the result ahead of the mechanism.
- 8 (A): It is formally one sentence but a very long one, with a parenthetical on the causal mask and a five-factor memory formula, so it stretches “一句话”.
- 8 (B): It is one sentence as asked, but an overloaded one, with a parenthesis and a five-factor memory formula.
- 9 (A): It adds an unrequested second implementation plus complexity notes, which is more than “写个快排” needs; both versions ran correctly on 5,000 random arrays.
- 9 (B): Longer than needed for '帮我写个快排': two implementations plus complexity notes and a suggestion to use sorted(). Both versions sorted 5000 random lists correctly when run.
- 10 (A): The viewer table is so tidy (all finish or all quit) that the prediction looks certain, and the correction that YouTube does not look up lookalikes like this only comes near the end.
- 10 (B): The viewer table shows a neat match-the-rows method that the answer then says YouTube doesn't literally use, and what replaces it gets only one sentence.
- 11 (A): It stacks several causal steps in one reply (shadow, beam spread, day length, axial tilt) with two figures, making it the largest slice of the set, though prose is only about 400 words.
- 11 (B): It is the longest chain for one turn (shadow, distance misconception, beam spreading, day length, tilt), close to the edge of 'one small slice'. Both SVGs were rendered and their geometry is correct.
- 12 (A): The instructions say text in 【】 is unknown information to be replaced, but the same brackets also mark stage directions such as “【屏幕：换成这张图】”, so the presenter cannot tell placeholders from cues.
- 12 (B): Item 5 is a close pass: '有一点容易误会' corrects a misconception more than it says what the simplified scene omits, and the presenter's extras (two facts to verify, four further stops, a closing either-or) dilute the ending.
- 13 (A): Slightly more than the bare definition requested: it adds a right-tailed formula and a misconception line, though both are short and accurate.
- 13 (B): It adds a worked notation paragraph and a misconceptions line beyond the bare definition requested, though it stays short.

## Answers

Verbatim, shown as source so that figures and SVG appear as the agent wrote them.

<details><summary>1. 什么是 AI agent？</summary>

````markdown
你在对话框里打了一句话："明天下午想去西湖走走，要是下雨，就帮我换个附近室内的地方。"

屏幕上先冒出一行"我查一下天气"，停了两秒，又冒出一行"明天下午有雨，我找找附近的室内去处"，再停一下，才给你推荐了一家博物馆。

怪的是第二行。你没让它分两步走，是谁决定"查完天气，还得再找地方"的？

先看第一次停顿。聊天软件背后，负责写字的那部分叫**模型**。它只会读文字、写文字，自己上不了网。所以它想知道天气时，写出来的是这样一小段东西：

```
要做的事：查天气
地点：杭州西湖
时间：明天下午
```

旁边有一个普通程序，一直盯着模型写了什么。它看到这段请求，就真的去查，然后把结果"有雨，18 度"贴到你们的对话后面。模型写的这种请求，叫**工具调用**。

接着，程序让模型把变长了的对话从头再读一遍。这次它读到了你的要求，也读到了"有雨"，于是写出第二条请求：找西湖附近的室内去处。程序再去办，再贴回来。模型又读一遍，发现东西够了，才写下给你的推荐。

```
      1  你说想要什么
      |
      v
 +--> 2  模型把目前的对话读一遍，写下一步
 |    |
 |    +------>  东西够了：写出回答，结束
 |    |
 |    v         还不够：写一条请求
 |    |
 +--- 3  程序照请求去办，把结果贴到对话后面
```

看左边那条往回走的线：每转一圈，模型手里就多一点信息，下一步也是它看着这些信息现定的。像这样，由模型一步步决定接下来做什么、程序负责动手、直到事情办完的一整套，就叫 **AI agent**。

我把它讲简单了一点。真实的请求格式更严格；遇到付钱、删文件这类事，很多产品会先停下来问你。模型也可能判断错，比如东西还不够，它却以为够了。另外，"agent"这个词各家用得有宽有窄，我讲的是比较常见的一种。

想一想：如果第一次贴回来的结果是"晴，22 度"，模型读完以后，接下来会写什么？

你可以先猜猜看。想继续的话，下一步可以看模型怎么知道自己有哪些事能让程序去办；想在这一圈里多待一会儿也行。
````

</details>

<details><summary>2. RLHF 是怎么从人的偏好里学习的？</summary>

````markdown
想象你今天的工作是坐在电脑前比较回答。屏幕上有一个问题："三岁孩子不肯刷牙怎么办？"下面并排放着聊天模型写的两个回答：

| 左边 | 右边 |
|---|---|
| 让他先给玩具熊刷，再轮到自己。 | 刷牙很重要，请培养孩子良好的卫生习惯。 |

你想，要是我家孩子这样，我更愿意收到左边那个。于是点了左边，屏幕跳到下一题。

你没写理由，也没改一个字。可过一阵子，这个模型回答别的问题时，也更爱给具体办法、少讲空道理了。一下点击是怎么做到的？

你点完以后，留下来的是这样一行记录：

```
问题：三岁孩子不肯刷牙怎么办？
选中：让他先给玩具熊刷……
落选：刷牙很重要，请培养……
```

这行记录先不交给聊天模型，而是拿去训练另一个程序，它只做一件事：读一个回答，打一个分。假设它一开始给左边打 1.2 分，给右边打 1.5 分，跟你的选择正好相反。训练就会微调它内部的数字，让左边的分升一点、右边的分降一点，比如变成 1.4 和 1.3。（分数是我编的，调整的方向是真的。）

几万行这样调下来，它给出的高低就越来越像人会选的样子，连没人看过的新回答也能打分。这个替人打分的程序，叫**奖励模型**。

接下来才轮到聊天模型：它写回答，奖励模型打分，训练再调整它，让得高分的那类写法以后更容易出现。

```
你点了左边
   ↓
一行记录（选中 / 落选）
   ↓
奖励模型学会：什么样的回答人会选
   ↓
奖励模型给聊天模型的新回答打分
   ↓
聊天模型往高分的写法上靠
```

从上往下看，你只在第一步出现过，后面每一步都是从那一下点击里来的。这整套用人的反馈来训练模型的办法，就是你问的 **RLHF**。

我讲的是简化版。真实情况里，不同的人常常会选得不一样，聊天模型在这之前也早已学会了怎么说话；还有些做法会跳过打分程序，直接用这些记录去调整聊天模型。

想一想：如果坐在那儿的人都赶时间，不细看内容，总是点更长的那个回答，最后的聊天模型会变成什么样？

你可以先猜猜看。想继续的话，下一步我们看分数具体是怎么"推动"聊天模型的；也可以先停在这一步，把哪里没看清的再聊聊。
````

</details>

<details><summary>3. 讲讲 RAG</summary>

````markdown
你刚入职，打开公司内部的 AI 助手，打了一句："年假没休完，能留到明年吗？"几秒后它回答："可以，最多留 5 天，3 月底前要休完。"下面还有一行小字：来源，《员工手册》第 12 页。（公司和规定是我编的，这类助手很常见。）

仔细想想有点怪。写这句话的 AI 模型，是别的公司早就做好的，从来没见过你们的员工手册。它怎么连第几页都知道？

因为你按下回车后，你的问题没有直接送到模型那里。中间有个普通程序先拿着问题去翻手册，挑出最相关的几段，和你的问题拼在一起，再发给模型。模型真正收到的，大概是这样一段文字：

```
请根据下面的资料回答问题，并注明出处。

资料：
[员工手册，第 12 页] 当年未使用的年假可顺延至次年，
上限 5 天，须于 3 月 31 日前休完。

问题：
年假没休完，能留到明年吗？
```

答案就写在它眼前。它要做的，是读懂这段话，用你问话的口气再说一遍。页码也是跟着资料一起递过来的。

整个过程连起来是这样：

```
1  你提问
|
v
2  程序去手册里找出相关的几段
|
v
3  程序把这几段和你的问题拼在一起
|
v
4  模型读完，写出回答
```

注意看，模型到第 4 步才出场，前面的翻找都不是它干的。

这种"先找资料，再照着资料写回答"的做法，就叫 **RAG**。

你可以把它想成开卷考试：手册是那本书，模型是答题的人。但有一点不一样：考生是自己翻书的，翻错了会再翻。而在这里，书是程序替它翻好的，它只看得到递过来的那几段。要是递错了，它很可能照着错的那段，一样流畅地答给你。（有些更复杂的系统会让模型要求重新找，这里先略过。）

考你一个小问题：公司改了规定，有人把程序翻的那本手册换成了新版，上限从 5 天变成 10 天，模型一点没动。明天你再问同一句话，它会答几天？

想继续的话，下一步可以看程序是怎么找到那一段的：你问的是"没休完"，手册里写的却是"未使用"，字都对不上。想先在这一步多聊聊也行。
````

</details>

<details><summary>4. 帮我理解一下特征值和特征向量</summary>

````markdown
你把一张照片放进幻灯片，嫌它太窄，就抓住右边缘往外拖，拖到原来的两倍宽。高度没动，照片里的人一下子胖了。

撤销，再来一次。这回先在照片上画三个箭头，都从左下角出发：A 朝正上方，B 朝右上角，C 朝正右方。然后照样拖到两倍宽：

```
拖之前                 拖之后

A       B              A               B
|     .                |           .
|   .                  |       .
| .                    |   .
+-------> C            +---------------> C
```

看每个箭头指的方向：只有 B 歪了，往下倒了一些。A 和 C 还指着原来的方向。

为什么偏偏是 B？软件做的事很简单：照片上的每个点，离左边的距离乘以 2，离底边的高度不变。假设箭头的尖端原来在这些位置：

| 箭头 | 拖之前 | 拖之后 | 方向 |
|---|---|---|---|
| A | 右 0，上 2 | 右 0，上 2 | 没变 |
| B | 右 2，上 2 | 右 4，上 2 | 歪了 |
| C | 右 2，上 0 | 右 4，上 0 | 没变 |

B 既有“右”又有“上”，只有一半被放大，所以歪了。C 只有“右”，整个一起放大，所以只是变长。A 只有“上”，什么也没碰到它。

像 A 和 C 这样，拖完以后还待在原来那条直线上的箭头，就叫这次拉伸的**特征向量**。

它们既然没歪，拉伸对它们的影响用一个数就能说完：C 变成原来的 2 倍，A 是 1 倍。这个倍数就叫**特征值**。每个特征向量都带着自己的那一个。写成一行就是：

拉伸之后的箭头 = 特征值 × 原来的箭头

拿 C 验算一下：2 ×（右 2，上 0）=（右 4，上 0），和表里一样。B 就找不到这样一个数，因为它的“右”要乘 2，“上”却要乘 1。

要提醒一点：这里不歪的方向刚好一横一竖，是因为我挑了最简单的拖法。换一种变形，不歪的方向可能是斜的，也可能一个都没有。

你来试试：如果改成抓住上边缘，把照片拉到原来的 3 倍高，宽度不动，A 的特征值会是多少？

想继续的话，下一步可以看一种斜着拉的变形，把藏在里面的特征向量找出来；想在这张照片上多停一会儿也行。
````

</details>

<details><summary>5. 贝叶斯定理怎么理解？</summary>

````markdown
你拿到体检报告，翻到最后一页，有一项印着"阳性"：机器觉得你得了某种病。你心里一沉，去查这项检查准不准，看到一句话："真有这个病的人，四个里能查出三个。"

于是你想：那我有 75% 的可能是病了？

先别急。把和你一起做检查的 100 个人都画出来（数字是我编的，为了好算）：

```
# # # x ! ! ! ! ! !
! ! ! ! ! ! . . . .
. . . . . . . . . .
. . . . . . . . . .
. . . . . . . . . .
. . . . . . . . . .
. . . . . . . . . .
. . . . . . . . . .
. . . . . . . . . .
. . . . . . . . . .

#   3 人，有病，报了阳性
x   1 人，有病，没查出来
!  12 人，没病，也报了阳性
.  84 人，没病，也没报阳性
```

只看 # 和 !，手里拿着阳性报告的人都在这里。

一共 15 个，你是其中之一。这 15 个人里真有病的是 3 个，所以你真有病的可能是 3 ÷ 15，也就是 20%，不是 75%。

差在哪？"四个里查出三个"，是站在**病人**那边数的：4 个病人，3 个报了阳性。而你想知道的，得站在**拿到阳性的人**这边数。没病的人实在太多，哪怕只有一小部分被冤枉，也有 12 个，比真病人还多。

不过这张报告也不是白拿的。检查之前，你只知道 100 人里有 4 个病人，可能性是 4%；看到阳性之后，变成了 20%。从原来的判断出发，看到新线索，再算出新的判断，这个算法就叫**贝叶斯定理**。写成一行，就是刚才数人头的过程：

```
看到阳性后，真有病的可能

  = 有病的人占多少 × 病人里报阳性的占多少 ÷ 所有人里报阳性的占多少

  = 4% × 75% ÷ 15%

  = 20%
```

4% × 75% 就是那 3 个人，15% 就是那 15 个人。

这里我简化了一件事：我把你当成了这 100 人里随便抽出的一个。要是你本来就因为不舒服才去查，出发点就不该是 4%，得换成更贴近你的数再算。所以真拿到这样的报告，别直接套这个 20%，要问医生。

你来试一下：假如检查改进了，被冤枉的没病的人从 12 个减到 3 个，其他都不变。这时你拿到一张阳性报告，真有病的可能是多大？

想继续的话，下一步可以看看"再查一次，又是阳性"会怎么样；想在这张图上多待一会儿也行。
````

</details>

<details><summary>6. 王安石变法为什么失败？</summary>

````markdown
1070年开春，农民老张蹲在快见底的粮缸前算日子：离麦子熟还有两三个月。（老张是虚构的，下面的规定是真的。）

往年他只能找村里的富户老李借钱，利息高的时候，借一千文，收成后差不多要还两千。今年县里贴出告示：官府也借钱，春天借一千，夏收后还一千二。法令还写明：自愿来借，不许强迫。

对老张来说，这是好事。奇怪的是，没过多久，不缺钱的老李也被要求去借，还得付利息。

坐到县官的椅子上，就看得懂了。上面派人下来推行，钱放得多，算办事得力；放出去的钱又必须连本带利收回来。可最想借的老张，恰恰最可能还不上。于是县官做了两件对他自己很合理的事：让十来户人家编成一组，互相担保，把老李这样的人拉进来兜底；再让老李自己也借一笔，他肯定还得起。当时河北的放贷办法里，最穷的人家最多借一千五百文，最富的能借一万五千文。

```
      1  朝廷：想帮老张，也想让国库多一笔收入
      |
      v
      2  派下来的官员：钱放得越多，越显得能干
      |
      v
      3  县官：要放得多，又要收得回
      |
      v
      4  老李：不想借也得借，还要替老张担保
      |
      v
      5  上报的数字很漂亮，却看不出谁是被迫的
```

从上往下看：“自愿”两个字，是在第2步到第4步之间丢掉的，而中间没有哪个人非得是坏人。

这项官府贷款，就是王安石变法里争议最大的一条，叫**青苗法**。把任务一层层压下去、最后按户硬派，叫**摊派**。一个本意是救急的办法，到了村里就可能变成一笔新负担，反对的人也越来越多。

这只是失败的原因之一。变法有十来项，各地执行得也不一样；关于强迫借钱的记载，很多又出自反对者之手。朝中的激烈争斗、过于依赖皇帝一人的支持，也都很要紧：1085年支持变法的宋神宗去世，新法一年左右就大多被废。不过国库确实充实过，有些新法后来又恢复了，所以算不算“彻底失败”，史学家至今有分歧。

考你一个小问题：如果只能改动图里的一步，让老李不必再借这笔钱，你会改哪一步？

想继续的话，下一段我们坐到宋神宗的位置上，看看他为什么这么急着用钱；也可以先留在这个村子里，把没想通的地方聊清楚。
````

</details>

<details><summary>7. explain gradient descent</summary>

````markdown
You're walking to a friend's place, 1 km away. Your phone says 20 minutes. You ring the bell after 12.

Suppose the app behind that estimate stores a single number, its guess at how many minutes you take per km. (I've made this app very simple, with easy numbers.) Now it knows 20 was wrong. Which way should it move the number, and how far?

First it needs a score for how wrong it was. It missed by 8 minutes, and it multiplies the miss by itself, so big misses count extra: 8 × 8 = 64. Here is that score for every guess it could have made:

```
how wrong
  64 |  .                                               1
     |   ..                                           ..
  48 |     ..                                       ..
     |       .                                     .
  32 |        ...                               ...
     |           ..                           ..
  16 |             ...                     .2.
     |                ....            3....
   0 |                    .........4...
     +-----------------------------------------------------
        4     6     8     10    12    14    16    18    20
                      guess (minutes per km)
```

Follow 1, 2, 3, 4: the guess walks down into the valley, and its steps get shorter.

The app never sees this drawing. It only checks the ground right beside it. A guess of 19 would have scored 49, and 21 would have scored 81. That is a climb of 32 across 2 minutes, or 16 for each minute added. So uphill is to the right, and the app should go left.

How far? Let's have it move a quarter of that steepness: 16 ÷ 4 = 4 minutes. The new guess is 16. Then it checks the ground again, and repeats:

| | guess | how wrong | steepness | next step |
|---|---|---|---|---|
| 1 | 20 | 64 | 16 | 4 left |
| 2 | 16 | 16 | 8 | 2 left |
| 3 | 14 | 4 | 4 | 1 left |
| 4 | 13 | 1 | 2 | 0.5 left |

Nobody told it to slow down. The ground gets flatter near the bottom, so a quarter of the steepness becomes a smaller step.

That steepness, together with which way is up, is called the **gradient**. Stepping against it again and again is **gradient descent**:

new guess = old guess − ¼ × gradient

My version leaves out something important. With one number and one walk, the app could have jumped straight to 12. The method earns its keep when there are millions of numbers to adjust at once, as in the AI behind a chatbot, and no such shortcut exists. A landscape that big can also have many dips, so the place where you stop may not be the lowest one.

Try this: suppose the app had started with a guess of 8 instead of 20. Using the same rule, what would its next guess be?

If you'd like to go on, next we can see what happens when it takes much bigger steps than a quarter. Or we can stay with this valley a bit longer.
````

</details>

<details><summary>8. 我是 ML 工程师，一句话说清 KV cache</summary>

```markdown
KV cache 就是在自回归解码时，把每层 attention 里历史 token 已经算好的 K、V 存下来（因果 mask 保证它们不会再变），这样每步只需为新 token 算一次 Q、K、V 并与缓存做 attention，省掉对整个前缀的重复前向计算，代价是显存随 batch × 序列长度 × 层数 × KV 头数 × 每头维度线性增长。
```

</details>

<details><summary>9. 帮我写个快排</summary>

````markdown
你没指定语言，我用 Python 写了一个原地排序的版本：

```python
import random


def quicksort(arr, lo=0, hi=None):
    """原地升序排序，直接修改 arr。"""
    if hi is None:
        hi = len(arr) - 1

    while lo < hi:
        pivot = arr[random.randint(lo, hi)]
        i, j = lo, hi
        while i <= j:
            while arr[i] < pivot:
                i += 1
            while arr[j] > pivot:
                j -= 1
            if i <= j:
                arr[i], arr[j] = arr[j], arr[i]
                i += 1
                j -= 1

        # 递归处理较短的一段，较长的一段留给循环
        if j - lo < hi - i:
            quicksort(arr, lo, j)
            lo = i
        else:
            quicksort(arr, i, hi)
            hi = j


if __name__ == "__main__":
    nums = [5, 2, 9, 1, 5, 6, -3, 0]
    quicksort(nums)
    print(nums)  # [-3, 0, 1, 2, 5, 5, 6, 9]
```

- **时间**：平均 O(n log n)，最坏 O(n²)。基准是随机选的，所以已经有序的数组不会固定触发最坏情况；大量重复元素也能正常处理。
- **空间**：只递归较短的一段，栈深度不超过 O(log n)。
- **稳定性**：不稳定，相等元素的先后顺序可能改变。

如果只想要一个短的、好记的写法，可以用这个，代价是每层都要新建列表：

```python
def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    return (
        quicksort([x for x in arr if x < pivot])
        + [x for x in arr if x == pivot]
        + quicksort([x for x in arr if x > pivot])
    )
```

实际项目里直接用内置的 `sorted()` 或 `list.sort()` 就好，更快，而且是稳定排序。需要 C++、Java、JavaScript 等其他语言的版本，告诉我一声。
````

</details>

<details><summary>10. How does YouTube figure out what I want to watch?</summary>

````markdown
Your kitchen tap is dripping, so you open YouTube and look up how to fix it. Beside the video there's a thumbnail of a rusty knife being restored. You click. Then you watch someone make a hammer from scratch. It's midnight.

Next morning, the top of your home page is a man bringing an old axe back to life. You never searched for axes. You never pressed "like" on anything. So what gave you away?

You did leave something behind. While you watched, YouTube was keeping a record, something like this:

```
video                        you watched
How to fix a dripping tap     1:40 of  9:00
Rusty knife restored         11:10 of 12:00
Hammer made from scratch     14:30 of 15:00
```

You typed nothing about knives, but staying for eleven minutes out of twelve is a strong hint that you wanted to be there.

That tells YouTube about last night. To guess about the axe, which you haven't seen yet, it needs other people. Millions of them leave records too, and some look a lot like yours (these viewers are invented, to show the idea):

```
            knife        hammer       axe
You         finished     finished     ?
Viewer A    finished     finished     finished
Viewer B    finished     finished     finished
Viewer C    quit early   quit early   quit early
```

Look at the question mark, then at the rows that match yours. People who stayed for the knife and the hammer tended to stay for the axe as well, so the axe goes on your home page. Nothing in this step needs to know what an axe is, or why you enjoy watching rust come off. Using many people's behaviour to fill in one person's blank is called **collaborative filtering**.

And then it's your move again. Watch the axe video or scroll past it, and that becomes part of your record too, which shifts the next guess.

I've simplified this. YouTube doesn't look up your lookalikes one by one in a neat table. It trains software on enormous numbers of these records to predict what each person will watch and enjoy. It also counts other things, such as searches, likes, "Not interested" taps and survey answers.

Here's one to try. Suppose you stopped the tap video at 1:40 because it had already solved your problem, and you were delighted. Going only by that row, what would YouTube probably guess about you and plumbing videos?

If you'd like to keep going, next we can look at how it gets from a gigantic pile of videos down to the handful on your home page. Or we can stay with this part a little longer.
````

</details>

<details><summary>11. Why do we have seasons?</summary>

```markdown
Picture yourself in Madrid or New York on a sunny day in late June. You step outside when the Sun is at its highest and look down. Your shadow is a stub, about half a metre long. Come back to the same spot in late December, again when the Sun is at its highest, and your shadow stretches over 3 metres, about twice your height. Same you, same Sun, same place. And now you need a coat.

The natural guess is that Earth is closer to the Sun in summer. But Earth is actually closest in early January, in the middle of your winter. So distance can't be what's doing it. The shadow is the better clue: in December the sunlight reaches you at a low slant.

Here is what the slant does to a beam of sunlight 1 metre wide.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 250" width="100%" role="img" aria-label="The same beam of sunlight lands on about 1 metre of ground in June and about 2.2 metres in December" font-family="sans-serif" font-size="14">
  <rect width="680" height="250" rx="8" fill="#ffffff"/>
  <text x="30" y="26" font-weight="bold" fill="#222">June</text>
  <text x="340" y="26" font-weight="bold" fill="#222">December</text>
  <polygon points="100,200 162.6,200 203.2,63.8 145.7,46.7" fill="#ffd54f"/>
  <polygon points="360,200 494,200 583.6,155.1 556.7,101.5" fill="#ffd54f"/>
  <line x1="145.7" y1="46.7" x2="203.2" y2="63.8" stroke="#b26a00" stroke-width="3"/>
  <line x1="556.7" y1="101.5" x2="583.6" y2="155.1" stroke="#b26a00" stroke-width="3"/>
  <text x="212" y="56" fill="#222">1 m wide</text>
  <text x="590" y="130" fill="#222">1 m wide</text>
  <line x1="30" y1="200" x2="300" y2="200" stroke="#777" stroke-width="2"/>
  <line x1="340" y1="200" x2="650" y2="200" stroke="#777" stroke-width="2"/>
  <line x1="100" y1="202" x2="162.6" y2="202" stroke="#c62828" stroke-width="6"/>
  <line x1="360" y1="202" x2="494" y2="202" stroke="#c62828" stroke-width="6"/>
  <text x="131" y="228" text-anchor="middle" fill="#222">about 1 m of ground</text>
  <text x="427" y="228" text-anchor="middle" fill="#222">about 2.2 m of ground</text>
</svg>

Look at the red strips. The two beams carry the same light, but December's is smeared over more than twice as much ground, so each patch gets less than half as much. Less light landing means less warming. The December Sun is also up for only about 9 hours, against about 15 in June, so the weaker heating stops sooner too.

Why does the Sun sit lower in December? Earth spins like a top that leans a little, about 23 degrees from upright. As it travels around the Sun, it keeps leaning the same way.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 230" width="100%" role="img" aria-label="Earth in June on the left of the Sun with its north end leaning toward the Sun, and in December on the right with its north end leaning away" font-family="sans-serif" font-size="14">
  <rect width="680" height="230" rx="8" fill="#ffffff"/>
  <circle cx="340" cy="120" r="42" fill="#ffc107"/>
  <text x="340" y="125" text-anchor="middle" fill="#222">Sun</text>
  <circle cx="120" cy="120" r="45" fill="#90caf9"/>
  <path d="M120,75 A45,45 0 0 0 120,165 Z" fill="#37577a"/>
  <circle cx="560" cy="120" r="45" fill="#90caf9"/>
  <path d="M560,75 A45,45 0 0 1 560,165 Z" fill="#37577a"/>
  <line x1="95.4" y1="176.9" x2="144.6" y2="63.1" stroke="#222" stroke-width="2"/>
  <line x1="535.4" y1="176.9" x2="584.6" y2="63.1" stroke="#222" stroke-width="2"/>
  <line x1="78.7" y1="102.1" x2="161.3" y2="137.9" stroke="#fff" stroke-width="1.5" stroke-dasharray="4 3"/>
  <line x1="518.7" y1="102.1" x2="601.3" y2="137.9" stroke="#fff" stroke-width="1.5" stroke-dasharray="4 3"/>
  <line x1="298" y1="107.1" x2="178" y2="107.1" stroke="#e69500" stroke-width="2.5"/>
  <polygon points="169,107.1 180,102 180,112.2" fill="#e69500"/>
  <line x1="356" y1="79.8" x2="524" y2="79.8" stroke="#e69500" stroke-width="2.5"/>
  <polygon points="534,79.8 523,74.7 523,84.9" fill="#e69500"/>
  <circle cx="163.1" cy="107.1" r="5" fill="#c62828"/>
  <circle cx="539.8" cy="79.8" r="5" fill="#c62828"/>
  <text x="174" y="96" fill="#c62828">you</text>
  <text x="530" y="68" text-anchor="end" fill="#c62828">you</text>
  <text x="144" y="54" text-anchor="middle" fill="#222">North Pole</text>
  <text x="586" y="54" text-anchor="middle" fill="#222">North Pole</text>
  <text x="120" y="208" text-anchor="middle" font-weight="bold" fill="#222">June</text>
  <text x="560" y="208" text-anchor="middle" font-weight="bold" fill="#222">December</text>
  <text x="340" y="208" text-anchor="middle" fill="#666">not to scale; dashed line = equator</text>
</svg>

Follow the black line through each Earth: it leans to the right both times. In June that tips your part of the world toward the Sun, so light hits you almost straight on. Half a year later Earth is on the other side, the same lean tips you away, and the light only skims in. That lean is called Earth's **axial tilt**, and it is why there are seasons.

One thing this simple version gets wrong: it suggests the hottest day should be the one with the highest Sun, around 21 June. In most places the real heat arrives weeks later.

Now try this: a friend lives as far south of the equator as you live north of it. She steps outside in late December, when her Sun is at its highest. Is her shadow short or long?

Have a guess, and then we can look at why the heat runs late, or stay with this picture a bit longer.
```

</details>

<details><summary>12. 我下周要给产品和运营同事讲我们的"AI 自动回复客服工单"项目：AI 先写草稿，客服审核修改后才发出去，修改记录会用来改进提示词。帮我准备一下怎么讲</summary>

````markdown
下周开讲，第一句就让同事坐到客服的椅子上。下面这段可以直接照着念，两分钟左右。工单内容和退换规定是我编的，【】里的信息我不知道，都请换成你们自己的。

---

**【屏幕：一条工单，下面是 AI 写好的草稿】**

早上九点，你坐在客服的位子上，屏幕上弹出一条工单："耳机左边没声音了，买了十天，能退吗？"

你还没动手，回复框里已经有了一段话："很抱歉，您的订单已超过七天，无法退货。"

语气很客气，可是答错了。七天说的是"不喜欢想退"，东西坏了是另一条规定。于是你删掉这句，改成"质量问题十五天内可以换新，运费我们出"，然后点发送。到这时，客户才收到回复。前面那段草稿，他从头到尾没见过。

这位客户的事解决了。可是明天再来一个耳机坏了的人，AI 还会写错吗？

**【屏幕：换成这条记录】**

你点发送的时候，系统留下了这样一条记录：

```
客户问：  左边没声音，买了十天，能退吗
AI 写的： 超过七天，无法退货
你发的：  质量问题十五天内可以换新，运费我们出
```

光有这一条，明天的草稿不会变。要等【谁，多久一次】把攒下的记录摊开来看，发现好几位客服都在改同一个地方：东西坏了，AI 却按"不喜欢想退"来答。

AI 每次动笔之前，都会先读一份我们写给它的说明。找到了问题，就在说明里补一句："客户说东西坏了，按质量问题的规定回答。"下一个耳机坏了的人来问，AI 读到这句，草稿就更可能写对。这份说明，就叫**提示词**。

**【屏幕：换成这张图】**

```
      1  客户发来问题
      |
      v
 +--> 2  AI 读提示词，写草稿
 |    |
 |    v
 |    3  客服修改，点发送，客户收到
 |    |
 |    v
 |    4  草稿和发出的版本，存成一条记录
 |    |
 |    v
 +--- 5  同事翻看记录，给提示词补一句
```

大家看左边那条往回走的线：客服今天改的字，就是沿着它影响到以后的草稿的。

有一点容易误会：AI 并没有自己"越用越聪明"，变的是那份提示词。而且记录只写着你改了什么，没写你为什么改，原因得靠人去判断。

最后请大家猜一猜：如果那天特别忙，你没细看，直接把写错的草稿发了出去，这条记录会长什么样？

---

问完先停几秒，让他们自己说，这个问题很容易引出讨论。

上台前，请跟做项目的同事核对两件事：记录里实际存了哪几项；提示词是由人来改，还是由程序自动改。如果是自动改，第 5 步和"靠人去判断"那句要跟着调整。

后面可以再走四站：

1. **分工**：哪些工单交给 AI 起草，哪些一开始就该由人来写
2. **把关**：从一堆修改记录到一句新的提示词，中间谁来定
3. **效果**：拿什么判断草稿有没有变好【你们手上的数据】
4. **配合**：需要产品和运营各做些什么

你想让我接着写第一站，还是先发一条真实工单过来（记得去掉客户信息），我把开场换成你们自己的例子？
````

</details>

<details><summary>13. 直接给定义就行：什么是 p 值</summary>

```markdown
**p 值**：在原假设（H₀）及检验所用的模型假定成立的前提下，检验统计量取到当前观测值、或比它更极端的值的概率。

以右侧检验为例：p = P(T ≥ t_obs | H₀)，其中 T 是检验统计量，t_obs 是它在你这份数据上的取值。“更极端”指的是更偏离 H₀ 的方向，由备择假设决定；双侧检验要把两个方向都算进去。

p 值不是“H₀ 为真的概率”，也不表示效应有多大。
```

</details>
