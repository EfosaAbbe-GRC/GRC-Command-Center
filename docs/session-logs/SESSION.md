# Session Log — 2026-12-28 (Monday; no Groq): v15 read blind, outcome C, reverted

The fresh reader session had saved its form, error list and 39 borderline questions; all 243 checkable quotes were found word
for word. Working out without the key which questions could affect a row cut 39 to 20, and the owner ruled on those
after asking for each in plain English with a recommendation. Marks frozen, key opened: #12 fixed, the second target
missed (6 of 10 → 8 of 10), two new errors at 4 of 5. The outcome is C under any ruling of the borderline cases.
The owner: "yes, put the old instructions back and open the pull request."

Reverted and dev rebuilt the same night. Two things to keep: an instruction to the model can end up in the answer
("that list is complete" became "no other documents are mandated"), and the blind reading caught a grader miss (a bullet)
that Claude had already reported as "right 1 time in 6"; it was 0 of 6.

---

# Session Log — 2026-12-27 (Sunday; Groq): v15 merged and sampled, blind reading next

The owner: "PR #26 merged, Mufasa off". 11 before calls on the old prompt, dev rebuilt from the v15 branch, PR #27 opened
and merged by the owner, 30 after calls on the new prompt: 41 of 41 answered, 0 errors, identical passages on both
sides. Details in the draft's §11. Two slips caught on the way: a hash mismatch between dev and the repo that turned out to
be Windows line endings only, and a rebuild that ran on `main` because the branch switch before it had failed (no effect; the
build now runs only if the branch check passes). The scoring script was written and tested before the after answers existed.

Results are held back until a fresh session has read the 61 answers without knowing which prompt wrote them.

---

# Session Log — 2026-12-26 (Saturday; no Groq used): v15 drafted, and "#12 invented it" corrected

Cold start: PR #25 found merged (12-19), `main` CI green, dev stack up on `891ca4c5…`. The queue said
"v15: list-only instruction". Measuring before drafting changed it: #12's "information security
guideline (5.2 e)", called invented in the v9 to v13 records, is in the retrieved context every time,
from a machine-translated ISACA Germany guide that calls the 5.2 policy a "guideline". "Don't add
what isn't in the context" was already in the prompt, so the queued wording would probably have
failed. The draft tells the model that a verified card wins on the points it covers, and that rules
keep their scope in summaries. Since that gives the label real power, the draft also strips it from
retrieved text and questions (0 of 16,993 chunks and 0 of 50 questions carry it today).

Today's contexts were rebuilt from the live index and compared with `audit_logs`: the answers already
on file for #12, #17, #24, #33 and #49 were made from exactly today's context, so they count as
"before" samples at no Groq cost. Two of Claude's own drafting errors were caught by re-deriving:
"43 questions unchanged since v12" (it is 39; v14 also changed #25, #26, #28, #33), and a loose
definition of "promotion" that would have counted #33's faithfully copied TIA line. Prototype in
scratch space: 14 of 14 cases, 50 of 50 contexts rebuilt byte for byte. Nothing in the app changed.

**Second look, same evening** (the owner: "reassess your work one more time"). Two findings that change
the plan. (1) PR #26, documents only, came back red: CVE-2026-120506 in `orjson`, CRITICAL, no fixed
version, reported since the last green build on 12-19. Measured on the running image: loaded by
`langsmith`, 0 calls in our chat chain, and the app loads and runs that chain with it blocked. Drafted
as `Orjson_CVE_refactor.md`, decision O1; no exception added. (2) The v15 draft had four faults, all
fixed in it (§10): the label guard could be beaten by nesting the label inside itself (the tests
searched with the guard's own pattern, so they shared its blind spot); "don't add a requirement only
another passage claims" would have suppressed correct law missing from an abridged card; row 2's limit
could pass on noise at a lower before count; no rule for failed calls. While rewriting, a claim that
#26's passages contain Art. 5(1)(d)'s erasure duty was checked and removed: the matches were vendor
checklists.

**The owner: "Yes I approve"** (O1 (a), P1–P4 as recommended, EXECUTE v15 on Sunday once PR #26 is
merged and Mufasa is off). T03 added to the register and `.trivyignore.yaml` on PR #26.

---

# Session Log — 2026-12-19 (Saturday; Groq): v14.2 run, outcome A on the reading stated

The owner: "i merged pr #24, Mufasa off, run v14.2." Pre-flight green (merge `9a74e13`, tree =
tested tree, hash `891ca4c5…` everywhere, readiness 6/6, Mufasa down). The Groq probe reported a
100-request daily limit for the first time (1,000 before); recorded, not acted on. 5/5 calls, 0
errors. Row 0 proven more tightly than before: each context is the header, the card verbatim, then
v14's retrieved context byte for byte. Read all five: every body right; E2 and E3 gone (0 of 5); E1
1 of 5 (s1, same shape as a v14.1 counted sentence). s4's summary ("requires concrete safeguards
(human review, the ability to contest, and clear information)" after naming all three bases) is
borderline: not counted on the stated reading (no scope stated; v14.1 left ambiguous wording
uncounted), but counting it makes E1 2 of 5 → outcome C. Put to the owner as **W1** rather than
settled by the card's author (F1 lesson). **Owner: W1 (a)** ("i will go with your recommendation"): card kept, outcome A. Pre-commit re-derivation caught two of Claude's own figures
(a context length off by one; v14's E1 column credited with v14's *before* answers); corrected.

---

# Session Log — 2026-12-18 (Friday; no Groq): v14.2 Art. 22 card executed

Cold start: PR #23 (the v14.2 draft) found merged on 12-14 (`a88cbe7`); local `main` synced. The
owner asked for a QA pass before deciding. It re-checked every clause of the card against the PDF
(poppler), the three-edit claim against v14.1's `c3f31af` (sentence diff), the test strings and the
233 baseline (re-run). Found: draft §4's Recital 71 test, read literally, would check the whole entry,
whose `verified.note` names Recital 71, and fail on correct data; narrowed to the card text +
citations (corrected in the draft with a dated note). Also three errors in Claude's chat summary,
none in the card: a page-46 search miss blamed on the PDF's layout was Windows `pdftotext` CRLF
breaking the search; "3 of the 5 errors" should have been "3 of the 5 answers"; "the run could be
tomorrow" left out the merge and Mufasa-off conditions.

Owner: "Yes go ahead". Executed steps 1–7 (draft §9): 7 red → green; 7 of 7 mutations caught; CI unit
240; 13 of 13 clauses with pypdf 4.0.1 (image) and poppler, Art. 9(2) (a)–(j); fires for #24 only,
other cards unchanged; dev + test rebuilt, hash `891ca4c5…` everywhere, readiness 6/6; retrieval
probe byte-identical to v14's (a first `cmp` mismatch was the working copy's CRLF; the committed
bytes match). Data commit `e620406` (revertible), docs commit, PR for the owner. Next: merge, then the
weekend run with Mufasa off.

---

# Session Log — 2026-12-14 (Monday; no Groq): v14.2 Art. 22 card drafted

The owner: "draft v14.2". Draft `docs/refactors/GDPR_Art22_Card_v14_2_refactor.md` on branch
`rag/v14.2-art22-card-draft`, docs only. The card is v14.1's with three edits, one per measured error
family: E1 (safeguards applied to every exception) gets a sentence scoping 22(3) to points (a)/(c) and
pointing (b) to the authorising law (22(2)(b)); E3 (22(4) widened to any Art. 9(2) ground) gets the two
accepted points, (a) and (g), quoted from p38; E2 (Recital 71's explanation as a "must") loses its
source: `audit_logs` re-counted today shows "explanation" 0 times in v14's #24 contexts (572, 578, 584)
and once in each v14.1 context (590–594), at character 2,565 inside the card. 446 words (v14.1: 408);
triggers unchanged. Checklist splits v14.1's row 2 into 2a (the card's own text wrong → revert on
any) and 2b (paraphrase, same family ≥ 2 of 5 → revert). Pre-commit check caught one figure: the
expected test count is 240, not 239 (four test functions, not three; v14.1's
`keeps_explanation_in_the_recital` is deliberately not restored). Next: owner Q1–Q4 + EXECUTE.

---

# Session Log — 2026-12-13 (Sunday; Groq): v14, GDPR text layer re-extracted, outcome C as written

The owner: "pick up cold … run the benchmark for this week." The next run, v14, had no draft and the
stack was down, so the draft came first (`GDPR_Text_Layer_refactor.md`), with the defect measured
on the live index (read-only container): 13.4 % of the Regulation's tokens are fragments under the
ingest's pypdf 4.0.1; "supervisory authority", "necessary", "appropriate", "third country" are never
intact. **The 09-27 record ("purpose" 0 intact) was measured with the laptop's pypdf 6.5.0**, so it
described a different reader; corrected with dated callouts. A zero-Groq retrieval probe (repeats
`query()` steps 0–1, deterministic) showed #28 drew 1 of 10 chunks from the Regulation.
**"Execute as recommended, Mufasa is off today."** Index backed up; before-run (6 GDPR questions × 3);
clean copy made by script (88 pages, letters/digits identical per page under 4.0.1; negative control
refused); original to `Excluded Docs/`; re-ingest 17 min, 16,993 chunks; non-GDPR chunks
byte-identical; after-run. Probe = `audit_logs` 18/18 both runs. Regulation chunks #28 1 → 7, #24
2 → 4, #25 7 → 8; two error families gone, Art. 45/44/36 now cited correctly; #26 COMPLETE 3/3.
**Row 6 tripped on #33** ("required by Recital 77", 2 of 3), though its source chunk sat at the same
position in all six contexts; **#24 lost Art. 22(3)'s safeguards in 3 of 3**, an omission row 6 as
written doesn't count, caused by the change (Regulation chunks displaced a secondary summary; the
22(3) chunk is just below the cut). Outcome C as written; put to the owner as **M1** (recommended:
keep), not settled. Also found: 38 line-end hyphenation splits remain in the copy (were broken in
the original too). Report `RAG_Benchmark_Report_v14.md`; scripts `reextract_pdf_text_layer.py`,
`retrieval_probe.py` (L4). Bot branch `rag/v14-gdpr-text-layer`.

