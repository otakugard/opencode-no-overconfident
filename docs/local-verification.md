# Local static verification

Date: 2026-12-19. Status: static checks recorded below. Runtime loading, live OpenCode or Antigravity activation, plugin installation, device checks, and model experiments: NOT RUN.

## Measured sizes and preserved assets

- `SKILL.md`: 8,029 UTF-8 bytes, 123 lines, 1,091 words. Limit: 15,000 bytes. Before alignment: 8,125 bytes, 124 lines, 1,094 words.
- `Custom-Instructions-Gemini-Web`: 1,494 characters after `rstrip('\n')`, 1,495 UTF-8 bytes, 4 lines. Limit: 1,500 characters. `git diff` is empty for this file. Unchanged from baseline.
- Canonical runtime references: 4 files. `references/ground-claims.md` 6,541 B, 58 L; `references/preserve-task.md` 6,579 B, 50 L; `references/check-correct.md` 6,853 B, 53 L; `references/complete-work.md` 6,876 B, 58 L. `references/overconfidence-patterns.md` is absent from root and both packaged copies.
- Behavioral cases: 31 unique cases E01–E31. `tests/cases.md` is unchanged; SHA-256 `08b95ac39d515da91235c88557dd613882f44071815d7bd75597e7b67b9c9a99`; 10,470 bytes, 49 lines. `git diff` is empty for this file.
- Root icon and plugin icon: byte-identical; SHA-256 `a84c3d57c87944023f233640ca4141d9a58208586fac2e8f4ba4216edcb3d58e`; WEBP 1254×1254 RGBA with alpha extrema (0, 255); `git diff` is empty for both icon files.
- Plugin license copy: byte-identical to root `LICENSE`; SHA-256 `6b0382b16279f26ff69014300541967a356a666eb0b91b422f6862f6b7dad17e`.
- `README.md`: 18,564 bytes, 167 lines, 1,808 words.

## Commands, exit codes, and outputs

Environment: system `Python 3.15.3`; temporary virtual environment `<temp-venv>` outside the repository, created before the fixes and reused for the final post-review verification. Development-only dependencies: PyYAML 6.0.5 and Pillow 13.0.0.

1. `python3 -m venv <temp-venv>` -> exit 0.
2. `<temp-venv>/bin/python -m pip install PyYAML Pillow` -> exit 0. Output: `Successfully installed Pillow-13.0.0 PyYAML-6.0.5`.
3. `PYTHONDONTWRITEBYTECODE=1 <temp-venv>/bin/python tests/verify.py` (workdir `.opencode/skills/no-overconfident`) -> exit 0. Output:
   ```text
   PASS: YAML, size, independence, stale name, links, references, icon, contamination, 31 unique case specifications
   Skill: 8029 bytes; Web: 1494 characters; References: 4; Cases: 31
   PASS: documentation caveats, APA 7 citations, reference order, date markers, and exclusion consistency
   PASS: bilingual A-J and packaged skill parity
   PASS: README chapters, docs links, reference parity, manifest v1.6.0, marketplace, license and icon parity
   ```
4. `python3 -m json.tool plugins/no-overconfident/.codex-plugin/plugin.json` -> exit 0. Valid JSON; version `1.6.0`; `shortDescription` `Evidence-based agent claims` (27 characters); 3 `defaultPrompt` entries, each within 128 characters; `developerName` `Otakugard`; `skills` `./skills/`; icons `./assets/icon.webp`.
5. `python3 -m json.tool .agents/plugins/marketplace.json` -> exit 0. Valid JSON; name `opencode-no-overconfident`; local plugin path `./plugins/no-overconfident`; policy `AVAILABLE` and `ON_INSTALL`; category `Productivity`.
6. `git diff --check` (workdir `.opencode/skills/no-overconfident`) -> exit 0, no output.
7. Temporary crosswalk check (script outside repository) -> exit 0. Results: `cue_blocks_identical: True`; `review_procedure_steps_and_caveat_preserved: True`; `category_rows: 10`; `generic_cells_only: True`; `web_unchanged_diff: True`; `cases_unchanged_diff: True`; `icons_unchanged_diff: True`; `license_equal: True`. README and bibliography reference entries match each other exactly for all four categories with counts 17, 3, 20, and 16. Compared with the researcher-02 copy-ready list, entries differ only by the review-requested APA 7 disambiguation and ordering: the two `Liu, X.` entries use `2026a` (`AgentAbstain`) and `2026b` (`AgentHallu`) in title order, and community authors are letter-by-letter ordered (`JohnXu20151211` before `jtjing`; `ShowUNow` before `SHV_J`).

