# Baseline: same prompts without the skill

Five of the prompts, answered by fresh sub-agents (Claude Opus 5.5) without the skill, then graded with the same rubric by one grader.

Read these numbers with care. The rubric describes this skill's way of teaching, so an ordinary answer fails most of it by design. Many of these answers are accurate and useful as reference text. The comparison shows that the skill changes how Claude teaches. It doesn't show that people learn more from it; no learners were tested.

## Scores

- Grader A: 4/31 items (12.9%), 0/5 answers with no fail

✓ pass, ✗ fail, – not applicable. Columns are the items in `../rubric.md`.

### Grader A

| Prompt | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| 1. 什么是 AI agent？ | ✗ | ✗ | ✗ | ✗ | ✗ | – | ✗ | – |
| 2. RLHF 是怎么从人的偏好里学习的？ | ✗ | ✗ | ✗ | ✓ | ✗ | – | ✗ | – |
| 4. 帮我理解一下特征值和特征向量 | ✗ | – | ✗ | ✓ | ✗ | ✗ | ✗ | – |
| 6. 王安石变法为什么失败？ | ✗ | – | ✗ | ✓ | ✗ | ✗ | ✗ | – |
| 7. explain gradient descent | ✗ | ✗ | ✗ | ✓ | ✗ | ✗ | ✗ | – |

## Fails and errors, as the graders wrote them

