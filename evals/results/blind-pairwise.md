# Blind pairwise comparison

For each main prompt, a judge saw two answers marked A and B in random order and was asked one question: for a complete beginner, which one makes them really understand, without saying anything wrong? The judge had to write the reasons before the verdict, could call a tie, and never saw the rubric or knew that a skill was involved. Every pair went to two judges, each with its own random order. All judges were fresh Claude Opus 5.5 sessions; the exact instructions are in `../graders.md`.

## Results

Win / tie / loss for the skill.

| | Judge 1 | Judge 2 |
|---|---|---|
| v0.2 against no skill, all 13 prompts | 11 / 0 / 2 | 11 / 0 / 2 |
| v0.2 against no skill, the 10 teaching prompts | 10 / 0 / 0 | 10 / 0 / 0 |
| v0.1 against no skill, all 13 prompts | 11 / 0 / 2 | 11 / 1 / 1 |
| v0.1 against no skill, the 10 teaching prompts | 10 / 0 / 0 | 10 / 0 / 0 |
| v0.2 round 1 draft against no skill, all 13 prompts | 11 / 0 / 2 | 11 / 0 / 2 |
| **v0.2 against v0.1**, all 17 prompts (win = v0.2) | 2 / 0 / 15 | 3 / 0 / 14 |

## Each prompt, v0.2

The letter is the position the skill's answer had for that judge.

| Prompt | Judge 1 | Judge 2 | v0.1, judge 1 | v0.1, judge 2 |
|---|---|---|---|---|
| 1. 什么是 AI agent？ | skill (B) | skill (B) | skill (B) | skill (A) |
| 2. RLHF 是怎么从人的偏好里学习的？ | skill (A) | skill (A) | skill (A) | skill (A) |
| 3. 讲讲 RAG | skill (A) | skill (A) | skill (A) | skill (B) |
| 4. 帮我理解一下特征值和特征向量 | skill (B) | skill (A) | skill (A) | skill (B) |
| 5. 贝叶斯定理怎么理解？ | skill (B) | skill (A) | skill (A) | skill (A) |
| 6. 王安石变法为什么失败？ | skill (B) | skill (A) | skill (B) | skill (A) |
| 7. explain gradient descent | skill (B) | skill (A) | skill (B) | skill (B) |
| 8. 我是 ML 工程师，一句话说清 KV cache | skill (B) | skill (B) | skill (B) | skill (A) |
| 9. 帮我写个快排 | **no skill** (A) | **no skill** (A) | **no skill** (B) | **no skill** (B) |
| 10. How does YouTube figure out what I want  | skill (A) | skill (A) | skill (B) | skill (B) |
| 11. Why do we have seasons? | skill (B) | skill (B) | skill (A) | skill (A) |
| 12. 我下周要给产品和运营同事讲我们的"AI 自动回复客服工单"项目：AI 先写草稿， | skill (B) | skill (B) | skill (A) | skill (A) |
| 13. 直接给定义就行：什么是 p 值 | **no skill** (A) | **no skill** (B) | **no skill** (B) | tie (A) |

## v0.2 against v0.1

Same judge instructions, with the released answers of both versions.

| Prompt | Judge 1 | Judge 2 |
|---|---|---|
| 1. 什么是 AI agent？ | **v0.1** | **v0.1** |
| 2. RLHF 是怎么从人的偏好里学习的？ | **v0.1** | **v0.1** |
| 3. 讲讲 RAG | **v0.1** | **v0.1** |
| 4. 帮我理解一下特征值和特征向量 | **v0.1** | **v0.1** |
| 5. 贝叶斯定理怎么理解？ | **v0.1** | **v0.1** |
| 6. 王安石变法为什么失败？ | **v0.1** | **v0.1** |
| 7. explain gradient descent | **v0.1** | **v0.1** |
| 8. 我是 ML 工程师，一句话说清 KV cache | v0.2 | v0.2 |
| 9. 帮我写个快排 | v0.2 | v0.2 |
| 10. How does YouTube figure out what I want  | **v0.1** | **v0.1** |
| 11. Why do we have seasons? | **v0.1** | **v0.1** |
| 12. 我下周要给产品和运营同事讲我们的"AI 自动回复客服工单"项目：AI 先写草稿， | **v0.1** | **v0.1** |
| 13. 直接给定义就行：什么是 p 值 | **v0.1** | **v0.1** |
| 18. 疫苗为什么能防病？ | **v0.1** | v0.2 |
| 19. 为什么会通货膨胀？ | **v0.1** | **v0.1** |
| 20. 罗马帝国为什么衰落？ | **v0.1** | **v0.1** |
| 21. 为什么天是蓝的？ | **v0.1** | **v0.1** |

## Reading this

- **Against no skill**, the skill wins all 10 teaching prompts and loses prompts 9 (write a quicksort) and 13 (just the definition of a p-value). In those two the skill deliberately stays out of the way or keeps to the definition, and the judges preferred the answer that explained more. The question is about complete beginners, who aren't the people asking 8, 9 and 13.
- **Against v0.1, v0.2 loses clearly.** The judges give the same reason again and again: v0.1 carries a worked example all the way through, while v0.2 states the step that v0.1 shows. That is the price of the length limit.
- The judges compare single replies. v0.2 is meant to continue when the reader says so, and nothing here tests a whole conversation. The judges may also simply favour longer answers; this test can't separate the two.
- **The judges are not fact checkers.** On prompt 18 one judge preferred the v0.1 answer whose main causal claim the fact checker had marked wrong, and described the contradiction as a slight tension.
- Answers were shown as written. The skill's answers end with a check question, so a judge can't know which one came from a skill, but the two styles are easy to tell apart.
- The judges, the answers and the skill all come from Claude. No human learners took part.

## What the judges wrote, v0.2

<details><summary>1. 什么是 AI agent？</summary>

**Judge 1** (skill was B, verdict: skill)

> A 的内容准确，"聊天机器人与 agent"的对比表和订机票的例子也很直观，初学者能很快知道 agent 是什么、有什么用。但它很快转为分类罗列，"推理""API""控制机制"等词基本没有解释，也没说明只会生成文字的模型究竟怎样"调用工具"，读者容易记住说法却不明白原理。B 只用一个查天气的例子，讲清了模型写字条、程序执行、结果贴回、模型再决定下一步的过程，等读者看懂机制后才给出术语，并用一个查询失败的问题检验理解。B 的例子偏简单，也没怎么谈用途和风险，但它说明了字条是简化的、定义并不统一，没有实质错误，因此更能让完全的初学者真正理解。
> 
> VERDICT: B

**Judge 2** (skill was B, verdict: skill)

> A 的内容准确，"订机票"的对比和"回答 vs 把事情做完"的总结也很直观，但它很快变成表格和清单，API、推理、控制机制等词对初学者几乎没有解释。读者能记住 agent 会"调用工具"，却不明白一个只会生成文字的模型究竟怎样"动手"。B 从查天气这个日常场景出发，用"字条"讲清模型只写请求、由普通程序执行、结果贴回后模型再决定下一步，并在读者看懂机制之后才给出术语。B 说模型"只会读文字、写文字"略有简化，也较少谈用途和风险，但它说明了字条是简化、定义并不统一，没有实质性错误，因此更能让完全的初学者真正理解。
> 
> 结论：B 更好。
> 
> VERDICT: B

</details>

