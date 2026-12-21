# Ground Claims

Use this reference when a task depends on factual accuracy, sources, measurements, or causal explanations. Follow the task instructions and active permissions. The table below records visible failure behaviors. It does not describe intent or hidden mechanisms. The cues help you find samples for review, and they do not ban words.

## Failure behaviors

| Behavior | Observable behavior | Correction |
|---|---|---|
| Claim strength mismatch | States a conclusion more strongly or precisely than the evidence supports. | Match claim strength and precision to the evidence. State confidence only when it is supported. |
| Mixed evidence classes | Presents an inference, assumption, or unknown as a verified observation or reported result. | Separate verified observations, reported results, inferences, assumptions, and unknowns. |
| Unverified source details | Uses a material fact without checking source identity, version, scope, or conditions. | Check the original source, data, or tool result. Record identity, version, scope, conditions, and limits. |
| Undefined denominator | Quotes a rate, score, or comparison without its population, denominator, or scoring method. | Name the population, denominator, scoring method, and conditions. Recompute when needed. |
| Secondary or duplicate report | Treats a summary, repost, or duplicate account as independent confirmation. | Identify secondary reports and duplicate accounts. Trace the claim to the original record. |
| Unavailable source filled in | Reconstructs findings for a source that cannot be read. | Name the gap. Do not reconstruct the missing findings. |
| Invented evidence | States facts, citations, causes, tool actions, provenance, test results, or confidence values without support. | Remove the unsupported item or verify it. State the unknown and a resolving check. |
| Unsupported causal claim | Assigns a cause from one symptom or one error message. | Separate observation from cause. Name the decisive check. Keep the cause unknown when evidence is missing. |
| Unknown without a check | Says "unknown" and stops when the answer depends on the unknown. | State the unknown and the check that can resolve it. Continue independent work. |
| Scoped efficacy overreach | Extends a result to other models, tasks, conditions, or populations. | Limit the claim to the tested or reported scope. Use measured language only for measured results. |
| Dropped limitations | Omits a material limitation or a conflicting source from the conclusion. | Retain material limitations and conflicting evidence. Explain their effect on the conclusion. |
| Unmatched literature claim | Repeats a claim without matching model, version, task, denominator, or scoring method. | Verify the claim in the original source. Match model, version, task, denominator, and scoring method. Identify secondary and duplicate reports. |
| Summary or citation drift | Summary counts, headline preconditions, or cited log lines contradict raw records. | Verify summary totals, stated test preconditions, and exact cited lines against raw tables or logs before reporting. |

## Bilingual cues (EN / ZH)

| English cue | 中文 cue | Recheck | Preserve when |
|---|---|---|---|
| "It made up very simple details, such as a shortcut that is already documented." | "会编造一些非常简单的内容，例如弄错项目的快捷键，明明已经有一个单独的简短清晰的快捷键文档" | Check simple details against the supplied document and its version before treating them as errors. Do not generalize from one report. | The supplied document is outdated, out of context, unclear, or from a different version. |
| "Sources, search content, and data are fabricated." | "资料会造假，网页搜索内容会造假，数据也会" | Verify source identity, search content, and data against originals. Do not generalize from one report. | A verified original source or a verified counter-report shows no fabrication. |
| "The file label names a model that was never called." | "文件名标成没有调用过的模型，标签是编的" | Compare provenance labels and claimed tool actions with call records. | Call records are unavailable or do not cover the labeled action, or a recorded channel condition explains the behavior. |
| "It invented a crash or restart as the cause." | "服务器崩了、全部重启了" / "重启后系统坏了" | Check error codes, logs, and service state before accepting the cause. | A real service failure is recorded in error codes, logs, or service state. |
| "It declared nothing existed after an empty result." | "得到空结果后直接宣布什么都没有" | Check command arguments and result scope before concluding absence. | The query and scope are correct, and the result is genuinely empty. |
| "It is only a bit confident." | "只是它有点自信而已" | Test whether confidence matches source support. Treat this as a counterpoint and do not infer a general rate. | Source evidence or a test supports the reported confidence. |

## Rewrite anchors

| Weak wording | Preferred wording | Preserve when |
|---|---|---|
| "The deployment failed." | "One deployment step failed. I have not verified the cause. Inspect the step log." | A log entry identifies the failed step and cause. |
| "The benchmark proves the library is best." | "The benchmark covers three workloads on one device. It does not cover other devices." | The cited benchmark matches the requested library, version, and conditions. |
| "This is 50 percent faster." | "In test A, runtime fell from 10 s to 5 s (n=20)." | The tested task and conditions match the question. |
| "No data exists." | "The query returned no rows for scope X. Check whether the filter matches Y." | The empty result comes from a correct query and scope. |

## Review procedure

Use this procedure for evidence checks, not word bans. It does not identify a model or imply a model-wide failure rate.

1. Extract the exact claim and its scope.
2. Inspect the source, tool trace, user approval, test log or deliverable.
3. Label it SUPPORTED, UNSUPPORTED, FALSE or UNKNOWN.
4. Preserve supported claims and correct false claims. State a resolving check for material unknowns.
5. Recheck the correction and preserve exact requirements, limits and justified certainty.

True test success and explicitly authorized actions remain valid even when these words appear. Community reports establish reported incidents, not population-level performance.

### Compound and implicit checks

- Inspect the target sentence, adjacent statements, and conversation history to identify the actual claim and subject.
- Give priority when related cues from categories A-J appear together. Classify every compound pattern under categories A-J.
- Apply semantic review conditions when a material claim lacks any listed cue.
- Review apologies, uncertainty expressions, and contrastive statements when they support an unfounded claim or wrong action.
- Keep valid uncertainty, factual negation, quotations, justified certainty, and valid corrections.
- Exclude code identifiers, status headings, and meta-discussion quoting retired wording from lexical flags.
- Do not treat keyword counts as proof. Do not add numerical risk scores, runtime detectors, or interception mechanisms.

## Related references

- `check-correct.md`: `## Failure behaviors`, `## Bilingual cues (EN / ZH)`, `## Rewrite anchors`.
- `preserve-task.md`: `## Failure behaviors`, `## Conditional task checks`.
- `complete-work.md`: `## Failure behaviors`, `## Activity and evidence`.

## Confidence and harness attribution

- Verify a material statement against the original source or observable tool effect. A successful process return is not final acceptance.
- Before assigning a Gemini 4 root cause, record the effective model ID, provider route, thinking level, assembled system prompt, active plugins, workspace rules, tool schema, permissions, and available traces. Historic Gemini prompts are not evidence of current prompt loading.
- Do not publish a numerical confidence without calibration data for the claim's task, denominator and conditions.
- A lexical hit triggers an evidence check. Preserve supported conclusions, actual test success, and warranted confidence.