**Later the same day: M1 decided (a), keep** ("Let's go with your recommendation and fix #24 safeguard
gap as its own change"). Measuring #24 before drafting corrected the record: the safeguards are not
"just below the cut". Article 22's top chunk is cut at "…legitimate interests, at"; the safeguard
list opens the next chunk, which is mostly Art. 22(4) and Art. 23 and ranks 3,511th of 16,993, so no
small retrieval change reaches it (dated correction in the v14 report; HANDOFF struck through).
Drafted **v14.1** (`GDPR_Art22_Card_refactor.md`): one verified Art. 22 card, Regulation text checked
clause by clause; its triggers reach 0.70 for #24 only (next #26 at 0.520); 5-call run after merge.
Neighbour-chunk expansion (the class fix) queued as its own draft. Awaiting EXECUTE; rides PR #20.

**Pre-merge re-check (owner: "re-assess your work for accuracy").** Every number re-derived from raw
records. Wrong and corrected (dated, struck through, nothing deleted): v14 row 1 counts (331/80, not
324/79); #21 gets one GDPR chunk, not two; #35's dropped chunk was 2nd in the top 10; #24 "before"
had two of three safeguards, never the point of view; v14.1 draft: next-closest 0.520 (not 0.545),
overlap 0.36, ≈ 20k tokens (not 35k), card 408 words (not "similar to Art. 5"), overlap mechanism
(line-based, reproduced). Confirmed: run times, ids, #33 position, chunk ranks, card text verbatim,
38 hyphen splits, 233 unit tests. Lesson: re-derive figures from the raw record before writing them,
not from the session's own notes.

**Second pass, then EXECUTE** ("re-assess your work again and if there are no more errors or gaps
then EXECUTE"): three more narrative errors (v14 #24's special-category line is Recital 71, not Art.
22(4); #28's old range was 2 of 3; one draft sentence), corrected; none in the change itself. v14.1
executed, steps 1–7: tests red → card appended by script → every clause found on its page with pypdf
4.0.1 and poppler → 235 unit tests → fires for #24 only, other cards unchanged → dev + test rebuilt,
hash `6d4052b2…`, readiness 6/6 → probe identical. Committed to PR #20 (v13.1 precedent). Run after merge.

**Owner merged PR #20 (`6679328`): "run the v14.1 benchmark now".** Pre-flight clean (tree = tested
commit, hash repo = container, readiness 6/6, Groq 999/1000; Mufasa containers up, AI state unchecked).
#24 × 5 at 23:37 EST, 5/5. All three Art. 22(3) safeguards in 5 of 5 bodies, correctly scoped to (a)/(c);
misattribution 2 → 0. But summaries over-generalise: safeguards for every exception (3/5; also seen
pre-v14), Recital 71's explanation as a "must" (3/5), 22(4) widened to any Art. 9(2) ground (2/5) →
row 2a trips, **outcome C as written**. Not reverted; put to the owner as **R1** (recommended: follow the
rule, revert, then a v14.2 card draft). Report `RAG_Benchmark_Report_v14.1.md`; branch `rag/v14.1-run`.
**R1 (a), revert** ("go with your recommendation according to best practices"): `fae0eec`, `backend/`
identical to pre-card, dev + test rebuilt, hash `a45ad960…`, readiness 6/6, unit 233. v14.2 draft next.
**Close-out (12-14):** owner merged PR #21 (`d7dffe4`); `main` = dev = test hash `a45ad960…`. Doc chain
refreshed (HANDOFF date line, CI baseline 216 → 233, three durable gotchas in MEMORY). Next: v14.2 draft.

---

# Session Log — 2026-12-06 (Sunday; no Groq): startup account scan tested and shown to fire

The owner merged PR #18 and, on "yes" to a test for the startup account scan, got a draft first
(`Account_Scan_Test_refactor.md`): the scan had no test, had never fired on dev (0 events), and
`verify_password` returns False on any error, so a broken scan would look exactly like "no match".
**"Execute J1 and J2 as recommended."** The scan was extracted to
`security_config.flag_public_password_accounts` (behaviour unchanged; `main.py` keeps the database
part). Red first (10 tests, missing function), green (3 files 91 passed; CI unit command 229
passed), then five deliberate breaks, each red, files restored byte for byte. **J1:** on the test
stack, the viewer's stored hash was saved, replaced with the app's own hash of one listed value
(never printed), and the backend restarted: one `PUBLIC_PASSWORD_DETECTED` event (id 2840), viewer
forced to change, no value in event or log. Restored: no new event, the viewer logs in with its
real password, readiness 6/6; test stack stopped. Dev backend rebuilt `--no-deps`: no event, no
flag. `Security_Hardening_refactor.md` §S5's "CRITICAL"/`set_must_change_password` wording
annotated as built. Pipeline row 57. Bot **PR #19**.

**Pre-merge review** (owner's request): extraction confirmed identical, dev confirmed running the
committed code; one gap found by a sixth break: with the lookup's `append` removed, every test
stayed green and the scan would check nothing. The record had overclaimed ("the tests fail if the
wiring breaks") and was corrected. **"Execute K(a) as recommended":** the scan now fails closed
unless it sees each seeded account exactly once (one tuple feeds both the lookup and the check).
Red (14) → green (95; CI unit 233), four mutations red. On the test stack a normal boot passes, and
the same break injected into the running container stops the backend from starting with
`Startup account scan refused`; recreated from the image, healthy. Dev rebuilt, no event. Row 58.

---

# Session Log — 2026-12-05 (night; no Groq): deny-list completed (register G03/G04/G08/G13/G14)

The owner merged PR #16 and PR #17 (`3ded01b`; both `main` runs 7/7 green), then: "let's do the
deny-list fix next". Draft first (`Deny_List_Completion_refactor.md`) with the inventory gathered
before any edit: every `assigned-password` finding in `.gitleaksignore` read back from its commit
(values never printed, only fingerprints and locations): 6 distinct values, exactly the 2 from
pipeline row 41 missing (the April admin password and an old `.env.example` placeholder). The
pre-execution review re-checked completeness (32 of 32 password fingerprints yielded a value) and
why the list must stay plain strings (H1: the startup account scan bcrypt-checks stored hashes
against it). **"…if everything is accurate according to best practice, then Go-ahead and Execute."**
Red first: a new unit test holds the inventory as PBKDF2 fingerprints and failed naming both by
commit; both values added by script from history; green (3 files, 81 passed). Local gitleaks:
planted control caught; only the pre-existing G16 line in the changed files. Dev backend rebuilt
with `--no-deps`: healthy, readiness 6/6, `security_events` unchanged, no `PUBLIC_PASSWORD_DETECTED`,
no account flagged (H2). Test-stack backend image rebuilt, not started. Register rows → 2027-11-30
(H3); pipeline row 56. **Found while writing the record:** the startup account scan has no test
and no recorded run where it fired, so "no event" shows no match, not that the scan works; a first
draft of the record said otherwise and was corrected before commit. Raised as the owner's call.
Branch `security/deny-list-completion`, bot PR.

---

# Session Log — 2026-12-05 (evening; no Groq): PR #15 merged, F1 (a), nginx digest bumped (T02 closed)

The owner merged PR #15 from their own account and chose **F1 (a)**. Then: "let's do the nginx
bump". Draft first (`Frontend_Base_Digest_refactor.md`), with the evidence gathered before any edit:
Trivy 0.76.2 (checksum-verified, CI version) on saved images: the pinned base (nginx 1.31.8, Alpine
3.24.3) fails the CRITICAL gate without T02, today's `nginx:alpine` build (1.31.10, 3.24.4, digest
`7fc0fb4a…`) passes, HIGH 23 → 13; `nginx -t` ok on both. **"Execute, G1–G3 as recommended."**
Dockerfile pin + comment, T02 out of `.trivyignore.yaml`, register T02 → new **Closed** list (a
closed table row would trip the expiry test on 12-16); unit 34/34; dev frontend rebuilt: healthy,
`/` 200, readiness 6/6 through nginx's proxy; built image: secret + CRITICAL gates pass, 13 HIGH
from the base (G2: dependency draft). **Unplanned:** `up --build frontend` also rebuilt the backend
(dependencies are built too). Checked rather than assumed: only the `COPY backend/` layer differs,
and only by `requirements-ci.txt` and a local `.pytest_cache/` (`.dockerignore` matches it at the
root only), so the running code is the one v13.1 measured; small follow-up queued. Same PR carries
the F1 decision and PR #15's merge into the v13.1 report, HANDOFF and task.md (HANDOFF's date line
compacted, per its own rule).

---

# Session Log — 2026-12-05 (Saturday; Groq): v13.1 run, outcome A

The owner: "let's get to work with the benchmark". Pre-flight green: checkout = `origin/main`
(`b14c329`), mapping hash `a45ad960…` in repo and container, readiness 6/6, Groq 999/1000, only the
four `grc-*` containers up. Run `GRC_BENCH_ONLY=16,17 GRC_BENCH_REPEAT=5
GRC_BENCH_LABEL=v13_1_after`: 10/10, 0 errors, 13:10–13:14 EST. `audit_logs` 544–553 (read as
`grc_app`): the new sentence reached the model in 10 of 10 contexts. Every answer read in full:
the "notified body / third party for all high-risk systems" error **0 of 10** (v13: 2 of 6), #16
COMPLETE 5/5, no new error in the changed sentences, 4 of 5 #17 answers give the Art. 43 routes
correctly → **outcome A**. Checked against the Regulation on the way (p54): #17 s2 and s3 end with
summaries that make Art. 6(3)'s exception a condition ("provided it presents a significant risk of
harm"), bodies correct; outside row 4's scope as written, so reported as a lead rather than
counted. Read broadly ("Annex III routes"), row 4 would trip at 2 of 5, though a revert wouldn't
touch the 6(3) sentence; the reading is put to the owner, not settled by the AI. The card's
unchanged 6(3) sentence omits the profiling override and 6(4): owner decision **F1** (recommended:
keep v13.1, queue a one-variable 6(3) card edit after v14). Report `RAG_Benchmark_Report_v13.1.md`;
archive in `docs/reports/`. Docs-only **PR #15**, 10/10 checks green. The owner asked for a review
before merging: every claim re-checked against its source (log control for the 0-401/0-429 claim,
tier-1 quotes re-extracted, v13 card and answers re-read); corrections made in the same PR (row 4
scope disclosed as an interpretation with option (c); token figure marked as an estimate; three
uncounted nits listed; a misplaced CLAUDE.md line). The register-dated pipeline items are now
unblocked (nginx digest by 12-15 first).

---

# Session Log — 2026-11-30 (evening; no Groq used): PR #12 merged, E5 recorded

The owner merged PR #12 in the browser (`cf980bb`). The first `main` run went 7/7 green and was the
first to create attestations. **E5 (draft §12 row 54):** both the provenance (SLSA v1, records
`security.yml` on `refs/heads/main`) and the SBOM (CycloneDX) attestation name `grc-backend` at
`sha256:9980f2f7…`, the Docker image ID of the image CI built in that run, and both are in the
public Sigstore log. The laptop's backend image has a different ID, as §4's honest limit predicted:
the evidence covers what CI built and scanned, not what runs locally. Open for Phase 2: the
frontend image is scanned but not attested. The QA re-read also found two `.gitleaks-baseline.json`
mentions (workflow header comment, §4 table) that outlived the switch to `.gitleaksignore`; fixed
in the same small docs PR. Nothing runtime changed; Saturday's run is unaffected.

---

# Session Log — 2026-11-30 (Monday; no Groq used): pipeline Phase 1 executed

The owner was unwell the weekend of 11-28, so the v13.1 run moves to **Sat 2026-12-05** (weekend-only
Groq; PR #11 had merged 11-23). Then: "start the pipeline draft". The five-week-old Phase 1 draft
was re-verified in throwaway containers on a fresh clone (§12 rows 32–40): gitleaks' defaults caught
1 of 4 plain-text passwords (so §9's own first bad PR would have passed), `test_pii.py` silently
skips outside the image, `python-jose` has a CRITICAL with no fix (the original "CRITICAL with a
fix" rule would have let it through), 32 HIGH-with-fix Python findings, 1 ESLint error. The owner
asked for a QA pass: every claim re-checked (rows 41–47), six corrected in place with
strikethrough; new: two public historical passwords not on the startup deny-list (one the April
admin password), a CRITICAL in the frontend image, a deprecated attest action, two workflow
mistakes (cancelling `main` runs; attesting every PR push), Node 20 EOL. **"Execute"** (taken as
D6a, D7a): red first, then files; gitleaks' JSON baseline turned out to need the owner's email to
match, so `.gitleaksignore` fingerprints instead (row 48). **PR #12: 10/10 checks green.** E3: 13
bad changes red for the right reason locally (the first E3 attempt was invalid, a script that
deleted its own working folder; the green control caught it, so it was discarded and re-run);
throwaway PR #13 red on GitHub, closed. E4: Trivy's signature verified. No runtime code, image or
container changed. Awaiting the owner's merge of PR #12.

# Session Log — 2026-11-22 (Sunday; no Groq used): v13.1 executed

The owner: "Execute". E1–E3 taken as recommended (text approved; 5 samples; name v13.1). Per draft
§6: the new test red on the old card, the data change by a checked script (only the risk-tiers card;
triggers and the other six entries identical; the draft's §3.1 text present word for word), 18 card
tests green, full pytest without the Groq interview file **307 passed, 6 skipped**. The test stack
had been stopped since 11-15 (the first pytest pass hit 13 connection errors because of it); brought
back up and rebuilt with dev. Both containers hold mapping `a45ad960…`, readiness 6/6. Committed by
the bot to PR #11's branch so one merge carries v13's results, D5 and v13.1. PR #11 was still open
after an hour of watching, so the 10-call run waits for the merge (pre-flight requires
`origin/main`). No Groq call today.

# Session Log — 2026-11-21, afternoon (Saturday; Groq): v13 run

The owner: "we have a benchmark to take care of"; his own walkthrough work isn't finished, which doesn't
block this. Cold start from the doc chain, then pre-flight per draft §7 step 5: checkout =
`origin/main` (`ef50974`), mapping SHA-256 `eb4c6411…` in repo and container, readiness 6/6, Groq
probe 999/1000. A new container, `gravity_backend`, holds no Groq variable (names only checked).
**Subset run 5 × 3: 15/15, 0 errors**, ~7 min. `audit_logs` 529–543: golden blocks unchanged per
question, now carrying the corrected texts. Read all 15 answers against §6: **every pre-registered
card error gone in 3 of 3; #16 COMPLETE 3/3 → outcome A.** Read further and checked against the
Regulation (local `pypdf`): the model still elaborates beyond a correct card in 1 of 3 samples per
question (#17 s1 "conformity assessment by a notified body", wrong for most Annex III systems per
Art. 43(2); #19 s2 Art. 3(66) reasoning; #49 s3 copyright-policy scope). §6's outcome C had no
threshold, so whether #17's 1-of-3 item triggers the revert is **owner decision D5** (recommended:
keep v13; precision edit to the risk-tiers card as its own change). Also found, pre-existing: #21
presents Art. 100 EDPS fines on Union institutions as general fines in 9 of 9 samples since v12 and
omits Art. 99(5). No code changed. Report `RAG_Benchmark_Report_v13.md`; draft §11; HANDOFF's
quick-status lines corrected (44/44 → 47/47, 108 → 305 tests, "straight to main" → bot PRs).

**Later the same afternoon:** the owner decided **D5 (a)** ("I go with A. Draft the card fix").
Drafted **v13.1**, `Risk_Tiers_Conformity_refactor.md`: #16 s3 had the same error family as #17 s1
("third-party" for all high-risk systems), so 2 of the 6 samples that got the risk-tiers card. The
card is silent on who carries out the assessment; the draft replaces one sentence with four from
Art. 43(1)–(3) and 16(f), each read in the PDF (p78, p62, p53, Annex III p127; Annex III has 8
points, so 43(2) covers 7). Pre-registered with a threshold on every row (v13's lesson): 16,17 × 5,
the error pooled over 10 samples must be 0 to count as fixed. Waiting for EXECUTE. No code changed.

# Session Log — 2026-11-16, evening (Monday; no Groq)

Planning only. The owner asked for "control, evidence, design" to go on the build plan. Added
`Linked_Data_Model_refactor.md` **§2a**: each risk links to the controls behind its residual rating,
with a design and an operating assessment; "operating: effective" needs evidence (fail closed);
issues get a `deficiency_type` (design / operating); Phase 4 gets an operational/strategic reporting
tier. ISO 27001:2022 6.1.3 b and 9.1 checked in the official text. New **decision 4** for the owner
(approve §2a; no interim free-text controls field). No code, no rebuild. Branch
`drafts/risk-control-assessment-2026-11-16`, PR to `main`.

# Session Log — 2026-11-15, morning ("The copies were redundant: final")

The owner's go: "time to run the benchmark". Saturday
11-14's slot was missed, so v12's after samples ran Sunday. The dev stack had been stopped since
11-09; started it, then pre-flight per the draft's §7: readiness 6/6, container
`golden_mappings.json` SHA-256 = repo's, checkout = `origin/main`, Groq probe 999/1000.
`mufasa_backend` was up (it shares the Groq org), but the probe showed the budget untouched.
**10/10 calls, 0 errors, ~5 min.** `audit_logs` rows 519–528: golden context fired exactly as
before. #16 COMPLETE 4/4 twice; the rest answered. With the 11-08 full run as after-sample 1, every
target holds 3 of 3 on both sides → **outcome C, final**: the copied triggers were redundant, no
score correction. Re-reading the #19/#49 answers: the golden-text errors appear in every sample on
both sides (so they're the mapping's, not noise), and #49's after samples pin the open-source
exemption on "Article 51", a citation the model moved from the systemic-risk clause. Docs: report
"Final verdict", draft §11, HANDOFF schedule rewritten. Maintenance: the test stack was a build
behind `main` (built before the export hardening), rebuilt → smoke 47/47; full pytest 305 passed / 6 skipped with nothing deselected.
**Later the same day (owner: "yes proceed"), no Groq:** drafted `Golden_Reference_Correction_refactor.md`.
Audited all seven golden entries claim by claim against the tier-1 PDFs the system ingests (local
`pypdf` extraction, PDF page numbers): the three EU AI Act entries need correcting (3 + 7 + 5
errors; the open-source card fused Art. 2(12), 53(2)/54(6) and 25(4) into one rule), GDPR is
accurate but abridged, NIST AI RMF, OWASP and ISO 27001 verified with no change. Which entries
fire on #17/#21 was measured offline (#17: risk tiers + GPAI; #21: GPAI). Proposed: corrected texts,
a `verified` record on every entry, red-first tests, and a pre-registered 5 × 3 subset run on
Sat 11-21. **Then EXECUTED** (owner: "Sounds good. Execute"; D1–D4 as recommended, so this is
v13): tests first (11 red), JSON changed by script (triggers and the other four entries
untouched, texts equal the draft word for word), green, pytest 305/1/17, both backends rebuilt,
hash `eb4c6411…`, readiness 6/6. **Next:** the Groq run Sat 11-21 (draft §10).

# Session Log — 2026-11-08, night ("Fix the three, and look again first")

The owner asked to fix the three pre-existing issues, re-assessing first; he preferred Vendor Risk
frozen but left the call to Claude. Fixed it anyway, confined to the export function (security
issue; no screen, stage or rule touched; `test_tprm.py` unchanged and green). The re-assessment
found more than the three: section markers that a blanket guard would mangle; writes being
**resent** after network/server errors (duplicates in an append-only history); validation errors
shown as `[object Object]`; an unbounded refresh recursion; and **uploads/exports skipping the token
refresh**, proven on dev with a 16-minute idle test (Export → 401, nothing on screen), which would
have hit the owner's Vendor Risk evidence uploads after a break. Tests first (TPRM export red);
browser: viewer lands on Risk Register with no 4xx, refusals show in 0.1–0.2 s and are sent once.
Pytest 293/1; dev deployed. `Client_Export_Hardening_refactor.md`.

# Session Log — 2026-11-08, later ("Every terminal a view": risk register, Phase 1)

The owner asked whether the terminals could read the same records. Drafted the blueprint
(`Linked_Data_Model_refactor.md`: one shared spine, 10 rules, 5 phases) and Phase 1. On the owner's
EXECUTE ("after you fully re-assessed your work"), re-assessed first: 9 corrections (§0), the
weightiest being R1 (smoke must never create a risk on dev, since risks can't be deleted), R2 (CSV
formula injection; the same gap found in the TPRM export, not fixed), R4 (a change voids an
acceptance the current owner never gave) and ISO 6.1.3 f (the risk **owner** accepts residual risk;
an admin records it and can't be the proposer). Tests first: 36 red. Built `risk_register.py`,
`risk_scoring.py` and the terminal; `risk_events` became the 6th protected, hash-chained table. Two
test failures were my own test data (a too-short reason), which also exposed a test passing for the
wrong reason; fixed. Full suite 290/1; dev deployed: readiness 6/6, chain 6/6, smoke 47/47; browser
flows verified on the test stack; the dev register is left empty for the owner.

# Session Log — 2026-11-08 ("The copies were redundant; the reference text wasn't verified")

Owner's EXECUTE: the v12 full run. Saturday 11-07's slot was missed, so it ran Sunday; the after
samples move to **Sat 11-14** (both in one day would exceed the 200k/day Groq budget).
- **Pre-flight:** RPD 999/1000; readiness 6/6 (audit chain 5/5, PII active); only `grc-backend`
  holds a Groq variable among 13 running containers; container mapping hash = repo's; checkout =
  `origin/main` (PR #4 merged).
- **Run:** 17:29–17:52 EST, detached, 0 errors, two re-logins. **48/50 legacy and graded, identical
  to v11 on every query.** Archived `rag_benchmark_results.v12_no_benchmark_triggers.json`;
  re-grade of all archives unchanged (`benchmark_regrade_2026-11-08.json`).
- **Outcome C for #16/#19/#49 (provisional):** `audit_logs` show the same 9 questions got golden
  context; offline similarity in the container puts the three targets at 0.891 / 0.792 / 0.836
  through paraphrased triggers. The copies were redundant.
- **New finding (from reading the answers against `EU AI ACT 2024_Doc.pdf`):** the "verified
  reference" text of `EU_AI_ACT_OPEN_SOURCE` and `EU_AI_ACT_GPAI_GENERATIVE` is wrong in places
  (Art. 2(12)'s exceptions, Art. 53(2)'s scope, the missing 53(1)(b), "the Commission" vs the AI
  Office, Art. 50(2) absent), and #19/#49 reproduce it. Not fixed: no mapping change before 11-14.
  Report: `docs/reports/RAG_Benchmark_Report_v12.md`.
- **Owner's direction for using the tool:** run the owner's practice scenarios through every screen
  as a user-acceptance pass. Checked in code today: Vendor Risk, chat, Interview Simulator, Ops and
  the Executive "open findings" count (unaccepted TPRM gaps) are real; the Compliance policy grid,
  its framework mappings and export, and the Executive KPI cards and trend read the fixed
  `fixtures.json` with no way to enter data. Those are logged as gaps to build, not faults.

# Session Log — 2026-11-01 (owner's credential clean-up; PR #2 merged)

Guided step by step; the owner did each step, the AI verified each one.
- **Bot token regenerated** (it was the stray credential in the old `.env`). `gh` re-logged with the
  new one; the API confirms the bot, same scopes, new expiry **2027-01-31**.
- **PR #2 merged** (`488a653`). GitHub records the bot as the merger: the browser was still signed
  in as the bot. Nothing stops the bot from merging its own PRs today. Phase 2's branch protection
  (owner approval required) is the fix; HANDOFF's Phase 2 item now cites this.
- **Groq key reissued** into the secrets file; the old Command Center key deleted at Groq (the
  owner's other project has its own key, untouched). Both backends recreated; each container's key
  matched the file by hash, both healthy; Groq's `/models` accepted it (no tokens used, so v12's
  24-hour gap is unaffected).
- Old `.env` and `backend/.env` deleted from OneDrive's online recycle bin; still absent locally.
- `gh auth logout` for the owner: only the bot remains.
- Open: a password-manager copy of the secrets file (owner has none set up; low stakes, every value
  can be reset from this machine); revoke the unused `GOOGLE_API_KEY`.
- Docs: HANDOFF's baseline table had still shown the 10-27 numbers; corrected to the 10-31 run.
- **v12 part 1 EXECUTED (owner's go, evening):** guard tests red on exactly the 3 copied triggers,
  subset harness (`GRC_BENCH_ONLY/REPEAT/LABEL`) test-first, before-samples 15/15 on the old image
  (#16 complete 3/3; mappings fired as §2 measured), then the data change; both backends rebuilt,
  container hash = repo's, readiness 6/6, pytest 211/6. The schedule moved one weekend: full run
  Sat 11-07, after-samples Sun 11-08. Found: `core.autocrlf` rewrote the mapping file to CRLF on a
  rebase (would break the hash check); `.gitattributes` pins `backend/data/*.json` to LF.
  Details: the draft's §9.

---

# Session Log — 2026-10-31 ("Who could have changed the numbers?" — answered)

**Outcome:** `Secrets_DB_Privilege_refactor.md` executed on the owner's EXECUTE, then the Groq
verification pass that HANDOFF §0 had been waiting for. All green. Done on a branch as the bot and
opened as a PR; the owner merges in the browser.

- **Before:** the backend logged in as a Postgres superuser that owned every table, so a bug in the
  app could switch off the "immutable" triggers and rewrite evidence; schema setup ran inside the
  app and only logged failures; `security_events` had no protection; secrets sat in a OneDrive-synced
  `.env`. **After:** the backend is `grc_app` (append + read only on the 5 evidence tables, owns
  nothing) and refuses to start otherwise; a one-shot `db-migrate` (as `grc_owner`) gates it; the 5
  tables carry a SHA-256 hash chain; secrets live outside OneDrive; everything rotated but the Groq key.
- **Tests first:** 30 posture checks red before any fix, 39/39 green after. Plus negative boots
  (refused as `grc_admin` and as `grc_owner`), a fresh-volume drill (failed migration → backend never
  started), and a backup restore drill (chain intact in the restored copy).
- **Groq pass:** pytest **186 passed / 6 skipped** with nothing deselected; smoke 44/44 test and dev;
  `test_pii` 23/23 dev. Last Groq call ≈ 16:50 EDT.
- **Found:** the old `.env` had a stray credential line with no `=`, so `docker compose` couldn't
  parse it since 10-28 (the stacks had been started before). Not carried over; owner revokes it.
  `gh` still lists the owner's account (D1a said removed): owner logs it out.
- **Deviations from the draft** (shell bootstrap instead of Python, ownership via `ALTER DATABASE`,
  grants re-applied instead of default privileges): §11 of the refactor.

# Session Log — 2026-10-28 ("Check the plan against the vendor before the owner clicks")

**Outcome:** D1a done, guided step by step with the owner at the keyboard. The AI now works on
GitHub as **`Grcbot2026`**, a separate machine account with 2FA and write access (not admin) on
this repo only. The owner's admin login is no longer stored on this machine. No code changed and
no Groq was used (weekday).

- **The drafted plan would have failed at the last step.** Before sending the owner to the token
  page, GitHub's docs were checked: fine-grained tokens can't contribute to a repo where the
  account is only a collaborator. The owner chose a classic token over a GitHub App or keeping one
  identity. The gh source then showed `gh auth login` rejects any token without `repo` +
  `read:org`, so "public repos only" would have failed too. Final scopes are `repo`, `read:org` and
  `workflow`, expiring 2027-01-26, with real reach held to this repo by one standing condition: the
  bot is never added to another repo. Pipeline draft §11 rows 29–31.
- The token was pasted by the owner into `gh`'s own prompt, never into the chat.
- `gh auth logout` didn't remove everything: a leftover owner entry and a second owner token from
  another GitHub client were found in Windows Credential Manager and deleted. That removes the
  stored path to admin, not every path, since the AI runs as the owner's Windows user.
- Repo-local `git config` now commits as the bot (`349412009+Grcbot2026@users.noreply.github.com`).
  Until Phase 2's branch protection exists, "no direct pushes to `main`" is a rule the AI keeps,
  not one GitHub enforces. This session's own doc commit went in as a branch and PR, the first
  of the new flow.
- Next: EXECUTE Phase 1 (CI), then Phase 2 (guardrails), both with the owner's go.

---

# Session Log — 2026-10-27 ("The gap we were closing had already bitten")

**Outcome:** DevSecOps Phase 0 executed (owner's go). While proving the new dependency lock matched
the running image, the backend turned out to have been **refusing every chat question and interview
answer since 2026-10-26 22:11 UTC.** The previous evening's rebuild (security fixes) had re-resolved
the unpinned requirements and pulled `preshed 3.0.14`, a spaCy dependency published 10-24 and
yanked upstream. Every tokenizer call raised, so PII redaction failed, and redaction fails closed:
no unredacted text reached Groq, but nothing was answered either. `/health` said "healthy" the
whole time. That is gap G2 in the pipeline draft, happening for real.

- Fixed by the lock itself (`preshed==3.0.15`, upstream's fix; `preshed!=3.0.14` in
  `requirements.in` with the reason). Verified: one-package freeze diff, redaction probe in the
  image, `test_pii` 22/22 on the test stack, `/health` `pii_redaction: healthy` on both stacks.
- Made it visible: warm-up now runs a real redaction and `/health` + `/readiness` report it; a new
  image test runs redaction inside the built image (the host has no spaCy, so nothing else could).
- Rest of Phase 0: digest pins, baked/pinned models offline, multi-stage build, `cap_drop`,
  IPv4 healthchecks, test markers, 17 red-verified policy/hygiene tests. Details and the ten
  execution findings: `DevSecOps_Pipeline_refactor.md` §11 rows 15–24.
- Corrected my own draft: it claimed the new base still had Python 3.11.17; it has 3.11.18 (the
  bit-identical model outputs cover the benchmark concern).
- Tooling lessons: `pip-compile` downloads every platform's wheels (abandoned for `uv pip
  compile`); a slow link killed one build (retries + a BuildKit pip cache now); under `cap_drop`,
  even container root can't delete read-only files it didn't `chmod` first.
- Not done: D1a (bot account, owner at the keyboard), Phases 1–2. No Groq used (weekday).
- **Morning review, same day (owner asked to review and verify first).** Everything re-checked
  against the live system: both stacks healthy, deployed image ≡ lock, no OneDrive restorations,
  unit 58/6. Three gaps in my own Phase 0 work, each fixed red-first: `/health` only reflected the
  start-up probe (now every real redaction call updates it); a timed-out image test left its
  container running; and uvicorn as PID 1 leaves zombie processes, which twice stopped a container
  from shutting down (now `init: true`; proved 1 zombie without, 0 with). A first image-test run
  "failed" on timeouts only: I had run it alongside the in-container PII tests on a host Mufasa
  was also loading; run alone it passed 5/5. `test_pii` 23/23 on test and dev.

---

# Session Log — 2026-10-25 ("The criterion did its job by failing")

**Outcome:** v11 ran clean. Its criterion ("no grade changes") was **not met, and that's the
useful result.** #39 (NIST 800-61 steps) fell from COMPLETE 4/4 to INCOMPLETE 3/4. `audit_logs`
show v10's #39 had retrieved one of the three removed personal files, a likely cause of its
SANS-style wording. *(Softened 2026-10-26: generation runs at temperature 0.7, so one run can't
separate that from sampling noise.)* Without it, the answer cites only official NIST sources but omits the
post-incident phase. Exactly 1 of v10's 50 answers touched a removed file; 0 of v11's did. Files
stay removed. Report: `docs/reports/RAG_Benchmark_Report_v11.md`.

- Corpus: three files moved to `Excluded Docs/` (archived). Re-ingest 145 files / **16,998 chunks**,
  0 errors, 30 min. Confirmed first that the ingest endpoint doesn't descend into subfolders.
- Pre-flight RPD 999/1000 (twice). Run ~00:35–00:56, zero 401/429/errors, avg 4.1 s. Regrade
  `benchmark_regrade_2026-10-25.json`: v1–v10 unchanged.
- Checked rather than assumed: 800-61 **r3** has no "Detection and Analysis" / "Post-Incident
  Activity" phase names (CSF 2.0 structure). Those are the withdrawn r2's, which is what the
  grader checks. Open question for later, not decided.
- **Security (`fa6ee8d`):** an April SQLite file under `backend/backend/data/` was tracked and listed
  personal corpus filenames. The `.gitignore` rule for it was slash-anchored to `backend/data/` only.
  Untracked it and added unanchored `*.db` rules. Found while assessing an unsolicited marketplace
  email about this repo's `.agents/skills/` (no action taken on the email).
- **Security hardening, drafted and EXECUTED the same night** (`Security_Hardening_refactor.md`).
  The sweep found the stack published on `0.0.0.0`, reachable from the LAN through a Public-profile
  firewall rule, while all six live accounts (dev + test) still used passwords hard-coded in this
  public repo. It also found `backend/.env` baked into the images (the `.dockerignore` had the same
  slash-anchoring mistake as the `.gitignore`), no login throttling, and IP-keyed rate limits made
  global by Docker NAT. Fixed: loopback ports, secrets required via compose, fail-closed startup,
  per-username throttle, password policy, timing-equal unknown-user check, creds out of tests, and
  every exposed secret rotated (6 accounts, JWT, Postgres). Verified without Groq; the Groq-dependent
  checks (interview-sim tests, both smokes, test_pii) wait for a fresh day. No evidence of outside
  login attempts, though NAT means the log can't prove there were none.
- Two of my own claims were corrected before publishing: the baked `.env` did **not** contain the
  Google key (its line was empty), and "unset in the container env" didn't mean unset, because
  settings also load from a `.env` *file*.
- No smoke run afterwards (benchmark-day budget rule).
- **Evening: clarity cleanup drafted and EXECUTED** (`Clarity_Cleanup_refactor.md`). April skills
  retired to `docs/archive/` (GOVERNANCE §B amended, files unchanged). Removed the dead
  `ingest_documents()` trap (known since 2026-09-21), three dead scripts, the SQLite
  `DATABASE_PATH`, the stale "18,337 splits" UI message and wrong version strings. Fixed the
  launcher broken by the August move. The Mufasa script and the local decoys went to the owner's
  workspace archive.
- **OneDrive restores deletions here.** Files deleted around 01:30 (including the retired
  `backend/.env`, whose values were all dead) were re-created by OneDrive at 18:20 with original
  timestamps. Deleted again. A deletion in this folder isn't final until it's re-checked later.

---

# Session Log — 2026-10-17 ("The descriptions were the missing piece")

**Outcome:** v10 ran clean and met its criterion. #18 (OWASP Top 10 for LLMs), refused in every
run so far, is now `ANSWERED` / `COMPLETE`: all ten 2025 risks, each described in line with the
official text the mapping now carries. No other query changed grade. #12's invented item is still
there, as expected (v14). Report: `docs/reports/RAG_Benchmark_Report_v10.md`.

- Pre-flight: readiness 4/4, RPD 999/1000. Mufasa is off at weekends (owner) and its log showed no
  Groq calls in 12 h; its `/api/admin/costs` needs an admin login (403), so its spend wasn't read.
- Ran 23:33–23:54, zero 401/429/errors, avg 3.70 s. No smoke run afterwards (benchmark-day budget rule).
- Next: v11 next weekend (HANDOFF §0). The guided Vendor Risk walkthrough is still open.

---

# Session Log — 2026-10-12 ("Using it for real, the tool gets audited too")

**Outcome:** no code changed. Two things happened:

1. **The owner settled the three open benchmark decisions** by taking the recommendation on each.
   All three are queued as separate variables after v10/v11: **v12** removes the v6
   exact-wording triggers (expect #16/#19/#49 to drop: their passes were inflated by design), **v13**
   re-extracts the damaged GDPR PDF and re-ingests, **v14** adds the "list only what the mapping
   lists" instruction. Each still needs its own draft and EXECUTE. See HANDOFF.
2. **First guided, owner-driven use of the Vendor Risk terminal on a realistic audit task** (owner
   clicks, Claude guides; the task is tracked in the owner's private workspace). It created a fictional
   cloud-hosting vendor with one API egress flow and recorded a verdict on all 11 applicable
   stages. Notes still to be added next session. **Eleven findings about the app itself** were
   logged privately, each checked against code or data before logging. Those relevant to this repo:
   - **Smoke tests pollute dev:** the 2026-10-04 dev smoke run (`GRC_TEST_BASE=:8001`) left 3
     "SmokeTest Vendor" vendors and their integrations in the dev register.
   - **Risk tier ignores direction and transfer method**, and "volume per transfer" can't describe a
     hosting provider. A host holding all production PII tiers as MEDIUM unless a regulated keyword
     matches (`compute_risk_tier`, `tprm.py:186`).
   - **`REGULATED_KEYWORDS` has 4 entries** (hipaa/phi/gdpr/pci): CCPA, US state breach laws, GLBA
     are not recognised.
   - **No contract/DPA/certification fields on `Vendor`** (name + email only), even though stage 13
     asks for exactly that evidence.
   - **Intake can't be edited or withdrawn** (no PUT/PATCH/DELETE). A wrong intake answer forced a
     duplicate "(corrected)" integration; the erroneous one remains.
   - **Vendor chips go stale after a create.** `/tprm/vendors` isn't refreshed, so the chip showed
     MEDIUM while the DB held CRITICAL, i.e. the screen understated risk.
   - **Pass/Gap accept empty notes**: only N/A requires a justification (`tprm.py:448`).
   - Cosmetic: header hardcodes `v2.5.0-STABLE` (project is 1.5.0); the "Universal Time" clock shows
     local time; the session ID falls back to `USR_ANONYMOUS_…` while logged in.

**Agreed fix order (owner, 2026-10-12): build only after the walkthrough finishes**, so the
assessment isn't split across two rule sets: (1) quick wins: vendor refresh, version source, UTC
clock, username, smoke tests refuse dev unless overridden and clean up; (2) contract/certification
tracking on the vendor (ISO 27001 5.20 clause checklist); (3) inherent-risk rating redesign
(access type, total data, operational criticality, regulations from a checklist; analyst can
raise with a reason, lowering needs a second approver); (4) versioned corrections ("withdrawn:
entered in error", never delete). Each is draft-first.

---

# Session Log — 2026-10-04 ("Three of four, and one invented item")

**Outcome:** v9 ran clean and measured Golden Mapping — **#4 and #26 fixed and correct, #12
complete plus one invented item, #18 still failing** (list right, explanations refused). PII
redaction then went live on dev and was verified end to end. Report:
`docs/reports/RAG_Benchmark_Report_v9.md`.

## v9

Pre-flight: the other Groq-org project's spend $0.00 (before and after), RPD 999/1000, readiness
4/4. Detached 11:02:50 → ~11:24, 50/50, 0 errors, two re-logins. Legacy 94% (47/50), graded 98%.
**One variable verified, not assumed:** the dev image was built 2026-09-27 20:07 — after the mapping
commit, before the PII commit (no Presidio inside) — and its `golden_mappings.json` is
byte-identical to the repo's.

**Reading the answers changed the headline again** (as on v8): #12's list carries an item that
isn't in ISO/IEC 27001:2022 — checked against the official booklet's clause 5.2 text — and isn't in
the mapping either; #18's mapping fixed the list, but the query asks to *explain*, and seven
explanations were refused. The partial-refusal rule that fails #18 is the deliberate 2026-08-05
scorer fix; left as is.

**Grader finding:** patterns use spaces, answers hyphenate (`internal‑audit`). Re-grading v1–v9
with hyphens flattened changes one detail and **no grade, ever**. Drafted
`Grader_Hyphen_refactor.md`.

**Corrections made during the session, before they reached a doc:** the hyphen cause was first
stated as "the special hyphen" (the grader already normalises that; the space is the cause); #18 was
first called a scorer problem (it is the intended rule); a "~50k tokens left" estimate was a guess
(Groq has no TPD header) and was withdrawn.

## PII redaction → dev

Rebuild ~10 min (pip cache evicted). test_pii 21/21 in the dev container; live chat with made-up
PII → three redactions, `audit_logs` placeholders only. Smoke **43/44 twice** — "Chat generation"
hit a Groq tokens-per-minute 429: the smoke test's `active-auditor` run and its chat check share a
minute. First diagnosis on the re-run said "no 429" — the log window searched was too short; the
full log shows the same 429. Not a PII fault (the standalone chat passed through redaction).

## Later the same day — Efosa's decisions, all executed

Efosa chose: descriptions for #18; the grader route for #12 (Claude's view: right first step — the
grader measures; telling the model to list only mapped items is the cure, kept as a later
variable); the hyphen fix and smoke pacing. Four changes, each drafted, approved, verified:
`Grader_Hyphen_refactor.md` (no grade changed anywhere), `Grader_Unsupported_Items_refactor.md`
(prototyped over v1–v9 first: one true catch, one paraphrase allowed, no false alarms; v9 graded
49 → 48, report corrected with strikethrough), `Golden_Mapping_OWASP_Descriptions_refactor.md`
(descriptions from the official PDF, two of Claude's own wording slips caught against the pages;
fires on #18 only), `Smoke_TPM_Pacing_refactor.md` (dev smoke 44/44). README gained a PII line.
pytest 71 + 1 skipped. A last test-stack smoke run hit the Groq **daily** cap (199,708 / 200,000
used) — today is spent; re-check on a fresh day.

**Tooling lesson (twice):** inline scripts passed through Git Bash heredocs lost backslashes — once
turning a regex `\b` into a literal backspace character in `rag_grading.py`, which would have
silently broken the SoA pattern. Caught by inspecting raw bytes; fixed via script files. A
whole-file `json.dumps` rewrite also reformatted unrelated entries; reverted and redone as a
targeted edit (+5/−1). Check diffs and raw bytes after scripted edits.

## Next

HANDOFF §0: **v10 next weekend** (one variable: the OWASP descriptions), then v11 = remove three
personal files, re-ingest, benchmark.

---

# Session Log — 2026-09-28/29 ("Privacy before the next benchmark") — *backfilled 2026-10-04*

*Not written at the time; reconstructed on 2026-10-04 from the commits (`bc98eb6`…`1c18214`), this
project's `HANDOFF.md`, and the PII refactor's execution record. Facts only, no new claims.*

- **2026-09-28 — v9 deferred; Groq org confirmed shared** (`bc98eb6`). One ~90-token probe per key
  showed `mufasa_backend` (a separate project) and this one share a Groq organization, so a
  benchmark needs that project's AI analysis paused. ~176k tokens left that day: too tight.
- **2026-09-28 — PII redaction drafted** (`78a1cfc`, `PII_Redaction_refactor.md`): redact personal
  data locally before a question reaches Groq or the immutable `audit_logs`. Groq Services Agreement
  §4.2 prohibits training on inputs/outputs; the owner chose not to rely on that alone.
- **2026-09-29 — Groq Zero Data Retention enabled org-wide** by the owner; v9 scheduled for the
  weekend of 3/4 Oct (`1dbd57e`).
- **2026-09-29 — repo hygiene:** MIT licence + third-party-material / advisory-use note (`7198277`);
  README unit-test count 50 → 65 (`9d93a11`); personal, non-GRC references removed from public docs
  and redacted from archived reports (`add49fc`, `8e45c31`, `916ebd0`, `2c22ee8`,
  `docs/reports/REDACTIONS.md`). Three personal files are queued to leave the corpus after v9
  (HANDOFF 0b).
- **2026-09-29 — PII redaction EXECUTED on the test stack** (`1c18214`): Presidio + spaCy `lg`,
  fails closed (503). `test_pii` 21/21, all 50 benchmark questions unchanged, pytest 65, smoke 44/44,
  live check stored placeholders only. Read-only scan of the dev `audit_logs`: no real personal data
  ever stored (one false positive, "warmup"). **Dev deploy held until after v9.**

---

# Session Log — 2026-09-27 ("v8 lands at 92% — and the scorer is caught lying in both directions")

**Outcome:** the clean v8 benchmark ran to completion on the third attempt: **92.0% (46/50), 0
system errors, avg 3.76 s**. Reading the actual answers of every flipped query, rather than the
summary, showed the headline is not what it looks like in two places. Scorer fix is now first.

## The run

Pre-flight verified, not assumed: token-refresh code read at source (`_Token`, 401 retry), dev
stack 4/4 ready, Groq probe HTTP 200 with 999/1000 RPD. Launched detached 11:20:19. Passed query
36 (the point both earlier attempts died by) at 11:35; the harness re-authenticated twice on its
own. Finished 11:41:40 — ~21 min, not the ~32 planned, because real latency (median 3.56 s) is a
fraction of v7's 16.86 s. That settles the "was v7 throttled?" question for good: it was.

## The Groq-org gate, finally checked

The handoff had carried "other stacks on this machine might call Groq — never checked" since
09-25. Checked: only `mufasa_backend` (besides this project's two backends) has a Groq variable. Its
key is **different** from this project's (SHA-256 fingerprint compared, keys never printed); whether
it is the same Groq *organization* cannot be told from here. Efosa confirmed it idle.

## What the spot-check found

| Query | v7 → v8 | Reading |
| --- | --- | --- |
| #6 CSF tiers | ❌ → ✅ | real gain, stable across all three v8 attempts, answer correct |
| #12 ISO 27001 mandatory docs | ❌ → ✅ | **wrong** — claims one mandatory document; scorer can't see it |
| #4 GOVERN outcomes | ❌ → ✅ | **variance** — refused in both partials; answer omits GOVERN 3 and 6 |
| #26 GDPR principles | ✅ → ❌ | enumeration weakness, as diagnosed 09-26 |
| #36 CSF ↔ ISO gap | ✅ → ❌ | correct refusal |

Zero-source answers went from 3 (v7) to **0**. Net: 92% means *answered without refusing*; a
strict correctness count on the checked queries is ~45, and 43 answers remain ungraded.

**The lesson for every future run:** the summary number would have been reported as "+2, curation
confirmed" without reading seven answers. Reading them took minutes and changed the queue.

## Docs corrected

`RAG_Benchmark_Report_v8.md` written. README ("42% → 90%" + "fresh benchmark pending" → "42% →
92%" with the scorer caveat), `CLAUDE.md` header, `MEMORY.md` (stacked 90%-until-v8 qualifiers
collapsed into the v8 fact), `HANDOFF.md` rewritten clean, `task.md` v8 item closed.

## Later the same day — the scorer fix, and what it found in v7

Efosa chose the scorer over a study-material review as the next priority (it protects a public claim,
costs zero tokens). Drafted `Benchmark_Grading_refactor.md` from a prototype run against every
archive first; he green-lit it ("do the score work"). Parts A–D shipped as `047cbc0`: seven grades,
closed-list completeness checks for the 8 queries with official answers, expected refusals
for #36/#50 tagged with the corpus they hold for, and a zero-token rescoring script. pytest 50 → 65.

**The prototype found a bigger problem than the one it was built for.** Checking a suspicious
v7 #39 "0/4" by reading the answer: it was `"I encountered an error processing your request."`,
scored ANSWERED. v7 has three — #35, #39, #45 — the same three the v7 report called "zero-source
answers, possible hallucinations". The engine-failure check that catches that string was added
2026-08-17, after v7 was scored, and never applied backwards. v7 was 42/50 with 3 engine errors:
invalid by the project's own rule. Correcting the v7 record is Part E — held for its own approval.

Two grader bugs caught before shipping, both by reading real answers rather than trusting output:
the model's `U+202F` narrow space ("Lessons Learned") defeated a keyword match, and the v7
error strings needed the engine-failure check re-applied to stored text. Both are now unit tests.

## Evening — Golden Mapping for the enumeration queries, drafted and executed

Drafted data-only entries for #4, #18, #26 after testing triggers at zero tokens in-container with
the app's own embedding model. First-round triggers failed (GOVERN falsely matched #1/#2/#16;
OWASP missed its own query) — iterated, disclosed. **Efosa then asked me to confirm the ISO 27001
standard wasn't in the corpus — it was.** `ISO 27001-2022 BookLet.pdf` is the official standard;
my first check had searched filenames and never opened it. #12 added back (paraphrased clause
references — copyrighted standard, public repo). Also found: the official GDPR PDF's text layer is
broken ("purpose" appears 0× intact, 261× as "pur pose") — revises the 09-26 diagnosis of #26.
*(Corrected 2026-12-13: those counts came from pypdf 6.5.0, not the index's 4.0.1; the index has
"purpose" intact, and the damage is on other words. `GDPR_Text_Layer_refactor.md` §1.2.)*

Executed on "Execute": +101 lines to `golden_mappings.json`, backend rebuilt, pytest 65/65. The live
matcher fires each new entry only on its own query; untouched rewordings 6/8 (two misses reported,
not patched). Pre-existing: the v6 EU AI Act entries misfire on #17 and #21. v9 measures it next.

## Parallel, outside this project

Started a review of private study material (tracked in the workspace's own local docs, not in this
repo). Installed `faster-whisper` in an isolated venv (`~/.venvs/whisper`) for transcribing course
videos; the
model download is blocked at network level (`huggingface.co` connection-reset; PyPI fine). Efosa
will fetch the model manually when back at the PC.

---

# Session Log — 2026-09-26 ("The budget was never the problem — the JWT was")

**Outcome:** the public README was corrected (six stale claims, three of which broke setup), the
v8 run was attempted again on a full budget and **truncated at 39/50 by an expired JWT — not a
rate limit**, and two more defects were fixed: the token expiry itself, and a hole in the previous
night's durability fix that its own passing tests had missed. **A clean v8 still has not run.**

## The public README was advertising a provider this project left six weeks ago

Started as a two-word fix for the 44% → 42% baseline. It was six corrections, and three of them
meant **nobody following the README could run the project**:

| Claim | Reality |
|---|---|
| Backend uses **Gemini 2.5 Flash** | Groq `openai/gpt-oss-120b` since 2026-08-13 |
| Prerequisite: **Google AI API key** | needs a Groq key |
| Setup: set **`GOOGLE_API_KEY`** | must be `GROQ_API_KEY` |
| `cd backend && python backend/tests/smoke_test.py` | that path cannot resolve from `backend/` |
| **27/27** smoke tests | 44/44 (27/27 was the April baseline) |
| RAG **44% → 90%** | 42% → 90%; 44 was the pre-correction score of the same run |

Verified against the code before changing anything (`rag.py:13` imports `ChatGroq`, `config.py:28`
states `GOOGLE_API_KEY` survives only for parked diagnostic scripts). Pushed as `9d29c2b`.

A portfolio repo whose headline claim is rigorous evidence-checking should not have a front page
contradicting its own code — and this is the artifact visitors and claude.ai actually read.

## The v8 attempt — and the diagnosis that mattered more than the result

Budget had fully refilled (999/1000 RPD). Every gate green, index confirmed byte-exact at
26,300,973 = 17,123 chunks. Launched detached with `-u` per the new procedure.

**Both of last night's fixes worked immediately and visibly:** progress appeared live in
`bench_run.log`, and `rag_benchmark_results.json` existed with 2 queries saved within 45 seconds.

It aborted at query 39/50. **The cause was not Groq:**

| Evidence | Value |
|---|---|
| `LOGIN_SUCCESS` → first `Invalid or expired token` | **15m 24s** |
| `JWT_EXPIRE_MINUTES` | **15** |
| Failures | queries 37, 38, 39 — exactly 22 s apart (the pacing gap) |
| Labelled | `ERROR (401)` — the scorer was honest |
| Latency on those | **0.02–0.03 s**, rejected at auth, **zero Groq tokens spent** |
| Groq probe immediately after | **HTTP 200**, 964/1000 remaining |

The harness logs in **once** and reuses that token for a **32-minute** run. It was always going to
die around query 36.

**This is the same root cause as last night's durability bug in a different disguise.** The
2026-09-21 pacing change took the run from ~3 minutes to ~32 and broke **two** independent
time-bound assumptions, neither visible in the diff that caused them:

1. *"results only need saving at the end"* — fixed 2026-09-25
2. *"one login is enough"* — fixed today

**Corollary: the 2026-09-25 run was doomed regardless.** It was killed externally at 14m26s,
**34 seconds** short of the same expiry. It would have started 401-ing at query ~35 either way.
That night's budget was never going to produce a complete run.

## The finding that changes the corpus picture

36 usable results (the three 401s produced no answer). Same-subset against v7 on those 36:

| | v7 | Today |
|---|---|---|
| Answered | 32/36 (88.9%) | **32/36 (88.9%)** |

**Dead even.** And there are now **four** flips, not three:

| # | Query | Change |
|---|---|---|
| #6 | NIST CSF 2.0 tiers | INSUFFICIENT_DATA → **ANSWERED** |
| #12 | ISO 27001 mandatory documentation | INSUFFICIENT_DATA → **ANSWERED** |
| #26 | Seven GDPR principles | ANSWERED → **INSUFFICIENT_DATA** |
| **#36** | **NIST CSF ↔ ISO 27001 gap assessment** | ANSWERED → **INSUFFICIENT_DATA** |

**#36 is new** — the 2026-09-25 partial stopped at query 33 and never reached it. So the curation
reads as **net zero, not +1**: two enumeration gains traded for two content losses. That is a
direct caution for the queued corpus authority review — **removing documents is not free**, and
the evidence now says it costs roughly what it gains.

Archived as `rag_benchmark_results.v8_PARTIAL_jwt_expiry_2026-09-26.json`, `valid: false`,
`accuracy_percentage: null`.

## Two fixes EXECUTED — both verified at zero Groq cost

**`Benchmark_TokenRefresh_refactor.md`** — a self-refreshing token (10-minute ceiling under a
15-minute expiry) plus re-auth-and-retry on any 401. Re-authentication is a local DB call, so the
fix costs nothing to run. **13/13 checks**, including a stubbed 401 that now scores on its retry
instead of as a failure. Also corrected `invalid_reason`, which reported *"3 engine failure(s)"*
for three HTTP 401s — the per-query labels were right, but the summary line asserted a cause that
was false.

**Raising `JWT_EXPIRE_MINUTES` was considered and rejected.** 15 minutes is a sound posture; the
*harness* was wrong to assume one login covers a 32-minute job.

### The correction that matters most: last night's fix shipped with a hole

Reading the real 39/50 output showed `complete: true` and **`accuracy_percentage: 64.0`** — a
citable-looking number on a run that never finished. `complete` was taken from the caller, where
it means "the script reached the end", and an aborted run reaches the end too via `break`.

So the exact artifact `Benchmark_Durability_refactor.md` exists to prevent is what it produced.
Only `valid: false` stood in the way. Fixed: `_save()` now requires **coverage** as well —
`complete` and `accuracy_percentage` are emitted only when `len(results) == total`. Re-verified
against a stub reproducing the 39/50 abort exactly (11/11).

**The lesson is about verification, not code.** Last night's 21 checks all passed and proved
nothing about this case, because they exercised a clean run and a mid-run snapshot but never an
*aborted* one — the single failure mode the refactor was written for. Stub coverage that omits the
case under discussion is worse than no coverage, because it produces confidence.

## Addendum, same day — the regressions were diagnosed, and it reverses the conclusion above

Done at zero token cost from `audit_logs`, which stores retrieved sources per query. Full write-up:
`docs/reports/Curation_Regression_Diagnosis_2026-09-26.md`.

**The curation was correct and should stand. Do not restore `Notes from Study +.pdf`.** The
"break-even" reading recorded earlier in this entry is superseded:

- **#6, #12 — real gains.** Under v7 the actual standard `NIST CSF 2.0 (CSWP 29).pdf` was **never
  retrieved** for #6; `Notes from Study +.pdf` and `B0DF8Z5HTT.pdf` occupied its slots. #12 had a
  byte-identical duplicate burning a second slot. Secondary material was out-competing primary
  standards — the corpus authority review's premise, now demonstrated.
- **#26 — exposed, not caused.** `GDPR_Regulation_Text.pdf` is live, indexed, and retrieved for
  three sibling GDPR queries that all answer. It simply loses to checklists on an enumeration
  query; the study notes had masked that with a tidy summary list. **#26 becomes a Golden Mapping
  target.**
- **#36 — an improvement scored as a loss.** No CSF↔ISO crosswalk exists in the corpus (zero
  `27001` hits in the CSF paper). v7 "answered" by extrapolating a generic gap-analysis
  methodology into a framework-specific table its own sources did not support. Today's refusal is
  correct. Needs an authoritative crosswalk, not code.

**The most consequential consequence:** the binary scorer cannot distinguish a correct refusal
from a failure, and that single mis-score is the entire reason the curation read as break-even.
Long filed as "not urgent"; it has now distorted a real decision, and is promoted in `HANDOFF.md`.

**Method note, third session running.** A conclusion I reported with confidence — "the curation is
break-even" — did not survive the first real check. It was an inference from a score delta,
reported as a finding, when the score itself was the thing that needed auditing. The pattern holds:
the number was right, what it *meant* was not.

## Next session

1. **Clean v8 on a fresh budget.** Both known blockers are closed. Watch query 36 — the point both
   previous attempts died at or before. No corpus change needed first; the diagnosis settled that.
2. **Golden Mapping** targets are **#4, #18, #26** — confirm against the real v8 before building.
3. **Acquire a NIST CSF ↔ ISO 27001 crosswalk** (NIST Informative References) for #36. Corpus
   acquisition, not a code fix.
4. **Fix the scorer's refusal blindness** — score a well-formed `INSUFFICIENT_DATA` as its own
   category rather than folding it in with failures.
5. Decide **A/B/C** on audit-write failure (from 2026-09-25, still open).

---

# Session Log — 2026-09-25 ("The benchmark died at query 33; the audit trail brought it back")

**Outcome:** the v8 run was attempted and killed externally at query 33 of 50, writing nothing —
then recovered in full from `audit_logs` at zero token cost. Two real defects found and fixed, both
EXECUTED and verified without spending a Groq token. **A clean v8 still has not run** and now needs
a fresh day's budget.

## Pre-flight was checked, not assumed — and it caught a decoy

Everything the handoff asked for, verified rather than trusted:

| Gate | Result |
|---|---|
| Dev stack | backend/db/backup healthy (`grc-frontend` "unhealthy" is the known loopback quirk) |
| `/readiness` | 4/4 green — DB, index verified, Groq key + model available, JWT active |
| Groq budget | **999/1000** RPD remaining — org essentially idle |
| Correct index loaded | proved by byte arithmetic, below |

**The repo's own `faiss_index/` directory is a decoy.** It is dated **2026-04-11** and the
containerised stack never reads it — the live index lives in the `grc-faiss` Docker volume at
`/app/faiss_index`, dated 2026-09-21 17:14 (the re-ingest). Anyone eyeballing the repo folder would
conclude the index had not been touched since April and be badly wrong.

The live index was confirmed to be the curated one **without running anything**: a FAISS flat index
is linear in vector count at 384 dims × 4 bytes, so

```
17,123 chunks × 1,536 + 45 byte header = 26,300,973 bytes   <- exactly the live file size
17,498 chunks × 1,536 + 45 byte header = 26,876,973 bytes   <- exactly the archived Aug-17 file
```

Both match to the byte. The container is definitively serving the 148-file / 17,123-chunk corpus.

## What killed it — not what the docs predicted

The run started 16:45:36 local, completed **33 queries** (20:46:09 → 20:59:43 UTC), and the process
died at 21:00:02 UTC, 19 seconds into a 22-second pacing sleep.

| Observation | Evidence |
|---|---|
| All 33 returned HTTP 200 | backend log, zero non-200s |
| **Zero** 429s | the documented failure mode did **not** occur |
| **Zero** engine failures | re-scored from `audit_logs`: 0 errors in 32 rows |
| Container never restarted | `StartedAt` 2026-09-23, `ExitCode 0`, `OOMKilled false` |
| Nothing written | no `rag_benchmark_results*.json` anywhere on the filesystem |

**The run was perfectly healthy when it died.** Every failure mode the codebase had been hardened
against — TPM throttling, TPD exhaustion, a dead engine, the scorer counting errors as passes —
behaved correctly or never triggered. The thing that actually cost a day was none of them: the
script wrote its results **once, after the loop**, so an interruption discarded everything.

Cost: Groq RPD went 999 → 967 across the window; adjusting for the bucket refilling ~11.7 requests,
the run consumed roughly **43 Groq calls for 33 queries** — about 10 internal retries from
`ChatGroq(max_retries=2)`. Call it **100,000–130,000 tokens, half to two-thirds of the
organization-wide daily budget, for no file.**

**Pacing caused this indirectly and nobody priced it in.** The 2026-09-21 pacing fix took the run
from ~3 minutes to ~32 — widening the interruption window **tenfold** — without anyone revisiting
the write strategy. The fix was correct; its consequence was not anticipated.

## The recovery — the audit trail held everything

`audit_logs` persists query, response, context and sources for every `/chat` interaction. The run
window held **32 rows for 33 requests**, and re-scoring them with `rag_benchmark.py`'s **own**
scorer (imported, not reimplemented) reconstructed the run for **zero tokens**.

Archived as `docs/reports/rag_benchmark_results.v8_PARTIAL_recovered_2026-09-25.json`, deliberately
written so it cannot be miscited: `valid: false`, `complete: false`,
**`accuracy_percentage: null`**, plus a `provenance` block stating what it is and is not.

**This is not a v8.** 32 of 50 queries; #34–#50 never ran. The only figure here worth reading is
the same-subset comparison, which *is* like-for-like:

| | v7 (Aug-17 corpus) | Recovered (curated corpus) |
|---|---|---|
| Same 32 query ids | 28/32 — 87.5% | **29/32 — 90.6%** |
| Engine errors | — | 0 |

## Three findings, each worth more than the run would have been

**1. Two of the four Golden Mapping targets fixed themselves.** `HANDOFF.md` item 2 queues Golden
Mapping as "the highest-value lever on RAG accuracy," aimed at enumeration queries **#4, #6, #12,
#18**. The corpus curation alone resolved two of them, with no query-time work:

| # | Query | v7 → recovered |
|---|---|---|
| **#6** | NIST CSF 2.0 Tier 1–4 implementation levels | INSUFFICIENT_DATA → **ANSWERED** |
| **#12** | ISO 27001 mandatory documentation | INSUFFICIENT_DATA → **ANSWERED** |
| **#26** | Seven core principles of GDPR | ANSWERED → **INSUFFICIENT_DATA** |

#4 and #18 still refuse. **Golden Mapping may now be a two-query problem, not four** — re-scope it
against a real v8 before building anything.

**2. #26 is a regression the curation caused.** One of the five documents removed on 2026-09-21 was
evidently carrying the GDPR principles. This is the cost side of the curation and the first
evidence that it was not purely additive. Investigate *after* v8 confirms it persists — diagnosing
against a partial reading would be premature.

**3. The v7 latency question is answered.** Inter-row deltas were ~25.5 s against 22 s pacing,
implying **~3.5 s** request latency versus v7's 16.86 s average. `HANDOFF.md` carried "establish
whether v7's latency was free-tier rate limiting (not yet proven a model property)" as an open
item. **It was throttling.** Recorded as a strong observation, not a measurement — latency is not
stored in `audit_logs`, so this is derived from timestamps.

## A real defect in the audit trail — found by accident

One query of 33 logged:

```
ERROR  Audit logging failed
  error: (asyncpg) CharacterNotInRepertoireError:
         invalid byte sequence for encoding "UTF8": 0x00
```

Query #13, *"How does ISO 27001:2022 address cloud security controls?"* — **answered normally,
HTTP 200, and no audit record written at all.** PostgreSQL `text` columns cannot represent `0x00`;
PDF extraction emits NULs routinely; `context` concatenates ~10 raw chunks so it is the exposed
field. The `except Exception` correctly kept the user request alive but converted a data-integrity
failure into a log line nobody reads.

Verified rather than inferred: **32 audit rows against 33 `/chat` requests** — exactly one missing,
matching exactly one error. On a platform whose headline claim is database-enforced immutable audit
trails, immutability was never the weak point; **capture** was. It is also the reason query #13 is
the single unrecoverable result from tonight.

## Both fixes EXECUTED and verified — zero Groq tokens

**`Benchmark_Durability_refactor.md`** — `backend/tests/rag_benchmark.py` now saves after every
query, flushes progress output, and marks any run that ends early as invalid by construction
(`len(results) == total` added to the validity test). A partial file carries
`accuracy_percentage: null` so it can never be read as a measurement. **21/21 checks pass** against
a stubbed `/chat`: incremental writes, a simulated kill at query 6 leaving exactly 5 saved results,
a clean 50-query run, and all seven v1–v7 archives still parsing with unchanged accuracy figures.

**`AuditLog_NulByte_refactor.md`** — `_pg_safe()` strips NULs before the INSERT and logs a
`WARNING` with per-field removal counts, so the trail discloses its own alterations instead of
silently changing them. **11/11 unit checks pass** against the real source (NULs stripped, unicode
and other control characters preserved, clean text untouched, no warning on the normal path).

**Deliberately deferred, needs a decision:** the `except Exception` still swallows unknown audit
failures. Three options are laid out in the draft — keep as-is (A), return `audit_logged: false` in
the response (B), fail closed (C). **B recommended**, matching this codebase's established honesty
pattern (`interview_sim.py`'s `grading_failed`, the ComplianceTerminal relabel). Not applied; it is
a response-schema change and deserves its own draft rather than riding along on a two-line fix.

## What I got wrong this session

**Justified skipping a pre-flight query with reasoning that only covered half the risk.** The
argument was that the 3-consecutive-error abort guard caps the damage from a dead engine, so a
~3,000-token probe was not worth it. True as far as it goes — but the guard protects against a
*failing* engine and does nothing for an *interrupted* one, and interruption is what actually
happened. The single end-of-run write was visible in the script when I read it and I did not flag
it. The pre-flight was never the weak point.

**Nearly reported a query artifact as a finding.** A `now() - interval '45 minutes'` window against
a run that had finished 56 minutes earlier returned "0 audit rows tonight," which looked like total
audit failure. Caught by checking `max(timestamp)` against `now()` before saying anything. Same
class of error as the four from 2026-09-21: an inference about to be stated as an observation.

## Environment note, not verified

`docker ps` shows several other stacks running on this machine (`mufasa_*`, `gravity_backend`,
`optionterminal-governor`, `uts-*`). Groq limits are **organization-wide**, so if any of those call
Groq they draw from the same 200,000/day budget. **Not checked** — flagged only because the
"confirm no other project needs tokens today" gate is hard to satisfy honestly without knowing.
Worth establishing once, since it affects every future benchmark day.

## Next session

1. **Clean v8, fresh budget, run detached** — `Start-Process` with `-u`, per
   `Benchmark_Durability_refactor.md`. An interruption now costs one query, not the day.
2. Re-scope **Golden Mapping** against the real v8 — likely #4 and #18 only.
3. Investigate **#26**'s regression once v8 confirms it.
4. Decide **A/B/C** on audit-write failure; draft B if chosen.

---

# Session Log — 2026-09-21 ("The index caught up with the curation, and three of my own claims didn't survive")

**Outcome:** the corpus curation from 2026-08-18 is finally *in* the index, and the benchmark that
was supposed to follow it was deliberately postponed — correctly, on evidence gathered during the
session rather than on the plan we started with.

**What was actually wrong, and it wasn't what the handoff said.** The handoff's top priority was
"run a clean v8 benchmark first." Verifying the preconditions instead of trusting them turned up
something nobody had recorded: the 2026-08-18 curation pass — 22 PDFs moved into
`GRC_Analyst/Excluded Docs/` — had never been applied, because no re-ingest had happened since.
The index was still the Aug-17 build. Benchmarking first would have measured a corpus state the
user had already abandoned, then required a second full day's token budget to measure the one he
actually wanted. So the sequence was inverted: re-ingest first (free — embeddings are local
HuggingFace, no Groq tokens), benchmark after.

**Three claims I made during this session did not survive checking, and the user asked for the
re-check that caught the third.** Recorded because the pattern matters more than the individual
errors — all three were inferences from partial evidence, stated with more confidence than the
evidence supported:

1. **"There's a bug pulling excluded documents back in."** `ingest_documents()` does use a
   recursive `**/*.pdf` glob that would have done exactly that — but it is **dead code, called from
   nowhere**. The live path is `initialize_index` (wired to `/ingest`), which uses a flat
   `os.listdir`. The exclusion method works. Worth knowing the dead function is a trap if anyone
   ever wires it up.
2. **"22 excluded documents are sitting in the index."** Only **5** were. The other 17 predated the
   Aug-17 ingest. Verified by unpickling the FAISS docstore and diffing source basenames against
   the live corpus, rather than reasoning from directory mtimes as I had been.
3. **"The documented 200k tokens/day figure is stale — the real limit is per-minute."** Wrong, and
   the most consequential of the three. Groq enforces **30 RPM · 1,000 RPD · 8,000 TPM · 200,000
   TPD** simultaneously; it simply **returns no TPD header**, and I treated that absence as
   evidence the limit did not exist. The draft I had written would have **deleted accurate TPD
   advice** from the benchmark's own failure message. Corrected in place with the original left
   struck through, per this project's standing correction convention.

**The correction produced a better finding than the error did.** `Benchmark_Scorer_Honesty_refactor.md`
claimed "queries #11–50 all returned 429." Counting the archive directly: 32 engine errors (that
headline is right), but **8 queries after #11 succeeded** (#12–16, #18, #19, #32), with unbroken
failure only from #33. That pattern is explained by *both* limits binding at different timescales —
TPM throttling causing intermittent failure from #11, TPD exhaustion causing permanent failure
from #33 onward. Neither limit alone fits the data. Also newly recorded: **Groq scopes limits to the
organization, not the API key or project**, so the user's other projects spend the same 200,000/day
and extra keys don't help.

**The re-ingest.** Archived the old index first (43 MB → `GRC Inspector/_archive/`, outside this
repo deliberately: a differently-named copy *inside* it would not have matched the `faiss_index/`
ignore rule). Result: **153 files/17,498 chunks → 148 files/17,123 chunks.** The −375 delta matched
the pre-run prediction exactly. Verified bidirectionally — zero `Excluded Docs` leakage, nothing in
the corpus missing from the index. Of the five dropped documents, four are secondary/marketing
material and one is a **byte-identical duplicate** (MD5 match) of a file still present; that
duplicate was load-bearing for query #37, whose support the surviving twin preserves. Manifest
re-signed, readiness green, no corrupted-file skips. **Timing: 2,191 s (36.5 min), not the ~11 min
the docs promised** — my 30-minute watcher timed out just short of the finish.

**Postponed, deliberately.** The benchmark was not run: the user confirmed other projects were
actively consuming the shared Groq budget. `HANDOFF.md` §0 carries the full staged procedure, and
the user set the run as **first priority for the next session** (recorded at the top of this
`task.md` and at the workspace level).

**Pacing change EXECUTED later the same session** (`Benchmark_Pacing_refactor.md`, commit
`96502f1`): configurable inter-query delay (22 s default, `GRC_BENCH_PACING`), `pacing_seconds`
recorded in the results JSON, `latency` left request-only for comparability with v1–v7, and the
invalid-run message expanded so the failure *shape* names the limit. No automatic retry —
`/chat` returns HTTP 200 with a generic error string, so a retry cannot distinguish a rate limit
from a real fault and could mask one. Verified without spending tokens.

**Then a fourth error surfaced — in the fix itself.** Asked to re-verify the day's work, the
pacing value turned out to rest on a *guessed* 3,500–4,500 tokens/query. That guess was
load-bearing: too low, and 22 s would have been insufficient and the fix would have failed
silently on benchmark day. Re-derived from the v7 archive (50 real answers, avg 1,707 chars, max
5,455) plus the fixed request parts: **~3,073 tokens typical, ~4,010 worst case.** The guess was
high, so 22 s holds — but by luck, not method. The same pass produced two findings that were
missed earlier: a full run costs **154,000–200,500 tokens, 77–100% of the entire
organization-wide daily budget** (so the "no other projects today" gate is load-bearing, not
advice), and `ChatGroq` is configured `max_retries=2`, meaning a throttled query can fire three
calls — which partly explains how v8 burned the daily cap as fast as it did. Commit `affc2b7`.

**Standing rule adopted as a result.** Four errors in one session, all the same shape: an
inference reported with the confidence of an observation. The user named it directly —
*"mistakes and assumptions that could have been detrimental to this workspace."* Two were serious:
calling an accurate handoff figure "drift" in a workspace whose governance model is built on
catching drift, and a draft that would have **deleted correct operational guidance** from a public
repo. Recorded in this assistant's memory as `verify-before-claiming`: trace before naming a bug,
count from the artifact rather than inferring from timestamps, treat absence of evidence as a
prompt to look harder, default to "the doc was right when written," never delete a documented fact
(strike through with a dated note instead), and label confidence explicitly.

**Net state:** the index and the corpus agree for the first time since 2026-08-18, and the citable
90.0% (v7) figure now describes a superseded corpus — flagged everywhere it's quoted rather than
silently left standing.

---

# Session Log — 2026-09-18 (Close-out catch-up: the 2026-08-21 reorg was never logged)

**Outcome:** found and fixed a real instance of this project's own documented failure mode — a
session that did real work but skipped the close-out ritual, leaving cold-start docs pointing at
paths that no longer existed.

**What happened:** commit `bd0fa34` (2026-08-21) reorganized the repo root into
`docs/{reports,architecture,refactors,roadmaps,session-logs}`, moving `MEMORY.md`, `SESSION.md`,
`task.md`, and `HANDOFF.md` out of the root into `docs/session-logs/`, and fixed a stale 86% RAG
figure in `README.md`. That session never wrote a `SESSION.md` entry for itself, never updated
`HANDOFF.md`'s date or added a note about the move, and left root `CLAUDE.md`'s "Cold-start order"
line pointing at `MEMORY.md`/`SESSION.md`/`task.md` with no path — i.e. still implying root, which
is now wrong (`README.md`'s own file-structure section, by contrast, already had the correct
`docs/session-logs/` path). No code or working state was affected — `git log` confirms `bd0fa34` is
still the tip, one month later, tree clean, fully pushed — this was pure doc drift, not lost work.

**Fixed this session:** this entry (closing the gap directly); `CLAUDE.md`'s cold-start pointer now
says `docs/session-logs/`; `HANDOFF.md`'s date line and content reviewed and confirmed still
accurate (nothing shipped between 2026-08-21 and today) with a note added recording the gap and
that it's now closed.

**Caught via:** the parent `GRC Inspector` workspace's own anti-drift rule ("verify before
trusting — spot-check, don't just read") — the user asked to review how the previous session's
close-out went, which surfaced this on inspection rather than assumption.

---

# Session Log — 2026-08-18 ("The Interview Simulator, and What It's Actually Grading")

**Outcome:** a new module shipped — the TPRM Interview Simulator — and the strongest evidence it
works isn't the test count, it's a screenshot of it correctly failing a bad answer.

**Where this came from:** the user surfaced a "GRC Analyst Agent" blueprint from an earlier
claude.ai conversation that had never been recorded in this project's doc chain (several
proposed modules, including a TPRM practice simulator). Two decisions confirmed before any code:
build the TPRM simulator first, and build it *inside*
`GRC_Command_Center` rather than as a standalone project, reusing the existing stack instead of
the blueprint's proposed OpenRouter/Crawl4AI one.

**The reuse argument turned out to be the actual finding.** The blueprint assumed synthesizing
mock-interview content from scratch. This project already had it: the 26 seeded TPRM stages carry
real `guidance`/`review_questions`/`evidence_to_collect`, and `Meridian Cloud Storage` (seeded for
the 2026-08-13 dogfooding pass) is a real mock vendor with real open GAP stages. Tier 1's whole
design is assembling already-verified platform capability into a new surface, not building new
infrastructure — see `Interview_Simulator_Roadmap.md` for the full "why this is smaller than it
looks" case, drafted and EXECUTE-approved before any code (per `GOVERNANCE.md` §4.A).

**Built:** `backend/core/interview_sim.py` (new router + two tables, mirrors `tprm.py`'s pattern of
keeping its own models local rather than in shared `models.py`), a new `INTERVIEW_RUN` capability,
`InterviewSimTerminal.jsx`. Session length genuinely varies by real data rather than a fixed
question count — vendor-scoped sessions use however many GAP/IN_REVIEW stages a vendor actually
has open; method-scoped sessions reuse `create_integration`'s own `applies_to_methods` filtering.
Grading is a live Groq call (same bounded client config as `rag.py`) with an explicit
`grading_failed` state — a failed call is surfaced honestly, never turned into a fabricated score.
That design choice was deliberate from the start, not a fix found later: this project has a real,
repeated history (the Groq-outage incident, ExecutiveTerminal's fixture KPIs) of a failure state
quietly reporting as a clean result, and this module was built to not repeat it.

**Verification, and why the screenshot matters more than the numbers:** smoke 44/44 (no
regression), full pytest 50/50 (38 prior + 12 new — kept deliberately LLM-call-frugal, only one
test in the new file actually hits the live Groq grading endpoint, given the documented shared
200k-token/day budget). A Playwright browser pass came back 9/9, zero console errors, zero failed
requests — but the number that actually proves the feature *works as intended*, not just that it
runs without crashing, is that an intentionally weak, off-topic test answer was graded **5/100**
across all three rubric dimensions with specific, non-generic feedback naming exactly what was
missing. A grader that gives everything a high score would still pass all 9 browser checks; this
one doesn't, which is the whole point.

**Committed and pushed** (`0e60631`) — draft → EXECUTE → verify → commit → push, same loop as
every other change in this project.

**Separately, the same session:** documentation work outside this repository (a doc-chain
standardization pass in the parent workspace). It is recorded in that parent workspace's own `SESSION.md`/`CLAUDE.md`, not duplicated here — this
project's own state didn't change as a result of that pass beyond what's recorded above.

---

# Session Log — 2026-08-17d ("The Corpus Refresh, and a Fake 96%")

**Outcome:** the user ran a full corpus curation pass, and the measurement of it exposed the same
defect class for the third time in one day.

**The corpus work (user-led, and it was the right call).** He proposed manually cleaning the corpus
and wanting "original standardized documents". Auditing what was actually there validated that hard
(`Corpus_Audit_2026-08-17.md`): **90 MB of the corpus yielded zero retrievable text** — image/carousel
exports that look healthy in a file listing and are invisible to RAG. The sharpest case: a file named
`ISO_27001_2022_the_significance_of_Clause_4.pdf`, clearly added to serve benchmark query #14,
contributing nothing. Eleven more files were text-starved (50-300 chars/page) and benchmark queries
pointed straight at several. And several "framework" files turned out to be commentary — `Nist Csf
2.0.pdf` was a third-party **audit checklist**, which directly explained why #6 had always failed
("names the tiers but never defines them").

Ran it as a gated procedure (`Corpus_Refresh_Runbook.md`): remove the provably useless first, stage
downloads in `_incoming/`, **validate at the gate before admission** (valid PDF, `%%EOF`, >300
chars/page, and page 1 confirming it is the publication not a summary), retire superseded files only
once their replacement is in, then one ingest. 12 files admitted — NIST CSF 2.0 (CSWP 29), SP 800-61
r2+r3, SP 800-171r3, the GDPR regulation text, AICPA Trust Services Criteria, IIA Three Lines Model,
PCI DSS 4.0.1, CMMC, ENISA NIS2 guidance and both EU Implementing Regulation parts. Net across the
session: **158 → 153 files, 684 MB → 460 MB**, but **chunks went UP (17,088 → 17,498)** — dense text
replacing images. Two useful catches along the way: `B0DF8Z5HTT.pdf` was a 45 MB CompTIA Security+
textbook hiding behind a meaningless filename, and NIST now ships 800-61r2 with a **withdrawn**
notice, so it was renamed to carry that status into any citation.

**Then the measurement lied.** v8 reported **96.0% (48/50)** — the best score ever recorded. It was
false. Groq's free tier caps at **200,000 tokens/day**; the run exhausted it at query #11 ("Used
199,902") and every subsequent query returned `429`. `/chat` returns **HTTP 200 with the error in the
body**, so the scorer's `status_code == 200` passed and the 44-character error string satisfied
`len(answer) > 20` → **ANSWERED**. 32 errors were scored as correct.

**This is the same defect class found and fixed twice earlier the same day** — `active-auditor`
reporting "4/4 substantiated" from four failed queries, and `smoke_test.py` reporting 43/43 through a
total outage. Both were fixed hours before; the benchmark was not checked. Every instance asks *"is
there a response?"* instead of *"is the response real?"*

Fixed (`Benchmark_Scorer_Honesty_refactor.md`): engine failures checked first and scored ERROR, three
consecutive failures abort the run, any run with an error is stamped `"valid": false` with a
DO-NOT-QUOTE banner, and the script **exits non-zero**. **Verified by reproducing the failure first**
— using the bogus-model trick so it consumed zero tokens — where the old code gave 96%, the new code
aborts after 3 queries and exits 1.

**What is and isn't known now.** The corpus refresh is done, verified and sound. Its *measurement does
not exist*: **v7's 90% remains the current figure**, the contaminated archive is quarantined as
`rag_benchmark_results.v8_INVALID_rate_limited.json`, and a clean v8 is the first task next session.
The only salvageable signal is queries #1-10: **9/10 vs v7's 8/10 with #6 recovered** — confirmed
independently by a live query citing the new CSF document. #4 still fails, exactly as predicted, since
it is the enumeration/chunking problem that corpus curation was never going to fix.

**A useful side-effect:** this confirms v7's unproven latency hypothesis. The 6.6s → 16.86s
"regression" was throttling as the token budget depleted, not a slower model. And it establishes a
hard operational constraint: **one benchmark run per day, and running it can take the app's AI
features down for the rest of that day.**

---

# Session Log — 2026-08-17c ("The Benchmark That Found the Engine Was Dead")

**Outcome:** Set out to run the oldest open item — re-run `rag_benchmark.py` against Groq. The
benchmark never got started: the warmup query came back empty, and the investigation turned up that
**the core RAG engine had been dead for up to four days.** Groq retired
`llama-3.3-70b-versatile` (404 `model_not_found` on every call) sometime after the 2026-08-13
migration verified it working. The user later confirmed Groq had sent advance notice naming
`openai/gpt-oss-120b` as the successor — so the outage was *foreseeable*, and the real failure is
that nothing in the system noticed.

**Four independent checks reported green through a total outage:** `/readiness` said "ready" (it only
checked a key string existed), `smoke_test.py` reported 43/43 twice today (its `/chat` check asserted
only that the fields `response` and `sources` were *present* — an error string and `[]` satisfied it),
`pytest` doesn't cover `/chat`, and worst of all **`active-auditor` returned "NIST AI RMF Audit
Complete — 4/4 core functions substantiated from corpus, severity LOW"** from four failed queries,
because its severity logic only counts a function unsubstantiated when the answer contains
`INSUFFICIENT_DATA` — and an error string contains no such marker. A GRC tool issuing a favourable
audit opinion from a dead engine. Same class as the fabricated Executive KPIs fixed hours earlier,
except generated at runtime rather than hardcoded.

**Fixed all four, plus a fifth found by testing.** Model swapped to `openai/gpt-oss-120b` — chosen by
running four candidates against the module's *own* `PRODUCTION_PROMPT_TEMPLATE` on both scored
behaviours, before knowing Groq had designated it; the two agreed independently. Model id now lives in
one place (`GROQ_MODEL` in `core/rag.py`) so `/readiness` validates the same string the chain uses.
`/readiness` now resolves that model against Groq's live model list. The smoke test now fails on the
generic error string or zero sources. `active-auditor` returns `status: "error"` with an explicit "no
audit conclusion is available" message. **The fifth:** the negative test revealed `/run-agent` decided
success by looking for an `"error"` *key*, so my handler's `status: "error"` still recorded
`COMPLETED` — Part D was honest in its payload and dishonest in its envelope. Caught only by running
the negative test instead of trusting the code.

**Every fix verified with a deliberate negative test** against a bogus model id (patched inside the
container, reverted by force-recreating from the image): readiness → `error` naming the model;
smoke → **43/44 with a precise diagnostic** where it previously reported all-green; agent → `failed`,
no severity, `AgentRun` row `FAILED` with the explanation. Then restored: **smoke 44/44** (the new
substance check is the +1), **pytest 38/38**, live `/chat` answering with real citations,
`active-auditor` back to its 31s baseline with 4 real sources.

**Then the original task finally ran — `RAG_Benchmark_Report_v7.md`, the first Groq-era measurement:
90.0% (45/50).** Against v6's Gemini-era 92% that is one query, comfortably inside noise. But the
failure set churned and the composition is the real story: #6/#50 still fail (both have documented
non-model root causes — a good sign the diagnosis was right), **#36 and #45 recovered** (#36 was a
confirmed Gemini *hallucination*, a quality win the number hides), and **#4/#12/#18 newly fail —
all three "list/enumerate" queries that refused despite successful retrieval.** `gpt-oss-120b` looks
stricter about completeness, which is arguably better auditor behaviour but costs points under a
binary scorer that cannot distinguish a correct refusal from a failure.

**Two things deliberately left as hypotheses, not conclusions:** the latency shift (6.6s → 16.86s
avg) is probably free-tier rate limiting, not the model — isolated calls ran 1.0-1.3s and the run's
first three queries took 3-5s before jumping to a 13-28s band; and three answers came back with
**zero retrieved sources** (#35/#39/#45), the signature of unguarded generation, which cannot be
classified because `validate_diagnostic.py`'s calibrated judge is *still Gemini-pinned and dead*.
That tooling gap has now blocked analysis twice.

**Most actionable follow-up:** #18 retrieves only **1 source** and refuses — on a document (OWASP Top
10 for LLMs 2025) that was added to the corpus *specifically to fix #18*. That reads as a retrieval
regression rather than model conservatism.

---

# Session Log — 2026-08-17b ("The Audit Before the Tests: Executive Was Serving Fiction")

**Outcome:** The user asked for automated screen tests, given that both 2026-08-16 bugs were
frontend-triggered and no frontend tests exist. **Pushed back on the ordering and the user accepted:**
writing tests against untested code encodes current behaviour as correct, and this codebase has a
documented history of fabricated data (ComplianceTerminal, Framework_Mappings, and the `stats: {running:
2}` default fixed hours earlier). Test-first here would have written
`expect(governancePosture).toBe('92.4%')` and cemented a fabrication as the expected contract. So:
audit first, fix, *then* tests.

Made the audit hypothesis-driven rather than open-ended — both prior bugs were the same class ("what
does this screen do with no data?") and the other four terminals had never been checked for it. Drove
all five as admin with every list endpoint intercepted to `[]`.

**The hypothesis came back clean.** All five render honest empty states, zero crashes, zero JS errors,
action controls reachable. The Ops deadlock was the only instance. A negative result worth recording.

**But it surfaced something larger on the way past: `ExecutiveTerminal` was serving `fixtures.json` as
live governance KPIs** — the last and largest instance of the exact class already fixed twice, on the
most stakeholder-facing screen in the app, with trend deltas ("+1.2% VS PRIOR PERIOD") implying a
historical baseline that exists nowhere in this system. `142 active users` against **3** real accounts.
8 open findings against 3 real gaps. 98% coverage. A fabricated AUG→JAN trend chart. Invented budget
figures including two `$450k`/`$120k` values hardcoded in the JSX. `UNIT_HEALTH: OPTIMAL` hardcoded.
`FISCAL_CONTEXT: Q3_FY2026` frozen (correct by luck in August, wrong from October). And `1M/3M/6M/YTD`
buttons with no `onClick` — the same defect as ComplianceTerminal's removed buttons. Roughly the top
two-thirds of the screen; the bottom third (identity audit, policy engine) always was genuinely real.

Fixed per the user's chosen approach, *wire what's real, label the rest* (`ExecutiveHonesty_refactor.md`):
the three footer metrics now compute from real state (unresolved TPRM gaps / policy `source_doc`
coverage / user count) via the established `_run_async` sync-bridge — using raw SQL for the gap count,
because `core.tprm` imports `core.database` and the ORM route would be circular. Four unbackable panels
got `Reference` badges with honest captions. `UNIT_HEALTH` now reads the real `/readiness` endpoint;
`FISCAL_CONTEXT` computes. Dead period buttons removed. **`policy_coverage` now honestly reads 0%** —
true, matching `policy-analyzer`'s independent finding, and deliberately not massaged.

**Verified:** new `backend/tests/test_executive.py` (**pytest 33 → 38**), **smoke 43/43**, **15/15**
browser checks with zero console errors, and an audit re-run showing no regression (Executive's button
count correctly 10 → 6).

**Three corrections from this session, all mine:**

- **A verification check gave a false pass.** `"READY" in page_text`, meant to prove `UNIT_HEALTH` was
  wired to real readiness, was satisfied by the unrelated `AUDIT_STATE` KPI card that also reads
  "READY" — while the tile actually rendered `--`. **A screenshot caught it, not the check.** This is
  the *second* false pass from whole-page text assertions in two days (the first nearly hid the
  evidence-notes data loss). Rewritten to read the specific DOM node. Lesson recorded in `MEMORY.md`:
  take screenshots even when checks are green.
- **That `--` then turned out to be correct behaviour**, not a bug — `/readiness` resolves after first
  paint, so the honest placeholder shows briefly before settling on `READY`. Confirmed by DOM dump and
  a cropped screenshot. The check now waits.
- **A scary rebuild failure was transient.** Compose reported `grc-backend is unhealthy / dependency
  failed to start` and never started the frontend; the backend logs showed a clean boot with health
  returning 200. Compose gave up before the healthcheck threshold. A second plain `up -d` fixed it.
  Consistent with the existing `MEMORY.md` warning about post-rebuild red herrings on this WSL2 setup.

**One addition beyond the approved draft, disclosed:** once four panels carry a `Reference` badge, the
three real footer metrics read as ambiguous by omission — added a counterpart green `Live` badge.
Three lines, serves the fix's purpose, called out rather than slipped in.

**Also noted honestly:** the audit re-run's Compliance row showed populated data rather than the empty
state, because the script arms interception after login and Compliance is the default landing terminal.
The original run did observe its genuine empty state; the re-run just didn't re-test that path.

**Next:** the component test harness (Vitest + React Testing Library, empty/render-state contracts for
all five terminals plus regressions for the three bugs fixed 2026-08-16/17) — now unblocked, and it will
assert the *corrected* Executive behaviour. It touches `package.json` and adds dev dependencies, so it
comes as its own draft.

---

# Session Log — 2026-08-16/17 ("Closing the UI Dogfooding Gap: Two Real Bugs, Both Fixed")

**Outcome:** Closed the open item the 2026-08-13 pass left behind — the browser/UI half of the
dogfooding ask. **First correction of the session: 2026-08-13's "no browser-automation tool was
available" was wrong.** The host's Python `playwright` package works with zero setup (Chromium 141);
nothing needed installing. Drove the real React UI as `admin` against the *same*
`Meridian Cloud Storage` data rather than throwaway records, having first confirmed the dataset was
intact (2 integrations, 21/3/2 pass/gap/N-A split, 3 acceptances, 2 evidence links) and dumped all 26
stage evidence notes to CSV *before* any mutating click.

**Two real bugs found, both invisible to the API-layer pass, both fixed and verified the same
session** (drafted per `GOVERNANCE.md` §4.A, EXECUTEd on approval):

1. **Stage evidence-notes wipe — silent data loss.** Clicking `pass`/`gap`/`review` on a stage
   destroyed that stage's `evidence_notes` and reassigned `reviewed_by`, with no warning or undo. The
   UI omits `evidence_notes` for those three statuses (only the N/A branch sets it), `JSON.stringify`
   drops the undefined key, and `tprm.py` assigned it unconditionally — so "field not sent" became
   "erase the audit rationale". Confirmed at the DB layer (notes 26 → 25 on one click) *and* as a
   user-visible symptom. Worth naming: `stage_responses` is not covered by the immutability triggers
   protecting `audit_logs`/`evidence_chain`/`risk_acceptances`, so the sign-off artifacts are
   append-only while the reasoning justifying them was overwritable. Fixed by gating on
   `payload.model_fields_set` (omission preserves, explicit null still clears) + a new pytest
   regression test. `StageNotes_Preservation_refactor.md`.
2. **Operations terminal deadlock.** `OpsTerminal.jsx`'s `!activeJob` early return sat *above* the
   **Run Agent** button — the only UI control that can create an agent run — so zero runs meant no way
   to start one, permanently. Reachable precisely *because* of legitimate recent work (Tier 4 hygiene
   + a restart left `agent_runs` genuinely empty). Fixed by scoping the empty state to the console
   pane. **The fix also had to remove a fabricated stats default** (`{running: 2, failed: 2}`, only
   recomputed when `jobs.length > 0`): invisible today *only because* the early return hid the header,
   so shipping the obvious fix alone would have displayed invented operational activity — the same
   class of dishonesty the ComplianceTerminal work existed to remove.
   `OpsTerminal_EmptyState_refactor.md`.

**Everything else passed:** zero console errors, zero failed requests, zero 4xx/5xx across every run.
CSV export downloads end-to-end from the browser (the control that previously carried a dead-auth-header
bug), the RISK ACCEPTED block renders with signer + expiry, evidence shows hash/uploader, tier badges
and N/A stages render correctly, and the 2026-08-06 panel-collapse fix still holds.
**Verification after the fixes:** smoke **43/43**, pytest **33/33** (was 32 — the new regression test),
plus a 16/16 browser pass. Meridian dataset diffed **byte-identical** to its pre-pass backup at the
end.

**Three method notes worth carrying forward, all self-corrections:**

- **A green check whose precondition never held is worse than a red one.** Run 1's "notes preserved"
  check *passed vacuously* — the UI CSS-uppercases text, so `inner_text()` returns `NOTES`, and the
  case-sensitive precondition was itself false. That green would have hidden the data-loss bug
  entirely. All 7 of run 1's "failures" were likewise script bugs, not app bugs.
- **A phantom bug, caught before reporting.** `api.post('\run-agent', …)` appeared to contain a `\r`
  escape that would break the endpoint. It doesn't — the file has a real forward slash (`U+002F`),
  verified by character codes *and* by watching the live request succeed. The search tool's output
  renders `/` as `\` in some content lines on this Windows setup (same artifact made
  `border-white/10` look like `border-white\10`). Verify that class of finding against raw bytes.
- **A planned verification step that had to change.** The Ops fix was meant to be verified against the
  isolated test stack (boots with zero runs), but `docker-compose.test.yml` has no frontend and
  `:3006` points at the dev backend; deleting the dev stack's `agent_runs` was correctly blocked as a
  destructive write. Substituted Playwright route-interception of `/ops/jobs` → `[]`, which isolates
  the frontend change and destroys nothing — arguably better, but a real deviation, so it's on the
  record in the refactor doc.

**Left deliberately:** `agent_runs` holds 3 real rows (seeded to break the deadlock, plus the runs the
verification created) — they keep Operations reachable, not test noise. **Still open:** no frontend
regression test for either bug (zero frontend component tests project-wide; both bugs this pass were
frontend-triggered, which is a fair argument the gap now costs something), and the UI still has no way
to *author* a stage note for pass/gap/review — read-only display, only the N/A prompt creates one, so
a browser-only analyst cannot write the rationale for a control they just passed. Needs a UI decision;
deliberately not bundled into a data-loss fix.

---

# Session Log — 2026-08-13 ("Committing a Half-Closed Session, a Genuine TPRM Dogfooding Pass, and a Forced LLM Migration")

**Outcome:** Picked up mid-stream from a prior session (2026-08-13) that had left work executed but
uncommitted — the working tree had two finished, verified refactors sitting as diffs: the
`Framework_Mappings` honesty caption and TPRM Tier 4 test-data hygiene (isolated test stack + dev-
stack reset). Investigated both diffs against their own `_refactor.md` docs (already marked EXECUTED
with verification detail) to confirm they matched what was claimed before committing anything — they
did, exactly. Committed as two commits (`6bb960f`, `56aaac1`), matching this repo's established
one-commit-per-refactor-doc convention. Then, with the dev stack confirmed clean (0 vendors/
integrations post-Tier-4-reset) and no strong pull toward a specific build, ran the standing
recommendation: a genuine dogfooding pass (see `MEMORY.md`'s "Project direction," open since
2026-08-06). No browser-automation tool was available this session, so it covered the backend API
surface only — real judgment-driven use of the same endpoints the frontend calls, not actual UI
clicking. **Zero application bugs found** — a real (negative) result, distinct from every prior pass,
which had each found at least one genuine bug.

## What happened, in order

1. **Investigated the 15-ish dirty working-tree items** the user flagged, rather than assuming they
   were safe to commit blind: read both untracked `_refactor.md` docs (`FrameworkMappings_Honesty_
   refactor.md`, `TPRM_Tier4_TestDataHygiene_refactor.md`), confirmed each already said `Status: ✅
   EXECUTED` with real verification numbers (Playwright 5/5, pytest 32/32, smoke 43/43), then diffed
   every changed file against what the docs claimed — `git diff` on `ComplianceTerminal.jsx` and all
   nine test files matched the docs' own diffs exactly, including a duplicate-import cleanup in
   `test_iam_08.py`. Checked `docker-compose.test.yml`'s default password fallback against
   `docker-compose-v2.yml`'s pre-existing convention before staging it, to rule out a new secret
   being introduced.
2. **Committed as two commits**, splitting `ComplianceTerminal.jsx`+doc from the nine test files+
   `docker-compose.test.yml`+doc (letting `MEMORY.md`/`task.md`'s combined diff ride with the larger
   TPRM Tier 4 commit, since splitting those two files' hunks precisely wasn't worth the friction for
   a same-day, same-session pair of changes).
3. **Confirmed dev stack state before proposing the dogfooding pass**: `docker compose ps` (all
   healthy), `/api/v1/readiness` (all green), direct `psql` count (0 vendors, 0 integrations) — not
   assumed from the Tier 4 doc's claim.
4. **Asked the user directly** how to source the dogfooding vendor (real vendor vs. realistic
   fictional vendor vs. user-driven browser walkthrough) rather than guessing — this is a judgment
   call about real-world exposure and time cost only the user could make. Chose: realistic fictional
   vendor, filled out with genuine reasoning.
5. **Read the actual TPRM module** (`core/tprm.py`, `data/seed_tprm_stages.py`) cold rather than
   working from memory of the roadmap docs, to get the real 13-stage egress/ingress question sets,
   endpoint payload shapes, RBAC capability names, and role hierarchy (`admin=3 > analyst=2 >
   viewer=1`) right.
6. **Wrote a one-off driver script** (`dogfood_tprm_pass.py`, kept in scratchpad, not committed —
   deliberately not a new permanent fixture generator, which would work against the same test-data-
   hygiene principle Tier 4 just fixed) that creates one vendor, **Meridian Cloud Storage**, with a
   CRITICAL-tier egress PII-backup integration and a LOW-tier ingress DR-test-return integration, and
   walks all 26 assessment stages with individually reasoned pass/gap/not_applicable judgments (not
   placeholder text) — 2 deliberate gaps on egress (manual SSH-key rotation; a 72hr vs. 24-48hr
   breach-notification mismatch), 1 gap + 2 genuine not-applicables on ingress. Also uploads 2
   evidence files, signs 3 risk acceptances, approves both integrations, and probes RBAC boundaries
   (unauthenticated, viewer, analyst) at each privileged step.
7. **Ran it against the real dev stack** (`localhost:8001`, not the new isolated test stack — the
   whole point is this is the app's first genuine non-test data). **61/61 checks passed.**
   Cross-checked beyond just trusting API responses: `docker logs grc-backend` showed only expected
   `Security Event` log lines (no swallowed exceptions), and a direct `psql` query confirmed the DB
   state matched exactly (26 stage responses split 21 pass / 3 gap / 2 not_applicable, 3 risk
   acceptances, 2 evidence links, vendor tier correctly recomputed to CRITICAL as the max across its
   two integrations).
8. **Documented the result** in `TPRM_Dogfooding_Pass_2026-08-13.md`, `task.md`, and `MEMORY.md`'s
   "Project direction" section — explicitly flagging what this pass does *not* cover (real browser/
   UI interaction — no automation tool was available this session) so a future session doesn't
   mistake "API-layer dogfooding passed clean" for "the dogfooding ask is fully satisfied." Also
   flagged Meridian's vendor data as real state now, not test noise, so a future Tier-4-style cleanup
   doesn't sweep it up by mistake.
9. **Ran the full boot-ritual verification** (`smoke_test.py` + `pytest`, both against the new
   isolated test stack) before committing the doc updates, as a sanity check — pytest came back
   32/32 clean, but smoke_test.py returned 28/34 with a cluster of 401s. Investigated rather than
   re-running blind: `docker logs grc-backend-test` showed the real cause was external, not a
   regression — `GOOGLE_API_KEY` hit a `403 PERMISSION_DENIED` and then the free-tier's
   20-requests/day `429 RESOURCE_EXHAUSTED` cap during the `active-auditor` RAG call, and with no
   fast-fail/circuit-breaker in `rag.py`'s retry loop, that single request stayed blocking the whole
   single-threaded backend for **~23 minutes** — long enough that the smoke test's own JWT expired
   mid-wait and cascaded into 401s on every subsequent check, including the TPRM vendor-creation
   check. Confirmed this wasn't a regression from anything committed this session (pytest's 32/32
   doesn't touch RAG at all; the dogfooding pass's 61/61 had already proven the TPRM/RBAC code path
   clean minutes earlier on the dev stack). Logged as a new `MEMORY.md` gotcha with an explicit open
   action item (check the Gemini project's billing/quota status) rather than silently patching
   `rag.py`'s retry behavior without being asked.
10. **User revealed the root cause directly**: they'd stopped paying for the Gemini API key — the
    `PERMISSION_DENIED`/quota issue wasn't transient, it was permanent. Asked what to use instead
    rather than guessing; recommended Groq's free tier (over local Ollama) as the lower-friction move
    most likely to hold the 92% RAG benchmark baseline, since `core/rag.py` already goes through
    LangChain's provider-agnostic chat-model interface — confirmed this via a cold read of `rag.py`
    before recommending, not assumed. User confirmed Groq.
11. **User asked whether to reuse an existing Groq key from a different project** — answered directly
    (dedicated key recommended: free-tier limits pool per-account either way, so a separate key buys
    clean usage attribution and independent revocation, not more quota) rather than treating it as
    obvious. User created a dedicated key and pasted it in chat.
12. **Migrated `core/rag.py`'s LLM call from `ChatGoogleGenerativeAI` to `ChatGroq`**
    (`llama-3.3-70b-versatile`), plus `requirements.txt`, `config.py`, `main.py`'s readiness/root-
    endpoint text, both `docker-compose*.yml` files, and `CLAUDE.md`'s architecture header. **Also
    closed the actual reliability gap from step 9, not just swapped providers**: added
    `max_retries=2, timeout=30` to the new client, since the old integration's total absence of any
    bound is what let one bad Gemini response block the backend for 23 minutes — bounding it now
    means no future provider's hiccup can reproduce that regardless of which API is behind it.
13. **A secret-hygiene mistake, caught and disclosed immediately**: a `grep` intended to check
    whether `.env` already had a `GROQ_API_KEY` line used `-n` (content) instead of `-c` (count) and
    printed the existing `GOOGLE_API_KEY` value into the transcript. Told the user directly in the
    same turn and recommended rotating that key in Google Cloud Console — practical risk was low
    (the key was already dead), but flagged rather than left unmentioned. Used `-c`-only checks and
    `sed`-based in-place edits for the rest of the `.env` work to avoid repeating it.
14. **Verified live, not just import-clean**: rebuilt both `grc-backend` and `grc-backend-test`
    images from the updated `requirements.txt`, confirmed `/api/v1/readiness` reports the Groq key as
    ready on both stacks, ran a real `/api/v1/chat` call that answered correctly with real corpus
    citations, then re-ran the full boot-ritual suite — **smoke 43/43** and **pytest 32/32**, both
    measurably *faster* than the failing-Gemini run from step 9 (pytest 76s vs. 108s). The specific
    `active-auditor` call that had blocked for ~23 minutes under the dying Gemini key completed in
    **~31 seconds** against Groq — back at the originally-documented baseline, confirming the block
    was the API key's failure mode, not something wrong with the architecture itself.
15. **Caught and fixed a dating mistake before committing**: had written "2026-08-14" throughout the
    new migration doc and doc updates, going purely off UTC timestamps in Docker logs without
    converting to local time. Checked directly (UTC 02:25 on the 14th converts to 22:25 EDT on the
    13th) — still the same calendar day this whole session has been dated. Renamed the doc file and
    corrected every reference before it could seed a future session's confusion, consistent with this
    workspace's own standing rule to convert relative/ambiguous dates to absolute ones and get them
    right the first time.
16. **Documented in `LLM_Groq_Migration_2026-08-13.md`, `task.md`, `MEMORY.md` (resolving the step-9
    gotcha rather than leaving it as an open action item), and `HANDOFF.md`** — including an explicit
    flag that the 92% RAG benchmark figure is now stale (measured against Gemini, not yet re-run
    against Groq) so a future session doesn't quote it as current without re-running
    `rag_benchmark.py` first.

---

# Session Log — 2026-08-06 ("TPRM, Execution Monitor UI, Agent Registry De-stubbing, and a Compliance-Grid Honesty Fix — Four Items, One Session")

**Outcome:** Picked "browser-verify TPRM's UI" off the post-TPRM pivot-point menu (recommended over
Execution Monitor UI, which needs design decisions before any code can be drafted). TPRM's four
Tier 2/3 surfaces (2.3 vendor rollup, 3.1 reassessment surfacing, 3.2 CSV export, 3.3 evidence
upload) had only ever been checked via API/curl/WS-client — never actually clicked through in a
real browser, despite the project's own history of finding real bugs (wrong WS token field, missing
auth header on an export button) exactly that way. Drove all four live via Playwright/Chromium
(no project-level run skill existed yet for this app, and `chromium-cli` wasn't on `PATH`, so used
Python's `playwright` package directly — already installed, browser binary launched clean). Found
one real bug (a stage detail panel that collapsed after every in-panel action); user chose to fix it
immediately rather than move on to Execution Monitor UI — drafted, EXECUTED, and regression-tested
it same day (see step 9 below). Then, same session, moved on to Execution Monitor UI itself: three
open scope decisions confirmed with the user, a full diff drafted and EXECUTED covering a new
`AgentRun` persistence layer, real audit logging, real WebSocket broadcasting, and a frontend
rewire — verified with smoke/pytest plus a two-tab Playwright regression proving genuine real-time
cross-tab updates (see steps 10-16 below). **Then, same session again**, moved on to a third item —
Agent Registry De-stubbing — scoped it cold (four decisions, all confirmed), drafted and EXECUTED
real logic for both stub handlers, and in the process of verifying it, caught and corrected two of
its own draft's estimates that turned out to be meaningfully wrong once actually measured (see
steps 17-24 below) — consistent with this whole session's pattern of not taking an estimate on
faith once the real system can just be asked. **User asked for one more before stopping, offered the
choice; picked `ComplianceTerminal.jsx`'s fixture-fake policy grid** over TPRM Tier 4 (which turned
out to be more architecturally loaded than expected — see step 25). Scoping it cold revealed the
problem was worse than the earlier flag suggested (misleading buttons doing something unrelated to
what they claimed, a fabricated incident log), and that genuine "de-stubbing" wasn't achievable (no
real infrastructure to wire to) — fixed via honesty instead (see steps 26-28).

## What happened, in order

1. **Boot-ritual verification first:** stack already up (20h+ uptime), smoke **42/42**, readiness
   all green. Noted in passing: 427 integrations / 434 vendors accumulated from repeated
   smoke/pytest runs — the existing Tier 4 test-data-hygiene item, not new.
2. **No project `run` skill existed for this app** — checked per the `run` skill's own instructions,
   found nothing. `chromium-cli` also wasn't installed. Fell back to Python's `playwright` package
   (present, browser binary launched successfully on the first try) rather than generating a whole
   new skill for a one-off verification pass.
3. **Wrote a Playwright driver** (`verify_tprm.py`, scratchpad) that logs in as admin, creates a
   throwaway vendor+integration, expands a stage, marks it `gap`, attaches a real evidence file,
   signs a risk acceptance, and exports the CSV — capturing a screenshot at every step plus all
   console errors and failed network requests.
4. **First run surfaced a real, previously-unknown UX bug immediately:** `VendorRiskTerminal.jsx`'s
   `openIntegration()` resets `expandedStage` to `null` on every call, and it's invoked after *every*
   stage-status button click (`updateStage`) and after signing a risk acceptance (`onSigned`) — so
   the detail panel collapses right after the action you just took, breaking the driver's
   `wait_for_selector` and, in real use, forcing an analyst to re-click after every single action in
   the module's core workflow (mark gap → attach evidence → sign acceptance). Not crash-causing, no
   console error — just a genuine papercut that only surfaced by actually clicking through, exactly
   the class of bug this pass was meant to find. **Not fixed** — flagged for a one-line fix
   (`setExpandedStage(stageId)` instead of `null` after refetch) whenever next in that file.
5. **Also discovered mid-script (not a bug, a UI default):** the "New Integration" modal's vendor
   field defaults to a `<select>` dropdown once ≥1 vendor exists (`newVendor` state initialized to
   `vendors.length === 0`) rather than the new-vendor text inputs — correct, intentional behavior,
   just had to toggle "+ New vendor" to reach a clean, identifiable test subject.
6. **All four features confirmed working end to end**, once the script accounted for both of the
   above: **zero console errors, zero failed network requests** across the full run.
   - **2.3 vendor rollup:** portfolio strip rendered all 435 real vendor chips, correct tier coloring.
   - **3.1 reassessment surfacing:** the WS-broadcast → refetch pipeline fired exactly as designed —
     6 GETs to `reassessments/due`/`acceptances/expiring` (1 initial mount + 2 broadcasting actions,
     each triggering 2 refetches) — though the badge itself wasn't visually confirmed on screen,
     since current data has 0 due/0 expiring (nothing in the corpus is old enough yet). Chose not to
     backdate database timestamps to force a visual (a heavier-handed test than this pass called
     for); the live network trace is sufficient evidence the mechanism itself works.
   - **3.2 CSV export:** real Chromium download, correct filename/auth/content, including the
     freshly-created test row in the Integrations section.
   - **3.3 evidence upload:** real file upload, evidence entry appeared with correct filename, size,
     hash prefix, and uploader.
7. **Pytest went 31/32 on the first re-run right after the browser session** — one `ReadTimeout` on
   `test_tprm_export_csv`. Didn't take it at face value: reran the single test in isolation (passed
   in 4.4s) and the full suite clean (**32/32** in 126s) — confirmed transient, not a regression.
   Reinforces the test-data-hygiene item as worth doing sooner given the dataset's now-real size.
8. **Updated `TPRM_Roadmap.md`, `task.md`, and this file** with the verification results and the one
   real finding.
9. **User chose to fix the panel-collapse bug before moving on to Execution Monitor UI.** Drafted
   `PanelCollapse_refactor.md` per GOVERNANCE §4.A draft-first (the fix touches production code, so
   the verification-only exemption didn't apply once actual changes were on the table). User replied
   EXECUTE. Applied exactly as drafted: `openIntegration` gained a `{ resetExpanded = true }` option;
   `updateStage` and `RiskAcceptanceModal`'s `onSigned` now pass `{ resetExpanded: false }`; the
   integration-list click keeps the default. Rebuilt `grc-frontend` only (frontend-only change, no
   schema risk). Smoke **42/42**, pytest **32/32** (one transient `ReadTimeout` on
   `test_tprm_export_csv` mid-verification, same pattern as earlier in the session — reran clean).
   Wrote a dedicated Playwright regression (`verify_panel_fix.py`, scratchpad) reproducing the exact
   original bug scenario end to end: mark a stage GAP → panel stays open, no re-click; sign a risk
   acceptance → panel stays open, "Risk Accepted" visible with no re-click; switch to a *different*
   integration → still correctly starts with no stage expanded. **7/7 checks passed, zero console
   errors.** One debugging detour along the way: the first regression-script attempt hit a false
   alarm (stage appeared not to update after marking GAP) that traced to the test's own 1-second
   blind sleep racing the async refetch, not a real bug — fixed the script to wait for the actual
   DOM update instead of a fixed delay, then confirmed clean. A second, unrelated flake (the "New
   Integration" modal's vendor-field default depends on whether the vendors list finished loading
   before the modal mounted) turned out to be pre-existing, harmless nondeterminism, not a
   regression — made the script tolerant of either starting state rather than "fixing" product code
   that wasn't the point of this pass.

10. **User chose to build the Execution Monitor UI next, same session.** Read
    `Execution_Monitor_UI_Roadmap.md` cold per its own instruction before assuming scope. Confirmed
    the one open factual question left in it (Decision #3 — does `run_agent_endpoint` currently
    audit-log?) by grepping the actual code: it called only `logger.info`, never
    `log_security_event`, unlike every other privileged action in the codebase — a real, confirmed
    gap. Presented all three of the roadmap's open decisions to the user with the roadmap's own
    recommendation on each; **all three recommended options confirmed** (build now, not sequenced
    after De-stubbing; stay synchronous; add audit logging).
11. **Drafted `ExecutionMonitor_refactor.md`** per GOVERNANCE §4.A, covering Tier 0+1+2 from the
    roadmap's recommended sequence (Tier 3 stays explicitly out of scope). Investigated actual
    current code before drafting rather than trusting the roadmap's claims verbatim — caught the
    roadmap itself citing a stray-backslash path bug in `api.js` that turned out not to exist in the
    current file (only the `agent_name`→`agent_id` field mismatch was real); corrected that in the
    draft rather than propagating it.
12. **User replied EXECUTE.** Applied across 7 files: new `AgentRun` model (`core/models.py`, plain
    string status column, not a SQLAlchemy Enum — sidesteps the ALTER-TYPE class of gotcha entirely
    for a new table); three new sync-bridge `AuditLogger` methods in `core/database.py`
    (`create_agent_run`/`finish_agent_run`/`list_agent_runs`, matching the existing `update_policy`
    pattern rather than `tprm.py`'s `Depends(get_db)` style, since `main.py` doesn't import that);
    `run_agent_endpoint` rewritten to persist + audit-log + broadcast `JOB_STATUS`; `GET /ops/jobs`
    repointed at the real table; `schemas.py` widened (`AgentResult.run_id`,
    `JobItem.result`/`.error`); `api.js`'s field-name fix; `OpsTerminal.jsx` rewired (real
    picker+trigger, real console rendering replacing the fabricated "SCANNING_RESOURCE"/
    "CRITICAL_THREAD_ABORT" text — which also fixed a latent bug found along the way: the old code
    checked `data.result.stdout`, a field neither stub handler has ever returned, so every prior
    manual trigger silently fell through to "No STDOUT received." regardless of the id/field bugs);
    `StatusBadge.jsx` gained a `PENDING` style. **Two corrections found only during implementation,
    not caught in drafting:** the draft claimed `main.py` already had `import json` — it didn't,
    added it; `core/database.py` also needed `import json` added (draft had this one right).
13. **Rebuilt both `grc-backend` and `grc-frontend`.** Backend booted clean, new `agent_runs` table
    created via the existing `create_all()` path with no errors. First smoke run came back 41/42:
    `/ops/jobs` moving from an always-3-rows fixture to real data meant a genuinely-empty list on a
    fresh boot with zero agent runs yet, breaking the old "≥1 item" assertion. Fixed by having the
    smoke test trigger a real `/run-agent` call first — this also gives direct smoke coverage of the
    new endpoint, not just a weakened assertion. Reran clean: **43/43**. Pytest: **32/32**, but ran
    noticeably slower (4m45s vs. the usual ~2min on the same 32 tests) — another data point for the
    Tier 4 test-data-hygiene item, not a regression from this session's changes.
14. **Manual curl verification:** triggered both real agents plus one deliberately-unregistered id;
    all three persisted correctly with real status/result/error, the unregistered one correctly
    403-equivalent-denied with a real error message stored. Confirmed Decision #3's actual point by
    reading `GET /admin/audit/security?event_type=AGENT_EXECUTE` directly — real audit rows exist,
    each correlated to its `run_id`.
15. **Two-tab Playwright regression** (`verify_exec_monitor.py`, scratchpad): tab 1 triggers a run
    via the new picker, tab 2 (already open, no manual action) picks it up live via the `JOB_STATUS`
    WebSocket broadcast. This is the actual "real-time monitor" claim the feature is named for, and
    it was the one thing curl alone couldn't prove. First attempt hit two script-only false alarms,
    both traced and fixed without touching product code: a hardcoded expected run-id collided with
    leftover rows from an earlier interrupted script run (fixed by capturing the real `run_id` from
    the actual API response instead of assuming a number), and a Playwright strict-mode ambiguity
    where "RUN_6" legitimately appeared in both a grid row and the console header text (fixed by
    scoping the locator to the grid column). Final run: **5/5 checks passed, zero console errors on
    either tab** — FAILED-row rendering, COMPLETED-row real result JSON, tab 1's own refresh, and
    tab 2's live WS-driven update all confirmed working.
16. **Updated `Execution_Monitor_UI_Roadmap.md`, `task.md`, `MEMORY.md`, `HANDOFF.md`, and this
    file** with the build results.

17. **User asked what to do next; recommended Agent Registry De-stubbing over TPRM Tier 4** — the
    Execution Monitor UI just built gives real infrastructure to show agent output in, but that
    output was still two hardcoded stub functions; wiring real logic in was judged the more
    compounding next step versus low-priority cleanup. User agreed, asked to start the scope.
18. **Investigated `core/agent.py` cold.** Found `rag_engine.query()` (the real pipeline behind
    `/chat`, 92% benchmark accuracy) as a natural substrate for `active-auditor` — but noted it's
    `async` while the handler/runner chain is sync, reopening Execution Monitor UI's own
    just-confirmed Decision #2 ("stay synchronous... handlers return in milliseconds"). Checked the
    real RBAC `Policy` table for `policy-analyzer` and found a genuine, immediately-defensible gap
    already sitting there: all 13 seeded policies have `source_doc: null`. **Separate discovery,
    explicitly flagged and not folded in:** `ComplianceTerminal.jsx`'s entire policy grid
    (`get_compliance_policies`) turned out to *also* be 100% static fixture data — same shape of
    problem `/ops/jobs` had before Execution Monitor UI, but on the primary compliance dashboard.
19. **Presented four scoping decisions** (what should each handler really do; sync-vs-async given
    RAG's real latency; whether new frontend input was needed) with recommendations on each,
    matching the pattern that worked for Execution Monitor UI. **All four recommended options
    confirmed:** fixed NIST AI RMF question set; real `Policy`-table gap analysis; stay synchronous;
    no new frontend input.
20. **Drafted `AgentRegistry_DeStubbing_refactor.md`.** Resolved the sync/async bridging question
    while drafting (not left as an open decision): converting `execute_agent` and both handlers to
    `async def` is safe, confirmed by checking `_run_async` (dedicated thread + fresh event loop —
    the same mechanism already proven this session by `create_agent_run`/`finish_agent_run`). Found
    a second caller the roadmap hadn't checked — `tests/security_audit.py`, a standalone diagnostic
    script that would have silently broken — and included its fix too.
21. **User said to EXECUTE if the timing trade-off still seemed worth it.** Judged sequential
    execution (not `asyncio.gather`) still correct — FAISS similarity search is documented in this
    codebase's own code as synchronous/CPU-bound, so concurrency would only partially help while
    adding shared-state risk to the lazy-loaded reranker, for a rate-limited admin-only action.
    Applied the diff across `core/agent.py`, `main.py`, and `tests/security_audit.py`. Rebuilt
    `grc-backend` (container took longer than usual to become responsive post-rebuild — confirmed
    via `docker stats` it was actively CPU-bound, not deadlocked; resolved on its own, logs were
    clean once startup actually began).
22. **First verification pass produced a real false alarm, traced honestly rather than shrugged
    off:** the smoke test's own `active-auditor` check failed with a 180s read timeout. Rather than
    assume a defect, isolated the variable — the failure coincided with a manual `curl` check run
    concurrently against the same backend. Re-ran the smoke test with nothing else hitting the
    backend: clean **43/43**. This also surfaced a real, worth-keeping architectural fact (not
    unique to the false alarm): `rag_engine.query()`'s FAISS/reranker work blocks the single event
    loop for its full duration, so *any* concurrent request queues behind an in-flight RAG-chaining
    call — confirmed directly by watching a login request stall behind an in-flight `active-auditor`
    run.
23. **Measured `active-auditor`'s real duration twice, isolated, to settle it precisely: ~43s both
    times (cold and warm).** The draft's ~16s estimate (based on the RAG benchmark's cited ~4s
    average latency) was simply too optimistic — this is the genuine steady-state cost of 4
    sequential real queries against this corpus, not a one-time model-load tax. Corrected the
    record in `AgentRegistry_DeStubbing_refactor.md`, `task.md`, `MEMORY.md`, and `HANDOFF.md` with
    the real number and the fuller blocking-scope finding, rather than letting the original,
    too-optimistic figure stand. Decision #3 ("stay synchronous") wasn't reversed — it was
    explicitly confirmed by the user and the code works correctly — but the number it was confirmed
    against was wrong, and that's now on the record accurately.
24. **Full verification, once run cleanly in isolation:** smoke 43/43, pytest 32/32 (back to its
    normal ~2min, confirming the earlier ~4m45s this session was dataset-growth variance, not
    related to this change), manual curl round-trips against both real agents plus a
    deliberately-unregistered id, `tests/security_audit.py` re-verified working inside the container
    (host Python lacks the RAG dependency stack; `backend/tests/` also isn't baked into the image —
    both now-documented gotchas, worked around with `docker cp` + `MSYS_NO_PATHCONV=1`; 3/4 cases
    pass, the 1 fail is a pre-existing stale test-case id unrelated to this change), and a Playwright
    browser pass triggering both real agents from the actual UI picker (7/7 checks, zero console
    errors) — confirming the real, high-quality NIST AI RMF findings (accurate answers, real source
    citations, correctly-computed severity) and real policy-gap output both render correctly.

25. **User asked for one more item before stopping, offered the choice.** Weighed TPRM Tier 4 against
    the flagged `ComplianceTerminal.jsx` fixture grid — investigated Tier 4 first and found its
    "small effort" label doesn't hold up: `RiskAcceptance` rows (and any `Integration` that has one)
    are protected by a DB-level immutability trigger blocking UPDATE/DELETE by design, so a naive
    "clean up old test data" fix would either fail outright or mean bypassing a security invariant
    this project deliberately built. Picked `ComplianceTerminal.jsx` instead — purely additive
    (make something honest instead of fake), no deletion risk, same shape as the day's other three
    fixes.
26. **Investigated `ComplianceTerminal.jsx` cold and found the problem was worse than originally
    flagged.** Its 5-policy grid is static fixture data representing *external infrastructure*
    controls (AWS S3 encryption, IAM MFA enforcement, etc.) — unlike TPRM/Execution Monitor/Agent
    Registry, there's no real system in this project to wire it to; building fake cloud-API
    integration would just swap one kind of fakeness for another. Worse: its `Update Policy`/
    `REMEDIATE_NOW` buttons both silently called `/ingest` (RAG re-indexing) regardless of which
    policy was selected — clicking "REMEDIATE_NOW" on the failed IAM MFA policy did nothing about
    MFA — and its evidence panel showed a hardcoded fake incident log ("Security policy threshold
    breach (Found: 644)") for any failed policy, static, never real.
27. **Presented this reframed finding to the user before drafting anything** — "de-stub it" wasn't
    achievable the way the other three were; the real choice was between honesty (relabel, stop the
    misleading buttons) and a bigger scope change (replace with a different real data source
    entirely). User confirmed the honest, smaller fix.
28. **Drafted and EXECUTED `ComplianceGrid_Honesty_refactor.md`** per GOVERNANCE §4.A: added a
    `REFERENCE_CATALOG` badge, removed both misleading buttons (replaced with a static "no live
    scan/remediate actions" note), replaced the fabricated incident log with an honest static
    explanation. Frontend-only, no backend/schema risk. Rebuilt `grc-frontend`, verified via
    Playwright: badge visible, old fake content confirmed gone, untouched functionality (search, CSV
    export, real data-structure view, framework mappings) still works — 10/10 checks, zero console
    errors.

## Where this leaves things

TPRM's entire roadmap (Tier 1+2+3) is now **fully built, browser-verified, and the one bug found in
that verification is fixed and regression-tested**. **RAG P3 Execution Monitor UI is now also fully
built and browser-verified**, the same session — all three of its open decisions confirmed, real
persistence + real audit logging + real cross-tab WebSocket updates proven live. **Agent Registry
De-stubbing is now also fully built and browser-verified, the same session again** — both handlers
do real work, with one important correction on the record: `active-auditor` genuinely costs ~43s of
full-backend blocking per run, not the ~16s/single-request framing its own draft estimated.
**`ComplianceTerminal.jsx`'s misleading "live scanning" UI is fixed too, the same session a fourth
time** — honest labeling in place of fake realism, since no real infrastructure exists to back
genuine compliance scanning here. Four substantial things shipped in one session, each following the
same discipline: investigate cold, surface what's actually true (even when it contradicts the
original framing or a prior estimate), present real decisions before drafting, verify for real
(smoke/pytest/curl/browser) rather than trust that code compiling means it works. Next session's
menu: **TPRM Tier 4** (test-data hygiene's real fix is likely a dedicated test schema, not a cleanup
script, given the immutability constraint found tonight — not yet fully investigated),
**`Framework_Mappings`' own separate fixture-fake data source** (same underlying issue as the policy
grid just fixed), or **revisiting `active-auditor`'s sync execution** with the now-accurate ~43s
number in hand (optional — not a defect, just worth a fresh look if it feels worse in practice than
it did on paper).

## Session close: a full assessment, and the durable direction it produced

After the four builds above, the user asked for a full professional assessment of the whole system
against real market GRC tools (Vanta/Drata/OneTrust-style continuous compliance automation,
ServiceNow/Archer-class enterprise GRC suites, ProcessUnity/Prevalent-class TPRM tools). Gave an
honest one: strong on domain modeling (TPRM's 13-stage lifecycle, DB-level immutability enforcement)
and on process discipline (draft-first governance, a doc trail that survives context resets, a
demonstrated pattern this session of finding and correcting real problems — including three of its
own draft estimates — rather than declaring victory on green tests); genuinely behind category
leaders on exactly the things that can't be fixed by writing better code alone (no real
infrastructure integration, no multi-tenancy/SSO, single-process architecture with the
full-backend-blocking issue found tonight, zero frontend tests). Also flagged that calling the two
registered agents "agentic" is a stretch against what that term now usually implies, though the
constrained zero-trust dispatch model is arguably the more defensible design choice for a
regulated-industry context regardless.

**User's response, now the durable framing for this project (also recorded in `MEMORY.md`):** this
is explicitly a progressive project — production is the eventual goal, not an imminent one, and the
gap list is already fully priced in, not new information. What the user wants before any real
production push is a genuine hands-on, rigorous personal-use pass — actual end-to-end workflows, not
the isolated feature-verification pattern used all session. That's the right thing to propose next
time the backlog runs dry or production comes up as a live topic, not a checklist to start closing
unprompted.

---

# Session Log — 2026-08-05 ("Golden Mapping Closes the EU AI Act Cluster; a Scorer Bug Traced Back Through Every Prior Run")

**Outcome:** Picked RAG P2 Golden Mapping off the post-TPRM pivot-point menu (over Judge
Calibration and Execution Monitor UI). Diagnosed the EU AI Act cluster (#16/#19/#49) against the
actual source PDF rather than trusting the v5 report's summary alone, drafted and EXECUTED a
query-time Golden Mapping layer, and closed all three targeted failures. A 4th flip in the same
benchmark run turned out to be a scorer artifact, not a real fix — asked to review it (and the PDF
defect) before committing anything, which led to tracing the exact same scorer bug back through
**every prior benchmark run this project has ever recorded** and correcting the whole historical
trajectory. Final, corrected number: **84.0% → 92.0%** (both the pre- and post-Golden-Mapping
figures moved down 2pts from what had been reported — see below, nothing about the retrieval work
itself changed).

## What happened, in order

1. **Boot-ritual verification first** (per HANDOFF.md instruction): stack was already up, readiness
   green, smoke 42/42, pytest 32/32 — matched docs exactly. Also found, incidentally, that
   `grc-frontend` has been reporting Docker-healthcheck "unhealthy" for its entire 40-hour uptime —
   traced to an IPv6/IPv4 loopback mismatch in the healthcheck itself (see MEMORY.md gotcha); the
   app is actually fine. Not fixed, just documented — out of scope for today's focus.
2. **Root-caused #16/#19/#49 against the real PDF**, not just the v5 report's one-line diagnosis:
   pulled actual extracted text from `EU AI ACT 2024_Doc.pdf` via `pypdf` to confirm exact article
   citations (Article 5 unacceptable risk, Article 6 high-risk, Article 50 limited-risk/
   transparency, Article 95 voluntary codes; Articles 51-56 GPAI/"general-purpose AI model" as the
   Act's actual term for what the benchmark calls "ChatGPT"; the open-source licence exemption
   clause). Also found, along the way, that this specific PDF's text extraction systematically
   injects spaces inside words (`"Ar ticle 9"`) — a real, previously undocumented corpus-quality
   defect, deliberately **not** fixed this session (bigger lever, would need re-extraction/
   re-ingestion of at least this file) — flagged in MEMORY.md as a future candidate.
3. **Drafted `Golden_Mapping_refactor.md`** per GOVERNANCE §4.A draft-first — before proposing a
   similarity threshold, actually ran the real `all-MiniLM-L6-v2` model (inside the running
   `grc-backend` container, read-only, `MSYS_NO_PATHCONV=1` needed for `docker cp`/`exec` on this
   Windows/Git-Bash setup — new gotcha, now in MEMORY.md) against all 50 benchmark queries to find
   the actual closest cross-framework false-positive risk (a NIST query at 0.648 cosine similarity)
   before picking 0.70 as the threshold — a data-backed number, not a guess.
4. **User replied EXECUTE.** Implemented: new `backend/data/golden_mappings.json` (3 hand-curated,
   source-cited entries), `rag.py` gained `_load_golden_mappings`/`_match_golden_mappings`
   (query-time cosine-similarity match against cached trigger-phrase embeddings, reusing the
   already-loaded embedding model — no new ML dependency). **One necessary deviation from the
   draft, found mid-implementation:** `RAGEngine` had no persistent `self.embeddings` attribute
   anywhere (every call site created its own local instance) — added a small `_get_embeddings()`
   cache rather than touch existing ingestion/query code paths, to keep blast radius additive-only.
   `numpy` promoted from transitive to declared dependency in `requirements.txt`.
5. **Rebuilt backend only** (no re-ingestion — this doesn't touch the FAISS index). Smoke **42/42**,
   pytest **32/32**, unchanged from pre-deploy baseline.
6. **Re-ran the full 50-query benchmark**, archived as `rag_benchmark_results.v6_golden_mapping.json`.
   Result: 94.0% raw (47/50). Verified the mechanism actually fired for #16/#19/#49 by reading the
   answer text itself — each one reproduces the curated `canonical_context` near-verbatim, not just
   a coincidental score flip. Zero regressions among the 43 previously-passing queries.
7. **Caught a 4th flip (#6, CSF tiers) that did NOT belong to this change:** Golden Mapping has no
   NIST CSF entry — reading the actual answer showed it's the same substantively-incomplete response
   v5 gave (Tier 1 only, explicit inline `INSUFFICIENT_DATA` for Tiers 2-4), just phrased so the
   literal string `INSUFFICIENT_DATA` no longer led the response — `rag_benchmark.py`'s scorer only
   checked `.startswith("INSUFFICIENT_DATA")`. Reported both numbers (94% raw / 92% attributable)
   rather than taking credit for what looked, at the time, like a one-off scorer quirk.
8. **User asked to review this and the PDF defect before committing anything.** Checking blast
   radius on the PDF issue first: confirmed via producer/creator metadata across all 158 corpus
   PDFs that `EU AI ACT 2024_Doc.pdf` is the **only** file with this producer — isolated, not
   systemic. Then, scanning every archived `rag_benchmark_results.v*.json` for the same
   `.startswith()` failure pattern found it wasn't a v6-only fluke: **v1 (#31, SOC 2), v2 (#6, CSF
   tiers), v3/v4/v5 (#35, Three Lines of Defense) all had exactly one identically-shaped false
   `ANSWERED`** — a real partial answer with an inline refusal for the unanswerable part. Every
   historical topline this project has ever reported (44/72/78/82/86/94%) had been inflated by one
   query, this whole time.
9. **User chose: fix the scorer + correct the old reports.** Changed `rag_benchmark.py`'s check to a
   substring match. Reclassified the affected entry in every archived JSON (plus the live
   `rag_benchmark_results.json`) with an added `_correction_note`/`_corrected_2026-08-05` field —
   nothing silently overwritten. Updated `RAG_Benchmark_Report.md` (v1), `_v2.md`, `_v3.md`, `_v5.md`,
   and `_v6.md` with correction callouts and the true numbers: **42/70/76/80/84/92%**. The trend and
   every inter-run delta (+28pts, re-ranker's +4 net) are exactly unchanged — only absolute values
   moved, each by one query.
10. **Found, initially left unfixed pending review:** re-checking v1's report against its own raw
    archive to correct the scorer bug's specific effect surfaced an unrelated problem — the report's
    category-breakdown table (NIST/ISO/EU AI Act/GDPR/etc.) didn't match the archive at all,
    independent of the startswith bug. Committed everything else first, then traced this
    specifically: confirmed it's not a category-scheme mismatch (`diagnose_rag.py`'s
    `get_expected_category()` uses identical id ranges to `rag_benchmark.py`'s comment blocks), and
    confirmed it's isolated to v1 only — v2's category table matches its own archive exactly on all
    7 rows; v3/v5 don't carry this table format at all. The errors in v1's table summed to exactly
    zero (which is why the grand total was still right despite 6 of 7 rows being wrong) — the
    signature of a table that was estimated to match a known total rather than computed. **User
    approved fixing it.** Corrected `RAG_Benchmark_Report.md` §2's table and §3's prose by direct
    computation from the archive (struck-through, not silently overwritten) — also caught two
    specific wrong claims in §3 along the way: Annex A.5.7 called a retrieval success when it was
    actually `INSUFFICIENT_DATA`, and the target-human-transparency EU AI Act query called a failure
    when it was actually `ANSWERED` (backwards).

## Judge Calibration (same session, picked up right after the above was committed)

Asked which RAG backlog item to pick up next; recommended Judge Calibration over Execution Monitor
UI, reasoning that this session's whole storyline was discovering the benchmark's own scoring layer
couldn't be trusted at face value — validating the LLM-judge layer was the natural continuation of
that same measurement-integrity thread. User agreed.

11. **Found the existing calibration data was badly stale before touching anything:**
    `diagnostic_results.v1_uncalibrated.json` / `validation_results.json` were both dated **May
    24** — from the original 44%-baseline diagnostic sprint, predating the entire July 18
    retrieval-tuning sprint and today's Golden Mapping work. That old file still called #16
    `HALLUCINATED` and #19 `REFUSED`, both now correctly `ANSWERED`. Only 4 queries are currently
    C1/C2 (down from 28) — asked the user whether to re-run the diagnostic pipeline fresh first
    (cost: several hundred LLM calls, real time) or just archive the stale data and stop. **User
    chose to re-run fresh.**
12. Archived the stale files via `git mv` (dated names, not deleted). `diagnose_rag.py` and
    `validate_diagnostic.py` import the RAG stack directly (not via HTTP) and need the full backend
    dependency set — neither the host Python nor the container has both the deps AND the test files
    together (`.dockerignore` excludes `backend/tests/` from the image by design, since
    smoke/benchmark tests hit the API over HTTP instead). Copied both scripts + the current
    `rag_benchmark_results.json` into the running `grc-backend` container to execute them where the
    dependencies actually live (same technique as the Golden Mapping threshold probe earlier).
13. **First `diagnose_rag.py` run died silently after 40/50 queries**, no error captured — likely
    the "Windows/WSL2 Docker Desktop network turbulence" pattern already in MEMORY.md. The script has
    no resume logic (confirmed by reading it) — patched a minimal checkpoint-resume into the
    container's working copy only (not the committed source), plus added `flush=True` /
    unbuffered mode after realizing the first attempt's apparent "silence" for 40 minutes was
    actually just Python's full-buffering-when-piped, not a hang — a poll-based Monitor reading the
    checkpoint JSON directly (bypassing stdout entirely) is what actually confirmed real progress.
    Resumed successfully from the checkpoint rather than repeating ~40 minutes of already-done work.
14. **Final diagnostic: 46 SUCCESS, 4 C1, 0 C2, 0 A, 0 B** — all 4 current failures (#6, #36, #45,
    #50) got the first-pass "C1" label. Ran `validate_diagnostic.py`'s second-stage judge on all 4,
    then pulled full evidence (retrieved chunks + relaxed-prompt responses) and formed an
    independent read before asking the user to render the actual human verdict per query (real
    calibration needs a human label, not another LLM's opinion standing in for one). **Found the
    first-pass discriminator has the exact same `.startswith("INSUFFICIENT_DATA")` bug already fixed
    in `rag_benchmark.py`'s scorer earlier this session** — same session, same bug class, second
    occurrence. It was wrong on #6, #36, and #50 (all mislabeled C1 when they're really A/B-gap or
    hallucination), right only on #45.
15. **User's human labels: 4/4 agreement with the second-stage "locked" judge, 1/4 with the
    first-pass discriminator.** Promoted the locked judge prompt to `v2_calibrated`. Published
    `JUDGE_CALIBRATION_v2.md` and `judge_calibration_v2.json` (the actual human-labeled set with
    full evidence/reasoning per query). Confirmed 4 queries is the *complete* current population for
    this judge, not an artificially small sample — it only ever runs on C1/C2 candidates in
    production, and there are only 4 of those today (down from 28 in May), because the retrieval
    work already fixed the rest.

## Things found and deliberately left unfixed (documented, not silently dropped)

- The PDF text-mangling defect (`"Ar ticle 9"`) — confirmed isolated to one corpus file, but fixing
  properly needs a new extraction dependency (`pdfplumber`/`PyMuPDF`, neither currently installed)
  plus re-ingestion. User chose to park this.
- `diagnose_rag.py`'s first-pass `.startswith()` discriminator bug (item 14 above) — same bug class
  as the already-fixed scorer, but low urgency since the calibrated second-stage judge is what real
  decisions should use.
- `diagnose_rag.py`'s missing resume-from-checkpoint logic — the fix used this session was ad-hoc
  (container-only, not committed to the tracked source).

## Execution Monitor UI — scoped cold, not implemented (same session, after agreeing to stop coding)

Asked whether to keep going or stop; agreed this was a natural stopping point for the RAG-quality
thread (Golden Mapping → scorer fix → historical correction → Judge Calibration is a complete arc).
User then asked for the next item to be scoped into a curated implementation plan so a future
session can start cold, rather than left as the one-line HANDOFF/task.md description it's had for
months.

Investigated the actual code fresh (agent registry, WS bus, DB models, `OpsTerminal.jsx`,
`useWebSocket.js`, `api.js`) instead of trusting the existing "frontend healthy, bus ready" framing
— which turned out to be wrong: the job grid is a static fixture that never updates, the
`JOB_STATUS` WS type it listens for is never broadcast anywhere in the backend, agent execution has
no persisted lifecycle at all (`execute_agent()` runs synchronously in-request, no job/run table
exists in `models.py`), and the "Run Agent" button has three independent bugs (bad URL, wrong field
name, references an unregistered agent id) making it non-functional today regardless of monitoring
scope. Published `Execution_Monitor_UI_Roadmap.md` — a TPRM-Tier-Roadmap-style scoping document
(tiers, what/why/where/depends-on, effort sizing) rather than a ready-to-EXECUTE diff, since real
design decisions need the user's input first: build the monitor before or after "Agent Registry
De-stubbing" (the other unchecked P3 item — building first means monitoring two hardcoded stub
responses faithfully in real time); keep execution synchronous or move to a real queue; whether
agent runs need audit-trail rigor like TPRM's immutable trail. Corrected `task.md`/`HANDOFF.md` to
point at this roadmap instead of repeating the stale "frontend healthy, bus ready" line.

**No code touched this part of the session** — investigation and planning only, per the user's
explicit request to prep for a cold start next time, not to start implementing now.

## Current deployed state

- RAG accuracy: **92%** (corrected; up from a corrected 84% baseline — see MEMORY.md's "Key
  numbers" for the full before/after table). Judge Calibration: **v2_calibrated**, 4/4 human
  agreement. TPRM unchanged (still fully complete per 2026-08-04). Smoke 42/42, pytest 32/32.
- New files: `backend/data/golden_mappings.json`, `judge_calibration_v2.json`,
  `JUDGE_CALIBRATION_v2.md`, `diagnostic_results.v2_calibrated.json`,
  `validation_results.v2_calibrated.json`. Modified: `backend/core/rag.py`,
  `backend/requirements.txt` (numpy declared), `backend/tests/rag_benchmark.py` (scorer fix), all
  6 `rag_benchmark_results.v*.json` archives + the live one, 5 `RAG_Benchmark_Report*.md` files.
  Archived (renamed via `git mv`, not deleted): the stale May-24 diagnostic/validation files.
- **Not browser-verified** — neither change this session has a UI surface (query-path and
  offline-diagnostic only), so N/A this time, unlike the outstanding TPRM UI-surface
  browser-verification gap (still open from 2026-08-04).

## Next session menu

1. **RAG P3 Execution Monitor UI** — **start with `Execution_Monitor_UI_Roadmap.md`**, not from
   scratch. Confirm the 3 open decisions with the user (sequencing vs. De-stubbing; sync vs async;
   audit-trail rigor), then draft the actual `_refactor.md` diff per GOVERNANCE §4.A.
2. **TPRM Tier 4** (opportunistic, still low-priority) / **browser-verify TPRM's UI surfaces**
   (still outstanding from 2026-08-04) — unchanged, not touched this session.
3. The EU AI Act PDF extraction defect — parked, not blocking; raise only if corpus/harness hygiene
   becomes a priority.
4. `diagnose_rag.py`'s first-pass discriminator bug + missing resume logic (items 14/13 above) —
   both real, both low-urgency, both easy fixes if anyone's back in that file.
5. The frontend Docker-healthcheck false-"unhealthy" (IPv6/IPv4 mismatch) — cosmetic only, fix is
   a one-line `HEALTHCHECK` change to `wget http://127.0.0.1:3006/` if ever worth doing.

---

# Session Log — 2026-08-03/04 ("Closing Out the TPRM Roadmap: Tier 2 → Tier 3, Start to Finish")

**Outcome:** Pushed the prior session's held-back commit, then executed and shipped the entire
remaining TPRM backlog in one continuous push — Tier 2's last item (2.3) and all three Tier 3
items (3.1, 3.2, 3.3). **The full TPRM roadmap (Tier 1 + Tier 2 + Tier 3) is now complete.** Found
and fixed three real, previously-undiscovered bugs along the way, none of them things this session
set out to look for.

## What happened, in order

1. **Pushed `f0bff91`** (Tier 1 + 2.4/2.1/2.2, held back at prior session's close).
2. **2.3 — Vendor-level risk rollup:** `_recompute_vendor_tier` (max-severity across a vendor's
   integrations) hooked into `create_integration` + both `approve_integration` paths. Frontend
   vendor-portfolio strip. Closes Tier 2.
3. **3.1 — Reassessment surfacing:** event-driven WebSocket broadcast (no backend scheduler exists
   in this repo, and none was added — confirmed with the user rather than assumed) nudges
   connected terminals to re-fetch `/reassessments/due` + `/acceptances/expiring`. Header badge +
   expandable panel. **Bug found:** `OpsTerminal.jsx`'s WebSocket had never actually connected —
   `user?.access_token` doesn't exist on the auth context; the real token lives in `api.js`'s
   private `tokenStore`. Fixed via a new `api.getAccessToken()`.
4. **3.2 — CSV assessment export:** `GET /tprm/export`, three-section CSV mirroring
   `/compliance/export`'s pattern. **Bug found:** that same `/compliance/export`'s existing
   "Export CSV Report" button used `window.location.href`, which sends no auth header — it had
   been silently 401ing. Fixed via a new shared `api.downloadFile()` helper.
5. **3.3 — Evidence linkage to `evidence_chain`:** the largest item. Real architecture decision
   (confirmed with the user before drafting): full file upload, not a lighter hash-reference
   alternative — this codebase had zero prior upload endpoints anywhere. New append-only
   `StageEvidenceLink` table, `POST/GET .../stages/{stage_id}/evidence`, `AuditLogger.log_evidence`
   widened to return the row id and propagate exceptions instead of swallowing them. **Bug found:**
   the new Docker volume for evidence storage mounted root-owned on first creation (Windows/WSL2
   Docker Desktop inherits ownership into a fresh named volume only from a path that already
   exists, chowned, in the image — `data/tprm_evidence` wasn't in `Dockerfile.backend`'s `mkdir`
   line, unlike `faiss_index`, which is why that one already worked). Fixed the Dockerfile,
   recreated the volume, and specifically proved durability (upload → rebuild → file and DB row
   both survived) rather than just trusting the fix.

Every item followed the same loop: draft artifact → confirm design calls via targeted questions →
apply → rebuild → smoke + pytest → close out docs/memory → commit → push (all explicitly confirmed
by the user each time, per GOVERNANCE §4.A).

## The three bugs, as a pattern

All three were variants of the same root cause: **a frontend action that bypassed `api.js`'s
central auth-header plumbing** (a raw `window.location.href`, a WebSocket built with the wrong
token source) or **an infra assumption that didn't hold under the non-root container user** (a
volume mount that needed the image to already own the path). None were things any Tier item asked
for — all three surfaced from reading the code adjacent to what was actually being built, then
verifying rather than assuming it worked. Worth the same scrutiny next time new frontend
download/upload/telemetry code — or a new Docker volume — gets added.

## One process correction worth remembering

Running `pytest backend/tests/ -v` from the repo root (instead of `cd backend && pytest -v`)
silently skips `backend/pyproject.toml`'s `--ignore=tests/smoke_test.py` rule (that ignore path is
relative to `backend/` as pytest's rootdir). This produced a false-alarm regression signal once
this session (2 `ReadTimeout`s that looked exactly like a code-caused failure) before being traced
to the invocation, not the change. Always run pytest from inside `backend/` in this repo.

## Current deployed state

- All TPRM roadmap work is live and pushed: `f0bff91`, `5f4e59c` (2.3), `21c3c3b` (3.1), `3abce53`
  (3.2), `70d5e84` (3.3). Repo fully in sync with `origin/main`.
- Smoke test: **42/42**. Pytest: **32/32** (5 IAM + 27 TPRM), run from `backend/`.
- New Docker volume `grc-tprm-evidence` (evidence file storage), correctly owned by `grcuser`.
- **Not browser-verified this session at all** — no browser-automation tool was available. Every
  new UI surface (2.3's vendor strip, 3.1's reassessment badge, 3.2's export button, 3.3's evidence
  upload/list panel) was verified via API/curl/WS-client checks only. Worth an actual browser pass
  next time one's available, even though nothing here is expected to be broken.

## Next session menu

TPRM's roadmap is exhausted — this is an open pivot point, not a "next item per the plan" like
every prior session this arc.

1. **RAG backlog** (parked behind TPRM since 2026-08-02, never actually abandoned): P2 Judge
   Calibration (results still flagged `v1_uncalibrated`), P2 Golden Mapping (the expected path from
   86% into the 90s, targets the EU AI Act cluster), or P3 Execution Monitor UI (deferred since
   April, frontend/WS bus both ready). Any of the three is a reasonable default to raise
   proactively, since there's no more TPRM backlog to fall back on.
2. **TPRM Tier 4** (opportunistic, explicitly low-priority): test-data hygiene (smoke/pytest have
   been accumulating vendors/integrations across many runs — hundreds by now), frontend component
   tests (none exist project-wide).
3. **Browser-verify the four TPRM UI surfaces** above, once a browser-automation tool is available.
