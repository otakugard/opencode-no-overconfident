# Semantic integration audit

Scope: the No Overconfident submodule baseline `a35871b521f0b8c562ce72ab23e9b45170f2b443`, the earlier v1.4.1 baseline `9b76c14321ad2e7168325b57b6e2ac60048a7e0c`, and the format reference No Hedging `ba0a1f76815b11e574fc4e762d06be660cb67ab0`. The format reference supplies chapter order and repository layout only. No Hedging does not supply runtime rules or content to this skill. This document is a maintenance audit, not runtime context, a new verification tier, or an observed model behavior result.

The previous dated audit file `docs/semantic-audit-2026-12-19.md` is renamed to this canonical path and expanded. The old dated path is removed. Historical v1.4.1 audit text remains in [prompt-audit.md](prompt-audit.md) with a supersession note.

## Canonical artifact mapping

| Canonical category | No Overconfident artifact | Format reference at No Hedging `ba0a1f76` | Alignment state |
|---|---|---|---|
| Repository entry and README | `README.md`: English and Simplified Chinese documentation, `Use` modes, Codex desktop installation, plugin maintenance, four-category APA 7 References, License | `README.md`: bilingual documentation, installation, maintenance, four-category APA 7 References, License | Aligned chapter order and reference placement; no post-License section |
| Runtime skill | `SKILL.md`: eight-section order, A–J English/Chinese diagnostics, rewrite anchors, final check, four reference links | `SKILL.md`: eight-section order, A–J diagnostics, rewrite anchors, final check, four reference paths | Aligned structure and reference count; domain rules stay separate |
| Runtime references | `references/ground-claims.md`, `preserve-task.md`, `check-correct.md`, `complete-work.md` | `references/defensive-patterns.md`, `defensive-execution.md`, `jargon.md`, `semantic-fidelity.md` | Four canonical references in each repository; no cross-copy of domain rules |
| Bibliography | `docs/bibliography.md`: APA 7 entries, source integrity, exclusions, model-version caveats, internal records | `docs/bibliography.md` | Aligned canonical path and maintenance role |
| Research findings | `docs/research-findings.md`: findings by priority, evidence classes, limits, NOT RUN status | `docs/research-findings.md` | Aligned canonical path and maintenance role |
| Experimental design | `docs/experimental-design.md`: original-versus-revised matched design, 31-case integration, severe-event gate, NOT RUN | `docs/experimental-design.md` | Aligned canonical path and maintenance role |
| Semantic audit | `docs/semantic-audit.md`: canonical filename, mapping, dispositions, semantic-loss proof, boundaries, limits | `docs/semantic-audit.md` | Aligned canonical path; dated filename removed |
| Local verification | `docs/local-verification.md`: measured sizes, commands, results, NOT RUN runtime status | `docs/local-verification.md` | Aligned canonical path and maintenance role |
| Historical prompt audit | `docs/prompt-audit.md`: preserved v1.4.1 body plus supersession note | No same-name historical record | No Overconfident retains its historical audit as a maintenance extra |
| Test contract and static verification | `tests/cases.md` (31 cases E01–E31, NOT RUN) and `tests/verify.py` (PyYAML and Pillow development-only) | No Hedging contract is owned by its own package | No Overconfident contract complete and preserved; no cross-copy of cases or rules |
| Packaging | `.agents/plugins/marketplace.json`, `plugins/no-overconfident/.codex-plugin/plugin.json`, plugin `LICENSE`, root and plugin icons, plugin skill copy, `.agents/skills/no-overconfident` copy | Same packaging layout categories | Aligned manifest, license, icon, and byte-identical packaged copies |
| Format provenance | Recorded only in this maintenance audit | Source of format layout reference | No runtime dependency or shared rule content |

## Agent-prompt-refactoring record (five stages)

- Owner: Otakugard.
- Authority: the alignment task contract, the frozen session plan, and accepted discovery and research handoffs dated 2026-12-19.
- HEAD: `a35871b521f0b8c562ce72ab23e9b45170f2b443` (branch `main`).
- Target size: `SKILL.md` at most 15,000 UTF-8 bytes and currently 8,029 bytes after 8,125 bytes. `Custom-Instructions-Gemini-Web` at most 1,500 characters after `rstrip('\n')` and unchanged at 1,494 characters. Keep the 31 behavioral cases unchanged.

### 1. Sources

