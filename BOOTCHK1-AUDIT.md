# BOOTCHK1-AUDIT — live READ-ONLY device presence recheck, BOOTSEQ1 Step0 gate

Caps honored: LIGHT only, NO flash, NO PIT capture (device PIT capture stays
main-agent same-session), NO device writes/reboot/power commands, NO builds,
NO emulation. Scratch only `tmp/phase-bootchk1/` (stub dry-run; removed,
verified absent). Evidence: `logs/phase-bootchk1-*.log`. Server restarted
mid-lane 2026-12-12: `adb devices` + `heimdall detect` re-run post-restart
(fresh values below); PIT/flash-plan/dry-run logs from pre-restart same day,
live hashes re-verified unchanged at resume. `tmp/phase-flash-pit.txt`
read-only throughout (hash before == after).

BOOTCHK1-VERDICT=DEVICE-NOT-IN-DOWNLOAD
BOOTCHK1-ORIG-SHA=82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188
PIT-FILE-SHA=5288ab756353bcacc01b8d3742390ae637891cf1d8bca3cc30c094cf6784b45b
PIT-FILE-SIZE=389
PIT-PARSE-RC=2
PIT-PARSE-TOKEN=BOOT-SIZE-NOT-FOUND
PARSER-SHA=b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930
CAPTURE-PIT-SHA=51c38c40f1e14975dfb9a32edf28d6ae9301260afbedbd81ab0236315d8a0270
FD17HAKIOS1-STATUS=READY-PENDING
BOOTSEQ1-STEP3-FD16=daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a

## Command table (verbatim + rc)

| # | Command | rc | Output token |
|---|---|---:|---|
| 1 | `timeout 10 adb devices` | 0 | `List of devices attached` + empty (post-restart rerun; pre-restart same day: `RZ8N71R3BSA recovery`) — state=empty |
| 2 | `timeout 15 heimdall detect` | 1 | `ERROR: Failed to detect compatible download-mode device.` (rc1 Failed-to-detect class, not download-present) |
| 3a | `sha256sum tmp/phase-flash-pit.txt scripts/pit-parse.py scripts/capture-pit.sh out/Mu-hakios-orig.img` (before) | 0 | PIT `5288ab75…b45b`; parser `b09d0adb…a930`; capture-pit `51c38c40…0270`; orig `82aad9fb…7188` |
| 3b | `stat -c '%s %n' tmp/phase-flash-pit.txt out/Mu-hakios-orig.img` | 0 | `389 tmp/phase-flash-pit.txt`; `1488896 out/Mu-hakios-orig.img` |
| 3c | `nice -n 10 python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` | 2 | `BOOT-SIZE-NOT-FOUND` (stdout+stderr) — 389B junk as expected, never trusted |
| 3d | `sha256sum tmp/phase-flash-pit.txt` + `stat` (after, resume re-verify) | 0 | identical: sha `5288ab75…b45b`, 389 B — file never overwritten by this lane |
| 4a | `nice -n 10 python3 scripts/flash-plan.py out/Mu-hakios-orig.img` | 0 | `table_match=true basename=Mu-hakios-orig.img expected=82aad9fb…7188 (16 entries parsed from scripts/flash-a71-boot.sh)` (HAKIOSPREP1 orig entry) |
| 4b | `PATH="…/tmp/phase-bootchk1/bin:$PATH" nice -n 10 bash scripts/flash-a71-boot.sh out/Mu-hakios-orig.img --pit tmp/phase-bootchk1/synthetic-pit.txt` (stub heimdall first in PATH, synthetic PIT-GO `Block Count: 16384` only, never real PIT file) | 0 | `sha_gate=KNOWN MATCH expected=82aad9fb…7188`; `size_gate=PASS (1488896 <= 67108864)`; `heimdall flash --BOOT out/Mu-hakios-orig.img`; `dry-run: nothing executed`; stub flash calls = 0 |
| 5 | `ls FD17HAKIOS1-AUDIT.md out/*fd17* out/*boot17*` | 2 | all absent (`No such file or directory`) — re-verified at resume |

## PIT state

| Item | Value |
|---|---|
| `tmp/phase-flash-pit.txt` | 389 B, sha256 `5288ab756353bcacc01b8d3742390ae637891cf1d8bca3cc30c094cf6784b45b` (before == after) |
| `scripts/pit-parse.py` sha256 | `b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930` |
| `scripts/capture-pit.sh` sha256 | `51c38c40f1e14975dfb9a32edf28d6ae9301260afbedbd81ab0236315d8a0270` (FUZZ40; NOT run here) |
| pit-parse on current file | rc2 `BOOT-SIZE-NOT-FOUND` |

## Tooling readiness (host gates)

Orig image `out/Mu-hakios-orig.img` 1488896 B sha `82aad9fb…7188` live-verified.
`flash-plan.py` rc0 `table_match=true` (16 entries). Stub dry-run rc0 KNOWN
MATCH, stub flash calls 0 — tooling ready; real flash still needs same-session
`capture-pit.sh` PIT-GO (main agent, device in Download mode) before dry-run
review and any `--execute`.

## FD17 status

`FD17HAKIOS1-AUDIT.md` absent, no `*fd17*`/`*boot17*` img in `out/` →
`FD17HAKIOS1-STATUS=READY-PENDING` (still-pending). BOOTSEQ1 Step3 candidate
= FD17 if it lands READY before Step3 gate, else FD16 fallback
`out/Mu-a71-boot16-fd16.img` sha `daf48e92…398a` (BOOTSEQ1-AUDIT Step3 table).

## Verdict + next user action

**DEVICE-NOT-IN-DOWNLOAD** — heimdall rc1 Failed-to-detect; adb empty
post-restart (pre-restart: recovery). Not `DEVICE-READY-FOR-MAIN-AGENT`,
not unauthorized-adb.

Exact next user action: Power the phone off, then from off hold VolDn+Power until the blue SM-A715F Download Mode screen shows with USB connected, and tell the main agent the Download screen is showing.

Then main agent: re-run `heimdall detect` (require rc0), `bash scripts/capture-pit.sh --img out/Mu-hakios-orig.img` same-session (require `PIT-GO`), dry-run review, user GO-AHEAD per flash.

## Harness

`scripts/test-bootchk1.py` (stdlib only, `nice -n 10`, host-only — never runs
real adb/heimdall): asserts orig sha token, `flash-plan.py` rc0
`table_match=true`; computes live PIT sha/size + pit-parse rc/token and
compares dynamically to audit-quoted `PIT-FILE-SHA`/`PIT-FILE-SIZE`/
`PIT-PARSE-RC`/`PIT-PARSE-TOKEN` (PIT file changed since audit → FAIL);
parser + capture-pit sha tokens; FD17 `READY-PENDING` vs live absence;
stub-heimdall dry-run rc0 KNOWN, stub_flash=0, scratch self-cleaned.
`--seed` flips orig sha in tmp audit copy → FAIL rc1, scratch removed.
Post-cleanup PASS rerun required. Logs: `logs/phase-bootchk1-*.log`
(adb, heimdall, pitparse, pitstate-before, pitstate-after, flashplan,
dryrun, fd17, harness, seed, postclean).

## Files delivered

- `BOOTCHK1-AUDIT.md` (this file)
- `scripts/test-bootchk1.py`
- `logs/phase-bootchk1-*.log`
- No other files changed; `tmp/phase-flash-pit.txt` untouched.
