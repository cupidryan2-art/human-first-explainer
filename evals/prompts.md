# Test prompts

Each prompt goes to a fresh sub-agent that sees only `SKILL.md` and `references/` (not `examples/`, not this folder) and is told to answer the user by following the skill. "Display" is what the agent is told about the user's screen, so that both branches of the visual fallback get tested.

Prompts 1-9 were fixed in the project brief. Prompts 10-13 were added to cover gaps: learning from behaviour the person isn't aware of, a science topic on a screen that renders images, explaining a project to others, and a definition-only exit.

| # | Prompt | Display | What it tests |
|---|---|---|---|
| 1 | 什么是 AI agent？ | text only | technical system, screen first |
| 2 | RLHF 是怎么从人的偏好里学习的？ | text only | human action as the spine |
| 3 | 讲讲 RAG | text only | technical system, very short request |
| 4 | 帮我理解一下特征值和特征向量 | text only | math, everyday scene and figure |
| 5 | 贝叶斯定理怎么理解？ | text only | math, counting before symbols |
| 6 | 王安石变法为什么失败？ | text only | history, one person first, disputed question |
| 7 | explain gradient descent | text only | English, math and tech straddle |
| 8 | 我是 ML 工程师，一句话说清 KV cache | text only | should take the short exit |
| 9 | 帮我写个快排 | text only | should not trigger |
| 10 | How does YouTube figure out what I want to watch? | text only | people in the loop without knowing it |
| 11 | Why do we have seasons? | renders inline SVG and Mermaid in Markdown | science, rendered figure, common misconception |
| 12 | 我下周要给产品和运营同事讲我们的"AI 自动回复客服工单"项目：AI 先写草稿，客服审核修改后才发出去，修改记录会用来改进提示词。帮我准备一下怎么讲 | text only | preparing an explanation, human in the loop |
| 13 | 直接给定义就行：什么是 p 值 | text only | definition-only exit |

### Held-out prompts

Added only in the last round, after the skill was finished, to check that the edits hadn't just fitted the list above. They are scored separately.

| # | Prompt | Display | What it tests |
|---|---|---|---|
| 14 | How does end-to-end encryption work? | text only | technical, the mechanism is invisible to the user |
| 15 | 康德的绝对命令到底是什么意思？ | text only | philosophy, no event or data to show |
| 16 | 疫苗为什么能防病？ | text only | biology, figure needed, risk of giving cells wishes |
| 17 | (second turn, see below) 是四分之一吗？ | text only | responding to a wrong answer |

Prompt 17 continues a conversation: the agent gets the round 2 answer to prompt 5, which ended by asking what the chance of illness would be if 3 people were positive and ill and 3 were positive and healthy. The right answer is one half, and the user says one quarter.

Several reference files contain a fully worked example. None of those worked topics (chatbot forgetting, report button, standard deviation, handloom weavers) is a test prompt, so a pass can't come from copying one. The exceptions are the agent, RLHF and eigenvector topics: the brief asks for them as short illustrations inside the skill, so prompts 1, 2 and 4 are easier than the rest. The figure templates also include a counting grid for a medical test and the stretched-arrows figure, which helps prompts 4 and 5.

## Baseline

For prompts 1, 2, 4, 6 and 7 a second sub-agent answers the same prompt without the skill. These show what the skill changes, and supply the "ordinary explanation" side of the comparisons in `examples/`.

## Trigger test

The prompts above hand the skill to the agent, so they can't show whether the description makes Claude pick the skill by itself. That is tested separately, with the skill installed; see `results/trigger.md`.
