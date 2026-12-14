# GDPR text layer: re-extract the Regulation's PDF and re-ingest (v14)

**Status: EXECUTED 2026-12-13** (owner: "Execute as recommended, Mufasa is off today"; L1–L5 as
recommended), steps 1–11 (§7). **Outcome C as written (row 6 trips on #33); owner decision M1
= (a) keep, 2026-12-13** (`docs/reports/RAG_Benchmark_Report_v14.md`); #24's Art. 22(3) gap →
`GDPR_Art22_Card_refactor.md` (v14.1). Drafted the same morning (GOVERNANCE.md §A).
Comes from owner **Decision 3** (2026-10-12, "do it"; queued as v13, renumbered v14 on 11-15).
Order: v13.1 done 12-05 → **v14 (this)** → v15 list-only instruction → #21 penalties / #49 / F1's
6(3) card edit. Built shift-left: the defect measured first, the outcome rules (with a threshold
and a scope on every row) before the run, stop rules before any Groq is spent on the "after" side.

## 0. In plain English

The official GDPR PDF in the corpus is the real thing (the Publications Office's Official Journal
file), but its hidden text layer, the part a computer reads, has spaces in the middle of words.
A person sees "supervisory authority"; the search index sees "super visor y author ity". It's like
a library book whose catalogue card is misspelled: the book is on the shelf, but a search for the
right title doesn't find it, and the librarian hands you a study guide instead.

**The fix:** make a copy of the same official document whose text layer has whole words, put the
damaged original aside (archived, not deleted), and rebuild the index. Nothing in the code changes.
Then measure whether GDPR questions start drawing on the Regulation itself rather than on
checklists about it.

**And a correction found while drafting (§1.2):** the damage we recorded in September was measured
with the wrong version of the PDF reader. The damage is real, but on different words than the
record says. "Purpose" and "Article" are intact in the live index; "supervisory authority",
"necessary", "appropriate" and "third country" are broken every single time.

## 1. The defect, measured today (no Groq)

### 1.1 What the index actually holds

Read straight from the live `grc-faiss` volume (read-only, one-off container, no network,
2026-12-13): **16,998 chunks in total, 431 from `GDPR_Regulation_Text.pdf`.** Across those 431:

| Word | Intact | Broken |
| --- | --- | --- |
| "supervisory authority" | **0** | 447 ("super visor y") |
| "necessary" | **0** | 124 ("necessar y") |
| "appropriate" | **0** | 116 ("appropr iate") |
| "third country" | **0** | 75 ("third countr y") |
| "purpose" | 260 | 4 ("pur pose") |
| "Article" | 527 | 0 |

Over the whole document, as the ingest's reader extracts it (pypdf **4.0.1**, the hash-locked
version in the image): **13.4 % of word tokens are fragments** (8,053 of 60,036; most common:
"visor", "super", "ity", "concer", "whic", "necessar", "countr", "appropr"), and about **450 of
451** chunk-sized windows contain at least one.

### 1.2 Correction to the 2026-09-27 record

`Golden_Mapping_Enumerations_refactor.md` (09-27) recorded "purpose" **0** intact / 261 broken and
"Article" **0** / 508, and concluded *"As far as the index can tell, the GDPR never uses the word
'purpose'."* That table reproduces exactly with **pypdf 6.5.0**, the version installed on the
laptop, and not with **4.0.1**, which has been pinned in `requirements.txt` since April (`f3db1ca`)
and built every index. The live index (§1.1) has "purpose" intact 260 times. So:

- **The defect is real and larger than recorded** (13 % of tokens, nearly every chunk), but on
  different words.
- **The #26 reasoning built on it doesn't hold as written.** "Purpose limitation" was searchable
  all along; "principles" too. Whether the damage contributed to #26 is unproven either way, and
  #26 is answered from its golden mapping anyway.
- Execution step 12 adds dated callouts (no deletions) where the old figures appear: the 09-27
  draft's table, `task.md` Decision 3, `HANDOFF.md` and `SESSION.md`.

**Lesson:** a measurement of what "the index sees" must use the index's own reader, or the index
itself. Today's numbers come from both.

### 1.3 Who uses the Regulation today (retrieval only, no Groq)

A probe that repeats the system's retrieval exactly (`core/rag.py` `query()`: 20 candidates from
FAISS, cross-encoder re-rank, top 10), run twice on the live index, identical both times. How many
of each GDPR question's 10 context chunks come from the Regulation itself:

| # | Question | Regulation chunks in top 10 |
| --- | --- | --- |
| 24 | automated decision-making and profiling | 2 |
| 25 | DPIA, when required | 7 |
| 26 | seven principles (golden mapping also fires) | 0 |
| 27 | Privacy by Design and AI training | 0 |
| 28 | cross-border transfers | **1** (the rest: checklists, ISO 42001, TPRM forms) |
| 33 | GDPR compliance of a non-EU third party | 0 |

Only 3 of the 50 benchmark questions retrieve any Regulation chunk at all (#24, #25, #28). #28 is
the sharpest case: Chapter V's wording is "transfers … to a **third country**", and the index has
that phrase **0** times intact.

## 2. The change (corpus only; no code, no schema)

### 2.1 How the clean copy is made

From the **same official file** (sha256 `bd84e63f…c2499`, OJ L 119, 4.5.2016, 88 pages):

1. Extract each page's text with **poppler `pdftotext`** (reads this file's glyph spacing
   correctly; already on the machine at `/mingw64/bin`).
2. Lay each page out as one HTML page (line breaks kept), print with headless Chrome to PDF: one
   output page per source page, so **page numbers and every existing citation (e.g. Art. 5 on
   pp35–36) stay valid**, and `test_golden_reference_accuracy.py`'s 88-page entry holds.
3. Provenance goes in the PDF's title metadata, not in the body (adding text would add chunks):
   *"Regulation (EU) 2016/679, OJ L 119, 4.5.2016: text re-extracted from the Publications Office
   PDF (sha256 bd84e63f…), 2026-12-13"*. The ingest also records the new file's hash in
   `evidence_chain`, as it does for every file.

### 2.2 Proof that only the spacing changed (prototype in scratch, 2026-12-13)

Checked with both pypdf 4.0.1 (the ingest) and 6.5.0:

- **88 pages → 88 pages.**
- **Letters and digits identical on every page**: the same characters, the same count (292,944 in
  both). The only thing that moves is the running head ("4.5.2016 EN Official Journal of the
  European Union L 119/36"), whose three parts come out in a different order; every moved fragment
  on every page was checked to consist of that page's running head only.
- Broken forms in the copy: **0** for every word in §1.1; "appropriate" 115 intact (was 0),
  "purpose" 261 intact.
- Curly quotes (‘ ’) survive as U+2018/U+2019.

So the copy says exactly what the official text says, word for word, with the spaces fixed. It is
a derived file, not the publisher's; the original stays archived beside it (§2.3).

### 2.3 Files

- Original → `GRC_Analyst/Excluded Docs/GDPR_Regulation_Text (OJ original, damaged text layer).pdf`.
  That subfolder is the existing convention for files taken out of the corpus (v11), and the
  ingest lists the top folder only, so it isn't indexed.
- Clean copy → `GRC_Analyst/GDPR_Regulation_Text.pdf` (same name, so `golden_mappings.json`'s
  `source_file` and `verified.against` stay correct).
- The script that makes and checks the copy → `scripts/reextract_pdf_text_layer.py` (L4). It
  refuses to write the output unless the page count and every page's letters and digits match.

### 2.4 What stays the same (one variable)

Code, model, prompt, temperature, chunking (1,000/100), embeddings, re-ranker, `k`, golden
mappings, and the other 144 files. Step 9 checks this instead of assuming it: every non-GDPR chunk
in the new index must be byte-identical to one in the old.

**Not in this change (L3):** the three Art. 5 qualifiers missing from `GDPR_ART5_PRINCIPLES`
(v13 draft D2). Adding them in the same run would make it impossible to tell which change
moved #26. Queued directly after v14.

## 3. Measuring it (pre-registered, written before the run)

**Runs:** `GRC_BENCH_ONLY=24,25,26,27,28,33`, `GRC_BENCH_REPEAT=3`, once on today's index
(`GRC_BENCH_LABEL=v14_before`) and once on the rebuilt one (`v14_after`). 36 calls, ≈ 126k tokens
at v13.1's ≈ 3.5k per call (Groq has no daily-usage header, so this is an estimate), ≈ 7 minutes
each at 22 s pacing. Why a fresh "before": answers are generated at temperature 0.7, and the
archives hold one sample per question; three against three is the minimum that separates the
change from sampling noise.

| # | What | Rule | Scope |
| --- | --- | --- | --- |
| 1 | **Mechanism** (no Groq): broken forms of §1.1's six words in the new index's GDPR chunks | **0** → go on; **> 0** → stop before the after-run, restore (§6) | GDPR chunks only |
| 2 | **One variable** (no Groq): non-GDPR chunks, old vs new index | **identical** (same multiset of source + page + content hashes) → go on; else stop, restore, investigate | the other 144 files |
| 3 | **Probe validity**: the probe's top-10 source set vs `audit_logs` sources, per before-answer | **18 of 18 equal** → row 4 is trusted; else row 4 is dropped from the report | before-run |
| 4 | **Retrieval** (no Groq): Regulation chunks in top 10, §1.3's six questions, before vs after; plus every one of the other 44 questions whose top 10 changes | reported, not scored; the other-44 list is reported by name as leads for the next full run | all 50 |
| 5 | **Regression guard**: #26 graded COMPLETE | **≥ 2 of 3** after, else outcome C | #26 |
| 6 | **New errors**: any statement about the GDPR in the 18 after-answers that the Regulation contradicts, and that appears in none of the 18 before-answers | the same new error in **≥ 2 of 3** samples of one question → outcome C; **1 of 3** → lead, reported | every after-answer, every GDPR statement, not only those from the new chunks |
| 7 | **Errors gone**: an error in ≥ 2 of 3 before-samples of a question and in 0 of 3 after | reported; called a result of the change only if row 4 shows that question's retrieval changed | every before-answer |

Every answer is read in full against the Regulation (tier 1), not just graded.

**Outcomes:**

- **A. Keep, effect shown:** rows 1–2 pass, 5–6 hold, row 4 shows the Regulation retrieved more
  for at least one GDPR question.
- **B. Keep, no measurable effect:** rows 1–2 pass, 5–6 hold, retrieval barely moves. The index
  now holds the correct text either way; the report says no effect was measured.
- **C. Regression:** row 5 or row 6 trips. Restore by default (§6); the owner may keep it after
  reading the evidence, since an error caused by correct text points at the model or prompt, not
  the file.

No percentage is quoted. The citable figure stays **"42% → 92%"**.

## 4. Execution steps (on EXECUTE)

**No Groq:**

1. Start the dev stack (`docker compose -f docker-compose-v2.yml up -d`; all four `grc-*`
   containers were down this morning). Readiness 6/6, `/health` `pii_redaction: healthy`, mapping
   hash repo = container, and the container sees the official file's hash (`bd84e63f…`).
2. Back up the index: `grc-faiss` volume → `C:\Users\efosb\grc-backups\faiss_pre-v14_2026-12-13.tar`
   (outside OneDrive), with its sha256 recorded.

**Groq (today, Sunday):**

3. Pre-flight per HANDOFF "Running a benchmark": Groq probe near 1,000; Mufasa's AI analysis not
   running (weekend; owner confirms); nothing CPU-heavy.
4. Before-run (`v14_before`, 18 calls). Then row 3 from `audit_logs` (read as `grc_app`).

**No Groq:**

5. Make the clean copy with the script (§2.1); it verifies before writing (§2.2).
6. Move the original to `Excluded Docs/`, put the copy in place; check the container sees the new
   hash and still 145 PDFs.
7. Re-ingest: `POST /api/v1/ingest` as admin, poll `/api/v1/ingest/status` → 145 files, 0 errors;
   record the chunk count (expected below 16,998: the same text with fewer stray spaces makes
   fewer chunks) and the time (v11: 30 min).
8. Row 1 on the new index. **Stop rule.**
9. Row 2 (old chunks from the backup, new from the volume). **Stop rule.**
10. Row 4 (retrieval probe, after). Readiness 6/6.

**Groq:**

11. After-run (`v14_after`, 18 calls). Read all 36 answers against §3 and the Regulation →
    `docs/reports/RAG_Benchmark_Report_v14.md`; archives `rag_benchmark_repeats_v14_before.json` /
    `_after.json`.

**Docs and PR (no Groq):**

12. §1.2's callouts; HANDOFF, task.md, SESSION.md, including the two items already owed: PR #19
    merged 12-06 (`1a62b73`) and PR #17's merge. Bot branch `rag/v14-gdpr-text-layer`, PR; the
    owner merges. Nothing in the run depends on the merge (no code changes).

**Time:** about 2–2½ hours end to end, most of it the re-ingest. If the after-run can't happen
today, the rebuilt index simply waits for next weekend's after-run; the before-run is still valid
because nothing else changes in between (step 2's backup proves what it ran against).

## 5. Decisions for the owner

- **L1. How to fix the file.** **(a) Recommended:** the clean copy made from the official file
  (§2.1–2.2: verified word for word, page numbers kept). (b) Download the PDF from EUR-Lex again in
  your browser (it refuses scripted downloads) and test its text layer first: better provenance if
  it's clean, but it's almost certainly the same 2016 file with the same defect. Not recommended:
  the EUR-Lex consolidated version, which includes the 2018 corrigendum, so the text itself would
  change (a second variable).
- **L2. Before and after, 3 samples each** (≈ 126k tokens of the 200k daily budget). **Recommended.**
  The cheaper option, after-only against the one-sample archives (≈ 63k), can't tell the change
  from temperature noise.
- **L3. The Art. 5 qualifiers wait for their own change after v14.** **Recommended**, for one
  variable per run (§2.4).
- **L4. Commit the two scripts** (`scripts/reextract_pdf_text_layer.py`,
  `scripts/retrieval_probe.py`; neither touches runtime code, the corpus or any secret).
  **Recommended**, so anyone can re-perform the check and the probe is reusable for future corpus
  changes (it costs no Groq).
- **L5. Approve the correction in §1.2** and its callouts. **Recommended:** re-perform one
  number yourself first, with the index's own reader rather than a PDF viewer (a viewer uses a
  different reader and may paste the words whole, which is §1.2's lesson in miniature). In
  PowerShell:
  `docker run --rm --network none --entrypoint python -v "C:\Users\efosb\OneDrive\Desktop\GRC Inspector\GRC_Analyst:/c:ro" grc_command_center-backend:latest -c "import pypdf; print(pypdf.__version__); print(pypdf.PdfReader('/c/GDPR_Regulation_Text.pdf').pages[35].extract_text()[:1500])"`
  prints 4.0.1 and page 36 (Art. 5) as the index read it: look for "appropr iate" and "necessar y"
  (command tested 2026-12-13). It takes a minute, and it's the same skill as re-performing a
  control instead of trusting the description.

## 6. Rollback

Restore the volume from step 2's backup (minutes, no re-ingest), move the original PDF back. No
code, schema or state to revert; `evidence_chain` keeps both hashes, which is correct.

**Found while drafting, not in scope:** the same defect class is recorded for
`EU AI ACT 2024_Doc.pdf` (`Golden_Mapping_refactor.md`). A corpus-wide scan with pypdf 4.0.1,
using §2.2's method, would show which other files need the same treatment. It costs no Groq and
could be a weekday job.

## 7. Execution record (2026-12-13, Sunday; Groq)

Owner: "Execute as recommended, Mufasa is off today." Every step as written in §4, in order.

| Step | Result |
| --- | --- |
| 1 | Dev stack up; readiness 6/6, `pii_redaction` healthy; mapping hash `a45ad960…` repo = container; container saw `bd84e63f…` and 145 PDFs |
| 2 | `grc-faiss` → `C:\Users\efosb\grc-backups\faiss_pre-v14_2026-12-13.tar` (sha256 `d4085818…`; `index.faiss` 26,108,973 B = 16,998 × 1,536 + 45) |
| 3 | Groq 999/1000; only the four `grc-*` containers running |
| 4 | `v14_before` 18/18, 0 errors, 12:42–12:50 EST; row 3 **18/18** (`audit_logs` 554–571, read as `grc_app`). The committed probe script reproduces the scratch probe byte for byte |
| 5 | Copy made by `scripts/reextract_pdf_text_layer.py` under pypdf 4.0.1: 88 pages, letters/digits identical on every page; sha256 `5f36d298…`. Negative control: one letter changed in 3 places → refused, naming pages 12, 35, 43 |
| 6 | Original → `Excluded Docs/`; container saw `5f36d298…`, 145 PDFs |
| 7 | `POST /api/v1/ingest` (the client timed out reading the 200; the log shows it accepted): 145 files, 0 errors, **16,993 chunks**, 1,016 s |
| 8 | Row 1: **0** broken forms |
| 9 | Row 2: non-GDPR chunks **identical** (16,567 = 16,567); GDPR 431 → 426 |
| 10 | Row 4 probe; readiness 6/6. New index also backed up (`faiss_v14_after_2026-12-13.tar`, `3225eaa8…`) |
| 11 | Groq 995/1000; `v14_after` 18/18, 0 errors, 13:12–13:20 EST; row 3 again 18/18 (572–589). All 36 answers read → report |

**Found during execution:**

- §0 and §2.2 said the copy has "whole words". Not entirely: 38 line-end hyphenation splits
  ("authoris ation") remain; the original had the same 39 places broken as soft hyphens, so nothing
  got worse. §2.2's own claim (0 broken forms of the §1.1 words) holds. Follow-up: join soft-hyphen
  breaks in the script.
- Row 6's scope ("every GDPR statement, not only those from the new chunks") made a new error with
  an **unchanged** source decide the outcome (#33, Recital 77; same chunk at the same position in
  all six contexts). A change-caused omission (#24, Art. 22(3)) falls outside "statement". Both are
  put to the owner as **M1** in the report, not settled here.

