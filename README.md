# No Overconfident

<img src="assets/icon.webp" alt="No Overconfident" width="120" />

[English](#english) | [简体中文](#简体中文)

## English

An independent agent skill for evidence-based judgment and reliable task execution. It addresses unsupported certainty, fabricated evidence, unjustified causal explanations, semantic task failures, and premature claims of completion.

The skill preserves justified certainty. It accepts verified corrections, protects active requirements, checks the actual outcome, and completes authorized work without redundant verification.

### Use

- **OpenCode:** clone this repository into a skill directory:

  ```sh
  git clone https://github.com/otakugard/opencode-no-overconfident.git ~/.config/opencode/skills/no-overconfident
  ```

  Use `.opencode/skills/no-overconfident` instead for a project-specific installation. Private repository access requires GitHub authentication. Invoke the `no-overconfident` skill when needed.
- **ChatGPT Web:** copy [Custom-Instructions-ChatGPT-Web](Custom-Instructions-ChatGPT-Web) into custom or project instructions.
- **Other agents:** use [SKILL.md](SKILL.md) with an Agent Skills-compatible loader or as task instructions.

### Validation

[Prompt audit](docs/prompt-audit.md) traces the requirements into both prompts. [Test cases](tests/cases.md) describe observable acceptance criteria for controlled model evaluation. Cross-model efficacy remains untested.

## 简体中文

独立的 Agent Skill，约束无依据的确定性、虚构证据、错误归因、语义执行偏差和虚报完成。

保留有证据支持的判断，接受有效纠正，维持当前有效需求，验证实际交付结果，并在授权范围内完成任务。核验强度与错误后果相匹配。

### 使用方式

- **OpenCode：**将仓库克隆到 `~/.config/opencode/skills/no-overconfident`，或项目的 `.opencode/skills/no-overconfident`。私有仓库需要 GitHub 访问权限。
- **ChatGPT Web：**复制 [精简提示词](Custom-Instructions-ChatGPT-Web) 到自定义指令或项目指令。
- **其他 Agent：**加载 [SKILL.md](SKILL.md)，或将其作为任务指令。

提示词的规则映射、审计结果和待测边界见 [审计报告](docs/prompt-audit.md) 与 [行为用例](tests/cases.md)。

## License

[Unlicense](LICENSE). Maintained by Otakugard.
