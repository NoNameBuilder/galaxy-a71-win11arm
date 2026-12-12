# PUSH360 — commit+push since PUSH359

## STEP0
- HEAD (expected, actual): `1e5c285c188a883dafd26845a47233dd83b7d06d` — match.
- Candidate lanes: DISPLAYIDS1, WIFI3, GPUFW1 (files named gpuw1), FD2BIN1, SILICBUG2 (+ patches silicbug1-d2/d5 only), LOGFS1, BOOTIMG1, WIFI4SYS1, DEPEX1, LOGFS2, WIFI5CTX1, FD17DESC1, GPU2SYS1, SECTE1, GOP1, FD17BIN1, GPU3MBN1. Per lane: `<LANE>-AUDIT.md` + `scripts/test-<lane>.py` (gpuw1 for GPUFW1) + `logs/phase-<lane>-*.log` (each glob non-empty). Counts per lane (audit+script+logs): DISPLAYIDS1 6, WIFI3 6, GPUFW1 7, FD2BIN1 9, SILICBUG2 8, LOGFS1 8, BOOTIMG1 10, WIFI4SYS1 6, DEPEX1 9, LOGFS2 8, WIFI5CTX1 6, FD17DESC1 9, GPU2SYS1 6, SECTE1 8, GOP1 5, FD17BIN1 12, GPU3MBN1 6 = 129, plus `patches/silicbug1-d2-framebuffer-zero.patch`, `patches/silicbug1-d5-sec-deadloop.patch` = 131 files.
- Polls 0–2 (6 s apart, `logs/phase-push360-step0.log`): all 131 present, identical size/mtime_ns/sha256 each poll, 757596 B total, HEAD unchanged. Missing: none. Freeze recheck == polls (`logs/phase-push360-freeze.log`); staged blobs == LIVE freeze bytes for all 131 (`logs/phase-push360-staged.log`).
- Excluded, not staged: running lanes SILICBUG3 (audit present, unconfirmed), LOGFS3, APRIORI1, WIFI6INF1, FB1, FD17DEPEX1 (incl. `FD17DEPEX1-AUDIT.md` and `logs/phase-fd17depex1-*.log`, which match a DEPEX1 substring search — excluded by exact `logs/phase-depex1-*.log` glob), GPU4SUC1; patches silicbug1-d3/d4; hard exclusions `config/a71.env`, `out/**`, `tmp/**`, and pre-existing modified files (`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`, `acpi/ASSERTSCAN-AUDIT.md`, HEALTH87/STATUS*/STOCKREADY* mods, `scripts/rehearse-production.py`, `scripts/fetch-stock-cp-csc.py`, `scripts/test-dsdtfix.py`/`test-el3cnt1.py`/`test-health87.py`/`test-preinjected-wim.py`/`test-prodimg1.py`/`test-production-e2e.py`/`test-stockready3.py`/`test-stockready4.py`/`test-statusrc1.py`). Whitelist intersection with excluded-running and hard lists: empty.

## Commit + push
- Staged: `git add --sparse -f -- <explicit 131-path whitelist>` only (never `-A`, never force). `git diff --cached --shortstat`: 131 files changed, 10195 insertions (`logs/phase-push360-staged.log`); staged set == whitelist exactly.
- Commit: `af1c863056fcd708c43758463803c2827eca27c8`
  - Subject: `work: push360, displayids1, wifi3, gpuw1, fd2bin1, silicbug2, logfs1, bootimg1, wifi4sys1, depex1, logfs2, wifi5ctx1, fd17desc1, gpu2sys1, secte1, gop1, fd17bin1, gpu3mbn1`
  - Parent: `1e5c285c188a883dafd26845a47233dd83b7d06d`
  - Diff: exactly 131 files, 757596 B blobs, 10195 insertions, 0 deletions (`logs/phase-push360-commit.log`).
- Push: no-force, `1e5c285..af1c863 main -> main`; final `git ls-remote origin HEAD` == `af1c863056fcd708c43758463803c2827eca27c8` == HEAD (`logs/phase-push360-push.log`).

## Pins + harness
- STEP0 pins computed: 131 files, 757596 B total, plus per-file sha256 for all 131 (embedded in harness, asserted == HEAD and COMMIT blobs).
- `scripts/test-push360.py` (stdlib only): commit exists/parent/subject/ancestor-of-HEAD, STEP0 count+bytes pins, per-file sha pins (HEAD+COMMIT), whitelist in commit/HEAD tree 131/131, show/diff vs parent == whitelist, excluded tree/diff absent (config, out/tmp/vendor prefixes, hard-modified paths, running-lane markers, silicbug d3/d4, FD17DEPEX1), blobs ≤1 MiB each and total == 757596 B, remote==HEAD (ls-remote retried ≤3).
- Seed: `python3 scripts/test-push360.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push360-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push360-pass.log`.
- Scratch `tmp/phase-push360/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push360-cleanup.log`.

## Deliverables (this lane, not in the PUSH360 commit)
- `PUSH360-AUDIT.md` (this file) and `scripts/test-push360.py` — untracked, for next push; `logs/phase-push360-*.log` (step0, freeze, staged, commit, push, seed, pass, cleanup).