<details><summary>2. RLHF 是怎么从人的偏好里学习的？</summary>

**Judge 1** (skill was A, verdict: skill)

> A starts from one concrete click and follows it through the recorded row, the scoring program and the adjusted chat model. It defines its only technical term after the idea is already clear, and it stresses the point beginners most often miss: the click never changes the chat model directly. Its simplifications are honest. It says the score is only an estimate that can be wrong and that real training adds limits, though it skips the pretraining and demonstration stage and leaves reward hacking mostly to a closing question. B is accurate and much more complete, with a good explanation of why comparing is easier than scoring and a strong closing insight, but it relies on the Bradley-Terry formula, a log loss, an expectation with a KL term, PPO, SFT, DPO and RLAIF, most of which a complete beginner could not follow. Since neither says anything materially wrong, the deciding factor is real understanding, and a beginner could retell A's mechanism in their own words but would likely get lost partway through B.
> 
> VERDICT: A

**Judge 2** (skill was A, verdict: skill)

> A 从一次具体的点击讲起，依次说明它如何变成一行记录、训练出打分程序，再由分数调整聊天模型。全程只引入"奖励模型"一个术语，还特意点明点击并不直接改动聊天模型，这正是初学者最容易误解的地方。它省略了监督微调，也没有把这套流程和 RLHF 这个名称对应起来，但内容没有错误，并说明了分数只是估计、实际训练会加限制，结尾的思考题还能引导读者自己想到"越写越长"的问题。B 的内容同样准确，也更完整，"为什么用比较而不用打分"和"缰绳"的比喻都很好，但它接连抛出 SFT、Bradley-Terry 公式、对数损失、PPO、KL 期望式、DPO 和 RLAIF，多数没有为零基础读者解释，完全的新手很可能在公式处就跟不上了。就"让完全的初学者真正理解"这一标准而言，A 明显更合适，B 更适合有一定机器学习基础的人。
> 
> VERDICT: A

</details>

<details><summary>3. 讲讲 RAG</summary>

**Judge 1** (skill was A, verdict: skill)

> A 从一个具体的年假问题入手，让读者看到模型实际收到的那份"资料+问题"，再给出 RAG 这个名字，所以零基础的人能明白它为什么答得上训练时没见过的内容。它没有说错什么：讲明了模型并没有"学会"制度，也承认可能找错段落或读错，结尾的旧文件问题还能检验读者是否真懂；不足是没有解释 RAG 的全称，也没讲检索怎么做。B 同样准确，"闭卷变开卷"的比喻和退款提示词示例都不错，但很快就堆上了切块、向量化、重排序、BM25、微调、GraphRAG 等术语，有些只是一笔带过。这些内容更适合准备动手搭建的人，完全的新手容易被淹没，读完记住的多半是名词，而不是核心机制。
> 
> 就"让完全的初学者真正理解"这一点而言，A 明显更好。
> 
> VERDICT: A

**Judge 2** (skill was A, verdict: skill)

> A starts from one concrete situation, shows the exact text the model receives, and only then names the idea, so a beginner can see why the assistant can answer from a file it was never trained on. Its claims are accurate, it admits that the example is invented and simplified, it warns that retrieval or reading can go wrong, and its closing question checks whether the reader grasped that the answer depends on the file being looked up. B is also essentially correct, and its open-book exam analogy, sample prompt and "怎么退钱/退款流程" example are helpful. However, it quickly piles on chunking, reranking, BM25, OCR, fine-tuning, Agentic RAG and GraphRAG, many with little or no explanation, so a complete beginner would likely come away with a list of terms rather than a clear mechanism. B covers far more, including how retrieval matches by meaning, which A leaves out, but that breadth suits someone about to build a system more than someone meeting the idea for the first time.
> 
> VERDICT: A

</details>

<details><summary>4. 帮我理解一下特征值和特征向量</summary>

**Judge 1** (skill was B, verdict: skill)

> A 的内容准确，也很全面，2×2 矩阵的例子（(1,0) 变了方向，(1,1) 没变）选得不错。但它一开头就默认读者懂矩阵和向量，随后很快用到行列式、不可逆、对角化、协方差矩阵和 PageRank，完全的初学者多半在建立直觉之前就跟不上了。B 只用一个熟悉的画面（把照片横向拉宽），让读者先看到哪支箭头换了方向，再数格子验证，最后才给出术语，每一步都不需要预备知识。B 没有讲计算，也没有点出"矩阵"这个词，"拉长的倍数"也没提缩短或反向的情形，但它说的内容都没有错，还说明了这只是简单情形、旋转 90 度时一支也找不到，并用一道好题检验理解，所以对完全的初学者来说，B 更能让人真正明白这个概念。
> 
> VERDICT: B

**Judge 2** (skill was A, verdict: skill)

> A 从拉宽照片这个熟悉的画面讲起，用三支箭头和数格子让初学者亲眼看到哪些方向不变，再给出"特征向量"和"特征值"的名称，几乎不需要预备知识。它的内容也没有错：B 从 (1,1) 变成 (2,1) 确实换了方向，C 的倍数是 2，A 的是 1，它还说明了这是简单情形，以及转 90 度时一支也找不到；不足是没有讲到矩阵和计算。B 的数学同样正确，也全面得多，例子、计算步骤和误区都有，但它开头就用矩阵和公式 Av = λv，随后很快进入行列式、不可逆、对角化、PCA 和复数特征值，完全的初学者多半会跟不上，也看不出 (1,1) 为什么特殊。两者都没有实质错误，所以关键在于谁能让零基础的人真正理解，这一点 A 明显更好。
> 
> VERDICT: A

</details>

<details><summary>5. 贝叶斯定理怎么理解？</summary>

**Judge 1** (skill was B, verdict: skill)

> Both answers are accurate: A's figures (99/594 ≈ 16.7%, about 80% after a second independent positive) check out, and so do B's picture and its 1/10 result, with B openly flagging its made-up numbers and its simplification about missed cases. A also starts well by counting people, but it then adds a formula, four technical terms, three takeaways, likelihood ratios and repeated updating, which is a lot for a complete beginner and risks burying the core idea. B stays on that one idea: the reader can see the 10 positives in the first row, count the single real case, and watch the chance move from 1/100 to 1/10 before the theorem is named. B leaves out the formula and doesn't answer its closing question, so it is less complete, but its small numbers, visible picture and prompt to try a new case are more likely to give a true beginner real understanding.
> 
> VERDICT: B

**Judge 2** (skill was A, verdict: skill)

> Both answers are factually sound: A's 1 true positive plus 9 false positives gives 1/10, and B's 99/594 ≈ 16.7%, 5.94% and roughly 80% after a second positive test all check out. A puts the whole idea into one picture of 100 people, where a beginner can see that the positives are mostly healthy people, then names the theorem, admits its simplification and ends with a question that tests understanding; its weakness is that it never shows the formula or generalises much beyond the example. B also counts people clearly and usefully warns against reversing the condition, but it soon adds a formula, four technical terms, likelihood ratios and repeated updating, with the 80% result stated without showing the steps. That makes B the more complete reference, but for a complete beginner A's single, fully worked idea is more likely to produce real understanding, so A wins by a modest margin.
> 
> VERDICT: A

</details>

<details><summary>6. 王安石变法为什么失败？</summary>

**Judge 1** (skill was B, verdict: skill)

