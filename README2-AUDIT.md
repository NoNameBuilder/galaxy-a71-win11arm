# README2 audit — README.md status refresh (lane README2)

Host-only docs edit, no device ops, no git commit/push. Scratch only
`tmp/phase-readme2/` (deleted at end, see Cleanup). Only existing
project file edited by this lane: `README.md` (surgical status
sections; structure, headings order and links preserved). New files:
this audit, `scripts/test-readme2.py`, `logs/phase-readme2-*.log`.
Full unified diff: `logs/phase-readme2-diff.log` (163 lines, 6 hunks,
84 insertions / 30 deletions per `git diff --stat -- README.md`;
README 243 -> 297 lines). Pre-edit copy sha256
`9232898b989f617f8e63f34f32d9563b6e301ea1fe157ba25a885742bee43ddc`;
post-edit sha256
`ad280111ce7b9668858020b2d3fa072be924e2243bc2fc42feeb4e5b2d416f26`.
Note: `git diff --name-only` also lists sibling-lane files
(`scripts/fd-build-windows9.sh`, `scripts/stage-drivers.py`,
`scripts/test-winpe-image.py`) — not touched by this lane.

## Snapshot sources (read in full / GUIDE2 section)

| Source | Fact taken into README |
|---|---|
| `FD11IASL-AUDIT.md` | FD11 built, DWC3-in-FV YES (XhciDxe GUID-proven), merged8 DSDT 16357 B, FD sha `5989059b…50da1`; built WITHOUT heap2 = NOT a flash-fix, same GCD assert expected |
| `BOOT11-AUDIT.md` | `out/Mu-a71-boot11.img` 1564672 B, sha256 `592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17`; artifact ready only, do not flash as a fix |
| `BISECTREADY-AUDIT.md` | FD2 bisect `out/Mu-a71-boot-bisect.img` 1517568 B, sha256 `c4ff708b7f6a5de6…c82`, FLASH-READY integrity PASS, FD2 byte-proven inside; no device boot claim |
| `acpi/GCD-AUDIT.md` | NEGATIVE (1 line): no memmap patch justified, heap2 comment-only; modelled Length `0x966000` vs Minimal `0x1D2000` cannot fire |
| `acpi/ASSERTSCAN-AUDIT.md` | Exactly 2 non-boilerplate binary candidates: `MemoryProtectionSupport.c:529 (*Length & 0xFFF) == 0` (prime) and `Gcd.c:2791 Length >= MinimalMemorySizeNeeded`; photo descriptor |
| `TEST-GUIDE.md` GUIDE2 (§§1–5, lines 277–409) | ASSERT photo step first on a hang; `boot11` flash only to get the photo; downloads still needed (Samsung AP exact name, Win11 ARM ISO, WinPE zip, `ntfs-3g`); Windows-host drivers pointer; status table (validator merged8 exit 0, 74/0/45, CAMP PASS) |
| WinPE: `WINPEBUILD-AUDIT.md` **absent** at snapshot -> `WINPECHK-AUDIT.md` | Local zip `winpe_desktop_NODRIVERS.zip` usable-with-manual-synthesis (one-file `bootaa64.efi` -> `bootmgfw.efi` copy, builder does not do it); real-tree builder run rc 0, image 1600 MiB |
| vendor: `VENDORPOP-AUDIT.md` **landed** (preferred) + `PILEXTRECOVER-AUDIT.md` | `vendor/drivers` POPULATED: 109 INFs, 10 patched, 17 `&SUBSYS_SEC07150` lines, `pil_ext_patch: APPLIED`; validate `drivers-present` PASS, only `iso-present` FAIL. Moorea stack complete |
| `scripts/test-readme-status.py` | Existing tokens read first (see Harness below); wording chosen to satisfy honest status + existing tokens without lying, no harness edit needed |
| `scripts/fd-build-windows10.sh` vs `fd-build-windows11.sh` | Identical-env pointer verified: both source `config/a71.env` when present (windows10 lines 60–65, windows11 lines 85–90); windows11 adds DWC3/heap2-gate/merged8-DSDT deltas |

## Sections changed (diff summary, 6 hunks)

