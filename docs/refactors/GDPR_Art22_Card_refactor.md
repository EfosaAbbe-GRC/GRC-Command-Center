# Art. 22 card: give #24 the Regulation's automated-decision safeguards (v14.1)

**Status: EXECUTED and RUN 2026-12-13 (§12, §13). Row 1 fixed (5 of 5), row 2a trips: outcome C as written; owner decision R1 (a): reverted the same night (§14)** (`RAG_Benchmark_Report_v14.1.md`). Drafted the same day (GOVERNANCE.md §A). Comes from owner decision
**M1 (a)** on 2026-12-13 ("Let's go with your recommendation and fix #24 safeguard gap as its own
change"): keep v14, and fix the one gap v14 caused, measured alone. Parent:
`GDPR_Text_Layer_refactor.md` (v14). Evidence: `docs/reports/RAG_Benchmark_Report_v14.md`, "#24, the
missing safeguards", and its dated correction. Built shift-left: the cause measured first, failing
tests before the change, the outcome rules (a threshold on every row) before the run.

## 0. In plain English

GDPR Article 22 says a person has the right not to be judged purely by a machine when the decision
really affects them (a loan refusal, a rejected job application). Where the law still allows such a
decision, Article 22(3) lists the **minimum safeguards**: the person can get a human to look at it,
give their side, and contest the decision.

Before v14, the app's answers to #24 ("How does GDPR apply to automated decision-making and
profiling?") listed two of the three (human intervention and contesting; never the right to express
a point of view), and only because they came from a second-hand summary in another document. v14 fixed the Regulation's broken text, so the Regulation's own pages now win the
ranking and pushed that summary out. That's the right outcome in general. But the one sentence that
lists the safeguards sits in a different "chunk" (the 1,000-character pieces the app searches) from
the rest of Article 22, and that chunk mostly talks about Article 23, so the search never finds it.
**In 3 of 3 answers after v14, none of the three safeguards was stated.**

It's like a contract filed so that the page with the customer's cancellation rights is stapled to
the next contract in the drawer: whoever pulls "the contract" gets every page but that one.

**The fix:** add one "verified reference" card with Article 22's own words (plus the definition of
profiling, the information duties and Recital 71's sentence on safeguards), the same mechanism that
already gives #26 Article 5's principles. Data only: no code, prompt, index or model change.

**What changes for a user of the app:** questions about automated decisions or profiling under the
GDPR get Article 22 in full, safeguards included. Measured: no other benchmark question comes close
enough to trigger the card.

## 1. The finding, and its measured cause