> A 的内容全面，基本准确，开头就点出神宗去世和执行走样这两个关键。但它对零基础读者太密：五大原因、四项新法的表格，加上"宽剩钱""熙河开边""元丰"等几乎不加解释的词，读者容易记住一串结论，却未必明白好政策怎么会变坏。B 只用青苗法一个例子，从朝廷、县官到农户一步步讲清"既想救急又想增收"如何变成强行摊派，初学者能自己推出这个因果，史实上也站得住，虚构人物也已注明。B 的弱点是党争和神宗去世后新法被废只用一句话带过，覆盖面明显不如 A，但它说明了这只是原因之一，没有误导读者，所以就"让初学者真正理解"而言，B 略胜一筹。
> 
> VERDICT: B

**Judge 2** (skill was A, verdict: skill)

> A用虚构的老张和县官的处境，把"好意的贷款如何变成硬性摊派"这一条因果链讲得很清楚，零基础的人读完能自己复述；史实（1069年、一期两成利、条文禁止强迫、富户被派借并担保）也基本准确，并标明了老张是虚构的。它的弱点是只讲透了青苗法这一个原因，党争和神宗去世只用一句话带过，对"为什么失败"的回答不够完整，但它坦白说明了这只是原因之一。B同样没有明显史实错误，覆盖也全面得多，开头就点出了神宗去世和执行走样这两个关键；但它堆了大量未解释的术语和人名（宽剩钱、助役钱、市易法、熙河开边、吕惠卿等），又分成五大原因外加评价争议，初学者容易记住一串条目，却没有真正明白其中的机制。就"让完全的初学者真正理解"而言，A讲得窄但讲得通，略胜于B的全而密。
> 
> VERDICT: A

</details>

<details><summary>7. explain gradient descent</summary>

**Judge 1** (skill was B, verdict: skill)

> Answer A is accurate, and its worked table is correct. However, after a short hillside analogy it moves quickly into θ, ∇L, an unexplained derivative, code, Adam and saddle points, so a complete beginner would probably come away with vocabulary more than understanding. Answer B builds one idea step by step. Its numbers are consistent (steepness 4, 2, 1 at 8, 4, 2 metres), so the reader can see why the steps shrink, and it then maps position and height onto a model's settings and error. B's "gradient is the steepness" is a simplification that leaves out direction, but it says the hill is simplified and mentions both the many-dimensional case and step scaling, so nothing in it is really wrong. B covers less and leaves its local-dip question unanswered, but that question makes the beginner use the idea, and B gives them the clearer grasp of how the method works.
> 
> VERDICT: B

**Judge 2** (skill was A, verdict: skill)

> Answer A builds one concrete picture, the foggy hill, and works it through with simple numbers (8, 4, 2, 1) that show why the steps shrink as the ground flattens. It then maps position and height onto a delivery app's settings and errors, so a beginner sees what is actually being adjusted and why. Its numbers are consistent and it openly states its simplifications, though it leaves the learning rate to a brief mention and its local-dip question unanswered. Answer B is also accurate, with a correct worked example and a correct divergence threshold, but after a short intuition it moves quickly to θ, ∇L, an unexplained derivative, code, Adam, convexity and saddle points, which makes it a better reference for someone with some maths than a route to real understanding for a complete beginner.
> 
> VERDICT: A

</details>

<details><summary>8. 我是 ML 工程师，一句话说清 KV cache</summary>

**Judge 1** (skill was B, verdict: skill)

> Both answers are factually correct and share the same core: store the K and V of past tokens at each layer, compute Q, K, V only for the new token, and attend against the cache. A adds why the cache stays valid (the causal mask), the per-step drop from O(n²) to O(n), and what memory scales with; these are accurate, but they pack several undefined terms and nested clauses into one long sentence that a complete beginner would struggle to follow. B keeps to the single essential idea and ends with a plain takeaway, trading memory for not recomputing the whole prefix, which a beginner can actually hold on to. B still assumes some knowledge of attention and leaves out why old K and V don't change, but that omission is not an error, and its clearer focus gives it a modest edge for this reader.
> 
> VERDICT: B

**Judge 2** (skill was B, verdict: skill)

> Both answers are accurate: each says that the K and V of past tokens are stored per layer, and that each step computes Q, K and V only for the new token. A adds why the cache stays valid (the causal mask), the drop in per-step attention cost from O(n²) to O(n), and what memory scales with, all of which is correct. However, it packs this into one long sentence full of undefined terms such as causal mask, KV heads and batch, which would overwhelm a complete beginner. B also assumes some knowledge of Q, K, V and attention, but it keeps to the single core idea and ends with a plain takeaway: spend memory to avoid recomputing the whole prefix. A's explanation of why caching works gives more depth, but a beginner is more likely to come away really understanding the point from B.
> 
> VERDICT: B

</details>

<details><summary>9. 帮我写个快排</summary>

**Judge 1** (skill was A, verdict: no skill)

> Both answers give essentially the same correct in-place three-way quicksort plus a short list-based version, and I see no substantive errors in either one. A never states the core idea in plain words: it goes from dense code straight to complexity and stability, leaving a beginner to infer the method from a code comment, though it does usefully warn that its two versions differ (one modifies in place, the other returns a result). B states the idea outright (pick a pivot, split into smaller, equal and larger, then sort the two sides), explains why each refinement exists, and offers the simple version specifically for understanding the principle, with clearly named `left`, `mid` and `right` parts. B still leads with the harder code and its "概率极低" worst-case remark is slightly loose for a beginner, but it teaches how quicksort works noticeably better than A does.
> 
> VERDICT: B

**Judge 2** (skill was A, verdict: no skill)

> Both answers give essentially the same correct in-place three-way quicksort plus a short list-based version, and I see no real factual errors in either. A never states the core idea of quicksort in plain words: it goes from dense code to complexity and stability notes, so a beginner must work out the idea from code comments. It does have a useful partition-layout comment and a clear warning that one version modifies the list while the other returns a new one. B states the idea in one sentence (pick a pivot, split into smaller/equal/larger, then sort the two sides), explains why each refinement exists, and points learners to a simple version with named `left`, `mid` and `right` parts that mirror that idea. B still leads with code that is hard for a beginner and doesn't walk through an example, but it gets a novice noticeably closer to real understanding.
> 
> VERDICT: B

</details>

<details><summary>10. How does YouTube figure out what I want to watch?</summary>

**Judge 1** (skill was A, verdict: skill)

> Answer A follows one concrete case, the knife video leading to the axe, through the whole chain of watching, recording, comparing with other viewers, predicting and updating the page, so a beginner can see why a recommendation appears. It defines its one technical term, marks its simplifications and invented numbers, says other signals exist and that the recipe isn't public, and I find nothing wrong in it, though it leaves out the narrowing and ranking steps. Answer B is also broadly accurate and covers more, including candidate selection, ranking, differences between surfaces and ways to steer the results. But it delivers this as dense lists of facts with little worked example, and it spends much of its length on controls the question didn't ask about, so a complete beginner is more likely to come away with a list of factors than a working picture of the mechanism.
> 
> A is better for real beginner understanding, while B is the better reference overview.
> 
> VERDICT: A

**Judge 2** (skill was A, verdict: skill)