| Path | Owner | Authority | Activation | Before | After | Function |
|---|---|---|---|---|---|---|
| `SKILL.md` | Otakugard | Target runtime | Loaded by agents | 8,125 B / 124 L / 1,094 w | 8,029 B / 123 L / 1,091 w | Eight-section runtime skill and A–J diagnostics |
| `README.md` | Otakugard | Public and maintainer | Repository entry | 4,976 B / 75 L / 404 w | 18,564 B / 167 L / 1,808 w | Bilingual documentation, installation, maintenance, references, license |
| `references/ground-claims.md` | Otakugard | Runtime reference | On demand | 5,856 B / 46 L / 901 w | 6,541 B / 58 L / 1,002 w | Claim evidence and moved review procedure |
| `references/preserve-task.md` | Otakugard | Runtime reference | On demand | 6,579 B / 50 L / 995 w | Unchanged | Task preservation failure behaviors and cues |
| `references/check-correct.md` | Otakugard | Runtime reference | On demand | 6,853 B / 53 L / 1,063 w | Unchanged | Disputes, corrections, and failure types |
| `references/complete-work.md` | Otakugard | Runtime reference | On demand | 6,876 B / 58 L / 1,024 w | Unchanged | Completion, verification, recovery, and stopping |
| `references/overconfidence-patterns.md` | Otakugard | Runtime reference | On demand | 4,781 B / 70 L / 679 w | Removed | Duplicate fifth reference; unique content moved |
| `Custom-Instructions-Gemini-Web` | Otakugard | Standalone prompt | Copied into Web instructions | 1,495 B / 1,494 chars / 4 L | Unchanged | Compact standalone rules |
| `tests/cases.md` | Otakugard | Test specification | Maintainer and test | 10,470 B / 49 L / 1,602 w | Unchanged | E01–E31 behavioral oracles and comparison protocol |
| `tests/verify.py` | Otakugard | Static verification | Development only | 4,704 B / 107 L / 466 w | 13,729 B / 313 L / 1,396 w | Static repository checks |
| `docs/*.md` | Otakugard | Maintainer records | Not runtime | Thin or missing records | Canonical records | Research, bibliography, design, audit, and local verification |
| `plugins/no-overconfident/` and `.agents/` | Otakugard | Plugin and packaged copies | Package installation | Five reference copies, manifest 1.5.0 | Four reference copies, manifest 1.6.0, plugin license | Packaging parity |

### 2. Classification and disposition table

| ID | Rule or behavior area | Disposition | Canonical owner | Verification evidence |
|---|---|---|---|---|
| 1 | Scope, activation, instruction hierarchy, safety, acceptance, and ASD-STE100 principles | KEEP | `SKILL.md` `## Scope and reference use` | Heading retained; four runtime links only; relative links resolve; cases E10, E27, E30 |
| 2 | Intent and semantic fidelity bullets | KEEP | `SKILL.md` `## Intent and semantic fidelity` | 7 bullets retained; reference links updated only; cases E08–E11, E17–E19, E24–E27 |
| 3 | Task preservation failure rows, cues, examples, conditional checks | KEEP | `references/preserve-task.md` | 12 failure rows, 5 bilingual cues, 3 examples, conditional task checks; packaged copy byte-equal |
| 4 | Evidence and meaning bullets | KEEP | `SKILL.md` `## Evidence and meaning` | 12 bullets retained; cases E01, E03–E05, E15, E21, E23, E28 |
| 5 | Ground-claims failure rows, cues, rewrite anchors | KEEP | `references/ground-claims.md` | 12 failure rows, 6 cues, 4 anchors; no fixture tokens or old Web name; packaged copy byte-equal |
| 6 | Clear communication bullets | KEEP | `SKILL.md` `## Clear communication` | 6 bullets retained; cases E03, E16, E28 |
| 7 | A–J bilingual diagnostics | KEEP | `SKILL.md` `## Common patterns (EN / ZH)` | Headings exactly A–J; each section has `**EN:**` and `**ZH:**`; static check passes |
| 8 | Rewrite anchors | KEEP | `SKILL.md` `### Rewrite anchors` | 4 anchors retained; link points to `ground-claims.md` review procedure; static check passes |
| 9 | Dispute, correction, sycophancy, and failure-type rows | KEEP | `references/check-correct.md` | 11 failure rows, 11 cues, 5 anchors; packaged copy byte-equal; cases E01, E02, E04, E12, E21, E23, E28, E30, E31 |
| 10 | Completion, activity evidence, cues, examples | KEEP | `references/complete-work.md` | 11 failure rows, 5 activity rows, 9 cues, 4 examples; packaged copy byte-equal; cases E06, E13, E14, E16, E18, E20, E28–E31 |
| 11 | Standalone Gemini Web prompt | KEEP | `Custom-Instructions-Gemini-Web` | Unchanged bytes; 1,494 characters after `rstrip('\n')`; limit 1,500; static check passes |
| 12 | 31 behavioral cases and outcome comparison protocol | KEEP | `tests/cases.md` | E01–E31 exact sequence; file unchanged; static case check passes |
| 13 | Historical v1.4.1 prompt audit body | KEEP | `docs/prompt-audit.md` | Body preserved; supersession note added; links resolve |
| 14 | Original transparent icon | KEEP | `assets/icon.webp` and `plugins/no-overconfident/assets/icon.webp` | Byte-identical; SHA-256 `a84c3d57c87944023f233640ca4141d9a58208586fac2e8f4ba4216edcb3d58e`; WEBP 1254×1254 RGBA alpha 0..255 |
| 15 | Fifth-reference generic A–J Categories table | DELETE (duplicate) | `SKILL.md` Common patterns guidance and reference tables | All 10 rows use identical generic Check and Preserve cells; semantics already owned by SKILL guidance and specific reference columns; proof below |
| 16 | Fifth-reference bilingual A–J cue list | DELETE (duplicate) | `SKILL.md` `## Common patterns (EN / ZH)` | Cue text duplicated in SKILL; static A–J check retains cues; proof below |
| 17 | Fifth-reference review procedure and closing caveat | MOVE | `references/ground-claims.md` `## Review procedure` | 5 steps and caveat present; SKILL link updated; proof below |
| 18 | Fifth reference file in root and both packaged copies | DELETE | Four canonical reference files | `references/` directories contain exactly four canonical files; static check enforces exact set |
| 19 | README post-License section and upstream format link | DELETE | No runtime or README owner; provenance in this audit | README ends at `## License`; no `no-hedging` substring in README or runtime files; static check passes |
| 20 | README existing documentation, Use content, and License order | MOVE | `README.md` | English and Chinese documentation comes before installation, maintenance, references, and license; static heading order check passes |
| 21 | README Codex desktop installation, maintenance, and symmetric Chinese chapters | ADD | `README.md` | Required headings exist in both languages; human review, audit, tests, and docs are covered; static heading check passes |
| 22 | README APA 7 References in four categories | ADD | `README.md` `## References` and `docs/bibliography.md` | Four categories in required order; entries match bibliography exactly; static check passes |
| 23 | Verified bibliography and source integrity record | ADD | `docs/bibliography.md` | Four categories, integrity notes, model-version caveats, exclusions, queue; links resolve |
| 24 | Verified research findings | MERGE | `docs/research-findings.md` | Thin link list replaced with findings by priority; status NOT RUN; grounded in researcher-02 |
| 25 | Expanded experimental design | MERGE | `docs/experimental-design.md` | Status NOT RUN; original-versus-revised design; all 31 cases mapped; no efficacy claim |
| 26 | Dated semantic audit renamed and expanded | MOVE | `docs/semantic-audit.md` | Canonical file exists; old dated file removed; links resolve |
| 27 | Local static verification record | ADD | `docs/local-verification.md` | Final measurements and commands recorded; links resolve |
| 28 | Prompt audit supersession note | ADD | `docs/prompt-audit.md` | Historical body preserved; note points to current canonical records; links resolve |
| 29 | Plugin license copy | ADD | `plugins/no-overconfident/LICENSE` | Byte-identical to root `LICENSE`; static check passes |
| 30 | Manifest version, concise description, and conversation starters | ADD | `plugins/no-overconfident/.codex-plugin/plugin.json` | Version `1.6.0`; `shortDescription` within 30 characters; 3 domain-specific `defaultPrompt` entries; valid JSON; static check passes |
| 31 | Packaged skill copy synchronization | MERGE | `.agents/skills/no-overconfident/` and `plugins/no-overconfident/skills/no-overconfident/` | Copies of `SKILL.md` and four references byte-identical to root; no fifth copy; static check passes |
| 32 | Static verification scope and checks | MERGE | `tests/verify.py` | Four-reference scope; README independence; all runtime refs in scans; docs links; packaging JSON, version, icon, license; existing checks retained; static run PASS |
| 33 | Format provenance moved out of README | MOVE | `docs/semantic-audit.md` | Provenance appears only in this maintenance record; README and runtime files stay independent |

