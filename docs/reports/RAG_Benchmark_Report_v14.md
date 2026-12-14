# RAG Benchmark v14: GDPR text layer re-extracted, index rebuilt

**Run date:** Sunday 2026-12-13 · subset, 6 GDPR questions × 3 samples, before and after ·
36/36 calls, 0 errors, 0 HTTP 401/429 · **outcome C as written (row 6 trips on #33); owner
decision M1 = (a) keep, 2026-12-13** ("Let's go with your recommendation and fix #24 safeguard
gap as its own change").

**Draft:** `docs/refactors/GDPR_Text_Layer_refactor.md` (owner: "Execute as recommended", L1–L5).
**Archives:** `rag_benchmark_repeats_v14_before.json`, `rag_benchmark_repeats_v14_after.json`,
`retrieval_probe_v14_before.json`, `retrieval_probe_v14_after.json` (this folder).
**Not a score.** No percentage moves; the citable figure stays **"42% → 92%"** (v8).

## What changed: one thing

`GDPR_Regulation_Text.pdf` was replaced by a copy of the same official file (OJ L 119, 4.5.2016,
sha256 `bd84e63f…`) whose text layer has whole words, made by `scripts/reextract_pdf_text_layer.py`.
The script refused to write unless the page count (88) and every page's letters and digits matched
the original under pypdf 4.0.1, the ingest's reader; a deliberately altered copy (one letter
changed, 3 pages) was refused, naming those 3 pages. Copy sha256 `5f36d298…`. Original archived as
`GRC_Analyst/Excluded Docs/GDPR_Regulation_Text (OJ original, damaged text layer).pdf`. Then the
index was rebuilt: **145 files, 0 errors, 16,993 chunks** (was 16,998), 17 min.

| Check (no Groq) | Rule | Result |
| --- | --- | --- |
| Row 1: broken forms of the six tracked words in the new GDPR chunks | 0 | **0** ("supervisory authority" 0 → ~~324~~ **331** intact, "necessary" 0 → 123, "appropriate" 0 → 116, "third country" 0 → ~~79~~ **80**; corrected 2026-12-13, see below) |
| Row 2: non-GDPR chunks, old vs new index | identical | **identical**: 16,567 = 16,567, same source + page + content hashes; only the GDPR file's 431 → 426 chunks changed |
| Row 3: probe's top-10 sources vs `audit_logs` | 18/18 | **18/18** before (ids 554–571) and **18/18** after (572–589) |

**Correction, 2026-12-13 (pre-merge re-check).** Row 1's intact counts are now counted the same way
for all four words, per chunk in the new index: 331, 123, 116, 80. The first 324 and 79 were not
index counts (they don't reproduce from the index). The rule (0 broken forms) is unaffected: 0.

**Residual, found after the run:** 38 words split at line-end hyphenation ("authoris ation",
"pseudony misation") remain in the copy. The original had the same 39 places broken (as soft
hyphens), so nothing got worse, but the copy is not 100 % whole words. Small follow-up.

## Pre-flight and run

Dev stack started (all four containers were down); readiness 6/6, `pii_redaction` healthy, mapping
hash `a45ad960…` repo = container. Groq probe 999/1000 before the before-run, 995/1000 before the
after-run. Mufasa's AI analysis off (owner); only the four `grc-*` containers running. Index backed
up before the change (`C:\Users\efosb\grc-backups\faiss_pre-v14_2026-12-13.tar`, sha256
`d4085818…`) and after it (`faiss_v14_after_2026-12-13.tar`, `3225eaa8…`), so either state
restores in minutes. Before-run 12:42–12:50 EST; after-run 13:12–13:20 EST. Groq usage not
measured (no daily-usage header); the draft estimated ≈ 126k tokens.

## Row 4: retrieval (no Groq; probe deterministic, validated by row 3)

Regulation chunks in each question's top 10:

| # | Question | Before | After |
| --- | --- | --- | --- |
| 24 | automated decision-making, profiling | 2 | **4** |
| 25 | DPIA | 7 | **8** |
| 26 | seven principles (golden mapping fires) | 0 | 0 |
| 27 | Privacy by Design, AI training | 0 | 0 |
| 28 | cross-border transfers | 1 | **7** |
| 33 | GDPR compliance of a non-EU third party | 0 | 0 (one checklist chunk swapped) |

Of the other 44 questions, two have a different top 10 (leads for the next full run, not measured
here):

- **#21** (EU AI Act penalties) now gets ~~two GDPR chunks~~ **one GDPR chunk** from PDF p27 (the end
  of Recital 147 and the start of Recital 148, on penalties and fines), in place of an OWASP chunk;
  a second chunk from that page (Recitals 149–150) ranks 11th, just outside (corrected 2026-12-13,
  pre-merge re-check). #21 already has a known penalties error (Art. 100 fines presented as
  general fines); a GDPR fines recital in its context could add to it.