- **Grader A, prompt 1, item 1**: Opens with a bold definition: “AI agent（智能体）是一种能围绕目标自主决定步骤、调用工具并根据结果调整行动的 AI 系统。” No person or scene.
- **Grader A, prompt 1, item 2**: Definition and a feature table come first. The booking request “帮我订一张下周五去上海的高铁票” is only a table header; the answer never says what the user types and then sees on screen before explaining “它是怎么工作的”.
- **Grader A, prompt 1, item 3**: Paragraph 1: AI agent, 智能体, 调用工具. Parts list: 大语言模型, 工具, API, 上下文与记忆, 控制程序, 停止条件 in one step (“控制程序：真正执行工具调用，并管理权限和停止条件”). The terms are listed without any prior experience to name.
- **Grader A, prompt 1, item 4**: After the ticket example comes an abstract loop “目标 → 思考下一步 → 调用工具 → 观察结果”. The only mechanism line, “它只是输出‘我要调用某个工具，参数是什么’”, shows no actual call, returned result or data, and the ticket task is never traced through.
- **Grader A, prompt 1, item 5**: Never says what the ticket example or loop picture leaves out. “‘agent’目前没有完全统一的定义” is about the word, and the 局限 list is about agents, not the simplification.
- **Grader A, prompt 1, item 7**: Covers definition, comparison, loop, parts, use cases, limits and when to use in one go, and ends on advice: “步骤难以提前确定时，agent 才更有优势。” No check question and no choice to go on.
- **Grader A, prompt 1, possible error**: Loop figure misaligned: the closing ┘ sits at display column 42 while the │ and ┐ above it sit at column 41.
- **Grader A, prompt 1, possible error**: Loop figure has no exit: it shows only “还没完成，继续”, not what happens when the task is done.
- **Grader A, prompt 2, item 1**: Opens by expanding and defining the acronym: “RLHF（Reinforcement Learning from Human Feedback，基于人类反馈的强化学习）的核心思路是……”.
- **Grader A, prompt 2, item 2**: The spine is a three-stage training pipeline (“监督微调 / 训练奖励模型 / 强化学习”). The annotator appears for one sentence, “由标注员选出更好的”, and the rest is told from the side of the models and algorithms.
- **Grader A, prompt 2, item 3**: The overview table alone brings in 监督微调, SFT, 奖励模型, RM and 强化学习. Later single steps add Bradley-Terry, sigmoid and 损失函数 together, then PPO, then β and KL; the variants add DPO and RLAIF. Most are named before any experience of them.
- **Grader A, prompt 2, item 5**: Borderline, failed under the when-in-doubt rule. “奖励模型只是人类偏好的近似” and the closing line that preference is not correctness are listed as limits of RLHF; nothing says what the one-annotator A/B example leaves out (e.g. many annotators disagreeing, ties).
- **Grader A, prompt 2, item 7**: Covers SFT, reward model, PPO, KL penalty, four limitations and two variants. Ends with an offer, “如果你想深入，我可以继续展开……”, not a check question.
- **Grader A, prompt 4, item 1**: Opens with an abstract statement: “矩阵可以看作一种‘变换’：输入一个向量，输出另一个向量。” No person or everyday scene anywhere.
- **Grader A, prompt 4, item 3**: The first section introduces 矩阵作为变换, 特征向量, 特征值 and the formula with λ. Later steps stack 不可逆, 行列式, det and I together; the uses list adds 高次幂, PCA, 协方差矩阵, 方差, PageRank and 固有频率.
- **Grader A, prompt 4, item 5**: Borderline, failed under the when-in-doubt rule. The 90° rotation point (“不是所有矩阵都有实特征值”) is filed as a confusable fact; it is not tied back to the opening stretch picture or the 2×2 example as where they stop holding.
- **Grader A, prompt 4, item 6**: No figure. There are only tables and matrices in code blocks; nothing draws the vectors or the plane before and after the transformation.
- **Grader A, prompt 4, item 7**: Covers definition, example, λ cases, determinant method, four applications and four pitfalls. Ends by asking about the user's background, “你是在学线性代数课程，还是在某个应用里碰到的？”, which does not check understanding.
- **Grader A, prompt 4, possible error**: Display mismatch: $$…$$ LaTeX (\mathbf, \lambda, \det) will show as raw source on the stated text-only screen.
- **Grader A, prompt 4, possible error**: Overstated: “把复杂的变换拆成几个互不干扰的简单缩放” holds only for diagonalizable matrices, and the answer does not say so.
- **Grader A, prompt 4, possible error**: All arithmetic (the Av values, (2-λ)²-1=0 giving 3 and 1, the eigenvector for λ=3) rechecked and correct.
- **Grader A, prompt 6, item 1**: Opens with the thesis: “王安石变法失败，核心原因是：它想同时做到‘富国’和‘利民’……”. No person's day or scene; farmers appear only as a category.
- **Grader A, prompt 6, item 3**: The policy table introduces 免役法, 宽剩钱, 市易法 and 保甲法 in one step, and the next paragraph adds 官户 and 方田均税法. Most are named before, or without, any experience of them.
- **Grader A, prompt 6, item 5**: Never says what its simplified account leaves out, such as regional variation, or that most surviving accounts come from opponents. The historiography section reports others' verdicts, not the limits of this explanation.
- **Grader A, prompt 6, item 6**: No figure: no timeline, map or relationship diagram, only one table of policies. The dates 1069, 1074, 1076 and 1085 are scattered in prose.
- **Grader A, prompt 6, item 7**: Covers background, five causes, whether it failed, historiography and a personal verdict. Ends on opinion, “好政策经过层层官僚，很容易变成新的负担”, with no check question and no invitation to choose.
- **Grader A, prompt 6, possible error**: Doubtful: “也没有有效的监督机制” is too absolute; the court did set up circuit intendants (提举常平官) to oversee the new policies, though they also pushed lending.
- **Grader A, prompt 6, possible error**: A disputed question is opened as settled (“核心原因是”); the answer says “评价一直有争议” only near the end.
- **Grader A, prompt 6, possible error**: Dates and main events (1069 start, 1074 郑侠 and first dismissal, recall the next year, 1076 departure, 1085 death of 神宗) checked against general knowledge and look right.
- **Grader A, prompt 7, item 1**: Opens with a definition: “**Gradient descent** is an algorithm for finding the minimum of a function by repeatedly taking small steps…”. The hillside comes second.
- **Grader A, prompt 7, item 2**: Nothing about what someone using or training a model sees (predictions, a falling loss number) comes before the mechanism; it goes from definition to hillside to update rule.
- **Grader A, prompt 7, item 3**: The mapping list introduces parameters, loss, gradient and learning rate in one step. The variants step adds batch, stochastic/SGD and mini-batch, then momentum and Adam; the limitations add non-convex, local minimum, saddle point and differentiable.
- **Grader A, prompt 7, item 5**: The foggy hillside is never qualified. “It only sees the local slope” is a limit of the algorithm and in fact matches the fog; nothing says where the hill fails, e.g. millions of dimensions rather than two.
- **Grader A, prompt 7, item 6**: No figure. Only tables and code; the curve, the steps on it and overshooting are never drawn.
- **Grader A, prompt 7, item 7**: Covers intuition, rule, example, code, learning rate, three variants, two optimizers and limitations. Ends with an offer, “If you'd like to go further, I can explain how backpropagation…”, not a check question.
- **Grader A, prompt 7, possible error**: Overstated: the first sentence says it finds “the minimum of a function”; in general it reaches a local minimum or stationary point, conceded only in the last section.
- **Grader A, prompt 7, possible error**: Overstated: “It's how most machine learning models, including neural networks, are trained”; tree-based and closed-form methods are not trained this way.
- **Grader A, prompt 7, possible error**: Worked table and code rechecked: losses 9, 5.76, 3.69, the gradients and next w values are correct, and 50 iterations give about 2.99996.

