# SURYACLONE audit — surya WoA pack clone + RTC/PRTC grep (host-only)

Lane SURYACLONE. Sources (read-only): `acpi/RTCSURYA-AUDIT.md` (surya
shorthand `remtrik-stuff/windows_oem_xiaomi_surya@6ea85c2f243` from
TOUCHWIN audit; luana 0; a52sxq full-URL pack had 0 RTC hits — pattern
precedent), `acpi/TOUCHWIN-AUDIT.md` shorthand lines verbatim below.
Shallow clone own scratch only (`tmp/phase-suryaclone/`), grep only,
no device ops, no project git ops. Clone deleted at lane end, verified
empty. Harness `scripts/test-suryaclone.py` (stdlib, clone-mode +
post-cleanup static); logs `logs/phase-suryaclone-*.log`.

## Verdicts (answers first)

| # | Question | Verdict | Evidence |
|---|---|---|---|
| 1 | Clone | OK. URL derived per brief (`https://github.com/remtrik-stuff/windows_oem_xiaomi_surya` — only allowed derivation, owner/repo from shorthand; not a recorded project URL, RTCSURYA counted full-URL `remtrik`=0). HEAD == recorded commit | §1, `logs/phase-suryaclone-clone.log` |
| 2 | RTC/PRTC in surya INFs | **0 hits all tokens** in 27 INFs: `ACPI000E` 0, `PRTC` 0, `RTCFLASH` 0, Models-RTC 0, word `RTC` any-line 0, INF filenames containing `RTC` [] | §2, `logs/phase-suryaclone-grep.log` |
| 3 | Package spec | **NONE.** No RTC INF hit → no INF name/HID/Class/.sys to stage. Surya also lacks an `ACPI000E` client; Windows time on surya rides ACPI firmware / inbox path outside this pack (pack binds no RTC device) | §2–§3 |
| 4 | Bonus `RtcAlarmSupport` | Surya: **absent** (0 lines in 0 files; no QcPmicApps-variant INF in pack at all). A71 vendor: `=0` verbatim §3 | §3 |

## 1. Clone record

- Shorthand verbatim (`acpi/TOUCHWIN-AUDIT.md:70`):
  "`remtrik-stuff/windows_oem_xiaomi_surya@6ea85c2f243` |
  `Drivers/Touch/nt36xxx.inf` | `ACPI\NTTS36672C`, HIDClass
  ("Renegade Project")" (also :51 `remtrik-stuff/windows_oem_xiaomi_surya`
  + `_vayu`, :104 same shorthand).
- Clone: `git clone --depth 1 https://github.com/remtrik-stuff/windows_oem_xiaomi_surya tmp/phase-suryaclone/surya`
  → exit 0, 516 files. `git rev-parse HEAD` =
  `6ea85c2f24355f75634ac40f5a1fda7423326ff3`, i.e. recorded prefix
  `6ea85c2f243` is HEAD itself ("Switch"); checkout of recorded commit
  is a no-op detached HEAD at that commit. Full recorded commit:
  `6ea85c2f24355f75634ac40f5a1fda7423326ff3`.
- Top-level layout (excl `.git`): 4 dirs — `Drivers`, `Platform`,
  `Settings`, `Setup` — + 3 files (`CODE_OF_CONDUCT.md`, `LICENSE.md`,
  `README.md`; 8 top entries incl `.git`).
  Total files excl `.git`: 516. INFs: 27 (Drivers 4, Platform 21,
  Settings 1, Setup 1).

## 2. RTC/PRTC grep (INFs only, UTF-16/UTF-8 decoded, 27 INFs)

Full log `logs/phase-suryaclone-grep.log`. Census verbatim:

- `ACPI000E`: **0 lines** in 0 files (no paths, no Models lines).
- `PRTC`: **0 lines** in 0 files.
- `RTCFLASH`: **0 lines** in 0 files.
- Models-RTC (word `RTC` on a line with `ACPI\`): **0 lines**.
- Word `RTC` any-line: **0 lines** in 0 files.
- INF filenames containing `RTC`: **[]**.
- `RtcAlarmSupport`: **0 lines**; `RtcAlarm`: **0 lines**.
- Decode sanity: `Drivers/Touch/nt36xxx.inf` Models line found verbatim
  `%TchDriver_Device_Desc% = TchDriver_Device.NT, ACPI\NTTS36672C`
  (1 hit) — grep path works, zeros are real absences, not decode misses.
- PMIC-adjacent: no QcPmicApps-variant INF exists in pack; only PMIC
  token hits are `Platform/Extensions/PMIC/BatteryCurrentLimiter/x3n_fgbclext.inf`
  :33 `ACPI\VEN_QCOM&DEV_147F&SUBSYS_IDP07150`, :36 `[PMIC_Ext_Inst.NT]`,
  :38 `[PMIC_Ext_Inst.NT.HW]` (battery limiter ext, no `RtcAlarm` key).
  `QCOM142F`/`QCOM1427`/`PmicApps`: 0 in surya INFs.

## 3. RtcAlarmSupport compare + verdict

- Surya value: **absent** — no `RtcAlarmSupport` token in any of the
  27 INFs, and no PMIC-Apps INF to carry it. Bonus 1-line answer:
  surya pack `RtcAlarmSupport` = (absent).
- A71 comparator (Moorea vendor, verbatim):
  `vendor/drivers/Drivers/SOC/PMIC/Apps/QcPmicApps7150.inf:58`:
  `HKR, RtcAlarm,               "RtcAlarmSupport",       %REG_DWORD%, 0`
  — A71 `RtcAlarmSupport`=0, sole vendor hit (1 occurrence repo-wide
  in vendor INFs). Surya has no equivalent key at any value.
- **Verdict: surya also lacks an RTC client in its WoA pack** — same
  negative as a52sxq clone (RTCSURYA §2, 0/23) and Moorea BSP (0/110).
  **Package spec: NONE.** No INF binds `ACPI000E`; nothing to stage.
  Windows time on surya must come from firmware/ACPI or inbox path
  outside this pack (pack-scoped statement only; no RTC device bound).

## 4. Harness

`python3 scripts/test-suryaclone.py` (stdlib): clone-mode (clone
present) asserts HEAD == `6ea85c2f24355f75634ac40f5a1fda7423326ff3`,
27 INFs, all RTC tokens 0 (incl. `RtcAlarmSupport`, Models-RTC),
`nt36xxx.inf` NTTS36672C sanity hit; post-cleanup static mode (clone
absent) asserts audit tokens, TOUCHWIN shorthand verbatim, vendor
A71 `RtcAlarmSupport` =0 line verbatim, and scratch absent. Seed: tmp
grep copy of `acpi/PEPWIN-AUDIT.md` under `tmp/phase-suryaclone/seed/`
with first `ACPI000E` flipped to `ACBPI000E` must FAIL the expected
count (5→4); normal run asserts this discriminator, `--seed-only`
exits 1 (expected). Scratch self-removed; clone deleted separately,
verified empty (`tmp/phase-suryaclone/` absent post-cleanup). Logs:
`logs/phase-suryaclone-clone.log`, `phase-suryaclone-grep.log`,
`phase-suryaclone-harness.log`, `phase-suryaclone-seed.log`,
`phase-suryaclone-harness-postcleanup.log`,
`phase-suryaclone-seed-postcleanup.log`.
