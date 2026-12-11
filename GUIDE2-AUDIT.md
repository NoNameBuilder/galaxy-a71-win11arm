# GUIDE2-AUDIT — TEST-GUIDE.md consolidation (lane GUIDE2)

Host-only docs edit. No device ops, no git ops. Only project file
edited: `TEST-GUIDE.md` (plus this audit, the harness, and logs).
Scratch only `tmp/phase-guide2/`, deleted at lane end.

## Diff summary

- `TEST-GUIDE.md`: 275 → 409 lines (+134 net). Unified diff 149 lines:
  135 added lines (appended `## 2026-12 update (GUIDE2)` section),
  1 line replaced (stale troubleshooting row, below). All existing
  steps, safety rules, prerequisites, and references preserved
  verbatim — checked by harness preservation tokens (Step 1
  `fastboot boot out/Mu-a71-boot.img`, Step 1 `was flashed with
  heimdall` token, Step 2/3 headings).

## Stale rows fixed

- Troubleshooting "DxeCore assert / Length hang" row: old text named
  `Gcd.c:2518 suspect, GCD cause under investigation`. Replaced with
  the two binary-proven candidates and a pointer to the photo step.
  Sources: `acpi/GCD-AUDIT.md` (NEGATIVE — neither candidate reachable
  modelled), `acpi/ASSERTSCAN-AUDIT.md` (exactly 2 non-boilerplate
  DxeCore Length asserts in FD10/FD11).
- No other existing rows changed. Step 1 note: `TEST-GUIDE.md` Step 1
  itself uses `fastboot boot` (no heimdall command exists in the
  original Step 1; the word `heimdall` appears in the FD9 hang note).
  The GUIDE2 photo step therefore gives the heimdall flash pattern
  from `FD10-REPORT.md` (`heimdall flash --BOOT out/Mu-a71-boot10.img`,
  rc=0 device history), extended to boot11.

## Sections added (all under `## 2026-12 update (GUIDE2)`)

1. **ASSERT photo step** — photograph now if still on screen; needed
   lines `ASSERT [module] file(line): expression` + line above;
   exact candidates `ASSERT [DxeCore]
   MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0` and
   `ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded`
   with preceding `CoreInitializeMemoryServices:` /
   `BaseAddress - 0x… Length - 0x… MinimalMemorySizeNeeded - 0x…`
   lines. Spec source: `acpi/DEBUGCAP-AUDIT.md` (FB 90×100, no
   scrollback, assert+DEBUG_INFO are last lines, frozen by
   `CpuDeadLoop()`), candidates from `acpi/GCD-AUDIT.md` +
   `acpi/ASSERTSCAN-AUDIT.md`. Phone-off path: flash only to get the
   photo, same hang expected; boot11 ready but NOT a fix
   (`BOOT11-AUDIT.md` FLASH-GATE, `FD11IASL-AUDIT.md`).
2. **PIT capture** — `heimdall detect` then
   `heimdall print-pit > tmp/phase-flash-pit.txt`, Download-mode
   caveat (stop if detect fails; PIT-AUDIT: device was NOT in
   Download mode, print-pit not run; prior dump is a failed
   connection log). Source: `PIT-AUDIT.md` capture spec.
3. **Downloads still needed** — AP tarball exact filename
   `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`
   + samfw search strings model `A715F` / PDA `A715FXXSBDXB1`
   (`RECOVERYALT-AUDIT.md` §4, no AP tarball local); Win11 ARM64 ISO
   pattern `Win11_ARM64.iso` (`WINIMG-AUDIT.md` §3, exact Microsoft
   filename UNKNOWN there); WinPE local-zip manual-copy fix
   (`WINPECHK-AUDIT.md` §3–4); optional `sudo pacman -S ntfs-3g`
   (`WINIMG-AUDIT.md`: ntfs-3g absent, gates production `--apply-wim`).
4. **Drivers build pointer** — `WINDOWS-HOST-GUIDE.md`: uke UFS →
   `vendor/drivers/Storage/UKEUFS/` (guide §4 proposed subdir, trio
   co-located), tas256X → `vendor/drivers/tas256X_win/` (exact trio);
   explicit `--drivers-dir vendor/drivers` trap; unsigned/test-sign
   state.
5. **Status snapshot table** — boot10 1533952 B sha `ccc3478c…`
   (`FD10-REPORT.md`); boot11 1564672 B sha `592331d9…` + FD11 sha
   `5989059b…` (`BOOT11-AUDIT.md`); WinPE status per snapshot —
   `WINPEBUILD-AUDIT.md` absent at snapshot, so `WINPECHK-AUDIT.md`
   used (usable-with-manual-synthesis, real-tree builder rc 0;
   host `out/a71-winpe.img` stat-verified this lane 1677721600 B);
   validator merged8 exit 0 74/0/45 (`acpi/CHECKINT-AUDIT.md`);
   GCD negative 1-line (`acpi/GCD-AUDIT.md`: modelled Length
   `0x966000` vs Minimal `0x1D2000`).

## Harness

`scripts/test-guide2.py` (Python stdlib only): 32 token checks —
GUIDE2 header, photo step + both exact candidate screen texts,
90×100/no-scrollback spec, boot11 NOT-fix, both heimdall flash
commands, PIT detect + print-pit commands, AP filename, samfw
strings, ISO pattern, ntfs-3g line, WinPE copy fix, drivers pointer
+ staging dirs, boot10/boot11 shas, merged8 exit-0 line, GCD
negative, plus original-guide preservation tokens (Step 1
`fastboot boot`, Step 1 heimdall token, Step 2/3 headings,
prerequisites, safety rules).

- Live: PASS rc 0, 32/32 (`logs/phase-guide2-harness.log`).
- Seed `--seed` (removes AP filename in `tmp/phase-guide2/` copy):
  FAIL rc 1, exactly the AP token (`logs/phase-guide2-seed.log`).
- Post-cleanup re-run PASS rc 0 (`logs/phase-guide2-postclean.log`);
  harness needs nothing from scratch.

## Deliverables / cleanup

- `TEST-GUIDE.md` (edited), `GUIDE2-AUDIT.md` (this file),
  `scripts/test-guide2.py`, `logs/phase-guide2-*.log`.
- `tmp/phase-guide2/` (orig copy, diff, seed copy) deleted at lane
  end; verified absent (`logs/phase-guide2-cleanup.log`).