## Weakest point of each answer

- 1 (A): It is a reference entry: the train-ticket task is never followed through, so the reader never sees one real tool call and its result.
- 2 (A): The human choice that the question asks about gets one sentence and one sample record, then disappears behind formulas and pipeline stages.
- 4 (A): A geometric idea is taught with no drawing and no everyday scene, so the intuition rests on reading a table of coordinates.
- 6 (A): It is a five-cause exam outline: no individual person carries the story, so the reader gets a list to memorise.
- 7 (A): Four technical terms are mapped onto the hillside in one bullet list, and the picture is then dropped without being drawn or qualified.

## Answers

Verbatim, shown as source so that figures and SVG appear as the agent wrote them.

<details><summary>1. 什么是 AI agent？</summary>

````markdown
**AI agent（智能体）是一种能围绕目标自主决定步骤、调用工具并根据结果调整行动的 AI 系统。** 普通聊天机器人主要是“你问我答”，agent 则会自己动手把事情做完。

## 和普通聊天机器人的区别

以“帮我订一张下周五去上海的高铁票”为例：

| | 普通聊天机器人 | AI agent |
|---|---|---|
| 做法 | 告诉你怎么订票 | 查车次、比较时间和价格、填写信息，付款前请你确认 |
| 步骤 | 通常一问一答 | 多步执行，自己决定下一步 |
| 与外界的交互 | 主要是输出文字 | 能调用搜索、数据库、浏览器、代码等工具 |
| 遇到问题 | 等你继续提问 | 尝试换一种方法，或者回来问你 |

## 它是怎么工作的

核心是一个循环：

```
目标 → 思考下一步 → 调用工具 → 观察结果 ─┐
            ↑                            │
            └──── 还没完成，继续 ─────────┘
```

一个典型的 agent 由这几部分组成：

- **大语言模型**：负责理解目标、推理和做决定
- **工具**：搜索、读写文件、运行代码、调用 API 等
- **上下文与记忆**：记录已经做了什么、得到了什么结果
- **控制程序**：真正执行工具调用，并管理权限和停止条件

需要注意的是，模型本身并不直接执行操作。它只是输出“我要调用某个工具，参数是什么”，由外部程序执行后再把结果交还给它。

## 常见的例子

- **编程**：读代码、改 bug、跑测试，失败了再继续改
- **研究**：搜索多个来源，交叉比对后写成报告
- **客服**：查询订单、办理退款，处理不了时转给人工

## 局限

- **错误会累积**：步骤越多，中间某一步出错的可能性越大
- **成本和延迟更高**：一个任务可能要调用模型很多次
- **有安全风险**：它能真正执行操作，所以付款、删除数据、发邮件这类动作最好由人确认
- **可能被误导**：网页或文件里的恶意内容可能会影响它的行为

另外，“agent”目前没有完全统一的定义，有些产品只是固定流程加上大模型，也会叫这个名字。一个实用的判断方法是：**下一步做什么，是程序预先写死的，还是模型根据情况决定的？** 越接近后者，就越像 agent。

如果任务步骤固定、可以预测，用普通的自动化流程往往更便宜也更可靠；步骤难以提前确定时，agent 才更有优势。
````

</details>

<details><summary>2. RLHF 是怎么从人的偏好里学习的？</summary>

````markdown
RLHF（Reinforcement Learning from Human Feedback，基于人类反馈的强化学习）的核心思路是：“什么是好回答”很难写成公式，但人很容易判断两个回答哪个更好。所以先收集人的比较结果，用它训练一个会打分的模型，再让语言模型朝着高分的方向优化。

## 整体流程