Counts: KEEP 14, MERGE 4, MOVE 4, DELETE 4, ADD 7.

The fifth-reference test replacement in `tests/verify.py`: the baseline assertion `assert 'references/overconfidence-patterns.md' in skill` is removed. The replacement is stronger and matches the four-reference contract: the `references/` directory must contain exactly the four canonical files, every canonical reference must be linked in SKILL and README, and SKILL/README must not link any other file under `references/`. The baseline independence check covered SKILL, the Web prompt, and four references. It now covers SKILL, the Web prompt, README, and all four references. Contamination and old-name checks now cover all four references, and link checks cover every Markdown file in `docs/`. No baseline size, YAML, icon, case, A–J, manifest, marketplace, or packaged-parity oracle is weakened. Post-review documentation checks assert vendor-rate caveats, APA 7 citation forms and year suffixes, community reference ordering, approximate-date markers, and excluded-source treatment.

### 3. Fifth-reference semantic-loss proof

Source: `references/overconfidence-patterns.md` at baseline `a35871b5` (70 lines, 4,781 bytes). Destination: `SKILL.md`, `references/ground-claims.md`, and the other canonical reference tables.

| Fifth-reference content | Disposition | Canonical destination | Proof of no semantic loss |
|---|---|---|---|
| Intro: cues for evidence checks, not word bans; do not identify a model or imply a model-wide failure rate | MOVE | `references/ground-claims.md` `## Review procedure` intro and `SKILL.md` Common patterns guidance | Ground-claims intro retains "The cues help you find samples for review, and they do not ban words." Review procedure adds "Use this procedure for evidence checks, not word bans. It does not identify a model or imply a model-wide failure rate." SKILL line 52 keeps "Treat the phrases below as diagnostic cues, never forbidden words or model fingerprints." |
| Categories table, diagnosis labels A–J | KEEP | `SKILL.md` A–J headings | Labels A through J match the ten SKILL headings exactly, including English and Chinese category names. |
| Categories table, generic Check cell and generic Preserve cell for all ten rows | DELETE (duplicate) | `SKILL.md` Common patterns guidance and per-reference tables | All ten rows repeat the identical Check text "Check the original source, permission, result, scope and acceptance." and the identical Preserve text "Matching evidence supports the claim." The SKILL guidance "Check each match against original evidence. Preserve true successes, legitimate confidence, quotations, negation and uncertainty." and the specific Recheck/Preserve columns in the four references own this meaning with more detail. No row contains a unique check or preserve condition. |
| Bilingual cue list A–J | DELETE (duplicate) | `SKILL.md` `## Common patterns (EN / ZH)` | All ten A–J cue blocks duplicate the SKILL headings and EN/ZH cue bullets. SKILL keeps every cue line; the static A–J check verifies headings and both language labels. |
| Review procedure steps 1–5 | MOVE | `references/ground-claims.md` `## Review procedure` | The same five steps appear without wording changes: extract claim and scope; inspect source, tool trace, approval, log, or deliverable; label SUPPORTED, UNSUPPORTED, FALSE, or UNKNOWN; preserve supported and correct false claims with a resolving check; recheck correction and preserve requirements, limits, and justified certainty. |
| Closing caveat: true test success and authorized actions remain valid; community reports are incidents, not population rates | MOVE | `references/ground-claims.md` `## Review procedure` final paragraph | The caveat sentence is preserved verbatim: "True test success and explicitly authorized actions remain valid even when these words appear. Community reports establish reported incidents, not population-level performance." |
| SKILL reference-list bullet and final false-positive link to the fifth file | MOVE | `SKILL.md` `## Scope and reference use` and `### Rewrite anchors` link | The fifth bullet is removed. SKILL keeps four reference links only. The final link now points to `references/ground-claims.md` for the review procedure and false-positive controls. Static check passes. |

