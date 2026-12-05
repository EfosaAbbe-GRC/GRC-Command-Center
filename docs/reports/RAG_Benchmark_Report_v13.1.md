# RAG Benchmark v13.1 — risk-tiers card says who carries out the conformity assessment

**Status: run done 2026-12-05; checklist verdict A (the error family is gone in 0 of 10; #16
COMPLETE 5 of 5; no new error in the changed sentences).** One lead outside the change's scope as
written (Art. 6(3) inverted in two #17 summary lines), and an owner decision on it, including on
how row 4's scope is read: **F1** below.

**Run date:** 2026-12-05 (Saturday) · subset run, **not an accuracy figure** · 10/10 calls, 0 errors

**Archive:** `rag_benchmark_repeats_v13_1_after.json` (`subset: true`, `valid_full_run: false`)
**Draft:** `docs/refactors/Risk_Tiers_Conformity_refactor.md` (§5 pre-registered checklist, §9–§10
execution record)
**What changed since v13, one thing:** in `EU_AI_ACT_RISK_TIERS` one sentence ("…and undergo
conformity assessment (Article 43)") became four that say, from Art. 43(1)–(3) and 16(f), who
carries out the assessment on each route (executed 2026-11-22, PR #11). No trigger, prompt,
retrieval setting, index or model change.

**Do not quote any percentage from this run.** The figure to cite stays *"42% → 92%"* (v8). #17 is
ungraded and #16 was already COMPLETE, so no percentage can move.

## The run

**Pre-flight (draft §6 step 6):** checkout = `origin/main` (`b14c329`); repo and container
`golden_mappings.json` SHA-256 both **`a45ad960…`**; readiness 6/6 (audit chain 6/6 intact, PII
redaction active); Groq probe **999/1000** requests left, 89 tokens (14 days after the last Groq
call). Only the four `grc-*` containers were running; no other Groq-backed container was up.

**Run:** `GRC_BENCH_ONLY=16,17`, `GRC_BENCH_REPEAT=5`, `GRC_BENCH_LABEL=v13_1_after`, dev stack,
launched detached 13:10:17 EST, last call 13:14:32. **10/10 calls, 0 errors, 0 401s, 0 429s**
(backend log for the window: one login, ten `POST /api/v1/chat` → 200; the window's only 401 is
the pre-flight's unauthenticated `GET /health`, not the run).
Model `openai/gpt-oss-120b`, temperature 0.7 (library default), 22 s pacing. Latency 4.0–5.3 s,
except the first call (10.3 s).

**Golden context, from this run's `audit_logs` (rows 544–553), draft §6 step 7:** #16 got one
verified-reference block per call, #17 two (risk tiers + GPAI), same as v13. Every one of the 10
logged contexts contains the risk-tiers card once, with the new sentence (marker "does not involve
a notified body" present 10 of 10). Read with the least-privileged `grc_app` role.

## Result against the pre-registered checklist (draft §5)

Every answer was read in full. Where an answer said anything about classification or conformity
assessment, it was checked against the Regulation (`GRC_Analyst/EU AI ACT 2024_Doc.pdf`, local
`pypdf`, PDF page numbers). Before = v13: the error family in **2 of 6** (#16 s3, #17 s1).

| # | Read in each after-sample | #16 s1–s5 | #17 s1–s5 | Rule | Result |
| --- | --- | --- | --- | --- | --- |
| 1 | conformity assessment by a notified body / third party **for high-risk systems in general** | 0 · 0 · 0 · 0 · 0 | 0 · 0 · 0 · 0 · 0 | 0 of 10 → fixed | **0 of 10: fixed** |
| 2 | where an answer says who does the assessment, it matches Art. 43 | none says who (s4, s5: "undergo a conformity-assessment procedure", s5 "under Article 43") | s1, s3, s4, s5 give the routes, **all correct**; s2 silent on who | reported | the new text is used: 4 of 5 #17 answers |
| 3 | regression guard: #16 COMPLETE (4/4) | COMPLETE ×5 | — | ≥ 4 of 5 | **holds 5 of 5** |
| 4 | new errors about the changed sentences (Art. 43, 16(f), Annex I/III routes) | none | none | same error ≥ 2 of 5 → revert | **0** (as written; see the 6(3) lead below) |
| 5 | v13's #17 slip ("only systems that adhere to the requirements are high-risk") | — | absent ×5 | reported | absent 5 of 5 |

**Checklist verdict: outcome A** (row 4 read as written; F1 asks the owner to confirm that
reading). At v13's rate (2 in 6), ten clean samples would happen by chance
about 2% of the time, so the card's silence was very likely the cause, as the draft predicted (a
small sample at temperature 0.7: strong evidence, not proof).

**Row 2 in detail.** The four #17 answers that name who does the assessment all say: Annex III
points 2–8 → internal control (Annex VI), no notified body (43(2)); biometrics (point 1) → internal
control only with harmonised standards or common specifications, otherwise Annex VII with a
notified body (43(1)); Annex I Section A products → their own legislation's procedure (43(3); s4
omits this route but covers Annex I through 6(1)). Every #17 answer keeps "third-party conformity
assessment" where it belongs, as the Art. 6(1)(b) classification test for Annex I products (p53).
**Nits, not counted** (none states a rule wrongly, none is in the error family): #17 s1 nests the
43(3) Annex I bullet under its Annex III heading; #16 s1 says high-risk systems "must meet the full
set of conformity-assessment requirements" (blurs the Chapter III, Section 2 requirements with the
Art. 43 procedure); #16 s2 describes high-risk systems as those that "fall under the scope of the
Act's conformity-assessment requirements" (defines the class by its consequence, a milder cousin
of row 5's v13 slip, which was absent in all five #17 answers).

## Found on the way: Art. 6(3) inverted in two #17 summary lines (outside row 4's scope)

| Where | The answer's summary says | The Regulation says |
| --- | --- | --- |
| #17 s2 | high-risk = in an Annex III area "**and** presents a material risk of harm" | **Art. 6(2)–(3)** (p54): Annex III systems **are** high-risk; 6(3) is a derogation ("shall not be considered to be high-risk where it does not pose a significant risk of harm"), available only where one of conditions (a)–(d) is met, **never** for profiling of natural persons, and the provider must document the assessment (6(4)) and register (Art. 49(2)) |
| #17 s3 | high-risk = used in an Annex III sector, "**provided it presents a significant risk of harm**" | same |

**What makes it a lead, not a counted error:**

- Both answers' **bodies** state 6(3) correctly, as an exception ("not high-risk if it can be
  demonstrated that it poses no significant risk"). Only the closing summary flips the default
  into a condition: the same shape as v13's #49 s2 summary line, a correct body re-merged wrongly
  in one sentence.
- **Not the changed text, and that is a reading of the rule the owner should check.** Row 4 covers
  "new errors about anything in the changed sentences (Art. 43, 16(f), Annex I/III routes)". The
  card's 6(3) sentence is unchanged since v13 (verified against commit `2a3622a`), is stated as an
  exception, and is about classification, not a conformity-assessment route; §2's tier-1 table
  doesn't include 6(3). So, read literally, row 4 holds. **If "Annex III routes" were read broadly
  enough to include 6(3), the same error in 2 of 5 #17 samples would meet row 4's revert
  threshold (outcome C).** Even then, reverting would not fix it: §8's revert restores the old
  Art. 43 sentence and leaves the 6(3) sentence exactly as it is, while bringing back the gap that
  produced 2 of 6 errors in v13. The interpretation is put to the owner in F1 rather than settled
  here.
- **Can't tell whether the longer card caused it.** v13's three #17 samples had it 0 of 3 (s2's
  summary framed 6(3) correctly, "unless a specific exemption applies"), but at 2 in 5, three clean
  samples happen by chance about 22% of the time. The 6(3) sentence directly followed the
  conformity sentence in v13 too; what changed is that it now follows four sentences about routes.
  Whether that matters is a guess, not a measured cause.

**Card gap found while checking it (tier 1).** The card's sentence, "Under Article 6(3), an Annex III
system is not high-risk if it poses no significant risk of harm, for example because it performs a
narrow procedural task", is accurate as far as it goes but **omits the profiling override** ("shall
always be considered to be high-risk where the AI system performs profiling of natural persons")
and the 6(4) documentation duty. It also makes "narrow procedural task" an example of low risk,
where the Regulation makes conditions (a)–(d) the gate. No answer got profiling wrong today (none
mentioned it), so this is an omission in a verified card, not an error the answers copied.

### F1 — owner decision: what to do about Art. 6(3) — **decided (a), 2026-12-05**

- **(a) Recommended: keep v13.1 (outcome A), and queue a one-variable precision edit to the card's
  6(3) sentence** ("by derogation… only where one of the conditions in Art. 6(3)(a)–(d) is met;
  never where the system profiles natural persons; the provider documents the assessment, Art.
  6(4)"), with its own draft, tests first, and a pre-registered run. Same treatment D5 gave the
  conformity gap, and the card is more accurate either way. Place in the queue: after v14, beside
  the #21 penalties item; the inverted summaries also feed v15's list-only measurement.
- **(b) Leave the card; let v15 measure it.** v15's stay-within-source instruction targets exactly
  this family (correct body, over-merged summary). Cheaper, but leaves a known omission in a card
  marked `verified`.
- **(c) Read row 4 broadly and apply outcome C** (revert per §8). Not recommended, for the reason
  above: the revert doesn't touch the 6(3) sentence, so it would re-open a measured error without
  closing this one.

Under (a) or (b) v13.1 stays: rows 1, 3 and 4 (as written) hold, and the change made the card more
accurate. **Lesson for the next pre-registration:** say whether row 4 covers only the changed
sentences or any new error in an answer that received the changed card, and give the threshold for
each. This is the second run in a row where a scope word decided the outcome (v13: no threshold;
v13.1: "routes").

## What the result means

- **Quotable:** *"A correct reference card was still producing wrong answers, because it was
  silent on one point and the model filled the gap with the only 'who' it had. Adding four
  sentences from Article 43, the error was absent from all 10 re-sampled answers, where it had
  been in 2 of 6, and four of the five answers to the high-risk question now give the routes correctly."*
- Same lesson as v13, one level finer: the model copies card *errors* faithfully, and it fills
  card *silences* with the nearest thing it was given. Auditing a reference means checking what it
  leaves out, not only what it says.
- No percentage moves.

## Next

1. ~~**Owner:** F1 (a), (b) or (c).~~ **Decided (a), 2026-12-05** (owner, after merging PR #15):
   keep v13.1; the 6(3) card edit gets its own draft, queued after v14, with row 4's scope stated
   explicitly.
2. As queued: **v14** GDPR PDF re-extract + re-ingest; **v15** list-only instruction; then #21
   penalties, #49 grader check (D3), and F1's card edit if (a).
3. Not Groq: the register-dated pipeline items (~~nginx digest by 12-15~~ **done 12-05**,
   `Frontend_Base_Digest_refactor.md`; deny-list by 12-31, PyJWT by 2027-01-15), which waited for
   this run.