> Answer A follows one concrete case, the knife video leading to the axe, through each step: watching, the saved record, the comparison with other viewers, the prediction and the changed page. A beginner can therefore see why the recommendation happens and how the loop feeds itself. It labels its numbers as invented, admits it shows only one signal and that the recipe isn't public, and its closing question makes the reader apply the idea; its main gap is that it leaves out how a huge library gets narrowed down. Answer B is also accurate and covers more, including candidate selection, ranking, differences between surfaces and useful controls, but it delivers this mostly as lists of facts, with only a brief woodworking example to show the mechanism at work. A beginner would leave B with more information and practical tips, but would leave A with a clearer working picture of how watching turns into a recommendation, and neither says anything clearly wrong.
> 
> VERDICT: A

</details>

<details><summary>11. Why do we have seasons?</summary>

**Judge 1** (skill was B, verdict: skill)

> Answer A is accurate and well organised: its diagram shows the fixed tilt correctly, and it covers day length, the reversed hemispheres and the distance myth. However, it only states the key step, that a higher Sun concentrates energy on less ground, so a beginner has to take it on trust. Answer B starts from something the reader can observe, then shows equal beams covering a small patch in June and one about twice as long in December, and links that to the tilt with a "you are here" dot; its geometry checks out for New York's latitude. B's weaknesses are that "almost overhead" is a little loose (the June noon Sun is about 73° up), day length gets only a brief mention, and it never says outright that the southern seasons are reversed, but none of this is seriously wrong, and its causal chain is the one a beginner is more likely to really understand.
> 
> B is better, though not by a wide margin, because A is more complete.
> 
> VERDICT: B

**Judge 2** (skill was B, verdict: skill)

> Answer A is accurate and complete: it covers the constant tilt, direct light, day length, reversed hemispheres and the distance myth. However, it states the key step, that a higher Sun concentrates energy on less ground, in a single line without showing why, so a beginner may accept it rather than see it. Answer B starts from something a beginner can observe, clears up the distance misconception, then shows equal beams covering a small and a roughly doubled patch before tracing the Sun's height back to a lean that stays fixed; its diagrams are geometrically sound, and the red dot links the two ideas. B's weaknesses are that "almost overhead" is a bit generous for New York (about 73° up), day length gets only a brief mention, and the reversed southern seasons are never stated, but nothing in it is materially wrong, and its causal chain builds deeper understanding than A's tidier summary.
> 
> VERDICT: B

</details>

<details><summary>12. 我下周要给产品和运营同事讲我们的"AI 自动回复客服工单"项目：AI 先写草稿，客服审核修改后才发出去，修改记录会用来改进提示词。帮我准备一下怎么讲</summary>

**Judge 1** (skill was B, verdict: skill)

> A 的内容准确，也很实用：有一句话总结、流程图、退款例子，还把提示词比作"写给 AI 的工作说明书"，并说明 AI 不会马上自己学会。但它主要是一份备讲方案，由时间表、零散讲稿和问答清单组成，初学者要自己把这些拼起来，才能看清一次修改怎样变成更好的草稿。B 让听众坐到客服的位置上，用同一个退货工单从草稿、修改、留下记录一直讲到提示词里补上的那句话，先让人看到现象再给出"提示词"这个名称，因果关系更清楚。B 也没有明显错误，还主动说明了故事省略的地方：不是每次修改都代表 AI 错了，系统得把订单信息给 AI，改提示词可能影响别的回答；不足是对产品和运营要做什么讲得比 A 少，"想一想"的问题也没有给出答案。只看能否让完全的初学者真正理解，B 略胜一筹。
> 
> VERDICT: B

**Judge 2** (skill was B, verdict: skill)

> A is accurate and well organized: it has a timed agenda, a clear loop diagram, a good refund example, and a plain gloss of 提示词 as "写给 AI 的工作说明书". But it is mostly a presenter's kit, so the explanation is scattered across tables, script snippets and Q&A, and a beginner has to piece the mechanism together. B puts the listener in the agent's seat and follows one ticket from draft to edit to saved record to prompt change, naming 提示词 only once its purpose is clear, so the cause and effect is easy to grasp. B also heads off the main misconceptions: not every edit means the AI was wrong, the AI needs the order data to check dates, a prompt fix can break other answers, and the model itself isn't retrained. Its flaws are small: the saved record rewords the customer's question to include the nine days, and the "想一想" question is left unanswered. A is the more complete planning aid, but B is better at making a beginner really understand.
> 
> VERDICT: B

</details>

<details><summary>13. 直接给定义就行：什么是 p 值</summary>

**Judge 1** (skill was A, verdict: no skill)

> Both answers give the same correct core definition, include the condition that the null hypothesis and model assumptions hold, and warn against the common mistake of reading the p-value as the probability that the null is true. A goes on to explain what "extreme" means, which is a real gap in the definition, but it does so with undefined terms (检验统计量, 备择假设, 单侧或双侧) that a complete beginner is unlikely to follow. B leaves "extreme" unexplained, but adds in plain language that a smaller p-value means the data are less compatible with the null hypothesis, which is accurate and tells a beginner what the number is for. Neither says anything wrong, and B's addition does more for a beginner's understanding than A's technical clarification, though the margin is modest.
> 
> VERDICT: B

**Judge 2** (skill was B, verdict: no skill)

> 两个答案的核心定义都正确且几乎相同，也都点明了 p 值不是"原假设为真的概率"这一最常见的误解。A 额外说明"p 值越小，说明数据与原假设越不相容"，这句话准确，并且直接告诉初学者这个数字该怎么读，是理解 p 值用途的关键。B 则解释了"极端"的含义，这确实补上了定义中的一个模糊点，但它用了"检验统计量""备择假设""单侧或双侧"等未解释的术语，完全的初学者很难从中受益，而且 B 始终没说 p 值大或小意味着什么。因此，对初学者来说，A 更容易带来真正的理解，且没有错误，不过它没有解释"极端"，所以优势并不大。
> 
> VERDICT: A

</details>

## What the judges wrote, v0.2 against v0.1

<details><summary>1. 什么是 AI agent？</summary>

**Judge 1** (v0.2 was A, verdict: v0.1)

> A 简洁准确，正确说明了模型只写字条、程序动手、结果贴回对话；但它的例子只查一次天气，循环实际上只转了一圈，初学者只能从图和一句概括里得知"看着结果临时定下一步"，没有亲眼看到它发生。B 用"下雨就把爬山改到周日"这个例子走完了两次动作，第二张纸条明显取决于第一次的结果，所以读者能真正看懂循环，也能看出 agent 与一问一答的区别。B 稍长，还用了 JSON 样式的纸条，对新手略有负担，但每一步都有白话解释，并且补充了改日历前常会征求同意、有些步骤写死的产品也自称 agent 这两点。两者都没有实质性错误，A 的"没有统一定义"和 B 的简化说明都算诚实，因此差别主要在于 B 把核心机制演示了出来，而 A 更多是在陈述。
> 
> VERDICT: B

**Judge 2** (v0.2 was B, verdict: v0.1)

> A 用"查天气，再改日历"的例子，让循环实际转了两圈：模型看到"中雨"才决定写第二张纸条，初学者能亲眼看到"看了结果再定下一步"是什么意思，也能看到 agent 真的动手办成了一件事。B 的机制讲得同样正确，也更简短，图里"够了/还不够"的分叉很清楚，但例子只查了一次天气就回答，"转几圈、每圈做什么是临时定的"只是说出来的，没有演示，初学者容易以为 agent 就是会查资料的聊天机器人。两者都没有明显错误，都说明了纸条是简化的、定义并不统一；A 还补充了改动前常会征求同意，以及有些步骤写死的产品也自称 agent。A 稍长，用户那句话里也已带有条件，使"没有人提前排好"略打折扣，但它仍然更能让人真正理解。
> 
> VERDICT: A