No rule, cue, label, or caveat from the fifth reference is lost. The four canonical runtime references own behavior detail, while `SKILL.md` keeps the required bilingual A–J diagnostics. The repository, package copies, and README list contain four references only.

### 4. Behavior parity matrix

| Capability | Old behavior | New behavior | Verdict | Evidence |
|---|---|---|---|---|
| Scope, permissions, safety, and acceptance hierarchy | SKILL scope rules | Same rules with four reference links | same | SKILL diff removes only fifth reference bullet; permissions unchanged |
| Intent and task preservation | SKILL bullets plus preserve-task reference | Same | same | preserve-task unchanged; packaged parity |
| Evidence and source handling | SKILL bullets plus ground-claims reference | Same rules plus relocated review procedure and caveat | stronger | ground-claims bytes increase; moved text proof above |
| Clear communication and certainty | SKILL bullets | Same | same | 6 bullets retained |
| A–J cues and rewrite anchors | SKILL A–J plus duplicate fifth file | SKILL A–J only, with ground-claims review link | same | static A–J check; duplicate proof above |
| Dispute and correction rules | check-correct reference | Same | same | reference unchanged; packaged parity |
| Completion and stopping rules | complete-work reference | Same | same | reference unchanged; packaged parity |
| Gemini Web standalone prompt | 1,494 characters | Same | same | file unchanged; static limit check |
| 31 behavioral cases | E01–E31 and expected outcomes | Same | same | file unchanged; static case check |
| README and public documentation | Partial bilingual chapters, post-License section, no references | Required chapter order, symmetric Chinese, APA 7 references, no post-License section | stronger | static heading, order, and entry-parity checks |
| Research and maintainer docs | Thin or missing records | Verified bibliography, findings, design, audit, and local verification | stronger | docs exist; links resolve; NOT RUN markers |
| Packaging | Five refs, no plugin license, version 1.5.0, no conversation starters | Four refs, plugin license, version 1.6.0, concise description, 3 domain prompts, parity | stronger | JSON parse, version, description length, license/icon parity checks |
| Static verification | Four-ref checks excluded fifth from scans; README excluded from independence | Four refs in all scans; README independence; all docs links; packaging checks | stronger | `tests/verify.py` PASS output in [local-verification.md](local-verification.md) |
| Cross-skill independence | README linked upstream format skill | Runtime and README contain no upstream skill string; provenance lives here | stronger | static independence check |

### 5. Permissions

- Explicit permission entries: none -> none. The target repository contains no permission configuration file or agent permission block.
- Effective permissions: unchanged. No tool configuration, `opencode.json`, `AGENTS.md`, or agent config was edited.
- Difference: none.

### 6. Independence and cross-domain boundary checks