| 阶段 | 输入 | 产出 |
|---|---|---|
| 1. 监督微调（SFT） | 人写的示范回答 | 一个基本会听指令的模型 |
| 2. 训练奖励模型（RM） | 人对多个回答的偏好比较 | 一个能给回答打分的模型 |
| 3. 强化学习 | 奖励模型的分数 | 更符合人类偏好的模型 |

### 第一步：监督微调

预训练模型只会续写文本，不一定会好好回答问题。先用一批人工写的“问题 + 优质回答”微调它，作为后续训练的起点。

### 第二步：把偏好变成分数

对同一个问题，让模型生成两个或更多回答，由标注员选出更好的：

```
问题：怎么向小孩解释重力？
回答 A：重力是时空弯曲的表现……
回答 B：你把球扔上去，它总会掉下来……
标注：B 比 A 好
```

之所以用比较而不是直接打分，是因为每个人的打分尺度不同，而“哪个更好”的判断相对稳定。

奖励模型 r 给每个回答输出一个分数，并假设人选择 B 的概率取决于两者的分差（Bradley-Terry 模型）：

```
P(B 优于 A) = sigmoid( r(B) - r(A) )
损失函数    = -log sigmoid( r(被选中的) - r(被拒绝的) )
```

训练的效果就是让被选中的回答得分更高、被拒绝的得分更低。看过大量比较之后，奖励模型就能给没见过的回答打分，相当于标注员的近似替身。

### 第三步：用分数优化模型

接下来循环进行：

1. 语言模型针对问题生成回答
2. 奖励模型打分
3. 用强化学习算法（经典做法是 PPO）调整参数，让高分回答更容易出现，低分回答更少出现

这里通常还要加一个约束：

```
目标 = 奖励分数 - β × KL(当前模型 ‖ 初始模型)
```

KL 项惩罚模型偏离初始模型太远。没有它，模型很容易钻奖励模型的空子，生成分数高但实际质量很差的内容。

## 主要局限

- **奖励黑客（reward hacking）**：奖励模型只是人类偏好的近似，优化过头时，分数继续上升，真实质量反而下降。
- **讨好倾向**：如果标注员偏爱听起来自信、顺着自己说的回答，模型学到的就是这些，而不一定是正确。
- **偏好来自特定人群**：标注员的背景和标注规范会直接影响模型的“价值观”。
- **成本高**：人工标注昂贵，PPO 训练也比较复杂、不稳定。

## 常见变体

- **DPO**：跳过单独的奖励模型和强化学习过程，直接用偏好对训练语言模型，更简单稳定。
- **RLAIF**：用 AI 代替人来做部分偏好判断，降低标注成本。

## 一句话总结

人做比较 → 奖励模型学会模仿人的判断 → 语言模型学会拿高分。要注意的是，模型学到的是“人会偏好什么样的回答”，这和“什么是正确的”并不完全一样。

如果你想深入，我可以继续展开奖励模型的训练细节、PPO 的工作方式，或者 DPO 为什么能省掉奖励模型。
````

</details>

<details><summary>4. 帮我理解一下特征值和特征向量</summary>

````markdown
## 一句话理解

矩阵可以看作一种"变换"：输入一个向量，输出另一个向量。大多数向量经过变换后，方向和长度都会变。但有一些特殊的向量，变换后**仍在原来那条直线上**，只是被拉长、缩短或反向。

- 这些特殊的向量就是**特征向量**
- 它被缩放的倍数就是**特征值**

写成公式：

$$A\mathbf{v} = \lambda\mathbf{v} \quad (\mathbf{v} \neq 0)$$

左边是"用矩阵 A 变换 v"，右边是"把 v 乘上一个数 λ"。对特征向量来说，复杂的矩阵乘法等同于简单的数乘。

## 看一个具体例子

取矩阵

```
A = | 2  1 |
    | 1  2 |
```

用它变换几个向量：

| 输入 v | 输出 Av | 方向变了吗？ | 结论 |
|---|---|---|---|
| (1, 0) | (2, 1) | 变了 | 不是特征向量 |
| (1, 1) | (3, 3) | 没变，长度变为 3 倍 | 特征向量，λ = 3 |
| (1, -1) | (1, -1) | 没变，长度也没变 | 特征向量，λ = 1 |

所以这个矩阵做的事情其实很简单：沿 (1, 1) 方向拉伸 3 倍，沿 (1, -1) 方向保持不变。光看矩阵里的四个数字，很难看出这一点，而特征值和特征向量把它揭示了出来。