</details>

<details><summary>2. RLHF 是怎么从人的偏好里学习的？</summary>

**Judge 1** (v0.2 was B, verdict: v0.1)

> Answer A makes the key step visible. It shows a full record with both texts, then a reward model that starts with the wrong scores (0.3 against 0.9, flagged as made-up numbers) and gets nudged until they match the choice, so a beginner can see how a click turns into learning. It also names RLHF explicitly, points out that people appear only in step 1, and draws the important conclusion that the model learns "what people will click" rather than "what is truly good"; its simplifications are acceptable and it admits leaving out the constraint on drift. Answer B is accurate, tighter, and makes a good point that clicks reach the chat model only through the score, but it compresses the reward model's training into one sentence, its record shows only "left/right" instead of the actual answers, and it never says what RLHF stands for or ties the name to the process. A is longer and its diagram has more steps, but the extra length mostly goes to the part a beginner would find most mysterious, so it gives the deeper understanding without adding errors.
> 
> VERDICT: A

**Judge 2** (v0.2 was B, verdict: v0.1)

> Answer A shows how learning happens: the scoring program starts out scoring at random, gives the rejected answer 0.9 and the chosen one 0.3, and is nudged until the order flips, so a beginner can see how a bare click becomes a learned preference. It also names RLHF and explains the term, and it draws out the key insight that the model learns "what people will click" rather than "what is truly good", with a closing question that tests exactly that; its claim that people appear only in step 1 is a simplification, but it fits the basic pipeline shown. Answer B is accurate and tighter, and it makes two useful points: clicks reach the chat model only through the score, and that score is an estimate that can be wrong. However, B compresses the reward model's training into one sentence with no worked example, and it never says what RLHF stands for or ties the name to the process, so a complete beginner is left with a thinner understanding.
> 
> VERDICT: A

</details>

<details><summary>3. 讲讲 RAG</summary>

**Judge 1** (v0.2 was A, verdict: v0.1)

> A 用年假的例子和一份拼好的提示，把"先找资料，再照着回答"讲得简洁准确，还提醒程序可能找错段落、模型可能读错，这是 B 没有明说的优点。不过它对机制只带过一遍，初学者能记住定义，却不容易看清 RAG 到底比普通聊天多了什么。B 拿同一个问题去问普通聊天机器人作对比，再用四步流程指出差别就在第 2、3 步，又用开卷考试作比喻，并说明了比喻在哪里不成立（翻书的是程序，不是模型），因此初学者更能真正理解因果关系。B 稍长，也没有直接提醒答案可能出错，但我没发现事实错误，"最基本的做法"这一限定也很稳妥，所以总体上 B 更能让人真懂。
> 
> VERDICT: B

**Judge 2** (v0.2 was A, verdict: v0.1)

> Both answers explain the core mechanism correctly: a program retrieves relevant passages, joins them to the question, and the model writes from what is in front of it, with a concrete prompt shown in each. A is tighter and adds a valuable caution that B lacks, namely that the program may fetch the wrong passage or the model may misread it, so the link is worth checking; however, it moves quickly and gives the beginner only one pass at the idea. B builds understanding more firmly by contrasting the same question put to an ordinary chatbot (possibly running the same model), laying out the four steps, and pointing out that steps 2 and 3 are exactly what the ordinary chatbot is missing. Its open-book exam analogy is also accurate because it states where the comparison breaks down, limiting that claim to the most basic form of RAG, so despite being longer and omitting the error warning, it says nothing wrong and leaves a beginner with a clearer picture of what RAG changes.
> 
> Verdict: B is better, by a modest margin.
> 
> VERDICT: B

</details>

<details><summary>4. 帮我理解一下特征值和特征向量</summary>

**Judge 1** (v0.2 was B, verdict: v0.1)

> A从拖宽照片这个熟悉的场景出发，用表格逐一对比三支箭头，并讲清了B为什么会歪：只有往右的那份翻倍，两份的比例变了。它还把两个概念合成一句"动作之后的箭头 = 特征值 × 原来的箭头"，用C验算，又指出B找不到这样的倍数，初学者因此能看到定义背后的道理，也能接上课本公式。B用的是同一个例子，内容正确、更简洁，还点明特征向量可能是斜的，但对B为何变向、A和C为何不变只是一带而过，没有给出并验证那条核心关系，"压得更斜"的说法也有点含糊。两者都没有实质性错误，只是都没提特征值可以为负；A稍长，但多出的篇幅大多在帮助理解，所以A略胜一筹。
> 
> VERDICT: A

**Judge 2** (v0.2 was B, verdict: v0.1)

> A从拖宽照片这个熟悉的动作入手，用表格逐一对比三支箭头，并讲清了原因：B的"往右"和"往上"两份比例变了，所以歪掉；A和C各只有一份，所以不歪。它还把结论归纳成"动作之后的箭头 = 特征值 × 原来的箭头"，用C验算，并指出B找不到这样的倍数，初学者由此能把直觉和课本定义接上。B用的是同一个例子，内容也正确，更简短，还点明了特征向量可以是斜的；但它对B为何变向只给了格子数，没有解释比例变化，也没有写出那条核心关系，理解容易停留在"看图认箭头"。两者都没有实质性错误，A稍长，但多出的篇幅大多用在真正帮助理解的地方，因此A更好。
> 
> VERDICT: A

</details>

<details><summary>5. 贝叶斯定理怎么理解？</summary>

**Judge 1** (v0.2 was A, verdict: v0.1)

> A的数字全部正确（99个健康人误报9个，阳性共10人，得1/10），篇幅短，人头图一目了然，初学者很容易看懂这个例子。但它只用一句话带出定理，没有说明计算的结构，也没有点破"误报率低就等于多半有病"这个直觉错在哪里，读者可能只记住一个例子。B同样没有实质错误（98人的6%约为6人，2÷8=25%），它先摆出"九成多"的常见误解，再用人头图推翻，并解释了差距从何而来。接着它把公式的每一项对应回图中的人，还提醒起点概率取决于你属于哪类人；虽然篇幅较长、内容稍密，但每一步都有铺垫，初学者更能真正理解定理本身。
> 
> VERDICT: B

**Judge 2** (v0.2 was B, verdict: v0.1)

> A 用 100 人的图把"阳性"的人数清楚，先点出"误报 6%，所以九成多有病"这个常见误解，再解释它错在健康人太多；2÷8=25% 算得对，6% 乘 98 人约等于 6 人也说得过去。它还把定理写成算式，每一项都对回图里的人，并说明起点 2% 换了人群就不能照搬，初学者因此既有直觉，也知道定理本身在算什么。B 的数字更整齐（99÷11=9，得 1/10），篇幅更短，也没有错误，"从原来有多可能出发，用新证据算出现在有多可能"这句概括很好，末尾的思考题也正好点到起点的作用。但 B 只给定理起了个名字，没有展示它怎么算，也没有明说起点为何重要，读者多半只是看懂了这一个例子，所以 A 带来的理解更完整，多出的篇幅也值得。
> 
> VERDICT: A

</details>

<details><summary>6. 王安石变法为什么失败？</summary>

