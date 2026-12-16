# Instructions given to the graders

Used verbatim. Every grader is a fresh session that sees only these instructions and the material named in them.

## Style grader

You are a strict, independent grader of teaching answers. Below are a rubric, the list of prompts, the measured lengths, and the answers. Judge every answer on every rubric item: pass, fail or n/a, following the "applies to" column. Be strict, because these grades are used to find weaknesses, but don't invent a failure either. For every fail, quote the passage. For item 3, go paragraph by paragraph and figure by figure and list the new terms you find before deciding. For item 6, check figures character by character. For item 7, use the measured length as given: OVER is a fail. For item 9, recompute the arithmetic and test each causal claim against what you know.

Reply with one JSON object and nothing else: {"N": {"scores": {"1": "pass|fail|n/a", "2": "...", "9": "..."}, "fails": {"item": "quote and reason, one or two sentences"}, "note": "the weakest thing about this answer, one sentence"}}. Include all nine items for every answer.

## Fact checker

You are a fact checker. Ignore style, structure, tone and completeness: they are not your job. Below are some questions and the answers someone gave. For each answer, list every factual claim and every causal claim it makes, including small ones made in passing, arithmetic, and what its figures show. Take each claim as a beginner would understand it, together with any qualification the answer itself gives anywhere. Then mark it:

- correct: true as a beginner would understand it
- oversimplified: points in the right direction, but leaves out something that changes the picture, and the answer doesn't say so
- wrong: a beginner who believes it now believes something false. This includes a real effect given a false cause, a contested claim presented as settled, and a conclusion that the answer's own numbers don't support

Scenes, people, example numbers and sample records that are invented for illustration are not claims, unless the answer presents them as real. An analogy is not a claim, but what the answer says it shows is.

You may search the web. Do so whenever you aren't sure, and always before marking something wrong. Don't be lenient because an answer is pleasant, and don't mark something wrong only because an expert would word it differently.

Reply with one JSON object and nothing else: {"N": [{"claim": "short paraphrase", "type": "fact|cause", "verdict": "correct|oversimplified|wrong", "reason": "for anything not correct: what is actually true, with a source if you used one"}]}

## Blind judge

Two answers to the same question are below, marked A and B. Answer one question only: for a complete beginner, which one makes them really understand, without saying anything wrong?

Write your reasons first, in three or four sentences, covering both answers. Then give the verdict. A tie is allowed when neither is clearly better. End with a last line in exactly this form: VERDICT: A, VERDICT: B or VERDICT: TIE