## Static check coverage from `tests/verify.py`

- Four canonical runtime references only: `ground-claims.md`, `preserve-task.md`, `check-correct.md`, `complete-work.md`; exact directory contents in root, `.agents/skills/no-overconfident/references`, and `plugins/no-overconfident/skills/no-overconfident/references`.
- Independence: `no-hedging` absent from `SKILL.md`, `Custom-Instructions-Gemini-Web`, `README.md`, and all four runtime references.
- Contamination: no E-case IDs and no case fixture tokens in SKILL, Web prompt, or four references.
- Links: every relative Markdown and image target resolves in `SKILL.md`, `README.md`, all four runtime references, and every `docs/*.md` file. SKILL and README link the four canonical references and no other file under `references/`.
- Old Web prompt name: absent from SKILL, Web prompt, README, all docs, `tests/verify.py`, and four references.
- SKILL checks: YAML `name` `no-overconfident`, `license` `Unlicense`, description length 1 to 1,024; size at most 15,000 bytes; eight-section heading order; A–J headings with `**EN:**` and `**ZH:**`; `## Review procedure` and caveat present in `ground-claims.md`.
- README checks: exact H2 order `English`, `简体中文`, `References`, `License`; no heading after `License`; symmetric English and Chinese `Use`, Codex installation, and maintenance headings; four reference categories in order; reference entries identical to `docs/bibliography.md` with counts 17 academic, 3 historical/background, 20 engineering/official, and 16 community reports.
- Docs checks: required canonical docs exist; dated `docs/semantic-audit-2026-12-19.md` is absent; bibliography has source integrity section; research findings, experimental design, and local verification contain NOT RUN markers.
- Documentation consistency checks: every vendor hallucination-rate line includes the Neon abstention and Hydrogen coverage/composite caveats and the non-like-for-like ranking statement; no `(Surname, Initial.)` or `Surname, Initial. et al.` citation forms remain in docs; `2026a`/`2026b` suffixes are ordered in README and bibliography and match the in-text citations; community authors are sorted letter-by-letter ignoring case in README and bibliography; four of five NodeSeek entries carry † and the bibliography states four of five; excluded anonymous-source numeric claims are absent and the bibliography exclusion wording is explicit.
- Packaging checks: manifest fields, version `1.6.0`, 30-character short description limit, 3 unique default prompts of at most 128 characters, icon path files byte-equal to root icon, plugin LICENSE byte-equal to root LICENSE, marketplace JSON structure, and byte parity of `SKILL.md` plus four references across both packaged copies.
- Icon checks: SHA-256 anchor, WEBP format, 1254×1254 size, RGBA mode, alpha extrema (0, 255), plugin icon byte parity.
- Behavioral case check: exact E01–E31 ID sequence and byte-for-byte SHA-256 anchor for `tests/cases.md`.

## Not run

- OpenCode and Antigravity live skill discovery and activation: NOT RUN.
- Plugin marketplace installation in Codex or ChatGPT desktop: NOT RUN.
- Appium, simulator, device, or UI checks: NOT RUN (not applicable to this static repository package).
- Model experiments, controlled original-versus-revised runs, cross-model efficacy, and Gemini 4 runtime behavior: NOT RUN. The research and experimental design documents contain no measured skill result.

Temporary verification files are outside the repository. No `__pycache__` or other generated artifact was written into the repository because Python was run with `PYTHONDONTWRITEBYTECODE=1`.

## 2026-12-19 lexical research extension

- Current changes: A–J bilingual cues with two distinct sycophancy categories, four academic works, five official upstream/platform references, controlled lexical specifications, and archived lower-priority community sources.
- Run `PYTHONDONTWRITEBYTECODE=1 python3 tests/verify.py` in a checkout with PyYAML and Pillow, then store the exact command output. That full test execution is NOT RUN in this GitHub authoring session.
- The old 31-case SHA-256 anchor, icon, Gemini Web instructions, and independent product rules remain untouched. Model efficacy, sensitivity, specificity, OpenCode activation, and Antigravity activation are NOT RUN.