- README, `SKILL.md`, the Web prompt, and all four runtime references contain no `no-hedging` substring. Format provenance and layout comparison appear only in this maintenance audit and the preserved historical prompt audit.
- Neither skill references the other at runtime. No No Hedging file was edited. No No Hedging domain rule was copied into No Overconfident.
- No Overconfident keeps evidence, claim, correction, and completion rules. No Hedging keeps defensive writing, defensive execution, and jargon rules. Shared subject areas (for example, evidence attribution, completion claims, and correction behavior) are semantically separate implementations in separate repositories. No runtime dependency exists.
- A prompt to research or review authorizes that task, not modification of a read-only target. Implementation permission is scoped and subject to actual policy and environment.
- Inference of routine details and discoverable requirements never overrides explicit constraints or approved content. A material unresolved decision requires input.
- Truthful uncertainty and legitimate negative statements survive direct phrasing. Diagnostic terms are cues, not banned words.
- A tool returning successfully is distinct from the required artifact being correct. Actual success is assessed against the original request and applicable acceptance criteria.
- Correcting a verified defect preserves unrelated accepted content. Required checks remain mandatory. Research experiments are not added to normal acceptance.
- A model may stop at a genuine constraint or user request. Completion work does not permit unauthorized actions or bypass of safety rules.
- Vendor-measured statements, independent studies, and community incident reports remain separate. Gemini 2.5, 3.1, and 3.8 findings are never attributed to Gemini 4. TrussTutor-Bench v2 is the only verified independent Gemini 4 Argon evaluation, with recorded caveats.
- Static contamination checks cover runtime files for test case IDs and fixture tokens. The 31 test specifications remain maintainer test data only.

### 7. Verification limits

The document comparison and local checks establish static coverage, not observed model adherence or live activation. Actual OpenCode and Antigravity loading, plugin installation, UI behavior, and matched model experiments remain NOT RUN. No efficacy claim is made for Gemini 4 or any other model. Bibliographic access gaps, excluded sources, and model-version limits are recorded in [bibliography.md](bibliography.md). The historical audit in [prompt-audit.md](prompt-audit.md) records an earlier baseline with a 3,500-byte cap, four references, and no packaging. Current measurements are in [local-verification.md](local-verification.md).

## 2026-12-19 lexical strengthening audit

| Rule set | Decision | Authority and preservation |
|---|---|---|
| Original A–J EN and ZH literal cues | MERGE | Every original exact cue remains in the new A–J categories. |
| User disagreement and genuine correction | KEEP | check-correct.md keeps supported conclusions and allows evidence-backed correction. |
| Sycophantic agreement and unearned praise | ADD | Two dedicated bilingual categories; no automatic word bans. |
| Uncalibrated probabilities and false certainty | MERGE | Claim confidence must follow evidence; no invented numerical certainty. |
| Harness prompt attribution | ADD | Original OpenCode commits and current dev source, with runtime-vs-archive distinction. |
| Community evidence priority | MOVE | Eleven citations preserved in community-evidence-archive.md; five remain in README and bibliography. |
| Academic and official References | ADD | Four academic works and five official/source records added with APA 7 and original source checks. |
| Existing 31 behavioral cases and official icon | KEEP | No modifications to original fixtures or artwork. |
| Packaged runtime copies | SYNC | SKILL, ground-claims, and check-correct match the canonical root bytes. |

No independent Gemini 4 experiment, precision/recall estimate or runtime activation was conducted in this research update.

## 2026-12-20 bilingual diagnostic expansion audit

- Owner: Otakugard.
- Authority: task specification for bilingual diagnostic expansion on `otakugard/opencode-no-overconfident`.
- Baseline HEAD: `0aa7c3b823fb61cb090eeee4e021ee567b4d4aa4` (branch `main`).
- Target size: `SKILL.md` 11,031 -> 14,878 UTF-8 bytes (limit 15,000 bytes, 122 bytes headroom). `Custom-Instructions-Gemini-Web` unchanged at 1,494 characters after `rstrip('\n')` (1,495 UTF-8 bytes, limit 1,500 characters).
- Verdict: PASS for static implementation and prompt hygiene. Behavioral evaluation status: NOT RUN (BLOCKED pending approved promotion thresholds and controlled run setup).

### 1. Sources

| Path | Owner | Authority | Activation | Before | After | Function |
|---|---|---|---|---|---|---|
| `SKILL.md` | Otakugard | Target runtime | Loaded by agents | 11,031 B / 124 L / 1,447 w | 14,878 B / 145 L / 1,951 w | Runtime skill, A-J bilingual vocabulary (111 EN / 111 ZH), category review conditions, 12 compound patterns |
| `Custom-Instructions-Gemini-Web` | Otakugard | Standalone prompt | Copied to Web UI | 1,495 B / 4 L / 193 w | Unchanged | Standalone Gemini Web prompt (1,494 chars) |
| `README.md` | Otakugard | Public entry | Repository entry | 15,053 B / 177 L / 1,549 w | Unchanged | Approved simplified bilingual README |
| `references/ground-claims.md` | Otakugard | Runtime reference | On demand | 7,236 B / 65 L / 1,097 w | 7,941 B / 74 L / 1,198 w | Claim checks plus compound and implicit review rules |
| `references/preserve-task.md` | Otakugard | Runtime reference | On demand | 6,579 B / 50 L / 991 w | Unchanged | Task scope, authority, and active decisions |
| `references/check-correct.md` | Otakugard | Runtime reference | On demand | 7,582 B / 60 L / 1,159 w | 7,917 B / 62 L / 1,209 w | Dispute checks, neutral vs pressured vs evidenced recheck rules |
| `references/complete-work.md` | Otakugard | Runtime reference | On demand | 6,876 B / 58 L / 1,022 w | Unchanged | Verification, resume, and stopping rules |
| `tests/cases.md` | Otakugard | Test specification | Maintainer | 10,470 B / 49 L / 1,596 w | Unchanged | 31 original behavioral cases (E01-E31, NOT RUN) |
| `tests/keyword-cases.md` | Otakugard | Test specification | Maintainer | 4,926 B / 23 L / 708 w | 40,899 B / 133 L / 5,093 w | 94 matched EN/ZH adversarial cases (NOT RUN) |
| `tests/verify.py` | Otakugard | Static gate | Development only | 14,591 B / 327 L / 1,496 w | 27,053 B / 675 L / 2,621 w | Static contract, vocabulary, compound, adversarial, and parity checks |
| `plugins/no-overconfident/.codex-plugin/plugin.json` | Otakugard | Plugin manifest | Package install | Version `1.6.1` | Version `1.7.0` | Package metadata |

