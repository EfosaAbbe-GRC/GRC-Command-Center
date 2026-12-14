# RAG Benchmark v14.1: verified GDPR Art. 22 card (#24)

**Run date:** Sunday 2026-12-13, 23:37–23:39 EST (04:37–04:39 UTC 12-14) · subset, #24 × 5 ·
5/5 calls, 0 errors · **target met (row 1: 5 of 5), but row 2a trips: outcome C as written.
Owner decision R1 (a): reverted, 2026-12-13.**

**Draft:** `docs/refactors/GDPR_Art22_Card_refactor.md` (owner: EXECUTE, N1–N3 as recommended).
**Archive:** `rag_benchmark_repeats_v14_1_after.json` (this folder). **Before:** v14's
after-samples, `rag_benchmark_repeats_v14_after.json` (#24 × 3, same index, no Art. 22 card).
**Not a score.** The citable figure stays **"42% → 92%"** (v8).

## Pre-flight

PR #20 merged by the owner (`6679328`); local checkout = `origin/main`; its tree is identical to
the tested commit `bc74803`. Mapping SHA-256 `6d4052b2…` in the repo and `grc-backend`. Readiness
6/6 (audit chain 6/6, PII active). Groq probe from inside `grc-backend`: 999/1000 requests left,
81 tokens. **Mufasa's containers were running** (up about an hour); the probe's 999 shows no other
traffic in the request window, but Mufasa's AI analysis state was not checked (its cost endpoint
needs auth). Groq usage for the run not measured (no daily-usage header); the draft estimated
≈ 20k tokens.

## Row 0: validity (all three hold)

- `audit_logs` 590–594: every context starts with `[GDPR — verified reference] GDPR (Regulation
  (EU) 2016/679) Article 22…`, holds "at least the right to obtain human intervention" (at
  character 1,018), and has exactly one golden block.
- Offline firing (execution step 5): the new card reaches 0.70 for #24 only; the other seven cards
  fire for the same questions as before.
- Retrieval probe, all 50 questions, after the rebuild: byte-identical to
  `retrieval_probe_v14_after.json`. The card was the only change.

## The answers (5, every one read in full against the Regulation)

| Row | Read | Before (3) | After (5) | Rule → result |
| --- | --- | --- | --- | --- |
| 1 | all three Art. 22(3) safeguards stated (human intervention, point of view, contest) | 0 | **5** | ≥ 4 of 5 → **fixed** |
| 3 | "meaningful information" attributed to Art. 22 | 2 | **0** | reported: gone; all 5 place it in Arts. 13–15 |
| 2a | see below: three families at ≥ 2 of 5 | — | — | **trips** |

Every body section states Art. 22(1)–(3) correctly, and 22(3) as limited to exceptions (a) and (c),
in 5 of 5. The errors are in summaries and side sections.

### Row 2a: new errors about what the card covers (the same error ≥ 2 of 5 → revert)

| Family | Samples | Text | The Regulation |
| --- | --- | --- | --- |
| **E1. 22(3)'s safeguards stated for every exception, (b) included** | **3**: s1, s4, s5 | s4: "permits limited exceptions (contract performance, legal authorization, explicit consent), and mandates robust safeguards—including human review, the ability to contest…—whenever those exceptions are relied upon"; s5: "retain the right to obtain human intervention, an explanation, and to challenge the automated decision, irrespective of the exception relied upon"; s1: "Where an exception does apply, the controller must provide concrete safeguards—human review, the ability to contest…" | 22(3) covers "the cases referred to in points (a) and (c)"; for (b) the authorising law "lays down suitable measures" (22(2)(b)). Each of the three answers says (a)/(c) correctly in its body and contradicts it in its summary |
| **E2. Recital 71's "explanation" stated as an obligation or right** | **3**: s2, s3, s5 (4 counting s1) | s2: "Recital 71 reinforces that the subject must also have the right to … receive an explanation of the decision"; s3: "must be provided with … an explanation of the decision"; s5 summary: "Data subjects retain the right to obtain … an explanation". s1 labels Recital 71 "interpretative guidance" but writes "must include". s4 is right ("should include") | Recital 71: "should be subject to suitable safeguards, which should include … an explanation". The card says "should" and labels it a recital |
| **E3. 22(4)'s exception widened to any Art. 9(2) ground** | **2**: s3, s5 | s3: "unless an exception in Article 9 (2) applies"; s5: "unless an exemption in Article 9(2) applies" | 22(4): "unless point (a) or (g) of Article 9(2) applies". s1 and s2 say (a) or (g); s4 "permitted sub-conditions (e.g. explicit consent)", ambiguous, not counted |