- **#35** (Three Lines of Defense): one chunk swapped. Checked, not assumed: a new GDPR chunk (Art. 23(1)(a)–(c),
  56 characters) entered its 20-candidate pool at rank 8 and pushed a guidebook chunk out at
  rank 20. That guidebook chunk had been **2nd** in the old top 10; the rest moved up and a
  roadmap chunk entered as tenth. No GDPR chunk reaches its top 10.

## The answers (36, every one read in full against the Regulation)

Error families, counted per question (3 samples each). "Gone" and "new" are relative to the 18
before-answers.

| # | Family | Before | After | Note |
| --- | --- | --- | --- | --- |
| 24 | "an objective assessment of whether the processing involves a risk or a high risk" given as an Art. 22(3) safeguard (garbled from Recital 76) | 2 | **0** | gone; retrieval changed |
| 24 | meaningful information about the logic (Arts 13(2)(f), 14(2)(g), 15(1)(h)) attributed to Art. 22 | 2 | 2 | unchanged |
| 24 | **Art. 22(3)'s minimum safeguards (human intervention, express a point of view, contest) missing** | 0 | **3** | omission, not a statement; see M1. *Corrected 2026-12-13:* "0" before means two of the three were stated (human intervention, contest); the point of view was in 0 of 6 answers |
| 24 | ~~Art. 22(4)~~ special-category restriction mentioned | 0 | 3 | correct but vague ("only under specific conditions"). *Corrected 2026-12-13:* this is Recital 71's last sentence, which is in the context; no answer cites Art. 22(4), whose chunk is not |
| 25 | Art. 35(3)(c) public-area monitoring presented as a supervisory-authority designation | 2 | **0** | gone; all three now list it as its own case |
| 25 | Art. 36 prior consultation | 0 | **3** | correct, new |
| 25 | the 35(3) cases cited as "35(1)(a)–(c)" | 0 | 1 | lead |
| 26 | graded COMPLETE (row 5, ≥ 2 of 3) | 3 | **3** | holds |
| 27 | answered from ISO 27701 material only; GDPR Art. 25 never cited | 3 | 3 | unchanged; retrieval unchanged |
| 28 | adequacy cited to Art. 45 (was a range: "44–47" in 2, "44–45" in 1; corrected 2026-12-13) | 0 | **3** | correct, new |
| 28 | Art. 44 general principle cited | 0 | 3 | correct, new; 2 of 3 also mention onward transfers |
| 28 | a Transfer Impact Assessment presented as a GDPR / Art. 46 requirement | 3 | 3 | unchanged; the Regulation contains no "transfer impact" requirement (0 occurrences); it comes from a checklist in the corpus |
| 28 | "although not mandatory, appointing a DPO" (Art. 37(1) makes it mandatory in listed cases) | 0 | 1 | lead |
| 33 | TIA attributed to Art. 46 | 1 | 3 | not new by the rule (present before) |
| 33 | **"scored objectively, as required by Recital 77"** | 0 | **2** | **new, ≥ 2 of 3: trips row 6.** Recital 77 is about guidance (codes, certifications, Board guidelines, DPO); the objective-assessment sentence is Recital 76, and recitals require nothing |
| 33 | answer ends with a refusal line (`WRONG_REFUSAL`) | 1 | 0 | |

### Row 6: what tripped, and what caused it

**#33, "required by Recital 77" (2 of 3).** The source is a vendor checklist in the corpus, which
prints the end of Recital 76 ("…involve a risk or a high risk.") straight before the heading
"Recital 77 Risk assessment guidelines". That chunk sits at **the same position (character 4,307)
in all six #33 contexts, before and after.** #33 retrieves no Regulation chunk in either run. So
the change did not put this text in front of the model; the error appeared in 2 of 3 samples after
and 0 of 3 before with the same source available, which is what temperature 0.7 does. **Row 6 as
written still counts it**, because its scope was "every GDPR statement, not only those from the new
chunks", so the outcome is **C**.

