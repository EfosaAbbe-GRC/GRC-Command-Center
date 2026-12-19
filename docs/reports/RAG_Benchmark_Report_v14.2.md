# RAG Benchmark v14.2: reworked GDPR Art. 22 card (#24)

**Run date:** Saturday 2026-12-19, 11:24–11:27 EST (16:24–16:27 UTC) · subset, #24 × 5 · 5/5
calls, 0 errors · **row 1: 5 of 5; E2 and E3 gone (0 of 5); E1 1 of 5 on the reading below →
outcome A (keep). One borderline E1 summary (s4) decided the outcome: owner decision W1 (a),
2026-12-19: s4 not counted, card kept.**

**Draft:** `docs/refactors/GDPR_Art22_Card_v14_2_refactor.md` (owner: EXECUTE 2026-12-18, Q1–Q4 as
recommended; §5 is the pre-registered checklist). **Archive:** `rag_benchmark_repeats_v14_2_after.json`
(this folder). **Comparisons:** v14.1, `rag_benchmark_repeats_v14_1_after.json` (same card except
the three edits); v14, `rag_benchmark_repeats_v14_after.json` (no card; today's index).

**Not a score.** The citable figure stays **"42% → 92%"** (v8).

**Every figure in this report was re-derived by script** from the archive and `audit_logs`
before commit (the standing rule since 2026-12-13).

## Pre-flight

PR #24 merged by the owner (`9a74e13`); local checkout = `origin/main`; its tree (`a93a2c36…`) is
identical to the tested commit `107cd20`'s. Mapping SHA-256 `891ca4c5…` in the repo,
`grc-backend` and `grc-backend-test`; `grc-backend` runs the image built at execution (12-18,
`485a7d55…`). Readiness 6/6 (audit chain 6/6 tables intact, PII active, model available).
**Mufasa's containers were not running.** Groq probe from inside `grc-backend` (removed after):
HTTP 200, 82 tokens; **requests remaining 99 of a limit of 100**, tokens 7,918 of 8,000.
**New:** every earlier probe reported a request limit of 1,000; the 8,000 token-per-minute limit
is unchanged. Five calls fit either way; `rag_benchmark.py`'s header comment still says 1,000 RPD
(left as is; noted for the next pacing review). Default pacing (22 s).

## Row 0: validity (all three hold)

- `audit_logs` 595–599: every context starts `[GDPR — verified reference] ` followed by the v14.2
  card **verbatim** (2,845 characters), then `\n\n`, then **v14's retrieved context unchanged**:
  each context ends with exactly the context of v14's #24 sample (`audit_logs` 584, 9,724
  characters), as v14.1's did (590). The five contexts are identical. Marker "covers points (a) and
  (c) only" at character 1,186 in 5/5; exactly one golden block; "explanation" and "Recital 71"
  appear **nowhere** in the context (v14.1: "explanation" once, inside the card).
- Offline firing (execution step 5, 12-18): the card reaches 0.70 for #24 only (0.896); the other
  seven cards fire for the same questions as before.
- Retrieval probe, all 50 questions, after the rebuild (12-18): byte-identical to the committed
  `retrieval_probe_v14_after.json`.

## The answers (5, every one read in full against the Regulation)

| Row | Read | v14 (3, no card) | v14.1 (5) | **v14.2 (5)** | Rule → result |
| --- | --- | --- | --- | --- | --- |
| 1 | all three Art. 22(3) safeguards stated | 0 | 5 | **5** | ≥ 4 of 5 → **kept** |
| 2a | the card's own text repeated and wrong | — | — | **0** | any → revert: **holds** |
| 2b E1 | 22(3)'s safeguards stated for every exception, (b) included | 0 (no safeguards stated; 2 of 3 in v14's *before* answers, old index) | 3 | **1** (s1); **2** if s4 counts | ≥ 2 → revert; 1 → lead |
| 2b E2 | Recital 71's "explanation" as a "must" or a right | — | 3 | **0** | gone |
| 2b E3 | 22(4) widened to any Art. 9(2) ground | — | 2 | **0** | gone: all 5 name (a) explicit consent and (g) substantial public interest |
| 2b other | 22(1) framed as a right to object (Art. 21's right) | — | 1 | **1** (s3) | lead |
| 2c | the "already has the information" exception miscited | — | 2 | **1** (s4) | reported |
| 3 | "meaningful information" attributed to Art. 22 | 2 | 0 | **0** | reported |

The v14 and v14.1 columns are those reports' own counts; the v14.2 column was re-derived by script
from the archive (row 1, E2, E3, row 3) and checked by reading every sentence (E1, leads).

**Every body is right, in 5 of 5:** Art. 22(1)–(2) stated correctly; 22(3)'s safeguards given for
points (a) and (c), with (b)'s safeguards those of the authorising law; 22(4) limited to Art. 9(2)(a)
and (g) with suitable safeguards; 4(4) correct; Arts. 13–15 for the information duties. The open
question is, again, in the summaries.

### E1, read sentence by sentence

Every summary sentence that ties human review or contest to the exceptions:

| Sample | Text | Read |
| --- | --- | --- |
| s1 | "**Implement** the required safeguards (human review, right to contest, etc.) where exceptions apply." | **Counted.** Same shape as v14.1 s1 ("Where an exception does apply, the controller must provide concrete safeguards—human review, the ability to contest…"), which was counted. Its own §3 scopes them to (a)/(c) |
| s2 | "three narrowly defined exceptions, each of which requires the controller to provide specific safeguards (human oversight, the ability to contest, **or legislated protections**)" | Not counted: the "or" maps the law's own measures to (b); 22(2)(b) does require them |
| s3 | "mandates specific safeguards (human review, contestability) **for the first and third exceptions**"; §7 "where required, implement the human-intervention and contestability safeguards" | Not counted: correct |
| s4 | "permits such decisions only under limited contract, legal-authorisation, or consent bases, and requires concrete safeguards (human review, the ability to contest, and clear information) especially when profiling or special-category data are involved." | **Borderline: not counted on this reading.** See W1 |
| s5 | §7 "implement the appropriate safeguards (human review, contestability, **or law-prescribed measures**)" | Not counted: correct |

**Why s4 is borderline.** For counting: after naming all three bases, it says the GDPR "requires"
human review and contest, which a reader could take to cover law-authorised decisions too; that is
E1's harm. Against: unlike v14.1's counted sentences ("whenever those exceptions are relied upon",
"irrespective of the exception", "where an exception does apply"), it states no scope at all; its
list mixes in "clear information", which is not a 22(3) safeguard, and ties the emphasis to
profiling and special-category data, so it reads as an overview of the GDPR's protections; and
v14.1's report left ambiguous wording uncounted (its s4 "permitted sub-conditions (e.g. explicit
consent)" for E3). The answer's own §3 scopes the safeguards correctly. **This reading decides the
outcome** (1 of 5 → A; 2 of 5 → C), and it was made by the person who drafted the card, so it is
put to the owner instead of settled here (the 12-05 F1 lesson).

