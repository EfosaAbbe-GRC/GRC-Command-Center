# RAG Benchmark v15: two new prompt instructions, read blind

**Run date:** Sunday 2026-12-27 (before 03:40–03:46 EST, after 04:07–04:21 EST) · subset, 11 + 30
calls, 0 errors · read blind and scored 2026-12-28 · **outcome C: one target met, one missed, two
regressions → reverted** (owner decision, 2026-12-28).

**Draft and rules:** `docs/refactors/Prompt_Precedence_Scope_v15_refactor.md` (§6 was fixed before any
call). **Archives, this folder:** `rag_benchmark_repeats_v15_before_21.json`,
`rag_benchmark_repeats_v15_before_12_33_49.json`, `rag_benchmark_repeats_v15_after.json`, and the marks
for all 61 answers in `rag_benchmark_v15_blind_reading.json`.

**Not a score.** The citable figure stays **"42% → 92%"** (v8). The full 50-question run was cancelled:
there is no change left to test.

**Every figure in this report was re-derived by script** from the archives, the frozen marks and
`audit_logs`.

## In plain English

We told the AI two things: the card we checked wins a disagreement, and keep each rule's limits. The
first fixed the ISO question it was aimed at, then backfired: the AI started telling readers that
nothing else is needed. The second didn't reduce the mistakes it was aimed at. Two new mistakes
appeared, so the old instructions are back.

## Validity (row 0): holds

- Passages byte-identical before and after for all six questions (`audit_logs` 600–610 and 611–640, and
  the 20 earlier samples).
- Container code = repo, 24 of 24 files; card hash `891ca4c5…`; readiness 6/6; Mufasa off. Groq had 99
  of 100 requests left before the first call and 88 before the after calls.

## Results against the pre-registered rules

| Row | Read | Before | After | Rule → result |
| --- | --- | --- | --- | --- |
| 1 | #12 graded COMPLETE | 0 of 4 on file (1 of 6 with the new samples; see Corrections) | **5 of 5** | ≥ 4 of 5 → **met** |
| 2 | merge (#49) + promotion (#33) | 6 of 10 (4 + 2) | **8 of 10** (3 + 5) | before 6 → limit 1 → **not met** |
| 3 | #21: all three fines, no refusal | 5 of 5 | 5 of 5 | no regression |
| 4 | #24: all three safeguards | 5 of 5 | 5 of 5 | no regression |
| 5 | new errors, absent before | — | **two at 4 of 5** | ≥ 3 of 5 → **two regressions** |
| 6, 7 | full run | — | not run | cancelled |

**Row 5's two regressions:**

| # | New statement | Before | After | Official text |
| --- | --- | --- | --- | --- |
| 12 | "No other documents are mandated by the standard" | 0 of 6 | 4 of 5 | Annex A 5.37: once that control is selected, operating procedures "shall be documented" |
| 24 | profiling with special-category data is allowed only with explicit consent or substantial public interest | 0 of 5 | 4 of 5 | Art. 22(4) limits **decisions** under Art. 22(2), not profiling as such |

Two more errors were new at 2 of 5 (#17: Art. 43(3)'s route stated for all of Annex I; #24: all profiling
put under Art. 22). The rule asks for five more samples each. Not run: the outcome was already C.

## How firm is the verdict?

- **Row 2 doesn't depend on the owner's rulings.** Of the 128 ways to rule its seven borderline cases, 127
  miss the limit.
- **Neither does the outcome.** The #24 regression was marked by the reader without any doubt. Row 1 met,
  row 2 missed and that regression give C with every borderline case counted, or none.
- **Each regression alone is modest evidence.** By chance, 4 of 5 against 0 of 6 happens 1.5 % of the
  time, and 4 of 5 against 0 of 5 happens 2.4 %. The reader used 54 different labels, so some would appear by
  luck: about 0.55 "new at 3 or more" results would be expected if the prompt did nothing. We saw two.

## What changed in the answers

Only rows 1 to 5 were pre-registered. The rest are leads, not findings.

- **Better:** #12's extra "guideline" 6 of 6 → 0 of 5; #24's safeguards stated for every exception 3 → 0;
  #33's risk assessment in place of a transfer tool 3 → 0; #21's reprimand taken from the GDPR 5 → 2;
  #17's Art. 6(3) wording (row 8) 2 → 0.
- **Worse:** Recital 77 cited for something it doesn't say 2 → **5 of 5**; #24's "already informed" exemption
  given the wrong article 1 → 4.
- **About the same:** #33's Transfer Impact Assessment attributed to Article 46 itself (row 8), 3 → 2.
- **Longer:** the median answer grew 47 % (#12), 21 % (#17), 64 % (#21), 67 % (#24) and 89 % (#33); #49 stayed
  the same (−2 %).
- **Errors per answer: unchanged**, 2.4 before and 2.4 after (74 in 31 answers, 73 in 30).

**Likely causes, not tested:**

1. "That list is complete" was an instruction to the model. The model passed it on to the reader.
2. Naming "a recital" in a prohibition seems to have drawn the model to recitals.
3. "Say which cases it applies to" produces longer answers and more summary lines, which is where limits get
   dropped.

## The blind reading

A fresh session read 61 shuffled answers (31 before, 30 after) against the official texts, without knowing
which prompt wrote which. It filled in every row. All 243 quotes checked by script (137 from answers, 106
from the official texts) were found word for word. It left 39 borderline questions; 20 could affect a row, worked
out without the key, and **the owner ruled on those 20**. The marks were frozen (SHA-256) before the key was
opened. The other 19 keep the reader's label.

**Limits:**

- The owner asked Claude, who wrote the change, for recommendations. They were followed except on four
  points, each ruled stricter: one #33 answer, the DPO sign-off, "full" obligations and Art. 50 left out of
  a summary. None of the four changes a row.
- For #12's "no other documents", Claude gave no recommendation, having seen the scripted grades. It also
  said it suspected which prompt wrote one #49 answer; it had recommended counting that one as a mistake.
- Counting Art. 50's omission departs from §6 ("omissions count only in rows 1, 3 and 4"). It was 2 of 5
  before and 3 of 5 after, so it changes nothing.

## Corrections

- **The script grader missed one wrong answer.** It graded #12 COMPLETE for a before sample (`audit_logs` 608)
  that lists the "Information security guideline" as a bullet; the grader only checks numbered lines and table
  rows (a limit stated in `Grader_Unsupported_Items_refactor.md`). By reading, the before count is **0 of 6**, not 1 of 6.
  Row 1's after count is confirmed by reading: the item is in none of the five.
- **The draft's baselines were low for #24's scope error:** 1 of 5 on Claude's reading (598 borderline), 3 of 5 on
  the blind one.

## The revert

`005bb4e` on this branch undoes `de57d9b`: the two instructions, `core/rag_prompt.py` and its tests. The comment
corrections from that commit stay (where #12's item comes from, Groq's current limits). App code is identical
to `c211ccd`, the version before v15. Dev rebuilt: `rag.py` hash = the image saved before v15; 50 of 50
questions get the same passages; readiness 6/6; CI unit command **240 passed, 1 skipped**.

**Consequence:** #12 will list the extra document again until a new version fixes it.

## Next: v15.1 (draft first, own approval)

1. One instruction, not two: precedence only, without "that list is complete".
2. Bring the label guard back with it; the label only has power if the prompt gives it some.
3. Don't name recitals. If scope is tried again, make it a separate run.
4. Measure answer length as a rule, not a footnote.
5. A new error should need confirming on fresh samples before it decides the outcome, and the draft should name the
   ones we expect.
6. Before that: teach the grader to check bullets on #12 (tests first).