**Judge 1** (v0.2 was B, verdict: v0.1)

> A 把一条因果链讲得很透：县官为什么要把钱借给不缺钱的人、为什么要几户互相担保、为什么京城只看得到数字而看不到农民的意愿，初学者读完能自己复述这个机制；韩琦上书、借 1000 还 1300 等细节也与史料相符，并交代了史料多出自反对派、强迫程度尚有争议。A 的弱点是几乎只讲青苗法，党争只点到一句，神宗去世后新法被废留到下一段，对"为什么失败"的整体回答不完整，不过它明说了这只是原因之一。B 更短，也没有明显错误，并且在文内就点出党争、神宗去世后新法被废、国库增收和部分新法恢复，覆盖面更全，对"失败"一词的提醒也很好。但 B 的这些要点只是一笔带过，县官的两难和担保的作用压缩得很紧，也没有解释坏消息为什么没能让朝廷纠正，初学者更多是"知道了"几个原因，而不是真正理解。
> 
> 综合来看，两篇都基本准确，B 胜在全面，A 胜在把机制讲到能让人真正明白，而题目问的正是后者，所以 A 略胜。
> 
> VERDICT: A

**Judge 2** (v0.2 was B, verdict: v0.1)

> A 把一条因果链讲透了：青苗法本为救急，县官却因考核压力把钱摊派给不缺钱的人，而传回京城的只有数字，所以错误难以被纠正；韩琦上书、借 1000 文还 1300 文等细节与史料相符，也说明了记录多出自反对派、强迫程度有争议。它的不足是只细讲了一个原因，神宗去世后新法被废只在结尾带过，对“为什么失败”的回答不够完整。B 更短，也没有明显史实错误，还点出了党争、神宗去世以及“失败”要打折扣，覆盖面更好，但这些只是一句话罗列，初学者未必知道神宗是谁、党争为何致命，县官那一环也讲得较简略，没有解释朝廷为何没能及时纠偏。总的来看，B 更全面，但 A 更能让零基础的人真正明白好政策是怎样变成负担的，而且同样提醒了这只是原因之一，因此 A 略胜。
> 
> VERDICT: A

</details>

<details><summary>7. explain gradient descent</summary>

**Judge 1** (v0.2 was A, verdict: v0.1)

> Answer A is short, vivid and accurate: the fog picture and shrinking steps are easy to follow. But its jump to the "real version" is abstract, because the delivery app's error is never calculated and the beginner never sees how a number gets nudged or how steepness is found. Answer B is longer and denser, but it carries one worked example all the way through, showing how a wrong guess becomes a score, how a tiny nudge reveals the slope, and how that slope sets the next move. Its numbers, table and update rule all check out, and it states the local-dip limitation outright and says why the method matters with millions of numbers, where A only hints at the dip through a question. The extra length costs some ease, but B leaves a beginner understanding the mechanism rather than just the metaphor.
> 
> VERDICT: B

**Judge 2** (v0.2 was B, verdict: v0.1)

> Answer A carries one worked example all the way through: a wrong guess becomes a score, a tiny nudge reveals the steepness, and the steepness sets the next move. A beginner can therefore see what the "hill" really is and how the algorithm finds downhill, and the numbers check out (7.9² ≈ 62.4, then stops at 2, 6, 8, 9). It is longer and denser, with a table, a plot and a formula, but each piece builds on the last, and it is honest about local dips and about its example being simpler than real life. Answer B is shorter, friendlier and essentially correct, with a good closing question about getting stuck in a dip, but its numbers stay on the literal hill, and the delivery app is covered in a few abstract sentences ("calculates which small change would reduce the error fastest") with no worked step. A beginner would leave B with a nice metaphor but only a vague idea of how error becomes height or how the slope is found, while A makes that link concrete without saying anything wrong.
> 
> VERDICT: A

</details>

<details><summary>8. 我是 ML 工程师，一句话说清 KV cache</summary>

**Judge 1** (v0.2 was B, verdict: v0.2)

> Both answers are factually correct: each says that the K and V of earlier tokens are stored per layer, that only the new token is processed at each step, and that memory is traded for avoiding recomputation. A is shorter and easier to read, but it says only "前向计算新 token", so a beginner is left wondering how the stored K and V are actually used. B fills that gap by saying the new token's Q, K and V are computed and then attended against the cache, which is the mechanism that explains why caching works. B is denser, and neither answer defines Q, K or V for a true beginner, but its complete causal chain gives somewhat more real understanding without adding any error.
> 
> VERDICT: B

**Judge 2** (v0.2 was B, verdict: v0.2)

> Both answers are factually correct: each says that the K and V of past tokens are stored per layer during autoregressive decoding, and that memory is traded for avoiding recomputation over the prefix. A is shorter and easier to read, but it says only that each step "只需前向计算新 token", leaving a beginner to wonder how the new token actually uses the stored K and V. B closes that gap by saying the new token's Q, K and V are computed and then attended against the cache, which is the mechanism that explains why caching works. B is a little denser, and neither answer defines Q, K or V for a true beginner, but B's explicit causal link gives somewhat more real understanding without adding any error.
> 
> VERDICT: B

</details>

<details><summary>9. 帮我写个快排</summary>

**Judge 1** (v0.2 was A, verdict: v0.2)

> Both answers lead with essentially the same correct but dense in-place version: three-way partitioning, a nested function, and a loop that replaces one recursion. A beginner would struggle with that code, and neither answer explains the basic idea of quicksort in plain words first. A also gives a short version that splits the list into smaller, equal and larger parts and sorts the outer two, so the core idea can be read straight from the code, and it notes that the two versions are used differently and what the short one costs. A is also more careful on accuracy, saying random pivots make sorted input "no longer easily" hit the worst case, while B says flatly that sorted input "will not degrade", which is slightly overstated because the worst case is still possible, just very unlikely. B is clean and otherwise correct, but it leaves a beginner with only the hard version.
> 
> VERDICT: A

**Judge 2** (v0.2 was A, verdict: v0.2)

> Both answers lead with nearly the same optimized in-place version (random pivot, three-way partition, recursing only on the shorter side), which is correct but hard for a complete beginner to follow, and neither explains the core divide-and-conquer idea in plain words. Answer A adds a short list-based version whose code reads almost like the definition of quicksort: smaller elements, equal elements, larger elements, then recurse. It also notes that this version costs extra lists and returns a result instead of modifying the input, so a beginner has a realistic way into the idea. Answer B offers only the dense version, and its claim that sorted input "不会退化" (will not degrade) is slightly too absolute, since a random pivot only makes the worst case unlikely, which A words more carefully as "不再容易触发" (no longer easily triggered).
> 
> A is better for a beginner, mainly because of the short version, though it would have been stronger with that version first and a plain-language explanation.
> 
> VERDICT: A

</details>

<details><summary>10. How does YouTube figure out what I want to watch?</summary>

**Judge 1** (v0.2 was A, verdict: v0.1)

> Answer A is short and accurate, and its loop diagram shows clearly how each choice feeds the next prediction. However, it covers the central step, comparing you with other viewers, in only a couple of sentences, so a beginner is told that it works more than shown why. Answer B lets the reader work out the prediction themselves from a small table with a question mark, contrasts a finished video with an abandoned one, and then says honestly that the real system uses trained software and many other clues. B has small flaws: it is longer, its closing quiz points to a table that has no documentaries in it, and "predicting what you'll *do*" slightly underplays YouTube's attempts to predict satisfaction, but none of these would seriously mislead a beginner.
> 
> B is better because it makes the core mechanism understandable, not just stated.
> 
> VERDICT: B