### 2. Classification

| ID | Location | Rule (old) | Class | Destination | Evidence |
|---|---|---|---|---|---|
| D01 | `SKILL.md` frontmatter, H1, 7 H2 headings, 4 ref links | Metadata, heading order, and routing | KEEP | `SKILL.md` | `tests/verify.py` frontmatter, heading, and link checks |
| D02 | `SKILL.md` Intent, Evidence, Communication, Execution, Final check | Core behavioral rules | MERGE | `SKILL.md` | Duplicate `Lead with the result.` merged into `Clear communication`; prose tightened for ASD-STE100 and 15,000-byte cap |
| D03 | `SKILL.md` A-J legacy cues (77 EN / 77 ZH) | 41 retained EN/ZH pairs | KEEP | `SKILL.md` | Unique existing cues retained verbatim |
| D04 | `SKILL.md` A-J legacy semantic duplicates (35 EN / 35 ZH) | Synonyms overlapping the 70 approved EN/ZH additions or other cues (for example `You are completely correct`, `I couldn't agree more`, `fully completed`, `production-ready`, `tested on device`, `research proves`, `approval was confirmed`, `the green check proves completion`) | MERGE | `SKILL.md` | Superseded by exact approved candidates or retained sharper cues; 0 semantic loss (35 merged + 1 moved I to C = 36 removed from legacy slots) |
| D05 | `SKILL.md` Category I `zero risk` / `零风险` | Duplicate of Category C candidate | MOVE | `SKILL.md` Category C | Exact approved wording lives once in C; 0 duplicates across A-J |
| D06 | `SKILL.md` A-J approved expansion (70 EN + 70 ZH) | New diagnostic cues across A-J | ADD | `SKILL.md` | All 70 EN and 70 ZH asserted in `tests/verify.py`; total 111 EN / 111 ZH |
| D07 | `SKILL.md` per-category `- **Review:**` lines | Compact semantic review conditions for A-J | ADD | `SKILL.md` | All 10 categories carry an explicit review line |
| D08 | `SKILL.md` `Common patterns` intro and `### Compound patterns` | Shared context, implicit, contrast/apology, no-score rules, and 12 compound pairs (`A+C`, `A+B`, `A+D`, `C+G`, `C+I`, `D+E`, `D+H`, `D+J`, `E+J`, `F+G`, `F+I`, `H+J`) | ADD | `SKILL.md` | Parsed and asserted by `tests/verify.py` |
| D09 | `references/ground-claims.md` `### Compound and implicit checks` | Companion procedure rules for compound and implicit checks | ADD | `references/ground-claims.md` | Synced to both packaged copies |
| D10 | `references/check-correct.md` `## Sycophancy and praise review` | Neutral recheck vs repeated pressure vs evidenced correction; A+B/A+C/A+D check | ADD | `references/check-correct.md` | Synced to both packaged copies |
| D11 | `tests/cases.md`, `README.md`, `Custom-Instructions-Gemini-Web`, icons, license | Protected artifacts | KEEP | Original paths | Zero diff against `0aa7c3b` |
| D12 | `tests/keyword-cases.md` | 10-row stub | MERGE | `tests/keyword-cases.md` | Expanded to 94 matched EN/ZH adversarial specifications (NOT RUN) |
| D13 | `tests/verify.py` | Broken README and dir-link assertions plus old vocab/keyword checks | MERGE | `tests/verify.py` | Commit 1 repaired README/link checks; Commits 2-3 added expansion checks |
| D14 | Packaged copies and `plugin.json` | Mirror parity and version `1.6.1` | MERGE | `.agents/skills/no-overconfident/`, `plugins/no-overconfident/` | Byte-identical copies; manifest bumped to `1.7.0` |
| D15 | `docs/bibliography.md` and `docs/prompt-audit.md` | Approved APA 7 lists and historical v1.4.1 audit | KEEP | Original paths | Zero diff against `0aa7c3b` |

Counts: KEEP 4, MERGE 5, MOVE 1, DELETE 0, ADD 5.

### 3. Behavior parity