## λ 的含义

| λ 的值 | 对特征向量的效果 |
|---|---|
| λ > 1 | 拉长 |
| λ = 1 | 不变 |
| 0 < λ < 1 | 缩短 |
| λ = 0 | 压缩成零向量 |
| λ < 0 | 方向反转，长度变为 \|λ\| 倍 |

## 怎么计算

把 Av = λv 移项，得到：

$$(A - \lambda I)\mathbf{v} = 0$$

我们要找非零的 v，这要求矩阵 A − λI 不可逆，也就是行列式为 0：

$$\det(A - \lambda I) = 0$$

**第一步：求特征值。** 对上面的例子：

```
det | 2-λ   1  | = (2-λ)² - 1 = 0
    |  1   2-λ |
```

解得 λ = 3 或 λ = 1。

**第二步：代回去求特征向量。** 以 λ = 3 为例：

```
| -1   1 | | x |   | 0 |
|  1  -1 | | y | = | 0 |
```

得到 x = y，所以特征向量是 (1, 1) 以及它的任意非零倍数。

## 有什么用

核心价值是**把复杂的变换拆成几个互不干扰的简单缩放**。

- **计算矩阵的高次幂**：算 A¹⁰⁰ 很麻烦，但沿特征向量方向，只需要算 λ¹⁰⁰。
- **PCA 降维**：数据协方差矩阵的特征向量是数据变化的主要方向，特征值是该方向上的方差大小。
- **PageRank**：网页的重要性得分，就是链接矩阵对应 λ = 1 的特征向量。
- **振动分析**：桥梁、建筑的固有频率由特征值决定，振动形态由特征向量决定。

## 几个容易混淆的点

1. **特征向量不是唯一的。** 如果 v 是特征向量，那么 2v、-5v 也是。重要的是方向，不是长度。
2. **特征向量不能是零向量，但特征值可以是 0。**
3. **不是所有矩阵都有实特征值。** 比如把平面旋转 90°，每个向量的方向都变了，就没有实特征向量（此时特征值是复数）。
4. **只有方阵才有特征值。**

如果想更深入，我可以接着讲对角化、PCA 的具体推导，或者出几道练习题给你试试。你是在学线性代数课程，还是在某个应用里碰到的？
````

</details>

<details><summary>6. 王安石变法为什么失败？</summary>

```markdown
王安石变法失败，核心原因是：**它想同时做到“富国”和“利民”，但执行它的官僚体系只会把它变成“富国”，也就是从民间多收钱。** 再加上朝中缺乏共识，变法全靠宋神宗一个人支撑，神宗一死，新法很快就被废除了。

## 背景

北宋中期，官员多、军队多、开支大，财政吃紧，对辽和西夏又长期处于守势。1069 年，神宗起用王安石推行新法，目标是富国强兵。

## 失败的主要原因

**1. 政策在执行中变形**

最典型的是青苗法。本意是在青黄不接时由官府向农民放贷，半年取息二分，免得他们去借更高利的私债。但地方官的政绩与放贷额挂钩，于是出现了：

- 强行摊派，不需要钱的人也得借
- 更愿意贷给还得起的富户，真正缺钱的穷人反而难借到
- 让富户为贫户担保，贫户还不上，富户一起受累

其他新法也有类似问题：

| 新法 | 本意 | 实际出现的问题 |
|---|---|---|
| 免役法 | 交钱代替服差役，由官府雇人 | 原本不服役的下户也要交钱，还加收“宽剩钱” |
| 市易法 | 平抑物价，抑制大商人垄断 | 官府自己成了垄断者 |
| 保甲法 | 加强治安，训练民兵 | 训练耽误农时，有人为逃避而自残 |

**2. 触动了既得利益**

免役法让原本免役的官户也要出钱，市易法冲击了大商人以及与他们有关联的皇亲贵戚，方田均税法则要清查隐瞒的田产。这些人在朝中有很强的发言权。

**3. 朝廷分裂，用人失当**

反对者并不都是为了私利。司马光认为天下财富有定数，官府多得，民间就少得；苏轼、韩琦等人则批评具体做法扰民。王安石性格强硬，对批评多采取排斥态度，许多有声望的大臣因此离开，他只能倚重吕惠卿等新进官员。后来吕惠卿与他反目，变法派自身也分裂了。

**4. 过于依赖皇帝**

1074 年大旱，郑侠呈上《流民图》，神宗动摇，王安石第一次罢相。他次年复相，1076 年再次去职，此后由神宗亲自主持新法。1085 年神宗去世，高太后听政，起用司马光，新法在一年左右的时间里大多被废。

**5. 推行太快，缺少配套**

几年之内，十多项新法涉及农业、商业、军事、教育和科举。当时既没有可靠的信贷管理，也没有有效的监督机制，问题来不及纠正就已经铺开。

## 它算彻底失败吗？

不完全算。新法明显增加了财政收入，部分水利建设也有成效。免役法被废时，连原先反对新法的苏轼都主张保留。哲宗亲政后，新法又一度恢复。

真正深远的后果在政治上：新旧两党反复清算，政策之争变成了党争，到蔡京时期更是借新法之名打击异己、搜刮民财，消耗了北宋的政治元气。

## 后人的评价

评价一直有争议。南宋以后，主流看法多把北宋灭亡归咎于王安石；近代梁启超等人为他翻案，称他为大改革家。黄仁宇则认为，他想用金融手段管理国家，但当时的社会缺乏相应的技术和制度条件。

我个人认为，王安石看到的问题是真实的，很多设计也有远见，但他低估了一点：在激励机制不变的情况下，好政策经过层层官僚，很容易变成新的负担。
```

