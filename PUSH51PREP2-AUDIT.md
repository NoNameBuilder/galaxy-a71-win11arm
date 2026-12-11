# PUSH51PREP2-AUDIT — PUSH50 retro pair + unpushed inventory / PUSH51 plan

Lane PUSH51PREP2, resource cap J2-light (no QEMU/builds, git read-only,
harnesses via `nice -n 10`, scratch only `tmp/phase-push51prep2/`, removed
at end). No commit/push in this lane. Deliverables only:
`PUSH50-AUDIT.md`, `scripts/test-push50.py`, this file,
`scripts/test-push51prep2.py`, `logs/phase-push51prep2-*.log`.

## 1. cfeacfc8 verified (PUSH50)

- HEAD == remote: `git ls-remote origin HEAD` =
  `cfeacfc83f6a43bb1a49687581e8466df8a38c45 HEAD` == `git rev-parse HEAD`.
- Parent `2cc24e623188840e43e95844c2b0ea555608b04c` (push49); subject
  `work: FD12 preflight PASS 7/7, README v5, push28/29 harness scoping, push49 record`.
- Actual `git show` files = 10, == expected 10, no mismatch (list in
  PUSH50-AUDIT.md); stat 10 files, 897 insertions(+), 17 deletions(-).
- Blob pins HEAD+commit via `git show`: check-acpi `1a70f677…ad48`,
  stage-drivers `7b45ef9c…54db39`, fd-build-windows11 `f047066b…695e`.
  Evidence: `logs/phase-push51prep2-verify.log`.

## 2. PUSH50 retroactive pair (honest)

PUSH50 audit/harness were skipped at landing (user stop; landing logs
`logs/phase-push50-{pre,stage,commit,push,status}.log` exist, no
audit/harness logs). This lane creates `PUSH50-AUDIT.md` +
`scripts/test-push50.py` retroactively (uncommitted, for batch 51A).
Harness: PASS rc0 (`logs/phase-push51prep2-push50-harness.log`, 18 PASS,
remote eq-HEAD recorded); seed `--seed config` FAIL rc1
`excluded-absent-tree bad=['config/a71.env']`
(`logs/phase-push51prep2-push50-seed.log`).

## 3. Unpushed inventory (git status --porcelain -uall, raw)

Timeline: lane start 12 modified + 47 untracked. Mid-lane siblings
landed SHAFIX12 (`scripts/test-push32.py`/`scripts/test-push33.py` +
`SHAFIX12-AUDIT.md`, +2M/+1U) and SHAFIX13 in-flight
(`scripts/test-push34.py`/`scripts/test-push35.py` edits, no audit yet,
+2M). With this lane's 4 deliverables candidates = 16 modified +
52 untracked = 68 files, all ≤23,317 B
(≤1MiB), none excluded (`config/a71.env`, `vendor/**`, `out/**`, `tmp/**`,
`logs/**` absent from porcelain; `logs/*.log` ignored). Full raw status,
numstat and per-file byte sizes: `logs/phase-push51prep2-inventory.log`.

Modified (16; numstat add/del): BISECT-PROTOCOL.md 157/5 (GUIDE10-era
bisect doc); TEST-GUIDE.md 21/0 (GUIDE11 assets append at EOF, no
harness built — aborted lane, see GUIDE11-AUDIT.md); acpi/ASSERTSCAN-AUDIT.md
234/113; scripts/fd-build-windows9.sh 0/0 mode 100755→100644 only (verify
before staging); scripts/test-amssrecover.py 7/4, test-push18.py 9/4,
test-push19.py 9/5, test-push22.py 9/4, test-push23.py 9/4,
test-push30.py 9/4, test-push31.py 9/4, test-push32.py 10/4,
test-push33.py 10/4 (harness HEAD-blob scoping fixes, SHAFIX pattern);
scripts/test-push34.py, scripts/test-push35.py (SHAFIX13 in-flight,
same HEAD-blob scoping pattern, still being edited mid-lane — numstat
in inventory log is a snapshot only);
scripts/test-winpe-image.py 9/3 + mode 100644→100755.