### Leads and notes (1 of 5, reported)

- **s3, 22(1) as a right to object:** "falls within the **right-to-object** scope". Art. 22(1) is a
  right not to be subject to the decision; objection is Art. 21. Same family as v14.1's s5 lead
  ("may object"); 1 of 5 both times.
- **s4, information exception miscited (row 2c):** "This information may be omitted only if the data
  subject already possesses it (Art 22(4))." The exception is Art. 13(4) (and 14(5)(a), with further
  ones in 14(5)(b)–(d), so "only if" is also too narrow); Art. 22(4) is about special categories.
  v14.1 had the same family twice, citing "Article 14 (4)" and "Article 4"; the draft's §5 places it
  in row 2c (source: the Art. 13 chunk `1bb816ac`, unchanged since v14). Counted under 2b instead,
  it would still be 1 of 5, a lead.
- **Not counted, wording:** s5 calls 22(1) "the absolute right in paragraph 1" in the sentence that
  lists its exceptions; s3 §7 adds "purpose" to the transparency items. Neither states a rule the
  Regulation contradicts as written.
- **Recital 71's examples** (automatic refusal of an online credit application, e-recruiting without
  human intervention) appear in s2, s3 and s5 as examples of 22(1). Accurate: they come from the
  Recital 71 chunk (`9a505c59`) retrieved since v14, not from the card, and are not stated as rules.

## Outcome

| Row | Rule | Result |
| --- | --- | --- |
| 0 | validity | holds (card verbatim 5/5, retrieved context = v14's; fires #24 only; probe identical) |
| 1 | ≥ 4 of 5 all three safeguards | **5 of 5: kept** |
| 2a | any card-text error → revert | **holds (0)** |
| 2b | a family ≥ 2 of 5 → revert | **holds on the reading above**: E1 1, E2 0, E3 0, objection 1. **Trips if s4 counts** (E1 2) |
| 2c | reported | information-exception miscitation 1 of 5 (v14.1: 2) |
| 3 | reported | 0 of 5 (v14: 2 of 3) |

**Outcome A on the reading stated (keep).** If s4 counts as E1, **outcome C** as written: revert
(draft §8), and, because the family would be E1 again, the draft says stop reworking the card and
take E1 to v15 (an instruction to stay within the source's scope) first.

**What the run shows, plainly:** each of the three edits removed the error it targeted where the
card was the cause. E2 is gone because its only source is gone (0 of 5; "explanation" no longer in
the context at all). E3 is gone now that the card names the two points (0 of 5; all five name both).
E1 fell from 3 of 5 to 1 (or 2); it was also the one family present before any card (v14's
pre-change answers, 2 of 3), so what remains of it looks like the model's habit of summarising
loosely rather than the card's wording, the target v15 was queued for.

## W1 (owner)

**Decided 2026-12-19: W1 (a)** ("i will go with your recommendation"): s4 is not counted as E1; **outcome A, the card stays**
(hash `891ca4c5…`). E1 (summary scope) carries into v15 as one of its measured families.

- **W1 (a) Read s4 as not E1: outcome A, keep the card. Recommended**, for the reasons in "Why s4
  is borderline": it states no scope, unlike every sentence counted in v14.1; and v14.1's report
  set the precedent of not counting ambiguous wording. Next: v15 as queued, with E1 (summary
  scope) as one of its measured families.
- **W1 (b) Read s4 as E1: outcome C, revert.** `git revert e620406`, rebuild dev and test, hash back
  to `a45ad960…`; #24 returns to v14's state (no safeguards, 2 of 3 misattributions). Then v15
  before any v14.3, as the draft's outcome C says.

**Groq used today:** the probe (82 tokens) and the 5 run calls (11:24–11:27 EST); no daily-usage
header, so the run's total isn't measured (draft estimate ≈ 20k tokens).
