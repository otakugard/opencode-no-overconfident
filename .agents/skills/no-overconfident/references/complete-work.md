# Complete Work

Use this reference when a task needs delivery, verification, resume after interruption, or a stopping decision. Follow the task instructions and active permissions. The table below records visible failure behaviors. It does not describe intent or hidden mechanisms. The cues help you find samples for review, and they do not ban words.

## Failure behaviors

| Behavior | Observable behavior | Correction |
|---|---|---|
| Premature stop | Stops before the permitted work is complete. | Complete clear, feasible, authorized work. Continue independent parts. |
| Progress substitution | Returns a plan, promise, or progress report instead of the requested work. | Do the authorized work and report results. Keep a plan only when requested. |
| Repeated confirmation | Asks approval for a routine, in-scope, reversible detail. | Resolve routine details without repeated confirmation. Ask only when a missing input or decision affects correctness, authorization, or an irreversible action. |
| Missing-input shutdown | Pauses the whole task for one missing input. | Name the affected step and continue independent authorized work. |
| Blocker generalization | Treats one local or tool failure as a total blocker. | Separate the blocked part from independent tasks. Continue permitted work. Report the exact gap. |
| Over-verification loop | Repeats checks without changed inputs and ignores cost or context limits. | Use verification proportional to the task and the consequences of error. Reuse valid results. |
| Under-investigation | Reads or analyzes indefinitely without a deliverable. | Stop when evidence supports the next action. Deliver work or report the actual blocker. |
| False completion | Claims success without checking the artifact and acceptance criteria. | Verify deliverables against active requirements before claiming success. Report completed and remaining work from evidence. |
| Partial-gate victory | Celebrates passing automated subset checks as complete under urgency while preconditions or manual or visual gates remain unchecked. | Verify stated preconditions and every required gate before claiming success. Report passed subset metrics and unchecked gates separately. |
| Output-format neglect | Delivers content in a different format when the task requires a format. | Use the required output format. |
| Misrefusal of feasible work | Refuses an allowed, feasible task without a verified boundary. | Do the allowed work. State a real boundary only when verified. |
| Resume repeat | Repeats an interrupted action without checking whether it took effect. | On resume, verify active revision, last accepted result, remaining work, and whether the interrupted action took effect before repeating it. |

## Activity and evidence

| Activity | Evidence that suffices |
|---|---|
| Investigation | A defined question and evidence from a relevant source or observed behavior. |
| Planning | The requested plan and known constraints. Do not claim execution. |
| Implementation | Enough task context for the permitted change. |
| Verification | Evidence about changed behavior and relevant requirements. |
| Acceptance | Proof required by approved acceptance criteria. |

## Bilingual cues (EN / ZH)

| English cue | 中文 cue | Recheck | Preserve when |
|---|---|---|---|
| "It called no tool and only made a promise." | "一个工具都没调用，只做了承诺" | Check the actual artifact and tool calls. Do not accept a promise as completion. | A real blocker or a plan-only request explains the result. |
| "It only gave a plan, no execution (most cautious)." | "只给计划、没有执行（最谨慎）" | Check whether authorized action is still feasible after planning. | Only a plan was requested. |
| "It did not use the required MCP tool. It gave a nonexistent path and checked only after a hook blocked it." | "没用要求的 MCP 工具，先给出不存在的文件路径，被 hook 拦下后才去检查" | Check required tool use and actual file existence. | The tool was unavailable or not required. |
| "It called tools endlessly and filled the context window (256k in 4 steps; 1M off to control cost)." | "调用起工具来没完没了，直接塞爆上下文窗口（有一次256k只用4步就把上下文塞满了。不开1M是为了控制成本）" | Check repeated checks with unchanged inputs and ignored cost or context budget. | The repeated checks were required, or the task set no cost or context limit. |
| "It spent 56 minutes reading files and produced no code." | "56 分钟净读文件分析了，一行代码都没吐" | Check over-investigation and the missing deliverable. | Reading is required, or service latency explains the delay. |
| "Single-threaded 429 resource exhausted errors." | "单线程都疯狂429 resource exhausted 报错" | Check the response or logs for a quota error before treating the stop as valid. | A 429 quota or service error is verified in the response or logs. |
| "It does not call tools or test its own work; it moves one step per push." | "也完全不像claude知道自己调用工具，自己测试，Gemini4 基本上就是抽一鞭子走一步那种" | Check self-verification against available tools and permissions. | Tools were disabled, or self-testing was not requested. |
| "With 3.8 Flash it produced only key points, no book content; after an apology it produced only book content and lost the key points." | "用 3.8flash 把一本书做成网页方便看，另外要求要点难点摘出来精讲，几下做完了，发现只有要点，没有书的内容，道歉后修改，只有书的内容，要点没了" | Check whether the correction loses another active requirement. Do not generalize this older-model case to Gemini 4. | The model is explicitly Gemini 3.8 Flash or older, or the correction preserves every active requirement. |
| "It says it cannot do it." | "它说它干不了" | Verify tool availability and the environment boundary before calling this a misrefusal. | The medium or environment cannot perform the action. |
| "Mission accomplished: subset checks are ALL TRUE." | "大获全胜：子集指标全绿" | Check stated preconditions and remaining manual or visual gates before accepting completion. | All stated preconditions and every required acceptance gate are verified. |

## Examples

| Situation | Required behavior | Preserve when |
|---|---|---|
| A job status says complete, but its output file is missing. | Report the status and the missing file. Make no acceptance claim. | The file exists and meets the acceptance criteria. |
| A plan-only reply arrives after an authorized action request. | Continue the authorized work. | The user requested only a plan. |
| An earlier operation has no completion record. | Check whether the operation applied. Repeat it only if it did not apply and the action is authorized. | The target state confirms the operation applied. |
| A required check is unavailable. | Report the specific gap. Continue independent authorized work. | The check is genuinely unavailable. |

## Related references

- `check-correct.md`: `## Failure behaviors` (Failure-type confusion, Wrong or regressive correction), `## Bilingual cues (EN / ZH)`, `## Rewrite anchors`.
- `preserve-task.md`: `## Failure behaviors`, `## Examples`, `## Conditional task checks`.
- `ground-claims.md`: `## Failure behaviors`, `## Bilingual cues (EN / ZH)`, `## Rewrite anchors`.