Untracked (52): root audits ASSETS-AUDIT.md (11274 B), FD11BUILD-AUDIT.md
(6952), GUIDE10-AUDIT.md (3712), GUIDE11-AUDIT.md (1497, aborted wrap),
GUIDE7-AUDIT.md (23317), GUIDE9-AUDIT.md (5306), PILPGMRECOVER-AUDIT.md
(8149), PRODREHEARSE-AUDIT.md (9440), R08FD-AUDIT.md (1983, aborted
minimal), R09FD-AUDIT.md (1007, aborted minimal), R11FD-AUDIT.md (1151,
aborted minimal), RUNBOOK-AUDIT.md (1775, aborted wrap), SCRIPTDIFF-AUDIT.md
(11544), SHAFIX11-AUDIT.md (2190, aborted wrap), SHAFIX11FINISH-AUDIT.md
(2149), SHAFIX12-AUDIT.md (4410, sibling mid-lane), SHAFIX3-AUDIT.md
(5761), SHAFIX5-AUDIT.md (5054), SHAFIX7-AUDIT.md (6178),
SPLITSPEC-AUDIT.md (15125), STOCKAP-AUDIT.md (8651), PHONE-READY.md
(2547, RUNBOOK lane); acpi audits acpi/AUDSTACK-AUDIT.md (10719),
acpi/BDSWIN-AUDIT.md (20811), acpi/BOOTMGR-AUDIT.md (7513),
acpi/EFIRT-AUDIT.md (12021), acpi/EXC2-AUDIT.md (13225),
acpi/HANGSYNTH4-AUDIT.md (11492), acpi/PAGETBL-AUDIT.md (12634);
patches/fd11-defaults.patch (7241), patches/stage-drivers-audstack.patch
(2621); scripts harnesses scripts/test-assets.py (3997),
scripts/test-audstack.py (10232), scripts/test-bdswin.py (22395),
scripts/test-bootmgr.py (7276, completed BOOTMGR lane),
scripts/test-efirt.py (19757), scripts/test-exc2.py (11762),
scripts/test-fd11build.py (12603), scripts/test-guide10.py (4595),
scripts/test-guide7.py (4076), scripts/test-guide9.py (8277),
scripts/test-hangsynth4.py (4469), scripts/test-pagetbl.py (13418),
scripts/test-prodreh.py (13330), scripts/test-runbook.py (6539,
completed RUNBOOK lane), scripts/test-scriptdiff.py (8993),
scripts/test-splitspec.py (7584), scripts/test-stockap.py (5434);
plus this lane PUSH50-AUDIT.md, scripts/test-push50.py,
PUSH51PREP2-AUDIT.md (this file), scripts/test-push51prep2.py.

Classification notes: BOOTMGR pair complete (audit+harness); GUIDE11 =
TEST-GUIDE.md edit + GUIDE11-AUDIT.md only (no harness, post-edit guide8
sha pin will fail until follow-up); RUNBOOK trio complete (harness ran
PASS once, seed not run per its audit); R08FD/R09FD/R11FD minimal aborted
audits only (no img/harness); SHAFIX11 = SHAFIX11-AUDIT.md +
SHAFIX11FINISH-AUDIT.md + test-push30/31 edits (UNPUSHED, just landed);
SHAFIX12 sibling = SHAFIX12-AUDIT.md + test-push32/33 edits;
SHAFIX13 in-flight = test-push34/35 edits only (no audit at snapshot).

## 4. PUSH51 batch plan (9 batches, ≤10 files each, 68 total)

Stage each batch explicitly by path (never -A), re-verify status first
(sibling lanes may add files), run its harness/audit checks, commit, push.

- 51A (9) SHAFIX11/12 + PUSH50 retro: SHAFIX11-AUDIT.md,
  SHAFIX11FINISH-AUDIT.md, scripts/test-push30.py, scripts/test-push31.py,
  SHAFIX12-AUDIT.md, scripts/test-push32.py, scripts/test-push33.py,
  PUSH50-AUDIT.md, scripts/test-push50.py
  Msg: `work: PUSH50 retro audit/harness, SHAFIX11/12 push30-33 HEAD blob scoping`
- 51B (7) BOOTMGR + RUNBOOK + GUIDE11: acpi/BOOTMGR-AUDIT.md,
  scripts/test-bootmgr.py, PHONE-READY.md, RUNBOOK-AUDIT.md,
  scripts/test-runbook.py, GUIDE11-AUDIT.md, TEST-GUIDE.md
  Msg: `work: BOOTMGR audit, phone runbook, GUIDE11 assets append (no harness)`