| Hunk (old -> new lines) | Section | Change |
|---|---|---|
| 1 (`@@ -2,10 +2,10 @@`) | Intro + Device test status heading | FD9-only test -> FD9+FD10 tests run; heading gains "FD11 packed, hang cause unknown" |
| 2 (`@@ -19,9 +19,32 @@`) | Device test status body | Suspect-line prose replaced: hang cause unknown, GCD NEGATIVE 1-line, ASSERTSCAN 2 candidates, photograph-the-screen next step (TEST-GUIDE GUIDE2 §1); FD11/boot11 ready artifact (DWC3-in, merged8 DSDT, NOT a flash-fix, sha `592331d9…`); FD2 bisect ready host integrity (sha `c4ff708b…`). FD9 proof, boot9 do-not-flash, recovery lines untouched |
| 3 (`@@ -35,15 +58,29 @@`) | Release v0.1.0-alpha status | Validator merged5-era -> merged8 exit 0 (74/0/45 CAMP PASS); added FD11/boot11, FD2 bisect, Moorea stack complete, WinPE usable-with-manual-synthesis (WINPEBUILD absent noted); missing list gains photo-needed + `WINDOWS-HOST-GUIDE.md` UKE pointer. Release asset line (`Mu-a71-boot.img` sha + NOT device-tested) kept byte-identical |
| 4 (`@@ -69,19 +106,27 @@`) | Quickstart (host build) | `fd-build-windows8.sh` pointer -> `fd-build-windows11.sh` (same `config/a71.env` sourcing as windows10 script); pack line -> explicit FD11->boot11 form; validator line merged5 -> merged8; `vendor/` paragraph: gitignored-but-populated `vendor/drivers` (109/10/17/APPLIED), Windows-host UKE/TAS256X staging pointer |
| 5 (`@@ -90,8 +135,11 @@`) | Quickstart next steps | Photo-first step + TEST-GUIDE GUIDE2 §§3–4 downloads / Windows-host pointer added; prior next-step links kept |
| 6 (`@@ -232,10 +280,16 @@`) | Closing verdict tail | FD9-only hang -> FD9 DXE Heap + FD10 Length ASSERT (cause unknown, GCD NEGATIVE, photo needed); FD11/FD2/validator/Moorea/WinPE host-side one-liners; Phase-3 history and still-ahead list kept |

Preserved untouched: all headings/structure, Safety, Verdict, Exact
target, Boot model, Phase 2/3 status (dated history), Layout,
Host-side quick check body, and every pre-existing link/file mention.
Downloads pointers kept via `TEST-GUIDE.md` (GUIDE2 §§3–4).

## Harness results

Existing `scripts/test-readme-status.py` (unmodified) — tokens it
asserts: `DXE Heap`, `FD9`, `SM-A715F`, `Download Mode`, `stock boot`,
DXE Heap hang, do-not-flash boot9, FD8 NOT device-tested, no
unqualified windows-boots/bootable claims, release-asset sha match
vs `RELEASE-AUDIT.md`. All satisfied by the refreshed wording
(boot11/FD11/bisect shas sit on lines naming boot11/windows11/
boot-bisect assets, never on `Mu-a71-boot.img` / windows8 lines):

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-readme-status.py` (post-edit) | **PASS rc0**, 15/15 | `logs/phase-readme2-existing-harness.log` |
| same, post-cleanup | **PASS rc0** | `logs/phase-readme2-existing-harness-postclean.log` |

New `scripts/test-readme2.py` (stdlib only; 28 token checks: boot11
sha prefix/full, FD11 sha prefix, DWC3, NOT-a-flash-fix, bisect sha,
GCD NEGATIVE + no-patch-justified, hang-cause-unknown, ASSERTSCAN
candidates `:529`/`Gcd.c:2791`, photograph/GUIDE2, validator merged8
exit 0 + 74/0, Moorea stack complete + 109 INFs, WinPE manual
synthesis, `WINDOWS-HOST-GUIDE.md`, windows11 script + same-env,
downloads pointer, DXE Heap regression):

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-readme2.py` | **PASS rc0**, 28/28 | `logs/phase-readme2-harness.log` |
| `--seed` (boot11 sha stripped in `tmp/phase-readme2/seed/` copy, self-cleaned) | **FAIL rc1**, exactly the 2 boot11-sha asserts | `logs/phase-readme2-seed.log` |
| post-cleanup PASS / seed | **PASS rc0 / FAIL rc1** (same) | `logs/phase-readme2-harness-postclean.log`, `logs/phase-readme2-seed-postclean.log` |

## Cleanup

- `tmp/phase-readme2/` (pre-edit README copy + seed subdir) deleted;
  verified absent (`logs/phase-readme2-cleanup.log`). Post-cleanup
  harness/seed/existing runs above re-verified after deletion.
- Logs: `logs/phase-readme2-existing-harness.log`,
  `logs/phase-readme2-existing-harness-postclean.log`,
  `logs/phase-readme2-harness.log`, `logs/phase-readme2-seed.log`,
  `logs/phase-readme2-harness-postclean.log`,
  `logs/phase-readme2-seed-postclean.log`,
  `logs/phase-readme2-diff.log`, `logs/phase-readme2-cleanup.log`.
- Deliverables: `README.md` (edited), this audit,
  `scripts/test-readme2.py`, `logs/phase-readme2-*.log`. No device ops,
  no git commit/push.
