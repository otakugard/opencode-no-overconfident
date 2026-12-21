# No Overconfident

<img src="assets/icon.webp" alt="No Overconfident" width="120" />

[English](#english) | [中文](#中文)

## English

An independent Agent Skill that addresses excessive agreement, sycophancy, unsupported certainty, fabricated evidence, unjustified causal claims, and false claims of task completion.

### Intended use

- Ground conclusions in evidence.
- Correct factual and reasoning errors.
- Preserve task requirements and constraints.
- Verify results before reporting completion.

### Core principles

Match claim strength to evidence. Accept verified corrections. Preserve justified conclusions. Complete authorized work and report actual results.

Use [SKILL.md](SKILL.md) and its [references](references/) for agent instructions.

Read revised instructions aloud. The maintainer makes the final wording decision.

### Installation

**OpenCode**

```sh
git clone https://github.com/otakugard/opencode-no-overconfident.git ~/.config/opencode/skills/no-overconfident
```

For project installation, use `.opencode/skills/no-overconfident`.

**Antigravity**

Use [.agents/skills/no-overconfident](.agents/skills/no-overconfident).

**Gemini Web**

Copy [Custom-Instructions-Gemini-Web](Custom-Instructions-Gemini-Web) into custom or project instructions.

**Codex / ChatGPT desktop**

Open **Customize → Plugins → Add → Add plugin marketplace**.

- Source: `https://github.com/otakugard/opencode-no-overconfident.git`
- Git ref: `main`
- Sparse paths: empty

Install **No Overconfident**. Refresh the marketplace to get updates.

### Plugin maintenance

Maintain the root `SKILL.md` and `references/` as the canonical sources. Synchronize the packaged copies and update the plugin version in the same commit. Run `python3 tests/verify.py` with PyYAML and Pillow. Maintain the [verification records](docs/local-verification.md) and [semantic audit](docs/semantic-audit.md).

## 中文

独立的 Agent Skill，约束过度附和、过度奉承、无依据的确定性、虚构证据、错误归因和虚报任务完成。

### 预期用途

- 根据证据得出结论。
- 纠正事实与推理错误。
- 保留任务需求与约束。
- 验证结果后报告完成。

### 核心原则

使主张强度与证据相匹配。接受经过验证的纠正。保留有依据的结论。在授权范围内完成任务并报告实际结果。

Agent 指令见 [SKILL.md](SKILL.md) 及其[参考文件](references/)。

朗读修改后的指令，最终措辞由维护者决定。

### 安装

**OpenCode**

将仓库克隆至 `~/.config/opencode/skills/no-overconfident`，或项目的 `.opencode/skills/no-overconfident`。

**Antigravity**

使用 [.agents/skills/no-overconfident](.agents/skills/no-overconfident)。

**Gemini Web**

将 [Custom-Instructions-Gemini-Web](Custom-Instructions-Gemini-Web) 复制到自定义指令或项目指令。

**Codex / ChatGPT 桌面应用**

打开 **Customize → Plugins → Add → Add plugin marketplace**。

- Source：`https://github.com/otakugard/opencode-no-overconfident.git`
- Git ref：`main`
- Sparse paths：留空

安装 **No Overconfident**。刷新 Marketplace 获取更新。

### 插件维护

以根目录 `SKILL.md` 和 `references/` 为规范来源。在同一提交中同步打包副本并更新插件版本。使用 PyYAML 和 Pillow 运行 `python3 tests/verify.py`。维护[验证记录](docs/local-verification.md)与[语义审计](docs/semantic-audit.md)。

## References

[Bibliography](docs/bibliography.md) · [Research findings](docs/research-findings.md) · [Experimental design](docs/experimental-design.md)

### Academic research

- Apostolakis, E., Hamdi, E., Jahedazad, S., & Lejeune, E. (2026). *TrussTutor-Bench: Benchmarking large language models on solution accuracy, sycophancy, and error detection in statics* [Preprint]. arXiv. https://arxiv.org/abs/2610.38917
- Bhattacharjee, H., Sheynin, Y., Singhal, S., Subramonian, A., Samanta, A., Michael, J., Milli, S., Nickel, M., & Shi, C. (2026). *From preference data to personalization: Tracing sycophancy in large language models* [Preprint]. arXiv. https://arxiv.org/abs/2611.21650
- Bo, J. Y., Kazemitabaar, M., Deng, M., Inzlicht, M., & Anderson, A. (2026). Invisible saboteurs: Sycophantic LLMs mislead novices in problem-solving tasks. In *Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems* (pp. 1–31). Association for Computing Machinery. https://doi.org/10.1145/3772318.3791365
- Cim, M., Topcu, B., & Kandemir, M. T. (2026). *Termination lag: Coding agents solve early but stop late* [Preprint]. arXiv. https://arxiv.org/abs/2611.14960
- ffrench-Constant, M., Yang, D., Huang, X., & Kapoor, S. (2026). *ConfidenceBench: Evaluating confidence calibration in large language models* [Preprint]. arXiv. https://doi.org/10.48550/arXiv.2607.20526
- Gabor, J., Lynch, J., & Rosenfeld, J. (2025). *EvilGenie: A reward hacking benchmark* [Preprint]. arXiv. https://arxiv.org/abs/2511.21654
- Hong, J., Byun, G., Kim, S., & Shu, K. (2025). Measuring sycophancy of language models in multi-turn dialogues. In C. Christodoulopoulos, T. Chakraborty, C. Rose, & V. Peng (Eds.), *Findings of the Association for Computational Linguistics: EMNLP 2025* (pp. 2239–2259). Association for Computational Linguistics. https://doi.org/10.18653/v1/2025.findings-emnlp.121
- Huang, H., & Zhang, T. (2026). *Anatomy of LLM sycophancy: What a flip rate hides* [Preprint]. arXiv. https://arxiv.org/abs/2610.06522
- Ibrahim, L., Hafner, F. S., & Rocher, L. (2026). Training language models to be warm can reduce accuracy and increase sycophancy. *Nature, 652*(8112), 1159–1165. https://doi.org/10.1038/s41586-026-10410-0
- Jeon, H., Lim, D., Kim, K., Choi, D., & Shin, J. (2026). DoG: Sniffing out overconfidence in LLM agents via post-hoc trajectory restructuring. In *Advances in Neural Information Processing Systems 39* (NeurIPS 2026). https://arxiv.org/abs/2612.03206
- Kim, T. M., Luo, L., Kim, S. E., Manrai, A. K., Topol, E., & Rajpurkar, P. (2026). The doctor will agree with you now: Sycophancy of large language models in multi-turn medical conversations. In V. Danilova, M. Kurfalı, Y. Söderfeldt, J. Reed, & A. Burchell (Eds.), *Proceedings of the 1st Workshop on Linguistic Analysis for Health (HeaLing 2026)* (pp. 19–34). Association for Computational Linguistics. https://doi.org/10.18653/v1/2026.healing-1.2
- Li, J., Du, X., Liu, A., Shi, J., & Cui, J. (2026). Agent-Trident: A three-level progressive diagnostic benchmark for tool-use hallucination in LLM agents. In H.-Y. Lee, S. Dev, J. Li, & D. Elliott (Eds.), *Findings of the Association for Computational Linguistics: EMNLP 2026* (pp. 39738–39761). Association for Computational Linguistics. https://doi.org/10.18653/2026.findings-emnlp.1862
- Liu, K., Liu, Y., Ju, J., Ruan, M., Lei, X., Li, P., & Liu, Y. (2026). *Instructions are evidence, not objectives: Measuring outcome alignment of agents* [Preprint]. arXiv. https://arxiv.org/abs/2610.17757
- Liu, X., Zhang, Y. E., Kasprova, V., Rabbani, P., Zahraei, P. S., Zhang, T., Ebrahimpour-Boroojeny, A., & Chandrasekaran, V. (2026a). *AgentAbstain: Do LLM agents know when not to act?* [Preprint]. arXiv. https://arxiv.org/abs/2607.10059
- Liu, X., Yang, X., Li, Z., Li, P., & He, R. (2026b). AgentHallu: Benchmarking automated hallucination attribution of LLM-based agents. In H.-Y. Lee, S. Dev, J. J. Li, & D. Elliott (Eds.), *Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing* (pp. 21290–21315). Association for Computational Linguistics. https://doi.org/10.18653/2026.emnlp-main.925
- Luo, H., Wen, B., & Wang, L. L. (2026). Agentic abstention: Do agents know when to stop instead of act? In *Advances in Neural Information Processing Systems 39* (NeurIPS 2026). https://doi.org/10.48550/arXiv.2606.28733
- Park, H., & Choi, B. (2026). *When do agent loops mistake stagnation for progress? Self-evaluation bias and externally grounded verification in long-running autonomous LLM agent loops* [Preprint]. arXiv. https://arxiv.org/abs/2607.25152
- Soni, H. (2026). *ToolFailBench: Diagnosing tool-use failures in LLM agents* [Preprint]. arXiv. https://doi.org/10.48550/arXiv.2607.04686
- Tang, N., Chen, C., Xu, G., Shi, Y., Huang, Y., McMillan, C., Dong, T., & Li, T. J.-J. (2026). *How coding agents fail their users: A large-scale analysis of developer-agent misalignment in 20,574 real-world sessions* [Preprint]. arXiv. https://arxiv.org/abs/2605.29442
- Xu, G., Zhang, R., Wu, X., & Chen, H. (2026). *What coding agents leave unsaid: Measuring task-state gaps between execution and reports* [Preprint]. arXiv. https://arxiv.org/abs/2610.20003
- Xuan, W., Zeng, Q., Qi, H., Xiao, Y., Wang, J., & Yokoya, N. (2026). *The confidence dichotomy: Analyzing and mitigating miscalibration in tool-use agents* [Preprint]. arXiv. https://doi.org/10.48550/arXiv.2601.07264
- Yang, G., Hosseinmardi, H., Liu, F., & Ghasemian, A. (2026). *Beyond the sycophancy score: How task, model, and pressure shape LLM yielding* [Preprint]. arXiv. https://arxiv.org/abs/2610.08840
- Zhang, H., Chew, A., Soe, R., Taha, A., Li, R., Shah, A., & Chaudhary, M. (2026). Stubborn or sycophantic? Auditing what sycophancy evaluations measure. In *NeurIPS 2026 Workshop on AI Evaluation (TAE)*. https://ahmedtaha.io/publications/stubborn-or-sycophantic/
- Zhang, J., Xiong, C., & Wu, C.-S. (2026). *Agentic confidence calibration* [Preprint]. arXiv. https://doi.org/10.48550/arXiv.2601.15778
- Zhang, S., Dong, Z., Li, X., Ji, T., & Yang, C. (2026). *When local progress misleads: Reachability judgment and premature completion in tool-calling language models* [Preprint]. arXiv. https://arxiv.org/abs/2612.17897
- Zhang, W., Sun, Y., Huang, P., Pu, J., Lin, H., & Song, D. (2025). *MIRAGE-Bench: LLM agent is hallucinating and where to find them* [Preprint]. arXiv. https://arxiv.org/abs/2507.21017
- Zhao, B., Srikanth, D., Wu, Y., & Jiang, Z. (2026). *SpecBench: Measuring reward hacking in long-horizon coding agents* [Preprint]. arXiv. https://arxiv.org/abs/2605.21384

### Historical methods and background

- Cuadron, A., Li, D., Ma, W., Wang, X., Wang, Y., Zhuang, S., Liu, S., Gaspar Schroeder, L., Xia, T., Mao, H., Thumiger, N., Desai, A., Stoica, I., Klimovic, A., Neubig, G., & Gonzalez, J. E. (2025). *The danger of overthinking: Examining the reasoning-action dilemma in agentic tasks* [Preprint]. arXiv. https://doi.org/10.48550/arXiv.2502.08235
- Lee, J. D., & See, K. A. (2004). Trust in automation: Designing for appropriate reliance. *Human Factors, 46*(1), 50–80. https://doi.org/10.1518/hfes.46.1.50.30392
- Moore, D. A., & Healy, P. J. (2008). The trouble with overconfidence. *Psychological Review, 115*(2), 502–517. https://doi.org/10.1037/0033-295X.115.2.502

### Engineering and official references

- Agent Skills. (n.d.). *Specification*. Retrieved December 19, 2026, from https://agentskills.io/specification
- Google AI for Developers. (n.d.). *Gemini deprecations*. Retrieved December 19, 2026, from https://ai.google.dev/gemini-api/docs/deprecations
- Google Antigravity. (n.d.-a). *Agent skills*. Retrieved December 19, 2026, from https://antigravity.google/docs/skills/
- Google Antigravity. (n.d.-b). *Build plugins*. Retrieved December 19, 2026, from https://antigravity.google/docs/build-plugins/
- Google Antigravity. (n.d.-c). *Customization discovery*. Retrieved December 19, 2026, from https://antigravity.google/docs/customization-discovery/
- Google Antigravity. (n.d.-d). *Marketplace*. Retrieved December 19, 2026, from https://antigravity.google/docs/marketplace/
- Google Antigravity. (n.d.-e). *Plugins*. Retrieved December 19, 2026, from https://antigravity.google/docs/plugins/
- Google Antigravity. (n.d.-f). *Rules*. Retrieved December 19, 2026, from https://antigravity.google/docs/rules/
- Google Antigravity. (n.d.-g). *Verification and guardrails*. Retrieved December 19, 2026, from https://antigravity.google/docs/learn/verification-and-guardrails/
- Google DeepMind. (2026, October 13). *Gemini 4 Argon model card*. https://deepmind.google/models/model-cards/gemini-4-argon/
- Google DeepMind. (2026, October). *Gemini 4 Argon safety & security report* [PDF]. https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf
- Google DeepMind. (2026, November 10). *Gemini 4 Carbon model card*. https://deepmind.google/models/model-cards/gemini-4-carbon/
- Google DeepMind. (2026, November). *Gemini 4 Carbon safety & security report* [PDF]. https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf
- Google DeepMind. (2026, November 12). *Gemini 4 Hydrogen model card*. https://deepmind.google/models/model-cards/gemini-4-hydrogen/
- Google DeepMind. (2026, November). *Gemini 4 Hydrogen safety & security report* [PDF]. https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_safety_report.pdf
- Google DeepMind. (2026, November 18). *Gemini 4 Neon model card*. https://deepmind.google/models/model-cards/gemini-4-neon/
- Google DeepMind. (2026, November). *Gemini 4 Neon safety & security report* [PDF]. https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_safety_report.pdf
- Kavukcuoglu, K. (2026, November 12). *Introducing Gemini 4 Hydrogen for agentic workflows*. Google. https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/
- OpenAI. (n.d.-a). *Package your plugin*. Retrieved December 19, 2026, from https://developers.openai.com/plugins/build/plugins
- OpenAI. (n.d.-b). *Upload and submit your plugin*. Retrieved December 19, 2026, from https://developers.openai.com/plugins/deploy/submission
- OpenCode. (2026, July 15). *refactor(core): Select system prompts through plugins* (Commit 720f062) [Source code change]. GitHub. https://github.com/anomalyco/opencode/commit/720f062cd0d6f093cf442e694b90883fa8c9fa61
- OpenCode. (2026, August 20). *refactor(core): Remove legacy Gemini system prompt* (Commit ea43a16) [Source code change]. GitHub. https://github.com/anomalyco/opencode/commit/ea43a16b7dc63039c9afcbba7ed05efaa094ab8c
- OpenCode. (2026). *Model-specific prompt optimization* [Source code, dev branch, commit ea61326689]. GitHub. https://github.com/anomalyco/opencode/blob/ea6132668942ba9e49bbe2a9253a934e8f1c7c56/packages/core/src/plugin/optimize.ts
- OpenCode. (n.d.-a). *Plugins*. Retrieved December 19, 2026, from https://opencode.ai/docs/plugins/
- OpenCode. (n.d.-b). *Skills*. Retrieved December 19, 2026, from https://opencode.ai/docs/skills/

### Community reports

- Guia_Lenta. (2026, December 3). *[Bug report] Gemini 4 Hydrogen — Multi-turn context drift, negative constraint failures & sycophancy loop in Gemini App* [Online forum post]. Google AI Developers Forum. https://discuss.ai.google.dev/t/bug-report-gemini-4-hydrogen-multi-turn-context-drift-negative-constraint-failures-sycophancy-loop-in-gemini-app/209096
- Le0. (2026, December 2). *[Bug] Gemini 4 Hydrogen severe EOS / turn-termination failures (multi-turn runaway, \x0c form-feed leakage, 6-min post-tool stall) — no response to in-app feedback* [Online forum post]. Google AI Developers Forum. https://discuss.ai.google.dev/t/bug-gemini-4-hydrogen-severe-eos-turn-termination-failures-multi-turn-runaway-x0c-form-feed-leakage-6-min-post-tool-stall-no-response-to-in-app-feedback/208154
- mqrkin. (2026, November 19). *[Bug] Gemini 4 全系列自 2026-11-18 06:45 UTC 起严重降智：思考消失（188 字节占位签名）、thinking_store 回填占位块、normalize_identity 移动 system prompt（附日志与 A/B）* (Issue No. 3997) [GitHub issue]. GitHub. https://github.com/lbjlaq/Antigravity-Manager/issues/3997
- SHV_J. (2026, December 8). *[Bug] Critical quality and alignment regression in Gemini 4 Carbon* [Online forum post]. Google AI Developers Forum. https://discuss.ai.google.dev/t/bug-critical-quality-and-alignment-regression-in-gemini-4-carbon/211071
- weiyunjun. (2026, October 24). *Gemini 4 Argon 进一步降智* (Topic No. 1251450) [Online forum post]. V2EX. https://www.v2ex.com/t/1251450

## License

[Unlicense](LICENSE). Maintained by Otakugard.