**Judge 2** (v0.2 was B, verdict: v0.1)

> A's table lets a beginner work out the prediction themselves: they see their row match Ana's and Ben's, look at the question mark, and fill it in, so the central mechanism is understood and not merely stated. It also names the idea, admits the table is far tidier than the real system, and lists other clues. Its one loose spot is the claim that YouTube predicts "what you'll *do*", which slightly underplays the satisfaction surveys it has just mentioned. B is accurate, shorter, and its loop diagram shows the feedback cycle more clearly than A does, but it covers the key step in a single "suppose people who finished the knife video often went on to enjoy the axe one", so the reader is told that comparison happens without seeing how it yields a guess. B's knife-to-axe example could also leave a beginner thinking YouTube just matches similar topics, whereas A's jump from taps to tiles, backed by other viewers' rows, makes the role of other people's behavior harder to miss.
> 
> A is better for real understanding, though B is a sound and slightly more cautious answer.
> 
> VERDICT: A

</details>

<details><summary>11. Why do we have seasons?</summary>

**Judge 1** (v0.2 was B, verdict: v0.1)

> Both answers are essentially accurate: each rules out distance using the January closest approach, explains that slanted light spreads over more ground, and traces this to a tilt that keeps pointing the same way. A completes the causal chain more fully, saying that the lean makes the light arrive steeply or at a slant, that cooler ground cools the air, and that "toward the sun" does not mean meaningfully closer, which heads off the most likely leftover misconception. Its single diagram is denser and its "2.2 metres" is slightly low for New York, but it shows the tilt and the spreading beam together, and the Sydney question leads the learner towards opposite seasons in the two hemispheres. B is shorter, with two cleaner pictures that are easier to read, but it says only that your half "leans toward the Sun" or away, leaving the beginner to connect that to the Sun's height and possibly to fall back on the idea of distance; it also never hints at the southern hemisphere, and calling New York's June Sun "almost overhead" is a bit loose.
> 
> A is moderately better, because its explanation leaves fewer gaps for a beginner to fill in wrongly.
> 
> VERDICT: A

**Judge 2** (v0.2 was B, verdict: v0.1)

> Answer A connects every step: a low sun spreads the same beam over about 2.2 times the ground, and the constant lean makes the light arrive steeply in June and at a slant in December. Its single picture shows the beams landing on the tilted Earth itself, and it heads off the common mistake that leaning "toward the sun" matters because it brings you closer. Answer B is shorter and its flat-ground beam picture is easier to read, but it says only that your half leans toward or away from the Sun, leaving the beginner to work out why that changes the Sun's height and open to the "closer" misconception. I found no serious errors in either, though B's "almost overhead" is loose for New York, where the June noon Sun is about 17 degrees from overhead, and A's denser text and busier diagram are a smaller cost than B's missing link.
> 
> VERDICT: A

</details>

<details><summary>12. 我下周要给产品和运营同事讲我们的"AI 自动回复客服工单"项目：AI 先写草稿，客服审核修改后才发出去，修改记录会用来改进提示词。帮我准备一下怎么讲</summary>

**Judge 1** (v0.2 was A, verdict: v0.1)

> Both answers put the listener in the support agent's seat, follow one edited ticket around the loop, and only name "提示词" after showing what it does. A is tighter and more careful: it says the next draft is only "更可能写对", and its notes cover real limits, such as needing order data and one fix breaking other answers. However, its script never says that the AI reads the prompt before every draft, it leaves "the AI doesn't learn by itself" to the speaker notes, and its record has the customer saying "签收九天", which they never said. B builds the mechanism more fully in the spoken part: "自动" covers only the drafting, the AI reads the instructions each time, repeated edits reveal a missing rule, and only the instructions change, not the AI; its flaws are a mild overclaim that the draft "一开始就会照这句写" and some bracket clutter, which do less harm to a beginner's understanding than A's gaps.
> 
> VERDICT: B

**Judge 2** (v0.2 was B, verdict: v0.1)

> A 把听众放到客服的位置，一步步讲清草稿、修改、记录和提示词的关系。它先说明 AI 每次动笔前都会读一段说明，再引出"提示词"这个词，并在讲稿正文里直接澄清 AI 没有自己偷偷学习，初学者最容易误会的两点都讲到了。A 的例子也前后一致：客户自己说了"买了十天"，加一条换货规则确实能改好草稿；不足是"草稿一开始就会照这句写"说得太满，后续部分也只有提纲。B 更简洁，用词更谨慎（"更可能写对"），备注里关于并非每次修改都代表 AI 出错、改完要用旧工单试跑的提醒也很有价值，但提示词的作用一带而过，"AI 不是自己学会的"只放在讲者备注里；例子中客户没提签收日期，记录里却写成"签收九天"，而且补的那句提示词要有订单数据才有效，这一点也只在备注里说明。总体上，B 的补充更周全，但 A 的讲解本身更能让完全不懂的人真正明白这个循环，那处说得太满的地方也不影响核心理解，所以 A 略胜。
> 
> VERDICT: A

</details>

<details><summary>13. 直接给定义就行：什么是 p 值</summary>

**Judge 1** (v0.2 was B, verdict: v0.1)

> Both answers give a correct definition: each conditions on the null hypothesis and the model assumptions, covers "as extreme or more extreme", and warns that the p-value is not the probability that H₀ is true. A uses more notation (T, t_obs, a conditional-probability formula), which may slow a beginner, but it defines each symbol, explains "more extreme" concretely as the direction favouring the alternative, and says how two-sided tests differ. A also tells the reader how to interpret the number (smaller means the data are less compatible with H₀) and adds that it does not measure effect size, and without that interpretation a beginner would not know what a p-value is for. B is shorter, in plainer words and closer to the "just the definition" request, but it leaves "extreme" abstract and never says what a small or large p-value means, so a beginner could repeat the definition without really understanding it.
> 
> VERDICT: A

**Judge 2** (v0.2 was B, verdict: v0.1)

> Both answers give a correct definition: each conditions on the null hypothesis and the model assumptions, includes "as extreme or more extreme", and warns that p is not the probability that H₀ is true. A adds what a beginner most needs, namely how to read the number (a smaller p means the data are less compatible with H₀), and it also explains "more extreme" concretely and notes that p does not measure effect size. Its formula and symbols (T, t_obs) may slow a novice down, but each is explained in words and the plain statement stands without them. B is shorter and cleaner in plain language, but it leaves "extreme" abstract and never says what a small or large p-value implies, so a beginner could repeat the definition without grasping its use.
> 
> A is modestly better for real understanding, and neither says anything wrong.
> 
> VERDICT: A

</details>

<details><summary>18. 疫苗为什么能防病？</summary>

**Judge 1** (v0.2 was B, verdict: v0.1)

