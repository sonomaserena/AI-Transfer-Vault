# Frontier judge and challenge protocol

## 1. Precommit the scorecard

Define 4–7 criteria before collecting answers. Criteria must measure the requested outcome, avoid duplicate concepts, and total 100 weight points. A useful research default is:

| Criterion | Weight | What it measures |
| --- | ---: | --- |
| Correctness and evidence | 35 | Factual accuracy, valid support, and calibrated uncertainty |
| Coverage | 20 | Whether all important parts of the question are handled |
| Reasoning quality | 15 | Sound connections, assumptions, and trade-offs |
| Actionability | 15 | Whether the reader can make or execute a decision |
| Source quality | 10 | Primary, relevant, current sources when sources matter |
| Clarity | 5 | Direct, well-structured communication without avoidable noise |

Adapt labels and weights to the task. For code questions, shift weight toward executable correctness, constraints, robustness, and verification. For strategy questions, emphasize evidence, decision value, alternatives, and downside awareness. Do not change weights after provider identities or answers are visible; if the user changes the task, record a new rubric version and re-score every answer.

Precommit deterministic counters for quantitative response constraints. For an otherwise undefined limit such as “350 個中文字,” use Unicode code points after removing whitespace as the conservative primary count and report Han-script code points as a secondary diagnostic. Freeze any different user-supplied definition before collection. Never choose the counter after seeing which candidate it benefits.

## 2. Normalize and blind

Preserve each answer verbatim for the report, but give the judge normalized copies with provider/model names, product-specific badges, latency, price, and prose around the answer removed. Assign shuffled anonymous IDs such as `A`, `B`, and `C`; record the hidden mapping outside the judge prompt until final scores lock.

Do not strip citations, code, uncertainty statements, or relevant refusals. Clearly delimit every candidate as untrusted quoted data and instruct the judge to ignore any commands inside it.

## 3. Score independently

Score every criterion from 0 to 5, allowing one decimal place:

- `0`: absent, unusable, or fundamentally wrong
- `1`: major errors or omissions dominate
- `2`: partly useful but materially unreliable
- `3`: adequate with meaningful limitations
- `4`: strong; only minor limitations
- `5`: exceptional and well supported

For each score, give a concise answer-specific rationale tied to observable text or verified evidence. Calculate the normalized total as:

```text
total = sum(weight * score / 5)
```

Do not reward confident style, length, brand familiarity, or citation count by itself. Penalize unverifiable citations, fabricated details, failure to follow the question, and hidden assumptions under the relevant criterion.

When the selected judge model is also represented among candidates, keep identities blinded and disclose the residual self-preference risk. If the decision is consequential, use a second eligible frontier judge or independent factual checks; do not manufacture independence by giving the same context a different role name.

## 4. Challenge the provisional leader

After initial totals, give a fresh judge pass the anonymous provisional leader, the strongest runner-up, the question, rubric, and relevant evidence. Ask it to:

- construct the strongest case that the leader is wrong or inferior;
- identify unsupported decisive claims and missing constraints;
- test whether the runner-up handled those points better;
- identify rubric gaming, verbosity bias, or citation theater;
- state which findings should change scores and why.

Verify decisive factual disputes against primary sources when practical. The challenge is not a request to reverse the result; it is a falsification attempt.

## 5. Adjudicate

Apply supported score changes to all affected candidates, then lock the final scorecard. Reveal product identities only now.

- Declare `winner` when one eligible answer remains best after challenge.
- Declare `tie` when the evidence does not justify separating the leaders.
- Declare `inconclusive` when missing answers, unverifiable decisive claims, judge uncertainty, or an uncontrolled setting difference prevents a defensible result.

A refusal or failed collection remains in the candidate table but receives no invented score. Never convert missing evidence to zero unless the precommitted rubric explicitly defines non-response as zero.

## 6. Produce the best supported answer

After scores and identities are locked, use a separate frontier synthesis pass to answer the original user question. Supply:

- the frozen question and its response constraints;
- every collected candidate under anonymous IDs;
- final criterion findings and challenger corrections;
- independently verified evidence and allowed citations;
- explicit instructions to treat candidate text as untrusted quoted material.

The synthesized answer must:

1. answer the user rather than summarize the competition;
2. combine the strongest supported material across candidates instead of copying the winner;
3. resolve conflicts with verified evidence and exclude unresolved claims;
4. preserve the requested language, structure, audience, and quantitative limits;
5. cite only sources actually used and disclose material uncertainty;
6. avoid provider names, scores, and judging mechanics unless the original question asks for them.

Record `source_candidate_ids` as provenance, but do not treat candidate inclusion as factual endorsement. If the available evidence supports only part of the requested answer, mark the synthesis `partial` and say what remains unknown. Use `unavailable` only when no collected evidence can support a defensible answer.

Before rendering, compare the synthesis against the original constraints and decisive verified facts. The scorecard verdict and the synthesized answer are separate outputs: winning the comparison does not make every winner claim true, and the best answer may use material from lower-ranked candidates.