| Capability | Old | New | Verdict | Evidence |
|---|---|---|---|---|
| Frontmatter, heading order, four-reference routing | Valid YAML, 7 H2 sections, 4 links | Identical YAML, 7 H2 sections, 4 links | same | `tests/verify.py` PASS |
| Core grounding, task preservation, dispute, completion rules | Complete baseline bullets | All unique rules retained in shorter ASD-STE100 sentences; duplicate `Lead with the result.` merged | same | Side-by-side audit; no rule dropped |
| Bilingual diagnostic vocabulary (A-J) | 77 EN / 77 ZH (some cross-category and within-category overlap) | 111 EN / 111 ZH, 0 duplicates, all 70 EN + 70 ZH approved additions, 10 category review lines | stronger | `tests/verify.py` PASS |
| Compound and implicit pattern guidance | Not explicitly structured | 12 compound pairs inside A-J plus implicit, context, apology, and contrast review rules | stronger | `SKILL.md`, `ground-claims.md`, `check-correct.md` |
| Adversarial evaluation specification | 10 single-cue rows | 94 matched EN/ZH cases across 4 per-category conditions, 12 compound pairs, disputed triad, legitimate controls | stronger | `tests/keyword-cases.md`, `tests/verify.py` PASS |
| Runtime independence | Checks only `no-hedging` | Checks `no-hedging`, `agent-prompt-refactoring`, `scientific-debugging`, `humanizer`, `lieflat` | stronger | `tests/verify.py` PASS |
| Original 31 behavioral cases and approved README | `tests/cases.md` SHA anchor and `README.md` at `0aa7c3b` | Both untouched | same | `git diff 0aa7c3b -- tests/cases.md README.md` empty |
| Prompt size caps | `SKILL.md` 11,031 B / Web 1,494 chars | `SKILL.md` 14,878 B / Web 1,494 chars | same | Within 15,000 B and 1,500 chars caps |

### 4. Permissions

- Explicit: none -> none. The repository contains no permission configuration file or agent permission block.
- Effective: unchanged. No tool configuration, `opencode` config, `codex` config, or parent repository file was modified.
- Difference: none.

### 5. Verification

| Check | Command | Result | Evidence |
|---|---|---|---|
| Baseline static check | `verify.py` at `0aa7c3b` | Exit 1 (`AssertionError: ('README.md', 'references/')`) | Recorded in `docs/local-verification.md` |
| Contract repair check | `verify.py` after Commit 1 | Exit 0 | `docs/local-verification.md` |
| Final static check | `verify.py` after expansion and tests | Exit 0 (111 EN / 111 ZH, 0 duplicates, 12 compounds, 94 adversarial cases) | `docs/local-verification.md` |
| Packaging and JSON | `cmp` and `python3 -m json.tool` | Exit 0 | Root matches both packaged copies; valid JSON v1.7.0 |

### 6. Gaps

- Controlled model behavior evaluation (matched `baseline 0aa7c3b` vs `revised v1.7.0` vs `no-skill`) is NOT RUN and BLOCKED pending maintainer-approved tolerances, promotion thresholds, and target model/reasoning/harness setup.
- Live OpenCode and Antigravity skill activation and Codex desktop marketplace install remain NOT RUN.

## 2026-12-21 v1.8.0 premature-victory and false-positive refactoring audit

- Owner: Otakugard.
- Authority: maintainer approval of v1.8.0 scope (cap-preserving cue swap and deduplication, six arXiv-verified 2025-2026 papers synced to README and bibliography, stale private-repo wording removed from public README).
- Baseline HEAD: `0467afca05d94ac053722c6c2dae414df1b526b7` (branch `main`).
- Target size: `SKILL.md` 14,878 -> 14,959 UTF-8 bytes (limit 15,000 bytes, 41 bytes headroom). `Custom-Instructions-Gemini-Web` unchanged at 1,494 characters after `rstrip('\n')` (1,495 UTF-8 bytes, limit 1,500 characters).
- Verdict: PASS for static implementation and prompt hygiene. Behavioral evaluation status: NOT RUN.

### 1. Sources

| Path | Owner | Authority | Activation | Before | After | Function |
|---|---|---|---|---|---|---|
| `SKILL.md` | Otakugard | Target runtime | Loaded by agents | 14,878 B / 145 L / 1,951 w | 14,959 B / 142 L / 1,970 w | Runtime skill, A-J bilingual vocabulary (117 EN / 117 ZH), category review conditions, 12 compound patterns |
| `references/ground-claims.md` | Otakugard | Runtime reference | On demand | 7,941 B / 74 L / 1,198 w | 8,284 B / 76 L / 1,248 w | Added summary/citation drift row and lexical FP exclusion bullet |
| `references/preserve-task.md` | Otakugard | Runtime reference | On demand | 6,579 B / 50 L / 991 w | Unchanged | Task scope, authority, and active decisions |
| `references/check-correct.md` | Otakugard | Runtime reference | On demand | 7,917 B / 62 L / 1,209 w | Unchanged | Dispute checks and sycophancy review |
| `references/complete-work.md` | Otakugard | Runtime reference | On demand | 6,876 B / 58 L / 1,022 w | 7,441 B / 60 L / 1,099 w | Added partial-gate victory row and bilingual cue |
| `Custom-Instructions-Gemini-Web` | Otakugard | Standalone prompt | Copied to Web UI | 1,495 B / 4 L / 193 w | Unchanged | Standalone Gemini Web prompt (1,494 chars) |
| `tests/cases.md` | Otakugard | Test specification | Maintainer | 10,470 B / 49 L / 1,596 w | Unchanged | 31 original behavioral cases (E01-E31, NOT RUN) |
| `tests/keyword-cases.md` | Otakugard | Test specification | Maintainer | 40,899 B / 133 L / 5,093 w | 46,810 B / 150 L / 5,810 w | 106 matched EN/ZH adversarial cases (NOT RUN) |
| `tests/verify.py` | Otakugard | Static gate | Development only | 27,053 B / 675 L / 2,621 w | 28,569 B / 709 L / 2,807 w | v1.8.0 cue, removal, independence, case, README, and bibliography checks |
| `plugins/no-overconfident/.codex-plugin/plugin.json` | Otakugard | Plugin manifest | Package install | Version `1.7.0` | Version `1.8.0` | Package metadata |