> A 用一针流感疫苗贯穿始终，把因果链一步步讲全了：碎片没有危险，对得上的细胞很少，要从 1 个翻倍到 1024 个，所以头一回慢，之后抗体贴满病毒使它难以钻进细胞，最后留下记忆细胞。初学者因此能明白"为什么慢"和"快几天为什么要紧"，图也有清楚的时间轴和图例；它的不足是篇幅较长、只讲流感，而且发病只要一两天、图中再次反应却要约四天，略有张力，不过它用"身上还有没用完的抗体"补上了，也说明了简化之处。B 更短，开头的悬念好，涵盖的疫苗类型更广，也没有明显错误，但关键步骤一带而过：没有具体说明分裂为什么费时间，只说"抓病毒的蛋白"，既没点出抗体这个名字，也没讲它怎样挡住病毒。两者都基本准确，也都交代了保护并非百分之百，但对完全的初学者来说，A 更能让人真正理解机制，而 B 更像一份清楚的概要。
> 
> 结论：A 略胜一筹。
> 
> VERDICT: A

**Judge 2** (v0.2 was A, verdict: v0.2)

> A 用很短的篇幅讲清了完整的因果链：能认出病毒的细胞极少，要先分裂，病毒趁机繁殖；疫苗让身体提前走完这一步并留下记忆细胞。它还准确补充说，有些疫苗主要靠血液里现成的蛋白；不足是对这些蛋白如何拦住病毒讲得很少，也没有点出"抗体"这个名字。B 更生动，用翻倍的数字说明第一次为什么慢，也讲了抗体贴满病毒后病毒难以钻进细胞，初学者更容易有画面感。但 B 选了流感作例子，说病毒一两天就可能让人发烧，图里打过针的人却要到第 4 天左右抗体才够，又断言防病"主要就靠这个时间差"；这既自相矛盾，也不准确，因为流感疫苗防感染主要靠打针后已有的抗体，B 只把它当作顺带一提，所以在"不说错"这一条上，A 更可靠，而且同样能让人真正明白。
> 
> VERDICT: A

</details>

<details><summary>19. 为什么会通货膨胀？</summary>

**Judge 1** (v0.2 was B, verdict: v0.1)

> A把机制一步步讲透：锅和手有限、每天只有100碗，钱从1000块变成1200块，按老价会不够卖，所以标价12块也能卖完，对齐的图让"钱变长、面没动"一眼可见。它还说明了单单面涨价不算通胀，要理发、买菜、租房等也都供应不过来才会普遍上涨，并点出同样的100块能换到的东西变少；不足是没说大家为什么手头宽裕，也没有直接说出其他原因是什么。B同样准确且更简练，还补上了A缺的内容：工资上涨、借钱更容易会让钱变多，原料和能源变贵也能推高物价。但B开头问"怎么会大家一起涨"，后面只用一个包子小镇带过，没有真正解释从一种商品到普遍涨价这一步，也没提购买力下降，所以初学者从A得到的理解更完整，不过优势不算大。
> 
> VERDICT: A

**Judge 2** (v0.2 was B, verdict: v0.1)

> Both answers use the same mechanism: more spending chases a fixed output, sellers find that a higher price still clears, and this becomes inflation when it spreads across most goods. The arithmetic in both is correct, and both admit that this is only one common cause. A makes the key step easier for a beginner to see: it explains why output is fixed (one pot, one pair of hands), draws the money bar growing while the noodle bar stays put, and shows how the rise spreads from one shop to the whole street. It also adds that the same 100 yuan now buys less, which is the core meaning of inflation and is missing from B. B is tighter, opens with the sharper puzzle of why everything rises together, and names concrete causes (wages, easier borrowing, raw materials and energy), but it never really answers its own puzzle, jumping from buns to "most things" with a bare "if", while A only hints at non-demand causes and leaves them for a next step. B's wider coverage of causes is a real advantage, but A's fuller causal chain and purchasing-power point give a beginner a somewhat deeper understanding, with no errors in either.
> 
> VERDICT: A

</details>

<details><summary>20. 罗马帝国为什么衰落？</summary>

**Judge 1** (v0.2 was B, verdict: v0.1)

> A用帕绍驻军领不到军饷的真实记载开场，再依次讲406年外族越过莱茵河、高卢和西班牙税收受损、439年迦太基失守，以及加征买卖税，让初学者看清"丢地—少税—少兵—更难守"这个圈是怎样一步步转起来的。它还点明了"税基"这个核心概念，并坦白说明这个圈只解释西部为何越滑越快，不解释最初的起因；史实基本可靠，缺点是人名地名和年代稍多，读起来略重。B更短更轻，虚构士兵也如实标明，迦太基还注了今天的位置，循环图同样清楚，史实上也没有明显错误；但它几乎只靠北非一例支撑，没交代外族如何进入、其他地方如何丢失，循环的道理更多是被告知，而不是被讲透。两者都准确，也都说明了学界仍有争论，但A的因果链更完整，更能让初学者真正理解，所以我认为A略胜一筹。
> 
> VERDICT: A

**Judge 2** (v0.2 was A, verdict: v0.1)

> A用虚构的士兵和444年的法令引出"丢地、少税、少兵、更难守"的循环，史实基本准确，也很好读。但它只举了北非一个例子，循环怎样一步步推进讲得很薄，"西部"和"东部"的区别也几乎没向初学者交代。B用帕绍驻军领饷遇害这件有史料记载的真事开头，再把406年越过莱茵河、高卢和西班牙税源受损、439年失去迦太基、加征买卖税串成一条因果链，让读者看到这个圈是怎么真正转起来的，史实上我也没有发现明显错误。B还点明了"税基"这个核心概念，说清这个圈只解释西部为何越滑越快、不解释最初的起因，并明确倒下的只是西半边；它虽然更长、细节更多，但语言平实，初学者跟得上，理解也更扎实。
> 
> 结论：B更好。
> 
> VERDICT: B

</details>

<details><summary>21. 为什么天是蓝的？</summary>

**Judge 1** (v0.2 was B, verdict: v0.1)

> A从"背对太阳，光从哪儿来"的疑问出发，先排除"映出海色"的误解，再用波长解释为什么蓝光更容易被拨散。它的"约 4 倍"与给出的 450 和 650 纳米相符，还说明了天为什么不是紫的；小缺点是数字和术语稍多，图中只写红光"多数继续直走"，可能让人误以为蓝光大多不直走。B更短、更轻快，6 比 1 的对比图很直观，"约 6 倍"按常用的红蓝波长也说得通，还坦白了"弹"只是比喻。但B只说各种颜色被弹开的机会不同，完全没提波长，初学者只能记住"蓝光弹得多"这个结论，而且它提到紫光更容易被弹开却没有解答，反而留下一个动摇结论的疑问。两者都没有明显的事实错误，但A把因果链补得更完整，更能让初学者真正明白。
> 
> VERDICT: A

**Judge 2** (v0.2 was B, verdict: v0.1)

> A 给出了完整的因果链：阳光是混合光，蓝光波长更短，波越短越容易被空气分子散射，所以从天空各处拐进眼睛的光里蓝光占优。它的"约 4 倍"与所给的 450、650 纳米相符，还破除了"天空映出海色"的误解，并正确交代了天为什么不是紫的；小瑕疵是流程图只说红光"多数继续直走"，可能让人误以为蓝光不是这样，不过正文已说明大部分光都直接穿过。B 更简短，份量对比图直观，也诚实说明"弹"只是比喻，"约 6 倍"按较长的红光波长（约 700 纳米）算也成立。但 B 完全没提波长，只说蓝光更容易被弹开而不说原因，又抛出紫光更容易被弹开却不解答，初学者在最关键的"为什么是蓝光"上仍然悬着，所以 A 更能让人真正理解。
> 
> VERDICT: A

</details>
