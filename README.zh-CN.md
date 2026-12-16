# human-first-explainer

一个给 Claude 用的 skill：讲东西的时候先讲人，再讲概念。

[English](README.md)

让 AI 教你点什么，它通常从定义开始。你只好先记住一个空名词，一路看完四个小标题和一串列表，才知道它是干什么用的。这个 skill 把顺序反过来：先从一件你能想象自己在做的事开始，你注意到哪里有点怪，然后看到背后实际发生了什么。名词最后才出现，这时你已经知道它指的是什么了。

## 前后对比

提问是“RLHF 是怎么从人的偏好里学习的？”。两段开头来自同一个模型，这里有删节，[完整对比](skills/human-first-explainer/examples/rlhf.zh-CN.md)一字未改。

**没有用 skill**

> RLHF（Reinforcement Learning from Human Feedback，基于人类反馈的强化学习）的核心思路是：“什么是好回答”很难写成公式，但人很容易判断两个回答哪个更好。[……]
>
> | 阶段 | 输入 | 产出 |
> |---|---|---|
> | 1. 监督微调（SFT） | 人写的示范回答 | 一个基本会听指令的模型 |
> | 2. 训练奖励模型（RM） | 人对多个回答的偏好比较 | 一个能给回答打分的模型 |
> | 3. 强化学习 | 奖励模型的分数 | 更符合人类偏好的模型 |

**用了 skill**

> 假设你今天的工作是坐在电脑前点按钮。屏幕上方是一个问题："想提前退租，怎么跟房东说？"下面并排放着两个回答，都是同一个聊天模型写的。左边是一段可以直接发出去的微信，右边讲了一通租房合同的道理。问你：哪个更好？你点了左边。
>
> 下一题马上弹出来。没人问你为什么选左边，也没人让你写一个标准答案。就这么一下，机器能学到什么？
>
> 先看你那一下留下了什么。系统里多了一行记录，大概是这样：
>
> ```
> 问题：想提前退租，怎么跟房东说？
> 选中：房东您好，我因为工作调动，想……
> 没选：根据租房合同的一般原则，租客……
> ```

另外两组完整对比：[特征值和特征向量](skills/human-first-explainer/examples/eigenvectors.zh-CN.md)，[gradient descent（英文）](skills/human-first-explainer/examples/gradient-descent.en.md)。

## 它会怎么讲

- **技术系统**：先讲你打了什么字、屏幕上出现了什么，再给你看背后那条消息或那行记录。
- **有人参与的系统**（RLHF、推荐、人工审核）：跟着人的动作走。人想要什么，在哪一步介入，那一下点击变成了什么数据，最后改变了什么。
- **数学和理科**：先是生活里的场景和一张图，再算真实的数字，最后才是公式。
- **历史和文科**：从一个具体的人的一年讲起，配时间线、地图或关系图。

每次只讲一小块，说清楚比喻或简化在哪里不成立，最后留一个检查问题，要不要继续由你决定。

如果你本来就懂，或者只想要定义，直接说就行，比如“直接给定义”“我是 ML 工程师，一句话说清”，它会给你精简的回答。写代码、改 bug、查一个命令这类请求，按设计不会触发它。

你用什么语言提问，它就用什么语言回答。

## 安装

**Claude Code，用插件方式**

```
/plugin marketplace add cupidryan2-art/human-first-explainer
/plugin install human-first-explainer@human-first-explainer
```

**Claude Code，手动复制**

```bash
git clone https://github.com/cupidryan2-art/human-first-explainer.git
mkdir -p ~/.claude/skills
cp -r human-first-explainer/skills/human-first-explainer ~/.claude/skills/
```

**Claude 网页版或桌面 app**

从[最新 release](https://github.com/cupidryan2-art/human-first-explainer/releases/latest) 下载 `human-first-explainer.zip`，在设置的 Skills 里上传。

装好以后，问一句“讲讲 RLHF”就可以试。也可以直接点名调用：`/human-first-explainer`；用插件方式安装的，是 `/human-first-explainer:human-first-explainer`。

## 怎么测的

一共 13 道题，每道题由一个只看得到这个 skill 的子 agent 回答，再由另外两个子 agent 按[八条标准](evals/rubric.md)分别打分。

| | 通过的条目 | 全部通过的回答 |
|---|---|---|
| 同一个模型，不用 skill（5 道题，一个评分员） | 4 / 31 | 0 / 5 |
| 第 1 轮 | 61 / 64 | 10 / 13 |
| 第 2 轮 | 63 / 64 | 12 / 13 |
| 第 3 轮，也就是发布的版本 | 63 / 64 | 12 / 13 |
| 最后一次修改之后才写的 3 道新题 | 18 / 18 | 3 / 3 |

每一轮里，两个评分员的总分都相同。另外单独测了 Claude 会不会自己选用这个 skill，22 条请求全部判断正确。

这些数字说明不了的事：

- 这套标准描述的就是本 skill 的讲法，所以普通回答大多通不过，这不代表它们不准确或没有用。
- skill、回答和打分都出自 Claude，没有找真人学习者测试过。
- 还没通过的那一条：让它帮你写讲稿的时候，它往往不会说明这个简化过的故事漏掉了什么。
- 故事讲得顺，不等于事实都对。第 3 轮讲疫苗的回答每条都通过了，但两个评分员都指出它最主要的因果说法有问题。重要的内容请自己核实。

每一份回答、分数和评语都在 [evals/results](evals/results) 里。

## 仓库里有什么

```
skills/human-first-explainer/
  SKILL.md           核心流程
  references/        按题材分的讲法，外加一份画图指南，用到时才读
  examples/          完整的前后对比
evals/               测试题、评分标准、触发测试、每一轮的结果
scripts/validate.py  结构检查，每次 push 也会自动跑
.claude-plugin/      让这个仓库可以当作插件安装
```

改了 skill 以后，跑一下 `python3 scripts/validate.py`，只需要 Python 3。

## 许可证

[MIT](LICENSE)
