# DDTP offline operation and recovery

The user timers `ddtp-offline-prepare`, `ddtp-offline-model` and
`ddtp-offline-promote` operate independently. Preparation verifies cached
Debian signatures and exact English descriptions, selects candidates by
Popcon rank and runs the five local QA tools. Ubuntu candidates are reused
when available. Local fallback drafts are also eligible. The SQLite queue is
in `.ddtp-offline-review/queue.sqlite3`.

The model timer compares candidates locally. These results are advisory and
provide no independent account approval. The promotion timer first checks
DDTSS availability and then verifies the live Debian source and publication
state. Only matching revisions enter the existing owner submission queue.
An outage leaves the local queue intact. A stale or conflicting source is
held for review. Actual independent approval remains a separate step.

`ddtp-self-heal.timer` retries failed, allowlisted DDTP archive and offline
oneshots with bounded backoff. Archive writers share one repository lock.
Known DDTP commits under Debian-DDTP can be resumed after an interrupted push.
Unknown commits, dirty worktrees and Git conflicts are preserved for review.
The healer does not rewrite user changes or fabricate approvals.

Local tests:
```sh
python3 -m unittest -q test_ddtp_offline_recovery.py test_ddtp_workbench_semantic_stage.py
systemctl --user list-timers 'ddtp-offline*' 'ddtp-self-heal*'
```

Locally corrected drafts can carry an explicit assistant source-comparison note.
The note is bound to the exact source and target hashes and five-tool report.
These drafts may enter the owner submission queue after live verification.
They do not count as an independent Malin approval. Interrupted staging is
reconciled against the batch, QA report and comparison evidence.

## Live source comparisons and translation memory

The backtranslation workbench indexes reports by package and input hash rather
than scanning the full journal for each candidate. The selected report is
unchanged. Backtranslations remain advisory.

The live-part reconciliation records missing individual source-part links as
null. A returned long translation can contain multiple paragraphs even when a
separate source-part link is absent. Compare the returned text against the
complete English description. Audit 004 compared four existing live
translations. Two matched the signed Swedish index and two were live-only.
No new submission or account approval was made for these four.

The translation-memory sync exports sv-ddtp-live-source-checked.tmx separately
from independently reviewed translations. The exporter requires exact source
and target hashes, a source comparison note and current five-tool QA.
Run python3 -m unittest -q test_ddtp_live_source_checked_tmx to test it.

## Local inference admission

The local model uses one inference slot. ddtp_model_http.py now registers
waiters in a SQLite queue before entering the legacy file-lock protocol.
Foreground requests receive up to three consecutive turns when background
work is waiting. Dead process and reused PID tickets are removed on admission.
Timeouts remove the waiting ticket. Existing legacy workers retain the
file-lock protocol until their read-only comparison cycles finish or migrate.

The queue is local to the model lock path. It does not change DDTSS write
pacing or approval requirements. Tests cover foreground ordering, background
progress, process failure and timeout cleanup.

    python3 -m unittest -q test_ddtp_model_queue test_ddtp_model_http_slot test_ddtp_model_waiter_fairness

## Reusing curated paragraphs in local drafts

ddtp_curated_paragraph_memory.py builds a draft-only paragraph index from
manual source snapshots 005–007 with hash-bound five-tool QA reports. Only
unambiguous exact English paragraphs with matching structure are reused.
The preparation worker records provenance and requeues changed candidates
for all five checks and separate source comparison. No account approval or
publication is inferred from a paragraph match.

    python3 -m unittest -q test_ddtp_curated_paragraph_memory test_ddtp_signed_paragraph_memory

The offline preparation timer runs five minutes after the previous run
finishes, with up to 30 seconds of random delay. Each run remains bounded
to 50 preparations and 50 five-tool QA checks. This increases local QA
capacity without changing DDTSS request pacing or approval gates.

## Source snapshot 008

Three current signed-source drafts were compared locally. The first libsodium
short used "huvudfiler"; a separate comparison flagged the terminology. The
revised "headerfiler" version is in local-direct-reviews/037. The earlier
snapshot in /036 is historical evidence only. Both are drafts, and neither
establishes an independent DDTSS account approval.

## High-priority missing descriptions

Intake curated Popcon 001 added four source-compared drafts for libapt-pkg7.0,
gcc-14-base, libgomp1 and libtsan2. The signed English hashes and current
package index were checked, and all four passed the five-tool QA. Evidence is
in translations/ Debian-DDTP/local-direct-reviews/038. Separate local
comparisons and live account review remain required.

Curated Popcon intake 002 covers fwupd and eleven Qt 6 descriptions.
All twelve exact signed-source drafts passed the five-tool QA. Archive
local-direct-reviews/039 records local evidence. Separate comparisons and
live account approvals are still required.

Curated Popcon intake 003 added six exact signed-source drafts, including
libnfs14 and Qt 6 modules. All passed five-tool QA. Archive 040 records the
local comparison evidence. No live approval is inferred.