- 51C (9) aborted-FD + FD11BUILD/PILPGM/HANGSYNTH4: R08FD-AUDIT.md,
  R09FD-AUDIT.md, R11FD-AUDIT.md, FD11BUILD-AUDIT.md, scripts/test-fd11build.py,
  patches/fd11-defaults.patch, PILPGMRECOVER-AUDIT.md,
  acpi/HANGSYNTH4-AUDIT.md, scripts/test-hangsynth4.py
  Msg: `work: R08/R09/R11FD aborted audits, FD11BUILD/PILPGM/HANGSYNTH4 audits`
- 51D (7) GUIDE7/9/10 + BISECT: GUIDE7-AUDIT.md, scripts/test-guide7.py,
  GUIDE9-AUDIT.md, scripts/test-guide9.py, GUIDE10-AUDIT.md,
  scripts/test-guide10.py, BISECT-PROTOCOL.md
  Msg: `work: GUIDE7/9/10 audits+harnesses, BISECT-PROTOCOL update`
- 51E (7) acpi AUDSTACK/BDSWIN/EFIRT: acpi/AUDSTACK-AUDIT.md,
  scripts/test-audstack.py, patches/stage-drivers-audstack.patch,
  acpi/BDSWIN-AUDIT.md, scripts/test-bdswin.py, acpi/EFIRT-AUDIT.md,
  scripts/test-efirt.py
  Msg: `work: acpi AUDSTACK/BDSWIN/EFIRT audits+harnesses`
- 51F (8) EXC2/SPLITSPEC/ASSETS/PAGETBL: acpi/EXC2-AUDIT.md,
  scripts/test-exc2.py, SPLITSPEC-AUDIT.md, scripts/test-splitspec.py,
  ASSETS-AUDIT.md, scripts/test-assets.py, acpi/PAGETBL-AUDIT.md,
  scripts/test-pagetbl.py
  Msg: `work: EXC2/SPLITSPEC/ASSETS/PAGETBL audits+harnesses`
- 51G (9) misc audits + SHAFIX records: PRODREHEARSE-AUDIT.md,
  scripts/test-prodreh.py, SCRIPTDIFF-AUDIT.md, scripts/test-scriptdiff.py,
  STOCKAP-AUDIT.md, scripts/test-stockap.py, SHAFIX3-AUDIT.md,
  SHAFIX5-AUDIT.md, SHAFIX7-AUDIT.md
  Msg: `work: PRODREHEARSE/SCRIPTDIFF/STOCKAP audits, SHAFIX3/5/7 records`
- 51H (10) harness fixes + ASSERTSCAN + this prep record:
  acpi/ASSERTSCAN-AUDIT.md, scripts/test-amssrecover.py, scripts/test-push18.py,
  scripts/test-push19.py, scripts/test-push22.py, scripts/test-push23.py,
  scripts/test-winpe-image.py, scripts/fd-build-windows9.sh,
  PUSH51PREP2-AUDIT.md, scripts/test-push51prep2.py
  Msg: `work: harness sha scoping fixes push18/19/22/23+amss/winpe, ASSERTSCAN, PUSH51 prep`
  Caution: fd-build-windows9.sh is mode-only (644) — confirm intentional
  before staging; test-winpe-image.py is mode+content.
- 51I (2) SHAFIX13 in-flight (sibling lane still editing at snapshot;
  add its audit to this batch when it lands, stays ≤10):
  scripts/test-push34.py, scripts/test-push35.py
  Msg: `work: SHAFIX13 push34/35 HEAD blob scoping (audit when landed)`

Exclusions for every batch: config/a71.env, vendor/**, out/**, tmp/**,
logs/** (`logs/*.log` ignored; do not force-add).

## 5. Harness + cleanup

- `scripts/test-push51prep2.py`: HEAD/parent, PUSH50 pair tokens, batch
  plan 51A–51I + every candidate named in this audit, no-excluded in
  status, candidates exist ≤1MiB, context-candidate presence,
  remote==HEAD-or-descendant recorded; seed FAILs (logs:
  `logs/phase-push51prep2-prep2-harness.log`, `…-prep2-seed.log`).
- Post-cleanup rerun of both harnesses:
  `logs/phase-push51prep2-harness-postcleanup.log`.
- Scratch `tmp/phase-push51prep2/` removed at end, verified absent
  (`logs/phase-push51prep2-cleanup.log`).