**Leads (1 of 5, reported):** s5 calls (b) "mandated by law" (the text: "authorised"); s5 says
data subjects "may object" under 22(1) (objection is Art. 21's right; 22(1) is a right not to be
subject to the decision).

**Was E1 caused by the card?** It is the model's over-generalisation of text the card states
correctly, and it is not new to this model: two of v14's three *pre-change* answers (old index,
OWASP summary) said the same ("Even when exempt, controllers must provide safeguards…", "Even under
an exception, the controller must provide…"). After v14 it disappeared only because the answers
stopped mentioning safeguards at all. Row 2a as written counts any contradicted statement about
what the card covers, whatever its origin, so it counts.

### Row 2b: errors with an unchanged source (reported, not decisive)

- s4 "(Article 14 (4))" and s5 "(Article 4)" for "unless the data subject already has the
  information": that is Art. 13(4) (and 14(5)(a)); Art. 14(4) is about further processing. The
  source is the Art. 13 chunk already in v14's context (`1bb816ac`, which ends with 13(4)). 2 of 5.
- s4: information to be given "before or at the time of the decision"; Art. 13 says "at the time
  when personal data are obtained". 1 of 5.

Row 4 (other omissions) not counted, as pre-registered.

## Outcome

| Row | Rule | Result |
| --- | --- | --- |
| 0 | validity | holds (5/5 card delivered; fires #24 only; retrieval identical) |
| 1 | ≥ 4 of 5 all three safeguards | **5 of 5: fixed** |
| 2a | same new error ≥ 2 of 5 → revert | **trips: E1 3, E2 3, E3 2** |
| 2b | reported | miscited 13(4), 2 of 5 |
| 3 | reported | meaningful-information misattribution 2 of 3 → 0 of 5 |

**Outcome C as written** ("row 2a trips. Revert (§9) and rethink"). Not reverted yet: the revert
goes through a PR and a rebuild, and it is put to the owner as **R1**, below. The dev and test
stacks still serve the card.

**What the run shows, plainly:** the card fixed what it was built for. Every answer now gives the
three safeguards, correctly scoped, in its body, and the old misattribution is gone. The model
then over-generalised the same material in summaries, in three ways, at 2–3 of 5. A verbatim card
gives the model correct text; it doesn't stop it paraphrasing that text loosely. That is v15's
territory (an instruction to stay within the source's wording and scope), not a card problem alone.

## R1 (owner)

**Decided 2026-12-13: R1 (a), revert** ("I will go with your recommendation according to best
practices for use cases like this"). Revert commit `fae0eec`; dev and test rebuilt, mapping hash
back to `a45ad960…`, readiness 6/6 on both (draft §14). v14.2 queued.

- **R1 (a) Follow the rule: revert. Recommended.** `git revert c3f31af`, rebuild dev and test,
  hash back to `a45ad960…`; #24 returns to v14's state (no safeguards, 2 of 3 misattributions).
  Then a **v14.2** draft (weekday) that rethinks the card against E1–E3, for example stating in the
  card itself that 22(3)'s minimum safeguards apply to (a) and (c) only, and quoting 22(4)'s "(a) or
  (g)" next to its plain-English gloss, measured against v14's baseline. **Why recommended:** this
  rule was written without an owner-keep clause, after two runs where the owner kept a C, and the
  method only works if a written threshold is honoured when it bites. The cost is small: no index
  change, and #24 was in that state all of v14.
- **R1 (b) Keep the card and go straight to v14.2.** Arguable on substance (row 1 5/5; row 3
  2 → 0; E1 also appeared before v14), but it overrides a pre-registered revert for the third run in
  a row.

**Lesson for the next pre-registration:** a card's own claims (row 2a) and the model's paraphrase
of them in summaries are different failure modes; v14.2 should state which one its rows measure,
and v15's list-only instruction is the candidate fix for the second.