Curated Popcon intake 004 added 18 current signed-source drafts with five-tool
QA. Archive 041 contains the source comparisons. An authenticated named fetch
for libapt-pkg7.0 returned a fetching state without a usable form. No
translation was submitted. Its attempted revision is recorded in
named-discoveries.sqlite3 to prevent a repeated fetch. DDTSS readiness remains
unverified.

## Asynchronous DDTSS fetches

The upstream DDTSS source (ccfc6f5aa52bf5c4b60828eae425c37ed6ec69d9) shows
that the "Fetching package" page can be returned when the package state is
missing, with a meta refresh to /fetch. The submission helper requests the
known description ID once through the shared write gate, then observes the
form up to three times, eight seconds apart. It never re-fetches during this
observation. If the form is still unavailable, the owner worker records
a pre-POST package hold and proceeds to the next package. The same exact
source, candidate and description ID may be rechecked after one hour. An
uncertain translation POST still requires reconciliation and is never replayed
by this path. Shared write pacing remains in force.

Tests: python3 -m unittest -q test_ddtp_fetch_pending test_ddtp_fetch_unavailable test_ddtp_fetch_conflict

## Contextual GUI expansions and preflight holds

Triage accepts the Swedish expansion of GUI in the specific standard
functionality and software manager contexts, and in the two verified
libqt6gui6 module phrases. Explicit Swedish negation is also required for
the non-GUI and little-or-no-GUI-support phrases. Other identifiers remain checked. A matching
preflight review-gate refusal with no description ID can be reconsidered
when the exact source and candidate now pass triage. Attempted writes and
changed revisions remain held for reconciliation.

Tests: python3 -m unittest -q test_ddtp_gui_expansion_retry

The archive submit worker checks policy file revisions between child
executions. It re-executes itself when a policy changes, allowing the
close-on-exec worker lock to be reacquired. It never interrupts a running
submission child for a policy reload.

Tests: python3 -m unittest -q test_ddtp_worker_policy_reload

Terminology QA also consults the signed reviewed sv-ddtp.tmx in the
swedish-tm sync checkout when available. The resource hash is recorded in
the terminology manifest. Reuse checks that hash before accepting a
previous terminology report. Recorded and draft TMX files are excluded
from this additional canonical suggestion source.

Tests: python3 -m unittest -q test_ddtp_terminology_memory

Batch 826 exposed a retry loop caused by a timed-out svlang/hunspell
report. The language report was regenerated and all 13 rows now have
current five-tool reports. Both selection and submission now require
the exact batch, source and candidate QA hashes before choosing a row.
Incomplete QA remains local for regeneration.

Tests: python3 -m unittest -q test_ddtp_batch_qa

Offline QA previously mixed multiple source revisions of the same
package in one batch. Reports are keyed by package, so this could hold
valid drafts. QA now selects one revision per package and rejects
duplicate package names in aggregate reports. Hash-bound local
collision holds without format errors are requeued for full QA.
Twenty-two holds were recovered. The next 50-row batch contained
50 unique packages and passed all five tool reports with zero lint
errors. These are local results and do not imply account approval.

Tests: python3 -m unittest -q test_ddtp_duplicate_qa_recovery

The comparison-reuse timer processes up to 500 locally queued drafts
per run. It reuses complete two-pass model evidence only for identical
English and Swedish text, allowing prose line wrapping to differ.
Paragraph boundaries, code, lists and indentation are checked.
The new source and candidate hashes are rebound explicitly, with
the original evidence hash retained. This is local comparison
evidence only and does not establish a separate account review.
The first run reused 99 wrapped and one exact comparison. The next
run reused 475 more. The local queue audit found 568 wrapped and 607
exact reused comparisons, all bound to valid current hashes.

Tests: python3 -m unittest -q test_ddtp_wrapped_comparison_reuse test_ddtp_exact_comparison_reuse

The ddtp-pending-qa-repair timer checks pending, otherwise eligible
reviewed rows every 15 minutes. It refreshes one highest-priority batch
with incomplete QA, using checkpointed reports. Actual lint errors
require correction and are not cleared by rerunning tools. Failed
refreshes are deferred for six hours. This service never submits
translations. The first run completed with no pending incomplete QA.

## Signed owner source and existing queue

The existing-queue producer observes pending owner revisions read-only.
It requires the signed current description MD5 and a matching public
description ID before indexing an exact source and candidate. The
readback, audit and five-tool report are hash-bound. Capturing an
existing revision does not constitute a new submission or approval.
The user timer runs the producer periodically.

Tests: python3 -m unittest -q test_ddtp_existing_queue_index test_ddtp_existing_queue_producer test_ddtp_current_submitted_revisions

## Signed semantic revision holds

The signed semantic worker excludes blocked exact source and candidate
revisions. Four terminology corrections from audits 034 and 036 retain
holds for their original candidates, while corrected candidates have
separate hashes and QA. This does not imply account approval.

Tests: python3 -m unittest -q test_ddtp_signed_revision_holds test_ddtp_signed_qa_planning test_ddtp_signed_qa_triage