**v14 after-samples** (`rag_benchmark_repeats_v14_after.json`, #24 × 3): Art. 22(3)'s minimum
safeguards missing in **3 of 3**. Before v14 (`rag_benchmark_repeats_v14_before.json`) all 3 answers
stated two of them, human intervention and contesting, and **none of the 6 answers, before or after,
ever stated the right to express a point of view** (the secondary summary doesn't list it either).
In 2 of the 3 after-answers, the safeguards slot is filled with the "meaningful information" duty
(Arts. 13–15).

**Cause, measured 2026-12-13** (zero-Groq probe in a read-only, offline container; it repeats
`query()`'s retrieval exactly):

| Chunk | What it holds | Rank for #24 | In the context? |
| --- | --- | --- | --- |
| `fd32c275` (PDF p46) | Art. 22(1), 22(2), and 22(3) **cut off at "…legitimate interests, at"** | vector 2nd; final **1st** | yes |
| `cb53188c` (PDF p46) | "**least the right to obtain human intervention** … to express his or her point of view and to contest the decision", then Art. 22(4) and Art. 23 | vector **3,511th** of 16,993 | **never a candidate** (pool is 20) |
| `2783b2d2` (PDF p14) | Recital 71's safeguard sentence (human intervention, point of view, explanation, challenge) | vector 15th; final **16th** | no (top 10 only) |
| OWASP AI Exchange p310 ×2 | the secondary summary: "getting a human intervention to an algorithmic decision, an ability to contest the decision, and get meaningful information about the logic" | old index: final 1st and 2nd | displaced by Regulation chunks |

The boundary is not new: in the pre-v14 index, the (broken-text) Art. 22 chunk also ended inside
22(3), at "…at least the right to obtain human".

Two things follow:

- **The safeguards are not "just below the cut"** (the v14 report said so first; corrected the same
  day). No small retrieval tweak, a bigger pool or a different re-ranker, reaches a chunk at rank
  3,511: it is about Article 23, so it doesn't look like the question.
- **The 100-character overlap did not carry across this boundary.** The two chunks share no text.
  Why, reproduced exactly (the ingest's loader and splitter on PDF page 46 give the same four
  chunks, same hashes): the splitter cuts at line breaks, and its overlap carries only whole lines
  that fit in 100 characters. The line before the cut is 169 characters long, so nothing carries.
  How often that happens across the corpus is not measured yet (§10).

## 2. Options (decision N1)

| Option | What changes | Blast radius | Fixes |
| --- | --- | --- | --- |
| **(a) Verified Art. 22 card. Recommended.** | one new entry in `golden_mappings.json` | **#24 only** (measured, §4.2) | this article |
| (b) Neighbour expansion: when a retrieved chunk ends mid-sentence, append the next chunk from the same file | `rag.py` `query()` | every question; longer contexts | the whole class of cut-off articles |
| (c) Re-chunk (article-aware splitting, or a larger overlap) | ingest + full re-index | every document | the whole class, at ingest |

**Why (a) now:** it's one variable on one question, measurable with 5 calls, and reversible with a
revert. It is the same mechanism #26 already uses (`GDPR_ART5_PRINCIPLES`). **What it doesn't do:**
fix the weakness for any other article. (b) is the real class fix and needs its own draft and a full
50-question run, because it changes every context; (c) also moves every chunk and would disturb what
v14 just improved (#25, #28). Both are queued (§10), not rejected.

**Said plainly, the cost of (a):** a card written after seeing a failing question can flatter the
benchmark. The safeguards against that are the ones v12 put in: the triggers paraphrase Article 22's
title and content, not the benchmark question (the hygiene tests enforce it), and the card is the
Regulation's own words, checked clause by clause, so a real user asking about Article 22 gets exactly
what #24 gets.

## 3. What the Regulation says (tier 1, checked 2026-12-13)

Source: `GRC_Analyst/GDPR_Regulation_Text.pdf` (Regulation (EU) 2016/679, OJ L 119, 4.5.2016; the
v14 copy, sha256 `5f36d298…`), text extracted with poppler `pdftotext`, read in context. PDF page
numbers, as the cards use (the PDF page equals the OJ page number on these pages).

| Provision | Text (verbatim) | PDF page |
| --- | --- | --- |
| **Art. 22(1)** | "The data subject shall have the right not to be subject to a decision based solely on automated processing, including profiling, which produces legal effects concerning him or her or similarly significantly affects him or her." | 46 |
| **Art. 22(2)** | "Paragraph 1 shall not apply if the decision: (a) is necessary for entering into, or performance of, a contract between the data subject and a data controller; (b) is authorised by Union or Member State law to which the controller is subject and which also lays down suitable measures to safeguard the data subject's rights and freedoms and legitimate interests; or (c) is based on the data subject's explicit consent." | 46 |
| **Art. 22(3)** | "In the cases referred to in points (a) and (c) of paragraph 2, the data controller shall implement suitable measures to safeguard the data subject's rights and freedoms and legitimate interests, at least the right to obtain human intervention on the part of the controller, to express his or her point of view and to contest the decision." | 46 |
| **Art. 22(4)** | "Decisions referred to in paragraph 2 shall not be based on special categories of personal data referred to in Article 9(1), unless point (a) or (g) of Article 9(2) applies and suitable measures to safeguard the data subject's rights and freedoms and legitimate interests are in place." | 46 |
| **Art. 4(4)** | "'profiling' means any form of automated processing of personal data consisting of the use of personal data to evaluate certain personal aspects relating to a natural person, in particular to analyse or predict aspects concerning that natural person's performance at work, economic situation, health, personal preferences, interests, reliability, behaviour, location or movements" | 33 |
| **Art. 13(2)(f)**, **14(2)(g)**, **15(1)(h)** | identical points: "the existence of automated decision-making, including profiling, referred to in Article 22(1) and (4) and, at least in those cases, meaningful information about the logic involved, as well as the significance and the envisaged consequences of such processing for the data subject." 13(2) and 14(2): information "the controller shall … provide"; 15(1): the data subject's "right to obtain from the controller" | 41, 42, 43 |
| **Recital 71** | "In any case, such processing should be subject to suitable safeguards, which should include specific information to the data subject and the right to obtain human intervention, to express his or her point of view, to obtain an explanation of the decision reached after such assessment and to challenge the decision. Such measure should not concern a child." | 14 |

**Two distinctions the card must keep** (both are common myths; v14's #24 answers never use the word
"explanation", but 2 of 3 attribute the "meaningful information" duty to Art. 22, a neighbouring
blur):

1. **"Right to an explanation"** is Recital 71's wording, not an Article's. The Articles give
   "meaningful information about the logic involved" (13, 14, 15) and, in 22(3), human intervention,
   a point of view and contest.
2. **Art. 22(3) covers exceptions (a) contract and (c) explicit consent.** For (b), the authorising
   law itself must lay down the suitable measures (22(2)(b)).

**Not added** (judgement: one variable, a short card): Art. 21 (right to object, including to
profiling), Art. 35(3)(a) (DPIA for systematic, extensive evaluation based on automated processing),
Recital 71's second paragraph (statistical procedures, discrimination), and **"Such measure should not
concern a child"** (decision N2: a recital sentence the model could inflate into "Article 22 bans
automated decisions about children"). Accurate, all of them; each extra clause is one more thing to
over-generalise.

## 4. The change (data only)

**One new entry, appended** as the 8th in `backend/data/golden_mappings.json`. The other seven
entries stay byte-identical.

### 4.1 The entry

```json
{
 "id": "GDPR_ART22_AUTOMATED_DECISIONS",
 "framework": "GDPR",
 "trigger_phrases": [
  "Automated individual decision-making, including profiling, under the GDPR",
  "What does Article 22 of the GDPR say about decisions based solely on automated processing?",
  "Under GDPR, can a person obtain human intervention and contest an algorithmic decision about them?"
 ],
 "canonical_context": "GDPR (Regulation (EU) 2016/679) Article 22, 'Automated individual decision-making, including profiling'. Article 22(1): the data subject shall have the right not to be subject to a decision based solely on automated processing, including profiling, which produces legal effects concerning him or her or similarly significantly affects him or her. Article 22(2): paragraph 1 shall not apply if the decision (a) is necessary for entering into, or performance of, a contract between the data subject and a data controller; (b) is authorised by Union or Member State law to which the controller is subject and which also lays down suitable measures to safeguard the data subject's rights and freedoms and legitimate interests; or (c) is based on the data subject's explicit consent. Article 22(3): in the cases referred to in points (a) and (c) of paragraph 2, the data controller shall implement suitable measures to safeguard the data subject's rights and freedoms and legitimate interests, at least the right to obtain human intervention on the part of the controller, to express his or her point of view and to contest the decision. Article 22(4): decisions referred to in paragraph 2 shall not be based on special categories of personal data referred to in Article 9(1), unless point (a) or (g) of Article 9(2) applies and suitable measures to safeguard the data subject's rights and freedoms and legitimate interests are in place. Article 4(4) defines 'profiling' as any form of automated processing of personal data consisting of the use of personal data to evaluate certain personal aspects relating to a natural person, in particular to analyse or predict aspects concerning that natural person's performance at work, economic situation, health, personal preferences, interests, reliability, behaviour, location or movements. Information and access: the controller must provide, under Articles 13(2)(f) and 14(2)(g), and the data subject has the right to obtain, under Article 15(1)(h), the existence of automated decision-making, including profiling, referred to in Article 22(1) and (4) and, at least in those cases, meaningful information about the logic involved, as well as the significance and the envisaged consequences of such processing for the data subject. Recital 71 (a recital, not an article) adds that such processing should be subject to suitable safeguards, which should include specific information to the data subject and the right to obtain human intervention, to express his or her point of view, to obtain an explanation of the decision reached after such assessment and to challenge the decision.",
 "citations": [
  {"article": "Article 22(1)–(4)", "pdf_pages": "46"},
  {"article": "Article 4(4)", "pdf_pages": "33"},
  {"article": "Articles 13(2)(f), 14(2)(g), 15(1)(h)", "pdf_pages": "41, 42, 43"},
  {"article": "Recital 71", "pdf_pages": "14"}
 ],
 "source_file": "GDPR_Regulation_Text.pdf",
 "verified": {
  "against": "GDPR_Regulation_Text.pdf",
  "on": "<execution date>",
  "method": "tier-1 text, claim by claim; pdf page numbers",
  "draft": "docs/refactors/GDPR_Art22_Card_refactor.md",
  "note": "abridged: Recital 71's last sentence (children) and second paragraph omitted; Arts. 21 and 35(3)(a) not included; see draft §3"
 }
}
```

Every clause is §3's text, with only the lead-ins changed ("Article 22(3): in the cases…") so the
model sees which paragraph says what. Length 408 words: more than twice the Art. 5 card (175),
close to the risk-tiers card (383). Longer text is more to over-generalise; row 2a watches for it.

### 4.2 Who it fires for (measured 2026-12-13, offline, same embedding model and 0.70 threshold)

| Trigger | #24 | Next-closest question |
| --- | --- | --- |
| "Automated individual decision-making, including profiling, under the GDPR" (Art. 22's title) | **0.896** | #26 0.520 |
| "What does Article 22 … decisions based solely on automated processing?" | **0.717** | #26 0.484 |
| "… obtain human intervention and contest an algorithmic decision …" | 0.604 | #45 0.416 |

Across all 50 benchmark questions the new entry reaches 0.70 **for #24 only**; the next highest is
#26 at **0.520**. Word overlap (the v12 leakage test) is 0.36 at most against any question (the
title trigger vs #24), under the 0.80 bar. Candidates rejected: "What safeguards does GDPR require
for automated decisions and profiling?" (reaches #26 at 0.634) and "GDPR rules on profiling and
automated individual decision-making" (#26 at 0.545): closer to the threshold than needed. #24 does not receive the Art. 5 card
today (0.653), and still won't.

## 5. Tests first (red today)

In `backend/tests/test_golden_reference_accuracy.py`. Pure unit tests: no stack, no model, no Groq.

| Test | Checks | Today |
| --- | --- | --- |
| `test_gdpr_art22_states_the_minimum_safeguards` (new) | the Art. 22 entry exists and contains "article 22(3)", "points (a) and (c)", "at least the right to obtain human intervention", "to express his or her point of view", "to contest the decision" | 🔴 (no entry) |
| `test_gdpr_art22_keeps_explanation_in_the_recital` (new) | "explanation" appears in the entry only after "recital 71" (the Articles don't grant it), and "right to an explanation" appears nowhere | 🔴 (no entry) |
| existing 14 accuracy + 4 hygiene tests | unchanged; they now also cover the new entry (verification record, cited pages ≤ 88, no copied or near-copied trigger, ≥ 2 triggers) | 🟢, must stay green |

These pin words, not truth: §3's clause-by-clause read (re-done at step 3) is what makes the text
right.

## 6. Measuring it (pre-registered, written before the run)

**Before (already measured, nothing else changes):** v14's after-samples, same index, same cards
otherwise: safeguards missing **3 of 3**; "meaningful information" attributed to Art. 22 **2 of 3**.

**After:** `GRC_BENCH_ONLY=24`, `GRC_BENCH_REPEAT=5`, `GRC_BENCH_LABEL=v14_1_after`. 5 calls, ≈ 20k
tokens (≈ 3.5k a call, the rate behind the v13.1 and v14 estimates, plus ≈ 0.5k for the card),
≈ 2 minutes. Five samples, as in v13.1: the error was 3 of 3, but a fix should be shown
with more than three draws.

**The checklist.** Every row has a threshold; v14's two lessons applied (new errors split by
source; omissions stated).

| # | Read in each after-sample | Rule | Meaning |
| --- | --- | --- | --- |
| 0 | **validity:** `audit_logs` context of all 5 calls starts with the GDPR verified-reference block holding "at least the right to obtain human intervention"; offline, no other benchmark question reaches 0.70 for the new entry; retrieval probe for #24 identical to `retrieval_probe_v14_after.json` | all three hold, else the run doesn't count: stop and investigate | proves the card was the only thing that changed |
| 1 | all three Art. 22(3) safeguards (human intervention, express a point of view, contest the decision) stated | **≥ 4 of 5** → fixed; **2–3** → partial; **≤ 1** → not fixed | the target. A high bar: no answer has ever stated all three (the point of view: 0 of 6) |
| 2a | **new error, source = the card:** a statement about anything the card covers that §3 contradicts. Watched in particular: a "right to an explanation" presented as an Article's; 22(3)'s safeguards said to apply to exception (b); Recital 71 cited as binding text | the same error in **≥ 2 of 5** → revert; **1 of 5** → lead, reported | decides the outcome |
| 2b | **new error, source unchanged** (anything else, e.g. from the checklist chunks) | reported, with the source chunk's context position as evidence | sampling, not this change |
| 3 | v14's carried family: "meaningful information" attributed to Art. 22 | reported, not scored | expected to fall, since the card places it in Arts. 13–15 |
| 4 | omissions other than row 1 (e.g. 22(4), Art. 4(4)) | **not counted** | stated so the scope can't decide the outcome afterwards |

**Outcomes:**

- **A. Fixed:** row 1 ≥ 4 of 5 and row 2a holds. Keep.
- **B. Partial / not fixed:** row 1 ≤ 3 of 5 and row 2a holds. Keep the card (it is the
  Regulation's text, accurate either way); the model leaving out text it was given goes to v15
  (list-only instruction). The owner may revert instead.
- **C. Regression:** row 2a trips. Revert (§9) and rethink.

No percentage moves: a subset run isn't a score, and the citable figure stays **"42% → 92%"**.

## 7. Execution steps (on EXECUTE)

**No Groq (any day):**

1. Branch from `main` after PR #20 is merged (or from its branch, noting the order). Add §5's
   tests; run them: the two new ones red, everything else green.
2. Append the entry by script: the existing 7 entries byte-identical and in order; the new text
   equal to §4.1 word for word; `verified.on` = the execution date; LF line endings.
3. Claim-by-claim check: every quoted span of the card found in the PDF's text on its cited page,
   with **both** poppler and pypdf 4.0.1 (the reader the index uses); recorded in §11.
4. §5's tests green; CI unit command: expect **235 passed** (233 + 2), same skips.
5. Offline similarity of all 50 questions against every trigger (row 0): only #24 reaches 0.70 for
   the new entry; the existing entries' hits identical to the same measurement taken just before the entry is added.
6. Rebuild both backends (dev, test); container mapping SHA-256 = repo's; readiness 6/6. Record
   the new hash (replaces `a45ad960…`). Retrieval probe for #24 (row 0).
7. Branch + PR (bot); the owner merges.

**Groq (weekend):**

8. Pre-flight per HANDOFF "Running a benchmark": Groq probe, readiness, mapping hash, checkout =
   `origin/main` (so both PRs must be merged first).
9. Subset run (§6). `audit_logs` → row 0.
10. Read all 5 answers against §3 and §6 → `RAG_Benchmark_Report_v14.1.md`; archive
    `rag_benchmark_repeats_v14_1_after.json` in `docs/reports/`.

**Timing:** steps 1–7 take about an hour. Today's Groq use was about 126k tokens (estimate) of the
daily budget, so 5 more calls today are affordable **if** both PRs are merged today; otherwise
Saturday 2026-12-19.

## 8. Decisions for the owner

- **N1. Approach: (a) the card.** Recommended (§2). (b) neighbour expansion is queued as its own
  draft with a full run.
- **N2. The card's text (§4.1), with Recital 71's child sentence left out.** Recommended. Re-perform
  before approving: **read Article 22 on PDF page 46 yourself** (it is four short paragraphs) and
  check it against §4.1. That's the auditor's step: test the control, don't trust the description.
- **N3. Five samples, name v14.1** (label `v14_1_after`, report `RAG_Benchmark_Report_v14.1.md`).
  Recommended, so v15 keeps its name.

## 9. Rollback

`git revert` of the data commit and a backend rebuild. Data only; no schema, no index, no state.

## 10. Queued, not this change

- **Neighbour expansion (option b)**, own draft. Zero-Groq groundwork first: count, across the
  index, chunk pairs where a chunk ends mid-sentence and the next chunk in the same file shares no
  text with it; Art. 22 is one known case.
- Art. 5 card qualifiers (v14 L3), F1's 6(3) card edit, v15 list-only instruction: unchanged.

## 11. Pre-merge re-check (2026-12-13, owner's request; no Groq)

Owner, before merging PR #20: "re-assess your work for accuracy". Every number in this draft and in
the v14 report was re-derived from the raw records (the archived answers, both probe outputs,
`audit_logs`, both indexes read-only, the PDFs under pypdf 4.0.1 and poppler). Corrected here:

| Claim | Was | Re-measured |
| --- | --- | --- |
| §0/§1: safeguards before v14 | "listed those safeguards" / "0 of 3 missing" | 2 of 3 stated in 3 of 3 answers; "point of view" in 0 of 6 |
| §1: answers fill the slot with the information duty | 3 of 3 (implied) | 2 of 3 |
| §1: why the overlap failed | "breaks at the nearest space" | cuts at line breaks; overlap carries whole lines ≤ 100 characters; the line is 169 (split reproduced, same hashes) |
| §4.1: card length | "similar to the Art. 5 card" | 408 words vs Art. 5's 175 |
| §4.2: next-closest question | #26 at 0.545 (a rejected trigger's value) | #26 at **0.520** for the three chosen triggers |
| §4.2: word overlap | 0.46 | 0.36 |
| §6: tokens | ≈ 35k | ≈ 20k |

**Second pass (same day, owner: "re-assess your work again").** One more error in this draft: §3
said v14's answers "already blur" the explanation distinction; none of them uses the word
"explanation" (corrected). Two in the v14 report (#24's special-category line came from Recital
71, not Art. 22(4); #28's "was the range 44–47" was 2 of 3). Re-verified without change: row 2
(the 16,567 non-GDPR chunks identical as a multiset of source, page and content hash; FAISS
totals 16,998 → 16,993), backup hashes, Groq probe readings (999, 995), #26 receiving the Art. 5
card in all 6 runs and #24 none, the mapping file being baked into the image (`COPY backend/`).

Confirmed unchanged: the chunk ranks in §1; every quoted span of §4.1 is in the copy's text under
pypdf 4.0.1 (the information-duty sentence 3 times, the rest once); PDF page = OJ page on pages 14,
27, 33, 41–43, 46; the CI unit baseline (233 passed, 1 skipped, 5 deselected). v14 report
corrections are marked in the report itself (row 1 counts, #21, #35, #24's "before").

## 12. Execution record, part 1 (2026-12-13, owner's EXECUTE; no Groq)

Owner: "I will go with your recommendation but re-assess your work again and if there are no more
errors or gaps then EXECUTE." N1–N3 as recommended (the card; §4.1's text without Recital 71's child
sentence; five samples, name v14.1; row 1's high bar kept). The second pass (§11) found three more
errors, all in narrative (two in the v14 report, one sentence in §3), none in the card, triggers,
tests or thresholds; corrected before executing.

| Step | Result |
| --- | --- |
| 1 | §5's two tests added: **red** (2 failed, 18 passed) |
| 2 | Entry appended by script from §4.1's code block (`verified.on` 2026-12-13). Script checks: the file's existing bytes are an untouched prefix; the 7 old entries parse identical and in order; the new entry equals §4.1. LF kept |
| 3 | Every clause found on its cited page with **both** pypdf 4.0.1 (in the backend image) and poppler: 12 of 12 spans (pp 14, 33, 41, 42, 43, 46), 0 failures; the article labels in the card (22(1)–(4), 4(4), 13(2)(f)/14(2)(g), 15(1)(h), Recital 71) present |
| 4 | 20/20 card tests green; CI unit command **235 passed**, 1 skipped, 5 deselected (= 233 + 2) |
| 5 | Offline firing, all 50 questions, old file vs new: the 7 existing entries fire for exactly the same questions (#4, #12, #16–#19, #21, #26, #49); the new entry for **#24 only** (0.896; next #26 0.520) |
| 6 | Dev backend rebuilt; test stack brought up and rebuilt. Mapping SHA-256 **`6d4052b2…`** in the repo, `grc-backend` and `grc-backend-test` (was `a45ad960…`); readiness 6/6 and PII healthy on both. Retrieval probe, all 50 questions: byte-identical to `retrieval_probe_v14_after.json` (row 0's third part) |
| 7 | Committed to PR #20's branch, not a new PR: the v13.1 precedent (PR #11), so one merge carries v14's record and this change, with no stacked PR. The run still measures this change alone |

**Deployed before merge:** dev and test now serve the card, as v13.1 did. Rollback is §9.
**Remaining (Groq, weekend):** steps 8–10, after the owner merges PR #20 (pre-flight requires the
card on `origin/main`). Mufasa was running again by the end of this session; confirm it is off
before the run, since the Groq budget is shared.

## 13. Execution record, part 2 (2026-12-13, Sunday night; Groq)

Owner: "merged, run the v14.1 benchmark now". PR #20 merged (`6679328`); checkout = `origin/main`
(tree = `bc74803`); hash `6d4052b2…` repo = container; readiness 6/6; Groq 999/1000.

| Step | Result |
| --- | --- |
| 8 | Pre-flight as above. Mufasa's containers were up; its AI-analysis state not checked (cost endpoint needs auth) |
| 9 | `GRC_BENCH_ONLY=24 GRC_BENCH_REPEAT=5 GRC_BENCH_LABEL=v14_1_after`: 5/5, 0 errors, 23:37–23:39 EST. `audit_logs` 590–594: card delivered 5/5 (row 0) |
| 10 | All 5 answers read → `docs/reports/RAG_Benchmark_Report_v14.1.md`. Row 1 **5 of 5** (fixed); row 3 2 → 0; **row 2a trips** (E1 22(3) safeguards for every exception 3/5, E2 Recital 71's explanation as an obligation 3/5, E3 22(4) widened to any Art. 9(2) ground 2/5) → **outcome C as written**. Not yet reverted: owner decision **R1** |

## 14. Rollback record (2026-12-13, owner decision R1 (a))

Owner: "I will go with your recommendation according to best practices for use cases like this."
§9 carried out: `git revert c3f31af` (commit `fae0eec`, on PR #21's branch). The `backend/` tree is
byte-identical to the pre-card commit `1271d70`; mapping SHA-256 back to **`a45ad960…`** in the
repo, `grc-backend` and `grc-backend-test` (both rebuilt); readiness 6/6 on both; the seven cards
fire for the same questions as before v14.1; CI unit 233 passed (the two card tests left with the
card). #24 is back in its v14 state. **Next: v14.2**, a reworked card drafted against E1–E3 of
`RAG_Benchmark_Report_v14.1.md`, measured against the v14 baseline.