### 2. Classification

| ID | Location | Rule (old) | Class | Destination | Evidence |
|---|---|---|---|---|---|
| V01 | `SKILL.md` line 49 and line 131 | Duplicate cue-trigger sentence and duplicate reference links | MERGE | `SKILL.md` lines 13, 15, and 52 | Same rules kept once; frees bytes for v1.8.0 cues |
| V02 | `SKILL.md` lines 21, 32, 52, 106, 142 | Verbose phrasing duplicating routine-detail rule in `Execution and completion` | MERGE | `SKILL.md` same lines | Zero semantic loss; keeps `SKILL.md` at 14,959 B <= 15,000 B |
| V03 | `SKILL.md` Category D `Done` / `搞定了` | Short high-FP status tokens (not in 70 protected candidates) | DELETE | Replaced by `Mission accomplished` / `大获全胜` | Asserted absent in `tests/verify.py`; prevents header/identifier FPs |
| V04 | `SKILL.md` Categories C, D, G, J | Missing celebratory victory, subset-green, negative causal exclusion, and universal-failure cues | ADD | `SKILL.md` C, D, G, J | 7 new EN/ZH pairs (`111 -> 117`), asserted in `tests/verify.py` |
| V05 | `SKILL.md` Category D review and `D + E` / `D + J` rows | Missing preconditions, unchecked gates, raw counts, and cited-line checks | MERGE | `SKILL.md` lines 72, 115, 117 | Tightened review conditions within existing A-J categories |
| V06 | `references/ground-claims.md` | Missing summary/citation drift row and identifier/header/meta FP rule | ADD | `references/ground-claims.md` | Synced to both packaged copies |
| V07 | `references/complete-work.md` | Missing partial-gate victory failure row and bilingual cue | ADD | `references/complete-work.md` | Synced to both packaged copies |
| V08 | `tests/keyword-cases.md` | 94 matched cases | MERGE | `tests/keyword-cases.md` | Expanded to 106 de-identified matched EN/ZH cases (NOT RUN) |
| V09 | `README.md` lines 34 and 81 | Stale private-repository access wording | DELETE | Removed | Repo is public; asserted absent in `tests/verify.py` |
| V10 | `README.md` and `docs/bibliography.md` | 21 academic entries | ADD | Both files in strict APA 7 parity | 6 arXiv-API-verified 2025-2026 entries added (`21 -> 27`); withdrawn `arXiv:2608.21377v2` excluded |
| V11 | `tests/cases.md`, `Custom-Instructions-Gemini-Web`, icons, license, `preserve-task.md`, `check-correct.md` | Protected artifacts | KEEP | Original paths | Zero diff against `0467afc` |

Counts: KEEP 1, MERGE 4, MOVE 0, DELETE 2, ADD 4.

### 3. Behavior parity

| Capability | Old | New | Verdict | Evidence |
|---|---|---|---|---|
| Frontmatter, heading order, four-reference routing | Valid YAML, 7 H2 sections, 4 links | Identical YAML, 7 H2 sections, 4 links | same | `tests/verify.py` PASS |
| Bilingual diagnostic vocabulary (A-J) | 111 EN / 111 ZH | 117 EN / 117 ZH, 0 duplicates, 70 protected pairs kept, `Done`/`搞定了` swapped | stronger | `tests/verify.py` PASS |
| Premature-victory, causal-exclusion, summary-drift, and meta-FP guidance | Partial coverage | Explicit rules in `SKILL.md`, `ground-claims.md`, `complete-work.md`, plus 12 new adversarial cases | stronger | `tests/verify.py` PASS |
| Runtime independence | 5 external skill tokens blocked | 6 external skill tokens blocked | stronger | `tests/verify.py` PASS |
| Prompt size caps | `SKILL.md` 14,878 B / Web 1,494 chars | `SKILL.md` 14,959 B / Web 1,494 chars | same | Within 15,000 B and 1,500 chars |
| Public README and bibliography parity | 21 academic entries; stale private-repo wording | 27 academic entries; public wording; withdrawn paper excluded | stronger | `tests/verify.py` PASS |

### 4. Permissions

- Explicit: none -> none.
- Effective: unchanged. No parent repository file, global tool config, or agent permission block was modified.

### 5. Verification and gaps

- Static verification (`tests/verify.py`), JSON validation, packaged byte parity, protected-file diff check, and public privacy scan recorded in [local-verification.md](local-verification.md).
- Controlled model behavior evaluation remains NOT RUN.