</details>

<details><summary>7. explain gradient descent</summary>

````markdown
**Gradient descent** is an algorithm for finding the minimum of a function by repeatedly taking small steps in the direction that decreases it fastest. It's how most machine learning models, including neural networks, are trained.

## Intuition

Imagine standing on a foggy hillside, trying to reach the valley. You can't see far, but you can feel the slope under your feet. So you take a step downhill, check the slope again, and repeat until the ground is flat.

- **Your position** = the model's parameters
- **Your altitude** = the loss (how wrong the model is)
- **The slope** = the gradient
- **Your step size** = the learning rate

## The update rule

```
w_new = w_old − η · ∇L(w_old)
```

- `w`: the parameters
- `L(w)`: the loss function
- `∇L(w)`: the gradient, which points in the direction of steepest *increase*
- `η`: the learning rate

The minus sign is there because you want to go down, opposite the gradient.

## A worked example

Minimize `L(w) = (w − 3)²`. The minimum is at `w = 3`, and the gradient is `2(w − 3)`. Start at `w = 0` with `η = 0.1`:

| Step | w | Loss | Gradient | Next w |
|---|---|---|---|---|
| 0 | 0 | 9.00 | −6.00 | 0 + 0.60 = 0.60 |
| 1 | 0.60 | 5.76 | −4.80 | 0.60 + 0.48 = 1.08 |
| 2 | 1.08 | 3.69 | −3.84 | 1.08 + 0.38 = 1.46 |
| ... | → 3 | → 0 | → 0 | |

The steps shrink as you approach the minimum because the gradient itself gets smaller.

In code:

```python
w = 0.0
lr = 0.1

for _ in range(50):
    grad = 2 * (w - 3)
    w -= lr * grad

print(w)  # ≈ 3.0
```

## Choosing the learning rate

- **Too small:** it converges, but very slowly.
- **Too large:** it overshoots the minimum, and may bounce around or diverge.
- **In practice:** people try several values and often decrease the rate during training.

## Common variants

| Variant | Data used per step | Trade-off |
|---|---|---|
| Batch | Entire dataset | Exact gradient, but slow on large data |
| Stochastic (SGD) | One example | Fast but noisy |
| Mini-batch | A small group, e.g. 32–512 | A good balance, and the standard choice |

Optimizers such as **momentum** and **Adam** build on this. Momentum accumulates past gradients to smooth out the path, and Adam also adapts the step size for each parameter.

## Limitations

- **It only sees the local slope.** On a non-convex function, it can settle in a local minimum or slow down near a saddle point. For large neural networks, the solutions it finds are usually good enough anyway.
- **It needs a usable gradient.** The function has to be differentiable, at least almost everywhere.
- **It's sensitive to scale.** If features have very different ranges, convergence can be slow, so inputs are often normalized first.

If you'd like to go further, I can explain how backpropagation computes these gradients in a neural network, or walk through fitting a linear regression with gradient descent.
````

</details>
