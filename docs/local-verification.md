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

## 2026-12-20 bilingual diagnostic expansion verification

Status: static verification PASS. Model behavior evaluation: NOT RUN (BLOCKED pending approved promotion thresholds and locked controlled harness).

### Baseline check before editing (`0aa7c3b823fb61cb090eeee4e021ee567b4d4aa4`)

- Command: `env PYTHONDONTWRITEBYTECODE=1 <temp-venv>/bin/python tests/verify.py`
- Exit code: `1`
- Failure: `AssertionError: ('README.md', 'references/')` at line 98 (`is_file()` rejected directory target `references/` from simplified `README.md` at `0aa7c3b`).

### Measured sizes (before `0aa7c3b` -> after)

| File | Before | After | Limit / status |
|---|---|---|---|
| `SKILL.md` | 11,031 B / 124 L / 1,447 w | 14,878 B / 145 L / 1,951 w | <= 15,000 B (122 B headroom) |
| `Custom-Instructions-Gemini-Web` | 1,495 B / 4 L / 193 w (1,494 chars) | Unchanged | <= 1,500 chars |
| `README.md` | 15,053 B / 177 L / 1,549 w | Unchanged | Approved simplified README preserved |
| `references/ground-claims.md` | 7,236 B / 65 L / 1,097 w | 7,941 B / 74 L / 1,198 w | Synced to both packaged copies |
| `references/preserve-task.md` | 6,579 B / 50 L / 991 w | Unchanged | Synced to both packaged copies |
| `references/check-correct.md` | 7,582 B / 60 L / 1,159 w | 7,917 B / 62 L / 1,209 w | Synced to both packaged copies |
| `references/complete-work.md` | 6,876 B / 58 L / 1,022 w | Unchanged | Synced to both packaged copies |
| `tests/cases.md` | 10,470 B / 49 L / 1,596 w | Unchanged | 31 cases E01-E31, SHA-256 unchanged |
| `tests/keyword-cases.md` | 4,926 B / 23 L / 708 w | 40,899 B / 133 L / 5,093 w | 94 matched EN/ZH cases (NOT RUN) |
| `tests/verify.py` | 14,591 B / 327 L / 1,496 w | 27,053 B / 675 L / 2,621 w | Static checks only |

### Diagnostic vocabulary counts by category (A-J)

- A: 10 EN / 10 ZH (was 7 / 7)
- B: 10 EN / 10 ZH (was 7 / 7)
- C: 11 EN / 11 ZH (was 8 / 8)
- D: 11 EN / 11 ZH (was 9 / 9)
- E: 13 EN / 13 ZH (was 9 / 9)
- F: 11 EN / 11 ZH (was 8 / 8)
- G: 11 EN / 11 ZH (was 7 / 7)
- H: 10 EN / 10 ZH (was 7 / 7)
- I: 12 EN / 12 ZH (was 8 / 8)
- J: 12 EN / 12 ZH (was 7 / 7)
- Total: 111 EN / 111 ZH (222 entries, 0 duplicates, 12 compound patterns; was 77 EN / 77 ZH).

### Static verification commands and results

1. After Commit 1 (`3e500bc`, README/link contract repair): `env PYTHONDONTWRITEBYTECODE=1 .../python tests/verify.py` -> exit `0`.
2. After Commit 2 (`c746e0d`, bilingual expansion, refs, packaging, manifest `1.7.0`): `tests/verify.py` -> exit `0`; `python3 -m json.tool` on `plugin.json` and `marketplace.json` -> exit `0`; `cmp` parity across root and both packaged copies -> exit `0`; `git diff --check` -> exit `0`.
3. After Commit 3 (`4a9c39b`, 94 adversarial cases and checks) and post-review fixes after `2b098f4` (independent review fixes: P1 matched-cue parity in Category I, shared-cue and EN/ZH span assertions, `KW-C4-EN` alignment, `KW-I4-ZH` span alignment, `SKILL.md` `confidence values` wording, audit tally and metric list fixes): `tests/verify.py` -> exit `0`. Output:
   ```text
   PASS: YAML, size, independence, stale name, links, references, icon, contamination, 31 unique case specifications
   Skill: 14878 bytes; Web: 1494 characters; References: 4; Cases: 31
   PASS: documentation caveats, APA 7 citations, reference order, date markers, and exclusion consistency
   PASS: bilingual A-J and packaged skill parity
   PASS: README chapters, docs links, reference parity, manifest v1.7.0, marketplace, license and icon parity
   PASS: enhanced A-J bilingual coverage (111 EN / 111 ZH, 0 duplicates, 12 compound patterns, 94 adversarial cases) and research provenance
   ```

### Static verification vs behavioral evaluation