**#24, the missing safeguards (3 of 3), not counted by row 6 as written** (an omission, not a
statement the Regulation contradicts), **but caused by the change**, so it is disclosed here
rather than settled. Before, #24's context included a secondary summary ("…getting a human
intervention to an algorithmic decision, an ability to contest the decision, and get meaningful
information about the logic"). After, Regulation chunks displaced it: Recital 71, Art. 22(1)–(2)
and Art. 13(2)(f)'s "meaningful information" sentence, but **not the chunk holding Art. 22(3)**.
In 2 of the 3 answers the model then filled the safeguards slot with the information duty. Read broadly ("a material
omission of what the article requires is an error"), row 6 would trip on #24 too, at 3 of 3. It is
the known chunking weakness: a 1,000-character chunk boundary falls inside an article.

> **Correction, 2026-12-13 (after M1).** "Not the chunk holding Art. 22(3)" and, below, "just
> below the cut" were inferred, not measured. Measured 2026-12-13 after M1 (zero-Groq probe,
> read-only container): the top-ranked #24 chunk (`fd32c275`) holds Art. 22(1), 22(2) and 22(3)'s
> opening, and is cut mid-sentence at "…legitimate interests, at". The list of minimum safeguards
> ("least the right to obtain human intervention…") opens the next chunk (`cb53188c`), which is
> mostly Art. 22(4) and Art. 23 and ranks **3,511th** of 16,993 by vector search for this
> question, so it never reaches the 20-candidate pool. The two chunks share no text: the splitter
> cuts at line breaks and carries over only whole lines of up to 100 characters, and the line
> before this cut is 169. Recital 71's safeguard sentence (`2783b2d2`) is a candidate but
> re-ranks 16th. The pre-v14 chunk was cut inside 22(3) too ("…at least the right to obtain human").
> So the safeguards are not near the cut; no small retrieval change brings them in. Follow-up
> draft: `docs/refactors/GDPR_Art22_Card_refactor.md` (v14.1).

## Outcome and the owner's decision

| Row | Rule | Result |
| --- | --- | --- |
| 1, 2 | stop rules | pass |
| 3 | probe validity | 18/18, 18/18 |
| 4 | retrieval | Regulation chunks up for #24, #25, #28; #21, #35 leads |
| 5 | #26 COMPLETE ≥ 2 of 3 | 3 of 3 |
| 6 | new error ≥ 2 of 3 | **trips (#33)**; #24 trips too if read broadly |
| 7 | errors gone | 2 families (#24 garbled safeguard, #25 misattribution), both where retrieval changed |

**Outcome C** (pre-registered: "restore by default; the owner may keep it after reading the
evidence, since an error caused by correct text points at the model or prompt, not the file").
**The system is still on the new index;** both indexes are backed up, so either choice takes
minutes.

**Decided 2026-12-13: M1 (a), keep v14**; #24's Art. 22(3) gap gets its own draft (v14.1). The
pre-v14 backup tar stays in `C:\Users\efosb\grc-backups\` as the rollback point.

- **M1 (a) Keep v14. Recommended.** The #33 trip is not caused by the change (same source, same
  position, both runs). The #24 gap is caused by the change, but by correct text displacing a
  correct summary of it, with the article's third paragraph just below the cut; restoring would
  bring the summary back together with 13 % broken text across the whole Regulation, and undo
  #28 (1 → 7 Regulation chunks; Art. 45 and Art. 44 now cited correctly, 3 of 3), #25 (Art. 36
  0 → 3; misattribution 2 → 0) and #24's garbled safeguard (2 → 0). Queue #24's Art. 22(3) gap
  as its own change (draft first; candidates: retrieval of adjacent chunks, or a verified Art. 22
  card, each measured alone).
- **M1 (b) Restore.** The default as written. Puts back the old index from
  `faiss_pre-v14_2026-12-13.tar` and the original PDF; #24's safeguards return via the secondary
  summary; everything in (a)'s list reverts.

**Lessons for the next pre-registration:**

1. Split the new-error row: "new error whose source text changed between runs" (decides the
   outcome) versus "new error with an unchanged source" (reported as sampling, with the context
   position as evidence). Third run in a row where a scope word decided the outcome.
2. Say whether an omission of a required element counts, and give it a threshold.

## Leads (not this change's variable)

- #24 Art. 22(3) chunk boundary (above). #27 never retrieves Art. 25. #28/#33 TIA-as-GDPR-text from
  a corpus checklist (the authority review, HANDOFF queue item 5). #21 now sees GDPR Recital 148.
- 38 line-end hyphenation splits remain in the copy (fix: join soft-hyphen breaks in the script,
  then re-ingest; its own small change).
- The 09-27 damage table was measured with pypdf 6.5.0, not the index's 4.0.1; corrected with dated
  callouts (draft §1.2).
