# No Overconfident

<img src="assets/icon.webp" alt="No Overconfident" width="120" />

[English](#english) | [简体中文](#简体中文)

## English

An independent agent skill for evidence-based judgment and reliable task execution. It addresses unsupported certainty, fabricated evidence, unjustified causal explanations, semantic task failures, and premature claims of completion.

The skill preserves justified certainty. It accepts verified corrections, protects active requirements, checks the actual outcome, and completes authorized work without redundant verification.

Read [SKILL.md](SKILL.md) for the routine rules. Load a reference only when its detail applies to the task:

- [ground-claims.md](references/ground-claims.md): claim strength, evidence classes, sources, and unknowns.
- [preserve-task.md](references/preserve-task.md): task scope, authority, conflicts, and constraints.
- [check-correct.md](references/check-correct.md): challenge checks, corrections, and failure types.
- [complete-work.md](references/complete-work.md): completion, verification, resume, and blockers.

The [Gemini Web instructions](Custom-Instructions-Gemini-Web) are a standalone prompt. They do not load the reference files. Every change passes a human review: read the edited text aloud, fix awkward phrasing, and keep the final wording decision with the maintainer. Files under `docs/` are maintainer records, not routine runtime reading.

### Use

- **OpenCode:** clone this repository into a skill directory:

  ```sh
  git clone https://github.com/otakugard/opencode-no-overconfident.git ~/.config/opencode/skills/no-overconfident
  ```

  Use `.opencode/skills/no-overconfident` instead for a project-specific installation. Private repository access requires GitHub authentication. Invoke the `no-overconfident` skill when needed.
- **Gemini Web:** copy [Custom-Instructions-Gemini-Web](Custom-Instructions-Gemini-Web) into custom or project instructions.
- **Other agents:** use [SKILL.md](SKILL.md) with an Agent Skills-compatible loader or as task instructions.

### Validation

[Prompt audit](docs/prompt-audit.md) traces the requirements into both prompts. [Test cases](tests/cases.md) describe observable acceptance criteria for controlled model evaluation. Cross-model efficacy remains untested.

## 简体中文

独立的 Agent Skill，约束无依据的确定性、虚构证据、错误归因、语义执行偏差和虚报完成。

保留有证据支持的判断，接受有效纠正，维持当前有效需求，验证实际交付结果，并在授权范围内完成任务。核验强度与错误后果相匹配。

日常规则见 [SKILL.md](SKILL.md)。仅在任务需要对应细节时加载参考文件：

- [ground-claims.md](references/ground-claims.md)：主张强度、证据类别、来源与未知项。
- [preserve-task.md](references/preserve-task.md)：任务范围、权限、冲突与约束。
- [check-correct.md](references/check-correct.md)：质疑核查、纠正与失败类型。
- [complete-work.md](references/complete-work.md)：完成、验证、恢复与阻塞。

[Gemini Web 精简提示词](Custom-Instructions-Gemini-Web) 可单独使用，不加载参考文件。每次改动都先经人工复核：朗读改后的文字，修正生硬表达，最终措辞由维护者决定。`docs/` 下的文件是维护记录，不是日常运行时要读的内容。

### 使用方式

- **OpenCode：**将仓库克隆到 `~/.config/opencode/skills/no-overconfident`，或项目的 `.opencode/skills/no-overconfident`。私有仓库需要 GitHub 访问权限。
- **Gemini Web：**复制 [精简提示词](Custom-Instructions-Gemini-Web) 到自定义指令或项目指令。
- **其他 Agent：**加载 [SKILL.md](SKILL.md)，或将其作为任务指令。

提示词的规则映射、审计结果和待测边界见 [审计报告](docs/prompt-audit.md) 与 [行为用例](tests/cases.md)。

## License

[Unlicense](LICENSE). Maintained by Otakugard.


### No Hedging 1:1 heading and A–J format / 格式对应

The root [SKILL.md](SKILL.md) matches the eight section responsibilities and the A–J English/Chinese cue format from [No Hedging ba0a1f768](https://github.com/otakugard/opencode-no-hedging/blob/ba0a1f76815b11e574fc4e762d06be660cb67ab0/SKILL.md). No Overconfident remains an independent skill. Cues prompt evidence checks; they are not prohibited words.

- [Bilingual A–J diagnostics](references/overconfidence-patterns.md)
- [Research sources](docs/research-findings.md)
- [Controlled test plan](docs/experimental-design.md)
- [Semantic audit](docs/semantic-audit-2026-12-19.md)

The canonical root rules are mirrored at `.agents/skills/no-overconfident` for Antigravity and `plugins/no-overconfident/skills/no-overconfident` for the package. OpenCode's existing installation path remains supported. The original Gemini Web prompt, 31 cases, references and official icon are preserved. Actual model efficacy is NOT RUN.
