# GUIDECUR1-AUDIT — TEST-GUIDE.md updated to shipped reality

Lane GUIDECUR1. LIGHT only, no emulation/QEMU, no builds, no device ops.
Python stdlib only, `nice -n 10`, ≤60s/run. Scratch only
`tmp/phase-guidecur1/`, cleaned and verified absent. Single-writer:
TEST-GUIDE.md fully read first (661 lines pre-edit); only TEST-GUIDE.md
edited (+ this audit, harness, logs). Mid-lane: FD16BUILD landed
(concurrent lane modified `scripts/flash-a71-boot.sh`, added
`out/Mu-a71-boot16-fd16.img` + `FD16BUILD-AUDIT.md`); TEST-GUIDE.md
showed only this lane's edits, guide re-read/re-verified before each
follow-up edit and boot16/flash-sha updated to the landed actuals.

## Claims verified (claim → live evidence)

| Claim written in guide | Live evidence (measured this lane) |
|---|---|
| `scripts/flash-a71-boot.sh` present, known-sha table incl. boot13/14/15/16 | Present 5609 B (pre-FD16) → sha `c4f85c21698e4d3ca6ae92434818d6f4a11687bbf17ad763644100991ae22f16`, 14 entries; after FD16BUILD landed: sha `12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5`, 15 entries (`Mu-a71-boot16-fd16.img EXPECTED=daf48e92…398a` line 89). Guide quotes the landed sha + 15 entries |
| boot13 full sha `704d003c…a5b369be` | `FD13BUILD-AUDIT.md` headline/pack table + live `sha256sum out/Mu-a71-boot13-fd13.img` = same; flash table line matches |
| boot14 full sha `f648208b…0cd51`, T01/T02 only | `FD14BUILD-AUDIT.md` headline + verify table (T01/T02 PRESENT, T03-T07 ABSENT feed-compile) + live sha256sum same; flash table line matches |
| boot15 full sha `d2966e8f…8f8eaed`, T01-T07 ALL | `FD15BUILD-AUDIT.md` headline + verify (T01-T07 ALL PRESENT) + live sha256sum same; flash table line matches; FLASHREHEARSE1 leg-3 image |
| boot16: initially absent → landed actual `daf48e92…398a`, 1564672 B, T01-T07 ALL ABSENT clean (FD15 minus trace) | At lane start `out/Mu-a71-boot16-fd16.img` ABSENT, `FD16BUILD-AUDIT.md` ABSENT (guide first written pending, no sha). Mid-lane FD16BUILD landed: audit headline (FD16 = FD15 stack minus sec-dxe-trace, T01-T07 ALL ABSENT, CNT timer + merged9) + live sha256sum `daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a`, size 1564672. Guide updated to actual (supersedes the pending draft row) |
| bisect `c4ff708b…5fbcd5c82` 1517568 B | Live stat+sha256sum; `BISECT-PROTOCOL.md` artifacts table same |
| boot12-fd12 `5b82dc20…d8ae5db15` 1564672 B | Live stat+sha256sum; `FD12BUILD-AUDIT.md` pack table same |
| Sizes 1564672 B class / bisect 1517568 B | Live `stat` on all six imgs (bisect 1517568; fd12/13/14/15/16 1564672 each) |
| `scripts/capture-pit.sh` sha `549380df…754b` | Live sha256sum = `549380df3cf77c5909463a4841ac230f739e6c3db5f7d40aba5730f4375d454b` (4400 B; FUZZFIX5 value, unchanged by FD16 lane) |
| Rehearsal legs summary (5 legs, stub_flash=0) | `FLASHREHEARSE1-AUDIT.md` chain table: leg1 detect rc0, leg2 capture PIT-GO `BOOT_bytes=67108864`, leg3 dry-run KNOWN MATCH, leg4 junk PIT rc2, leg5 flipped rc1 unknown-sha; `REHEARSAL-PASS legs=5 stub_flash=0`. `scripts/rehearse-flash.py` read (workdir must be under project tmp/) |
| Device NOT-IN-DOWNLOAD, heimdall detect rc1 | `DEVSESS-LIVE-AUDIT.md`: verdict NOT-IN-DOWNLOAD, `heimdall detect` rc1 `ERROR: Failed to detect compatible download-mode device.`, adb empty |
| PIT gate STOP: `tmp/phase-flash-pit.txt` 389 B junk, BOOT_bytes unknown | Live file 389 B, sha `5288ab756353bcacc01b8d3742390ae637891cf1d8bca3cc30c094cf6784b45b`, head `ERROR: Protocol initialisation failed!` (matches DEVSESS audit). Guide: PIT-STOP, BOOT_bytes unknown, phone→Download first → capture-pit.sh same session → dry-run review before `--execute`+`PITGO=1` |
| Bisect order FD2 first + photo duty + VolDn+Power ~10 s | `BISECT-PROTOCOL.md` Stage 1 (FD2 first; pristine 1.5 only class A; boot11/boot12-class 2 only class B) + Photo rule (whole screen before power cycle) + Stage 1 step 2/8 (VolDn+Power 10 s) |
| PIT 67108864 web-evidence vs dump-rule distinction | Guide §2 lines (WEBPIT 16384×4096=67108864, rejected 512 B candidate) preserved; new section restates: web value ≠ device dump, same-session dump governs. Flash/capture scripts apply `parsed_int * 4096` (read live) |
| Heimdall direct `.lz4` warning | Guide body had no `.lz4` flash warning (searched); added explicit line with same wording as SAFETY/GUIDE41 token (`Heimdall cannot send \`.lz4\` files directly — UNSUPPORTED direct`, Heimdall#502) |
| WinPE chain tools present | Live: `deploy-winpe-pe.py` 15206 B sha-prefix `20ffb34f`, `push-winpe-contents.py` 8640 B `b3de2539`, `rehearse-winpe-deploy.py` 9838 B `28e593e3`, `make-production-image.py` 14719 B `edd8c0ea` — all present |
| Production payload state (PRODPAYLOAD1 landed, LIMIT honest) | `PRODPAYLOAD1-AUDIT.md`: real streaming raw-ISO copy + sha256 slice-verify landed (`slice-verify=OK`); ESP placeholder marker only (no FAT32/EFI), pe zeroed until separate push-winpe-contents; NOT bootable by itself. Guide states this limit verbatim-in-substance |
| AP tarball stale fix | Live `~/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip` 5853721210 B present (guide §3 old name dropped `_meta_OS13` and implied absence) |

## Sections changed (TEST-GUIDE.md only)

1. §1 Stage 1: superseded note added (direct `heimdall flash` commands
   in Stages 1/1.5/2 superseded by capture-pit → flash dry-run →
   `--execute`+`PITGO=1`; kept verbatim, not deleted).
2. §3 AP download: superseded note added with live `_meta_OS13` filename
   + 5853721210 B present (old wording kept, marked superseded).
3. Appended `## 2026-12 update (GUIDECUR1)` with four subsections:
   FLASH (exact capture→dry-run→execute commands, PIT/known-sha/size/
   execute gates, rehearsal 5-leg summary, `.lz4` warning, PIT web-vs-dump
   distinction), CANDIDATE IMAGES table (6 rows), DEVICE SESSION
   checklist (live NOT-IN-DOWNLOAD/PIT-STOP state, photo duty, recovery),
   WinPE chain tools (present + PRODPAYLOAD limit).
4. Mid-lane refresh inside (3): flash script sha/table-count and boot16
   row updated from pending-draft to FD16BUILD landed actuals.

Stale claims fixed: 6 — (1) direct heimdall flash as current path,
(2) manual print-pit sequence as current path, (3) AP filename/absence,
(4) §5/assets tables ending at boot12-fd12 (missing FD13/14/15/16),
(5) missing `.lz4` direct warning, (6) current PIT-STOP device state
unstated (389 B junk / BOOT_bytes unknown / NOT-IN-DOWNLOAD).

## Pending items

- boot16: none — resolved mid-lane (FD16BUILD landed; actual sha/size/T-state in guide).
- Device session itself remains pending user action: phone → Download
  mode, then same-session capture-pit → dry-run review. No device ops
  this lane.

## Harness

`scripts/test-guidecur1.py` (stdlib): live-computed sha256/size for all
6 candidate imgs must appear (full + prefix8 + size) in guide; boot15
flash-table EXPECTED extracted from `scripts/flash-a71-boot.sh` must be
in guide and == live img sha; capture-pit live sha in guide; tokens
PIT-STOP / BOOT_bytes unknown / NOT-IN-DOWNLOAD / PITGO=1 / --execute /
dry-run / 67108864 / `.lz4` warning / superseded / FD2-first; WinPE tools
present+named. `--seed` flips boot15 sha first hex digit in a tmp copy
→ FAIL rc1 (3 failures), production untouched. Scratch
`tmp/phase-guidecur1/` self-cleans every exit.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-guidecur1.py` | PASS rc0, 44 checks | `logs/phase-guidecur1-harness.log` |
| `nice -n 10 python3 scripts/test-guidecur1.py --seed` | FAIL as required rc1 | `logs/phase-guidecur1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-guidecur1-harness-postclean.log` |

Cleanup: scratch `tmp/phase-guidecur1/` removed by harness, verified
absent (`exists=False` in every harness log + final check). Deliverables
only: TEST-GUIDE.md (edited), GUIDECUR1-AUDIT.md, scripts/test-guidecur1.py,
logs/phase-guidecur1-*.log. No other lane files touched (FD16BUILD's
flash-sha/img/audit changes are that lane's, read-only here). No QEMU, no builds, no device ops.
