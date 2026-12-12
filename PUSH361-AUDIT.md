# PUSH361 — commit+push since PUSH360

## STEP0
- HEAD (expected, actual): `af1c863056fcd708c43758463803c2827eca27c8` — match.
- Candidate lanes: SILICBUG3 (+ patches silicbug1-d3/d4 only), LOGFS3, WIFI6INF1, FD17DEPEX1, XHCI1, FD2MODADD1, WIFI8TZ1, CNTFRQ1, LOGFS4, SIMPLEFB1, GOPMODE1, PATCHSTACK1, GPU5QCVSS1, FB1, GPU4SUC1, TIMERASSERT1, HAKISHIM1, SECPRINT1, PANELMODE1, WIFI9SHM1, SDDGPT1, GOPPIN1, DSIXML1, WIFI10SHMTAIL1, WIFI11SYS1, GPU6VEDPIL1, RESERVED2HUNT1, EL3TARGET1, D3FD17CHECK1, PATCHMANIFEST1. Per lane: `<LANE>-AUDIT.md` + `scripts/test-<lane>.py` + `logs/phase-<lane>-*.log` (each glob non-empty). Counts per lane (audit+script+logs): SILICBUG3 8, LOGFS3 9, WIFI6INF1 6, FD17DEPEX1 8, XHCI1 8, FD2MODADD1 10, WIFI8TZ1 6, CNTFRQ1 8, LOGFS4 8, SIMPLEFB1 7, GOPMODE1 5, PATCHSTACK1 8, GPU5QCVSS1 6, FB1 7, GPU4SUC1 6, TIMERASSERT1 7, HAKISHIM1 7, SECPRINT1 7, PANELMODE1 5, WIFI9SHM1 6, SDDGPT1 12, GOPPIN1 5, DSIXML1 6, WIFI10SHMTAIL1 6, WIFI11SYS1 6, GPU6VEDPIL1 6, RESERVED2HUNT1 6, EL3TARGET1 8, D3FD17CHECK1 10, PATCHMANIFEST1 6 = 213, plus `patches/silicbug1-d3-dram-unique.patch`, `patches/silicbug1-d4-qtimer-skipdebug.patch` = 215 files.
- Polls 0–2 (6 s apart, `logs/phase-push361-step0.log`): all 215 present, identical size/mtime_ns/sha256 each poll, 1220055 B total, HEAD unchanged. Missing: none. Freeze recheck == polls (`logs/phase-push361-freeze.log`); staged blobs == LIVE freeze bytes for all 215 (`logs/phase-push361-staged.log`).
- Excluded, not staged: running lanes BOOTORDER1, DSCPCD1, PANELID1, WIFI12SHARE1, GPU7GMUWIN1, PITMAP1, NAMELOOKUP1; hard exclusions `config/a71.env`, `out/**`, `tmp/**`, and pre-existing modified files (`scripts/fd-build-windows9.sh`, `scripts/test-winpe-image.py`, `acpi/ASSERTSCAN-AUDIT.md`, HEALTH87/STATUS*/STOCKREADY* mods, `scripts/rehearse-production.py`, `scripts/fetch-stock-cp-csc.py`, `scripts/test-dsdtfix.py`/`test-el3cnt1.py`/`test-health87.py`/`test-preinjected-wim.py`/`test-prodimg1.py`/`test-production-e2e.py`/`test-stockready3.py`/`test-stockready4.py`/`test-statusrc1.py`). Whitelist intersection with excluded-running and hard lists: empty.

## Commit + push
- Staged: `git add --sparse -f -- <explicit 215-path whitelist>` only (never `-A`, never force). `git diff --cached --shortstat`: 215 files changed, 18482 insertions (`logs/phase-push361-staged.log`); staged set == whitelist exactly.
- Commit: `7c6e96158cba34082eec932ba34487bd34074803`
  - Subject: `work: push361, silicbug3, logfs3, wifi6inf1, fd17depex1, xhci1, fd2modadd1, wifi8tz1, cntfrq1, logfs4, simplefb1, gopmode1, patchstack1, gpu5qcvss1, fb1, gpu4suc1, timerassert1, hakishim1, secprint1, panelmode1, wifi9shm1, sddgpt1, goppin1, dsixml1, wifi10shmtail1, wifi11sys1, gpu6vedpil1, reserved2hunt1, el3target1, d3fd17check1, patchmanifest1`
  - Parent: `af1c863056fcd708c43758463803c2827eca27c8`
  - Diff: exactly 215 files, 1220055 B blobs, 18482 insertions, 0 deletions (`logs/phase-push361-commit.log`).
- Push: no-force, `af1c863..7c6e961 main -> main`; final `git ls-remote origin HEAD` == `7c6e96158cba34082eec932ba34487bd34074803` == HEAD (`logs/phase-push361-push.log`).

## Pins + harness
- STEP0 pins computed: 215 files, 1220055 B total, plus per-file sha256 for all 215 (embedded in harness, asserted == HEAD and COMMIT blobs).
- `scripts/test-push361.py` (stdlib only): commit exists/parent/subject/ancestor-of-HEAD, STEP0 count+bytes pins, per-file sha pins (HEAD+COMMIT), whitelist in commit/HEAD tree 215/215, show/diff vs parent == whitelist, excluded tree/diff absent (config, out/tmp/vendor prefixes, hard-modified paths, running-lane markers), blobs ≤1 MiB each and total == 1220055 B, remote==HEAD (ls-remote retried ≤3).
- Seed: `python3 scripts/test-push361.py --seed config` → rc1, `FAIL excluded-absent-tree bad=['config/a71.env']`, OVERALL FAIL (1 fail) — `logs/phase-push361-seed.log`.
- Pass: rc0 OVERALL PASS — `logs/phase-push361-pass.log`.
- Scratch `tmp/phase-push361/` removed, verified absent; post-cleanup rerun rc0 OVERALL PASS — `logs/phase-push361-cleanup.log`.

## Deliverables (this lane, not in the PUSH361 commit)
- `PUSH361-AUDIT.md` (this file) and `scripts/test-push361.py` — untracked, for next push; `logs/phase-push361-*.log` (step0, freeze, staged, commit, push, seed, pass, cleanup).
