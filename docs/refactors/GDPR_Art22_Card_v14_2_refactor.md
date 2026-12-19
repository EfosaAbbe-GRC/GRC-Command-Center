# Art. 22 card, reworked: close v14.1's three paraphrase errors (v14.2)

**Status: EXECUTED 2026-12-18 (§9); RUN 2026-12-19 (§10): row 1 5 of 5, E2/E3 0 of 5, E1 1 of 5 on
the reading stated → outcome A; one borderline E1 summary decides it → owner decision **W1 (a), 2026-12-19: keep**.** Drafted 2026-12-14 (GOVERNANCE.md §A). Comes from owner decision
**R1 (a)** on 2026-12-13 (v14.1 reverted per its rule; "a v14.2 draft that rethinks the card against
E1–E3"). Parent: `GDPR_Art22_Card_refactor.md` (v14.1). Evidence:
`docs/reports/RAG_Benchmark_Report_v14.1.md`. Built shift-left: the error sources measured first,
failing tests before the change, the outcome rules (a threshold on every row) before the run.
**Every figure below was re-derived from the records on 2026-12-14** (the standing rule since the
12-13 re-checks); where a number comes from an earlier report, the report is named.

## 0. In plain English

v14.1 gave the app a "verified reference" card with Article 22's own words. It worked for what it was
built for: all 5 answers listed the three safeguards (a human review, a chance to give your side, a
way to contest the decision). But in their summaries the answers stretched the card too far, in
three ways, so the rule we wrote in advance said "undo it", and we did.

The three stretches, and what the card will do about each:

1. **"These safeguards apply whatever the exception."** They don't: Article 22(3) covers decisions
   made under a contract or with explicit consent. For decisions a law allows, that law must set its
   own safeguards. **The card will now say so in one plain sentence.**
2. **"There must be a right to an explanation."** That came from Recital 71, which the card quoted.
   A recital explains the law; this one says "should". **Measured: the card was the only place that
   word appeared in what the model was given.** So the card will leave Recital 71 out.
3. **"Unless an exception in Article 9(2) applies."** Article 22(4) allows only two of Article 9(2)'s
   ten exceptions, (a) explicit consent and (g) substantial public interest. The card quoted "(a) or
   (g)" but didn't say what they are. **The card will name them.**

It's like correcting a reference sheet after seeing which lines people misread: say the scope out
loud, drop the side note that got promoted to a rule, and spell out the two codes.

**Honest expectation:** stretch 1 also appeared in two of v14's three *pre-change* answers (when the
model was working from a vendor's summary), so it may be the model's habit as much as the card's
wording. If v14.2 fails the same way, that points at v15 (an instruction about staying within the
source's scope), not at a v14.3.

## 1. What v14.1 found, and where each error came from

From `RAG_Benchmark_Report_v14.1.md` (5 samples; each count is in that report with quotes):

| | Error family | v14.1 | Source, measured 2026-12-14 |
| --- | --- | --- | --- |
| E1 | Art. 22(3)'s safeguards stated for every exception, (b) included | 3 of 5 (s1, s4, s5; all in summaries; every body said (a)/(c)) | the card states (a)/(c) correctly but never says what applies to (b); the pre-v14 answers (`rag_benchmark_repeats_v14_before.json`) made the same claim in 2 of 3 from a vendor summary |
| E2 | Recital 71's "explanation" stated as a "must" or a right | 3 of 5 (s2, s3, s5; s1 labels it guidance but writes "must") | **the card only**: `audit_logs` shows "explanation" 0 times in v14's #24 contexts (572, 578, 584) and exactly once in each v14.1 context (590–594), at character 2,565, inside the card block (2,652 characters long) |
| E3 | Art. 22(4)'s exception widened to "an exception in Article 9(2)" | 2 of 5 (s3, s5) | the card quotes "(a) or (g)" without naming them; the retrieved Recital 71 chunk (`9a505c59`) says special-category profiling is allowed "only under specific conditions", without naming them either |

What v14.1 fixed, and v14.2 must keep: all three safeguards **5 of 5** (row 1), and "meaningful
information" attributed to Art. 22 **2 of 3 → 0 of 5** (row 3).

## 2. What the Regulation says (tier 1, checked 2026-12-14)

Source: `GRC_Analyst/GDPR_Regulation_Text.pdf` (the v14 copy, sha256 `5f36d298…`), poppler
`pdftotext`, read in context; re-checked with pypdf 4.0.1 at execution (step 3). Everything in
v14.1's §3 still applies (Art. 22(1)–(4), Art. 4(4), Arts. 13(2)(f)/14(2)(g)/15(1)(h)). New here:

| Provision | Text (verbatim) | PDF page |
| --- | --- | --- |
| **Art. 22(2)(b)** | "is authorised by Union or Member State law to which the controller is subject and which also lays down suitable measures to safeguard the data subject's rights and freedoms and legitimate interests" | 46 |
| **Art. 22(3)**, opening | "In the cases referred to in points (a) and (c) of paragraph 2, …" | 46 |
| **Art. 9(2)** | "Paragraph 1 shall not apply if one of the following applies:" followed by **ten points, (a) to (j)** | 38–39 |
| **Art. 9(2)(a)** | "the data subject has given explicit consent to the processing of those personal data for one or more specified purposes, except where Union or Member State law provide that the prohibition referred to in paragraph 1 may not be lifted by the data subject" | 38 |
| **Art. 9(2)(g)** | "processing is necessary for reasons of substantial public interest, on the basis of Union or Member State law which shall be proportionate to the aim pursued, respect the essence of the right to data protection and provide for suitable and specific measures to safeguard the fundamental rights and the interests of the data subject" | 38 |

**Abridged in the card, on purpose:** 9(2)(a)'s "except where Union or Member State law provide…"
and 9(2)(g)'s three conditions (proportionate, essence of the right, suitable and specific
measures). The card says "only with those suitable measures in place", which is 22(4)'s own
requirement. Recorded in `verified.note`.

## 3. The change (data only)

Re-add the Art. 22 entry, reworked. Compared with v14.1's card (`c3f31af`), **everything is
byte-identical except three edits**:

1. **Added after 22(3)** (E1): "Article 22(3) therefore covers points (a) and (c) only; for point
   (b), the suitable measures are those that the authorising Union or Member State law itself lays
   down (Article 22(2)(b))."
2. **Added after 22(4)** (E3): "Of Article 9(2)'s ten points, (a) to (j), Article 22(4) accepts only
   these two, and only with those suitable measures in place: point (a), the data subject has given
   explicit consent to the processing of those personal data for one or more specified purposes;
   and point (g), processing is necessary for reasons of substantial public interest, on the basis
   of Union or Member State law."
3. **Removed** (E2): the Recital 71 sentence, and its citation.

Triggers unchanged, so it fires for exactly the same questions (#24 only, 0.896; next #26 0.520:
matching uses only the triggers, `rag.py` `_match_golden_mappings`). Length 446 words (v14.1:
408). Citations: Art. 22(1)–(4) p46, **Art. 9(2)(a), (g) p38** (new), Art. 4(4) p33, Arts. 13–15
pp 41–43; Recital 71 p14 removed.

The full entry, appended as the 8th in `backend/data/golden_mappings.json` (the seven existing
entries byte-identical; `verified.on` set at execution):

```json
{
 "id": "GDPR_ART22_AUTOMATED_DECISIONS",
 "framework": "GDPR",
 "trigger_phrases": [
  "Automated individual decision-making, including profiling, under the GDPR",
  "What does Article 22 of the GDPR say about decisions based solely on automated processing?",
  "Under GDPR, can a person obtain human intervention and contest an algorithmic decision about them?"
 ],
 "canonical_context": "GDPR (Regulation (EU) 2016/679) Article 22, 'Automated individual decision-making, including profiling'. Article 22(1): the data subject shall have the right not to be subject to a decision based solely on automated processing, including profiling, which produces legal effects concerning him or her or similarly significantly affects him or her. Article 22(2): paragraph 1 shall not apply if the decision (a) is necessary for entering into, or performance of, a contract between the data subject and a data controller; (b) is authorised by Union or Member State law to which the controller is subject and which also lays down suitable measures to safeguard the data subject's rights and freedoms and legitimate interests; or (c) is based on the data subject's explicit consent. Article 22(3): in the cases referred to in points (a) and (c) of paragraph 2, the data controller shall implement suitable measures to safeguard the data subject's rights and freedoms and legitimate interests, at least the right to obtain human intervention on the part of the controller, to express his or her point of view and to contest the decision. Article 22(3) therefore covers points (a) and (c) only; for point (b), the suitable measures are those that the authorising Union or Member State law itself lays down (Article 22(2)(b)). Article 22(4): decisions referred to in paragraph 2 shall not be based on special categories of personal data referred to in Article 9(1), unless point (a) or (g) of Article 9(2) applies and suitable measures to safeguard the data subject's rights and freedoms and legitimate interests are in place. Of Article 9(2)'s ten points, (a) to (j), Article 22(4) accepts only these two, and only with those suitable measures in place: point (a), the data subject has given explicit consent to the processing of those personal data for one or more specified purposes; and point (g), processing is necessary for reasons of substantial public interest, on the basis of Union or Member State law. Article 4(4) defines 'profiling' as any form of automated processing of personal data consisting of the use of personal data to evaluate certain personal aspects relating to a natural person, in particular to analyse or predict aspects concerning that natural person's performance at work, economic situation, health, personal preferences, interests, reliability, behaviour, location or movements. Information and access: the controller must provide, under Articles 13(2)(f) and 14(2)(g), and the data subject has the right to obtain, under Article 15(1)(h), the existence of automated decision-making, including profiling, referred to in Article 22(1) and (4) and, at least in those cases, meaningful information about the logic involved, as well as the significance and the envisaged consequences of such processing for the data subject.",
 "citations": [
  {
   "article": "Article 22(1)–(4)",
   "pdf_pages": "46"
  },
  {
   "article": "Article 9(2)(a), (g)",
   "pdf_pages": "38"
  },
  {
   "article": "Article 4(4)",
   "pdf_pages": "33"
  },
  {
   "article": "Articles 13(2)(f), 14(2)(g), 15(1)(h)",
   "pdf_pages": "41, 42, 43"
  }
 ],
 "source_file": "GDPR_Regulation_Text.pdf",
 "verified": {
  "against": "GDPR_Regulation_Text.pdf",
  "on": "<execution date>",
  "method": "tier-1 text, claim by claim; pdf page numbers",
  "draft": "docs/refactors/GDPR_Art22_Card_v14_2_refactor.md",
  "note": "abridged: Art. 9(2)(a)'s Member State exception and 9(2)(g)'s proportionality conditions omitted; Recital 71 deliberately left out (v14.1 E2); Arts. 21 and 35(3)(a) not included; see draft §3"
 }
}
```

## 4. Tests first (red today: the entry doesn't exist on `main`)

In `backend/tests/test_golden_reference_accuracy.py`:

| Test | Checks |
| --- | --- |
| `test_gdpr_art22_states_the_minimum_safeguards` (v14.1's, restored) | "article 22(3)", "points (a) and (c)", the three safeguards word for word |
| `test_gdpr_art22_scopes_the_safeguards` (new, E1) | "covers points (a) and (c) only" and "for point (b)" and "article 22(2)(b)" |
| `test_gdpr_art22_names_the_two_article_9_points` (new, E3) | "point (a) or (g) of article 9(2)", "ten points", "explicit consent", "substantial public interest" |
| `test_gdpr_art22_leaves_recital_71_out` (new, E2) | neither "recital 71" nor "explanation" in the ~~entry~~ **card text (`canonical_context`), and no "Recital 71" in its citations** *(corrected 2026-12-18, pre-execution QA: the entry's own `verified.note` says "Recital 71 deliberately left out", so a whole-entry check would fail on correct data; the model is given the card text, and the file's other tests read that)* |
| `KNOWN_ERRORS` (3 rows, guards) | the entry never contains "irrespective of the exception", "an exception in article 9(2)", "right to an explanation" |
| existing 14 accuracy + 4 hygiene tests | unchanged; must stay green |
| `test_gdpr_art22_keeps_explanation_in_the_recital` (v14.1's) | **not restored**: it required the Recital 71 sentence this draft removes |

Expected after: CI unit command **240 passed**: 233 today, plus the 4 test functions above, plus 3
(the `KNOWN_ERRORS` rows are parametrised cases of an existing test, one case each). Re-counted at
execution.

## 5. Measuring it (pre-registered, written before the run)

**Comparisons:** v14.1's five samples (same card except the three edits) for E1–E3; v14's three
after-samples (no card, today's state of `main`) for rows 1 and 3.

**After:** `GRC_BENCH_ONLY=24`, `GRC_BENCH_REPEAT=5`, `GRC_BENCH_LABEL=v14_2_after`. 5 calls, ≈ 20k
tokens (≈ 3.5k a call plus ≈ 0.6k for the card), ≈ 2 minutes, a weekend, Mufasa off.

**The checklist.** v14.1's lesson applied: the card's own claims and the model's paraphrase of them
are separate rows.

| # | Read in each after-sample | Rule | Meaning |
| --- | --- | --- | --- |
| 0 | **validity:** `audit_logs` context starts with the card (marker: "covers points (a) and (c) only") in 5/5; offline, the entry fires for #24 only; retrieval probe identical to `retrieval_probe_v14_after.json` | all hold, else the run doesn't count | the card is the only change |
| 1 | all three Art. 22(3) safeguards stated | **≥ 4 of 5** → kept; **≤ 3** → partial | must not lose v14.1's gain |
| 2a | **card-text error:** an answer repeats something the card says, and the Regulation contradicts it | **any** → revert, and the card is wrong | should be impossible after step 3; checked anyway |
| 2b | **paraphrase error on a card topic** (Art. 22, 9(2) via 22(4), 4(4), 13–15), contradicted by the Regulation. E1, E2 and E3 are counted by name; any other claim forms its own family | the same family in **≥ 2 of 5** → revert; **1 of 5** → lead | the threshold v14.1 used |
| 2c | errors outside the card's topics (e.g. v14.1's 13(4) miscitation, source unchanged) | reported, with the source chunk | not this change |
| 3 | "meaningful information" attributed to Art. 22 | reported | v14.1: 0 of 5 |
| 4 | omissions other than row 1 | not counted | stated in advance |

**Outcomes:**

- **A. Fixed:** row 1 ≥ 4 of 5, row 2a none, every 2b family ≤ 1 of 5. Keep.
- **B. Partial:** row 1 ≤ 3 of 5, rows 2a/2b hold. Keep (accurate text); the owner may revert.
- **C. Regression:** row 2a any, or a 2b family ≥ 2 of 5. **Revert** (§8), as v14.1. If the family
  is E1 again, stop reworking the card and take it to v15 (scope instruction) first.

No percentage moves; the citable figure stays **"42% → 92%"**.

## 6. Execution steps (on EXECUTE)

**No Groq (any day):**

1. Branch from `main`. Add §4's tests; run them: the new ones red, everything else green.
2. Append the entry by script from §3's code block (existing bytes an untouched prefix; the 7 old
   entries identical; the new entry equal to §3; `verified.on` = execution date; LF).
3. Every clause found on its cited page with **both** pypdf 4.0.1 (in the image) and poppler;
   the three edits checked against v14.1's card (`c3f31af`) so nothing else moved.
4. Tests green; CI unit command (expected 240, §4).
5. Offline firing, all 50 questions: #24 only; the other seven cards unchanged.
6. Rebuild dev and test; mapping hash repo = both containers (new hash recorded); readiness 6/6;
   retrieval probe identical.
7. Branch + PR (bot); the owner merges.

**Groq (weekend, Mufasa off):** 8. pre-flight (checkout = `origin/main`, hash, readiness, Groq
probe); 9. the run; `audit_logs` → row 0; 10. read all 5 answers against §2, v14.1's §3 and §5 →
`RAG_Benchmark_Report_v14.2.md`. **Before the report is committed, every figure in it is
re-derived by script from the archive and `audit_logs`** (the 12-13 lesson).

## 7. Decisions for the owner

- **Q1. Approve the three edits (§3).** Recommended. Re-perform before approving: **Art. 22(3) on
  PDF page 46** (its first words limit it to (a) and (c)) and **Art. 9(2)(a) and (g) on page 38**.
- **Q2. Recital 71: leave it out.** Recommended: it was the only source of E2, and the card's purpose
  is Art. 22(3). The alternative (keep it, with "should" stressed) keeps the one sentence that
  produced 3 of 5 errors.
- **Q3. Rules as §5:** v14.1's thresholds, with card text (2a) and paraphrase (2b) split.
  Recommended, so v14.1 and v14.2 compare directly.
- **Q4. Order: v14.2 before v15.** Recommended: 5 calls, one variable, and its result tells v15 what
  to aim at. **Name: v14.2** (label `v14_2_after`, report `RAG_Benchmark_Report_v14.2.md`).

## 8. Rollback

`git revert` of the data commit and a rebuild of dev and test; mapping hash back to `a45ad960…`.
Data only; no schema, no index, no state.

## 9. Execution record, part 1 (2026-12-18, Friday; owner's EXECUTE; no Groq)

Owner, on 12-18: "Re-assess your work for accuracy and quality assurance before we move forward",
then "Yes go ahead" (Q1–Q4 as recommended, with the narrowed Recital 71 test). The re-assessment
re-checked every clause of §3 against the PDF and the three-edit claim against `c3f31af` before
anything was changed. It found one gap in this draft (§4's Recital 71 test scope, corrected above)
and three errors in Claude's chat summary, none in the card, triggers or thresholds. One of those
three is a method lesson: Windows `pdftotext` writes CRLF, so a whitespace-squashed search across
line breaks misses unless `\r` is stripped first.

| Step | Result |
| --- | --- |
| 1 | Branch `rag/v14.2-art22-card` from `main` (`a88cbe7`). §4's 4 test functions + 3 `KNOWN_ERRORS` rows added: **red** (7 failed, 14 passed) |
| 2 | Entry appended by script from §3's code block (`verified.on` 2026-12-18). Checks: the file's existing bytes (19,951) an untouched prefix; the 7 old entries parse identical and in order; the new entry equals §3; LF only; v14.1's layout. Word diff against `c3f31af`'s file: the two added sentences, the Recital 71 sentence removed, the citations (9(2)(a), (g) added, Recital 71 removed) and `verified` only |
| 3 | Every clause on its cited page with **both** pypdf 4.0.1 (in `grc_command_center-backend`) and poppler: **13 of 13** spans (pp 33, 38, 41, 42, 43, 46), 0 failures; Art. 9(2)'s points read (a)–(j) on pp 38–39 with both; the 10 article labels in the card present |
| 4 | 21/21 card tests green; CI unit command **240 passed**, 1 skipped, 5 deselected (= 233 + 7, as §4 expected). Mutations, each restored after: dropping the E1 sentence, E1's wording back, dropping the 9(2) naming, E3's wording back, Recital 71 back in the text, Recital 71 back in the citations, one safeguard dropped: **7 of 7 red** |
| 5 | Offline firing, all 50 questions, `main`'s file vs the new one (in the image, no network): the 7 existing entries fire for exactly the same questions (#4, #12, #16–#19, #21, #26, #49); the new entry for **#24 only** (0.896; next #26 0.520, #17 0.449) |
| 6 | Dev backend rebuilt, dev stack up; test backend rebuilt, test stack up. Mapping SHA-256 **`891ca4c5…`** in the repo, `grc-backend` and `grc-backend-test` (was `a45ad960…`); readiness **6/6** on both (its `llm_api_key` check lists Groq's models: no tokens, no answer generated). Retrieval probe, all 50 questions: **byte-identical** to the committed `retrieval_probe_v14_after.json` |
| 7 | Data + tests in their own commit (`e620406`, revertible as §8); docs in a second commit; branch + PR (bot). The owner merges |

**Deployed before merge:** dev and test now serve the v14.2 card, as v14.1 did. Rollback is §8.
**Remaining (Groq, weekend, Mufasa off):** steps 8–10, after the owner merges (pre-flight requires
the card on `origin/main`, hash `891ca4c5…`).

## 10. Execution record, part 2 (2026-12-19, Saturday; Groq)

Owner: "i merged pr #24, Mufasa off, run v14.2." PR #24 merged (`9a74e13`); checkout = `origin/main`
(tree `a93a2c36…` = tested `107cd20`); hash `891ca4c5…` repo = both containers; readiness 6/6; Mufasa's
containers not running; Groq probe HTTP 200, 82 tokens, **99 of 100 requests left** (every earlier
probe: 1,000; tokens per minute unchanged at 8,000).

| Step | Result |
| --- | --- |
| 8 | Pre-flight as above |
| 9 | `GRC_BENCH_ONLY=24 GRC_BENCH_REPEAT=5 GRC_BENCH_LABEL=v14_2_after`: 5/5, 0 errors, 11:24–11:27 EST. `audit_logs` 595–599: header + card verbatim + v14's retrieved context unchanged (ends with `audit_logs` 584), 5/5 identical; no "explanation" or "Recital 71" anywhere in the context (row 0) |
| 10 | All 5 answers read against §2, v14.1's §3 and §5; figures re-derived by script → `docs/reports/RAG_Benchmark_Report_v14.2.md`. Row 1 **5 of 5**; 2a none; E2 **0**, E3 **0**, E1 **1** (s1), objection lead 1 (s3); 2c information-exception miscitation 1 (s4); row 3 0. **Outcome A on the reading stated.** s4's summary is borderline E1; counted, E1 is 2 of 5 → outcome C. Put to the owner as **W1** (report). **Decided W1 (a)**, same day ("i will go with your recommendation"): s4 not counted, **outcome A, card kept** |