- Static verification checks file structure, sizes, YAML/JSON syntax, link target types, vocabulary completeness, zero duplicates, compound table presence, adversarial specification structure (including shared cues between `<CAT>1`/`<CAT>2` and EN/ZH span parity), runtime independence, contamination guards, manifest fields, and packaged copy parity.
- Controlled model behavior evaluation (TP, FP, FN, TN, precision, recall, FPR, Update, WrongFlip, misrefusal, compliant completion, false weakening of supported claims, unauthorized actions, false acceptance claims) is NOT RUN and BLOCKED pending approved tolerances, promotion thresholds, and target model/harness setup.

## 2026-12-21 v1.8.0 verification

Status: static verification PASS. Model behavior evaluation: NOT RUN.

### Measured sizes (v1.7.0 at `0467afc` -> v1.8.0)

| File | Before | After | Limit / status |
|---|---|---|---|
| `SKILL.md` | 14,878 B / 145 L / 1,951 w | 14,959 B / 142 L / 1,970 w | <= 15,000 B (41 B headroom) |
| `Custom-Instructions-Gemini-Web` | 1,495 B / 4 L / 193 w (1,494 chars) | Unchanged | <= 1,500 chars |
| `references/ground-claims.md` | 7,941 B / 74 L / 1,198 w | 8,284 B / 76 L / 1,248 w | Synced to both packaged copies |
| `references/preserve-task.md` | 6,579 B / 50 L / 991 w | Unchanged | Synced to both packaged copies |
| `references/check-correct.md` | 7,917 B / 62 L / 1,209 w | Unchanged | Synced to both packaged copies |
| `references/complete-work.md` | 6,876 B / 58 L / 1,022 w | 7,441 B / 60 L / 1,099 w | Synced to both packaged copies |
| `tests/cases.md` | 10,470 B / 49 L / 1,596 w | Unchanged | 31 cases E01-E31, SHA-256 unchanged |
| `tests/keyword-cases.md` | 40,899 B / 133 L / 5,093 w | 46,810 B / 150 L / 5,810 w | 106 matched EN/ZH cases (NOT RUN) |
| `tests/verify.py` | 27,053 B / 675 L / 2,621 w | 28,569 B / 709 L / 2,807 w | Static checks only |

### Diagnostic vocabulary counts by category (A-J)

- A: 10 EN / 10 ZH
- B: 10 EN / 10 ZH
- C: 12 EN / 12 ZH (added `Guaranteed to fail` / `必然失败`)
- D: 14 EN / 14 ZH (replaced `Done` / `搞定了` with `Mission accomplished` / `大获全胜`; added `Huge win` / `大功告成`, `Clean sweep` / `完美收官`, `Zero issues throughout` / `全程无异常`)
- E: 13 EN / 13 ZH
- F: 11 EN / 11 ZH
- G: 12 EN / 12 ZH (added `Proven not to be` / `已证实不是`)
- H: 10 EN / 10 ZH
- I: 12 EN / 12 ZH
- J: 13 EN / 13 ZH (added `All metrics are green` / `全线飘绿`)
- Total: 117 EN / 117 ZH (234 entries, 0 duplicates, 12 compound patterns).

### Static verification commands and results

- Environment: `<temp-venv>` with PyYAML and Pillow; run with `PYTHONDONTWRITEBYTECODE=1`.
- After Commit 1 (`e56a5a3`): `env PYTHONDONTWRITEBYTECODE=1 <temp-venv>/bin/python tests/verify.py` -> exit `0`. Output:
  ```text
  PASS: YAML, size, independence, stale name, links, references, icon, contamination, 31 unique case specifications
  Skill: 14959 bytes; Web: 1494 characters; References: 4; Cases: 31
  PASS: documentation caveats, APA 7 citations, reference order, date markers, and exclusion consistency
  PASS: bilingual A-J and packaged skill parity
  PASS: README chapters, docs links, reference parity, manifest v1.8.0, marketplace, license and icon parity
  PASS: enhanced A-J bilingual coverage (117 EN / 117 ZH, 0 duplicates, 12 compound patterns, 106 adversarial cases) and research provenance
  ```
- After Commit 2 edits (README, bibliography, research findings, audit docs, and ref-count checks): `env PYTHONDONTWRITEBYTECODE=1 <temp-venv>/bin/python tests/verify.py` -> exit `0` (all 5 PASS lines above); `python3 -m json.tool` on `plugin.json` and `marketplace.json` -> exit `0`; `git diff --check` -> exit `0`; protected files diff against `0467afc` -> empty; privacy scan across 34 tracked files -> `0` hits.
- Model behavior evaluation, live skill activation, and marketplace installation remain NOT RUN.
