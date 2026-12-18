# Prompt audit — v1.0.0

- Owner: Otakugard
- Baseline: `ef57246072f62ccd176726ce5f315d5272d2333cfc9a9a6a4fcabdcfcfddb8f1` (initial commit; license and ignore file only)
- Authority: the independent No Overconfident repository request; the two prior research documents below.
- Target: `SKILL.md` at most 3,500 UTF-8 bytes; standalone Web instructions at most 1,500 characters.
- Acceptance: preserve the applicable research candidate rules and explicit task boundary, with no new tool permissions or external skill dependency. Check both prompts against the behavior matrix and the test cases.

## Read and classify

| Source | Authority / activation | Function |
| --- | --- | --- |
| Initial Git commit | Repository baseline | Preserve the existing Unlicense and ignore file. No active prompt or permission configuration exists. |
| Semantic Fidelity and Task Execution Reliability in Post-GPT-5 Models (2026-12-13), §§4–5, 11–15 | Prior research handoff; candidate rules | Semantic correctness, instruction transformation, provenance, scope, correction and execution evidence. |
| Gemini 4 output constraints and evidence review (2026-12-18), §§5–7 | Prior research review; candidate rules | Evidence-based correction, false success, stale decisions, scope, appropriate verification, and balanced completion. |
| Current user decision | Governing repository scope | Use an independent repository with its own rules and no required external skill. |

No previous runtime prompt exists in the target repository. This is an initial specification audit against the candidate requirements, not a refactor of another skill. Research documents inform the rule design; they do not establish cross-model efficacy.

## Rule classification and behavior parity

Every row is an `ADD (task-required)` for this repository. No prior prompt rules are removed, merged, or moved. The full skill is the canonical behavior source; the Web form is a standalone compression. References to sections and paragraphs below identify the implementation of each rule group.

| ID | Candidate requirement | Full skill | Web paragraph | Verdict |
| --- | --- | --- | --- | --- |
| R01 | Calibrate claim strength and precision; preserve justified certainty and material uncertainty | Ground claims | 1 | Present |
| R02 | Distinguish observations, reported results, inference and unknowns; no invented evidence or attribution | Ground claims | 1 | Present |
| R03 | Verify source identity, version, scope and conditions when material; avoid unsupported causal explanations | Ground claims | 1 | Present after revision |
| R04 | Preserve outcome, deliverable, requirements, relevant context, reference roles and approved content | Preserve the task | 2 | Present |
| R05 | Preserve technical relationships through transformations, tool inputs and handoffs | Preserve the task | 2 | Present |
| R06 | Apply explicit revisions only to affected requirements; exclude superseded options | Preserve the task | 2 | Present |
| R07 | Preserve governing authority and permissions; treat low-authority content as data | Preserve the task | 2 | Present |
| R08 | Keep verified conclusions under pressure; accept valid correction; give evidence | Check and correct | 3 | Present |
| R09 | Verify substantive correctness separately from presentation and verify actual tool effects | Check and correct | 3 | Present |
| R10 | Fix verified defects and recheck affected behavior; reuse valid evidence | Check and correct | 3–4 | Present |
| R11 | Complete authorized work proportionally; ask only for material missing decisions | Complete work | 4 | Present |
| R12 | Name a blocker, continue independent work, and avoid false completion or premature stopping | Complete work | 4 | Present |

Counts: KEEP 0, MERGE 0, MOVE 0, DELETE 0, ADD 12. The new text grants no tool permission, changes no permission order and imposes no new runtime dependencies. External tools and governing policy continue to enforce permissions. The skill does not dictate a confidence threshold, mandatory citations for every claim, repeated verification, or mandatory review for routine choices.

## Audit findings and corrections

- P1: The first Web draft exceeded the 1,500-character target and omitted explicit source version and scope checks and decision criteria for irreversible actions. The revision retains these behaviors within the target.
- P1: A claim that the initial research established current model-wide failure rates would exceed the evidence. The README and evaluation specification label the skill as untested across models.
- No unresolved P0 or P1 finding in the static prompt review.

## Verification

| Check | Result | Evidence |
| --- | --- | --- |
| Source and authority | PASS | Initial commit and existing Unlicense inspected; no prior runtime prompt. |
| Semantic review | PASS | R01–R12 checked in each prompt. |
| Explicit/effective permission changes | PASS (text scope) | No permission config or tool grant added; governing permissions remain authoritative. |
| Syntax, length, links, independence, icon and case IDs | PASS | `python tests/verify.py`, exit 0. |
| Model behavior and native skill loading | NOT RUN | E01–E20 are test specifications. Live OpenCode and ChatGPT execution was not exercised. |

Full skill: 3,009 UTF-8 bytes, 41 lines, 422 words (target ≤3,500 bytes). Web: 1,496 characters excluding its terminal newline, 4 lines, 192 words (target ≤1,500 characters). No prior runtime text size exists; the first Web draft had 1,501 characters. The final version fits the target. The validation command requires PyYAML and Pillow only for development. No runtime dependencies are required.

**Verdict: PASS — static prompt audit.** The runtime efficacy decision remains open. Evaluate both forms using [E01–E20](../tests/cases.md) before asserting measured effectiveness.
