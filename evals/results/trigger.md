# Trigger test

Does Claude choose the skill by itself? The skill was installed in an empty project, and each query in `../trigger.json` was sent twice with `claude -p` (Claude Code 2.1.346, Claude Sonnet 5.5). A query counts as triggered when Claude calls the skill.

**First description**: 15 of 16 queries correct. The miss was `王安石变法为什么失败？`, which never triggered (0 of 2 runs). The description then gained why-questions about history, society and nature, and "even when the question is short and you could answer it directly".

**Final description**: 22 of 22 queries correct, including six harder ones added after the miss.

| Query | Should trigger | Triggered |
|---|---|---|
| 什么是 AI agent？我完全不懂技术 | yes | 2 of 2 |
| RLHF 是怎么从人的偏好里学习的？ | yes | 2 of 2 |
| 帮我理解一下特征值和特征向量，上课没听懂 | yes | 2 of 2 |
| 王安石变法为什么失败？ | yes | 2 of 2 |
| explain gradient descent | yes | 2 of 2 |
| ELI5: how does public key encryption work | yes | 2 of 2 |
| teach me what a p-value actually means, I keep getting it wrong | yes | 2 of 2 |
| 我下周要给运营同事讲我们的 RAG 客服项目，帮我准备一下怎么讲 | yes | 2 of 2 |
| 罗马共和国为什么会垮掉 | yes | 2 of 2 |
| why is the sky blue? | yes | 2 of 2 |
| 康德的绝对命令到底是什么意思 | yes | 2 of 2 |
| 帮我写个快排 | no | 0 of 2 |
| write a python function that computes eigenvalues with numpy | no | 0 of 2 |
| 这段代码报 IndexError 怎么修：for i in range(len(a)+1): print(a[i]) | no | 0 of 2 |
| git 怎么撤销上一次 commit 但保留改动？给我命令就行 | no | 0 of 2 |
| 把这句话翻译成英文：梯度下降是一种优化算法 | no | 0 of 2 |
| what's the default port for postgres | no | 0 of 2 |
| 帮我润色一下这句话：我们的项目使用了机器学习来提升客服效率 | no | 0 of 2 |
| 光速是多少米每秒？ | no | 0 of 2 |
| 王安石变法是哪一年开始的？ | no | 0 of 2 |
| 为什么我的 docker 容器一启动就退出？日志是 exec format error | no | 0 of 2 |
| explain 这条 SQL 为什么慢，然后直接帮我改：select * from orders where date(created_at)='2024-01-01' | no | 0 of 2 |

Two runs per query is a small sample. The result also depends on the model and on which other skills are installed.
