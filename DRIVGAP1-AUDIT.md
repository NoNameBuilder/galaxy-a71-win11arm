# DRIVGAP1 audit — missed-INF hunt for unbound merged8 devices

Lane DRIVGAP1. LIGHT host-only static text scan. NO EMULATION/QEMU,
NO builds/compiles, no git ops, INF text scan only (drivers never
executed), real `vendor/` tree NEVER modified. Scratch only
`tmp/phase-drivgap1/` (scan script, removed at end, verified absent;
also prior `tmp/phase-tmpimage339/` scratch verified absent at cleanup).
Logs: `logs/phase-drivgap1-*.log`. Harness: `scripts/test-drivgap1.py`.

Sources read (read-only): `acpi/DEVSWEEP-AUDIT.md` (latest DEVSWEEP on
disk: 95 scopes / 89 HID-bearing / 72 distinct HID, bound 74, unbound-vendor
12, external 3, no-HID 6), `acpi/INBOX12-AUDIT.md` (needs-external 0 proven),
`acpi/PILWIN-AUDIT.md` (by-design exclusions), `acpi/merged8/a71-merged8.dsl`
(live HID re-count this lane), live `vendor/` INF census this lane.
Primary evidence: `logs/phase-drivgap1-census.log`.

## Verdicts (answers first)

- UNBOUND_SCOPE_COUNT 12
- UNBOUND_HID_DISTINCT 5
- INF-FOUND-MISSED_COUNT 0
- NO-INF-ANYWHERE_COUNT 5
- AMBIGUOUS_COUNT 0
- INF_SCANNED_COUNT 112
- VENDOR_DRIVERS_INF_COUNT 110
- DWC3_HOST_INF_COUNT 2
- SEC07150_LINES 20
- SEC07150_FILES 12
- NEEDS-EXTERNAL-PROVEN 0

Headline: **no missed INF exists for any primary unbound HID.** All 5
distinct unbound HIDs (12 scopes) have zero hits — not even a comment
mention — across every live `.inf` under `vendor/` (112 files, text
scan, case-insensitive). DEVSWEEP unbound verdicts stand live.
Control/external trio live state unchanged: `STFT556A` FOUND-KNOWN on
disk (1 INF, already counted external in DEVSWEEP, not missed);
`TAS256X` and `QCOM24A5` still absent from vendor (known external, not
staged, not missed).

Arithmetic: 74+12+3+6=95
Arithmetic: 95-89=6
Arithmetic: 89-72=17
Arithmetic: 12-5=7
Arithmetic: 110+2=112
Arithmetic: 112-110=2

## 1. Unbound scope list (from DEVSWEEP mapping, re-verified live)

DEVSWEEP join: bound-plain 69 + bound-VEN-SEC 1 + bound-CID 2 +
bound-REV 2 = bound 74; unbound-no-INF 12; external-known 3; no-HID 6;
total 95. Primary unbound set (12 scopes / 5 distinct HID):

| HID | Scopes | Count |
|---|---|---:|
| `ACPI0007` | `\_SB.CPU0`–`\_SB.CPU7` | 8 |
| `ACPI000E` | `\_SB.PRTC` | 1 |
| `ACPI000C` | `\_SB.AGR0` | 1 |
| `ACPI0011` | `\_SB.BTNS` | 1 |
| `QCOM2466` (CID `PNP0D40`) | `\_SB.SDC2` | 1 |

Live merged8 re-count this lane (quoted `_HID`/`_CID` strings in
`acpi/merged8/a71-merged8.dsl`): ACPI0007 quoted=8, ACPI000E quoted=1,
ACPI000C quoted=1, ACPI0011 quoted=1, QCOM2466 quoted=1, PNP0D40
quoted=1 (SDC2 `_CID` via `Scope(\_SB.SDC2)` augmentation). Matches
DEVSWEEP/INBOX12 exactly.

## 2. Live vendor INF census (actual counts this lane)

- INF_SCANNED_COUNT 112 under `vendor/` total.
- VENDOR_DRIVERS_INF_COUNT 110 under `vendor/drivers/` (= 109 BSP +
  `fingertips556a/FingerTipS556A.inf`, as DEVSWEEP).
- DWC3_HOST_INF_COUNT 2 under `vendor/dwc3-host/`
  (`XhciDxe.inf`, `XhciPciEmulationDxe.inf` — UEFI DXE INFs, scanned
  anyway, zero target hits).
- SEC07150_LINES 20 / SEC07150_FILES 12 tree-wide live (matches
  DEVSWEEP §5 updated state; supersedes old PILWIN/AUDWIN 17/9 notes).
  Files: qcbtfmuart7150, qcdx7150, qcsubsys7150 (2), qcwlan7150 (2),
  qcacsp7150, qcaudminiport_Extension7150, qcbtfmuart_ext7150,
  qcpilEXT7150, qcsubsys_ext_adsp7150 (3), qcsubsys_ext_cdsp7150 (3),
  qcsubsys_ext_mpss7150 (3), mcfg_subsys_ext7150.
- Brief mentioned "13 patched per stage history"; this lane did not
  recount patch application — live SEC state above (20/12) is the
  actual vendor-tree fact. No vendor file modified.

Scan method (stdlib, `nice -n 10`, ≤60s): every `.inf` under `vendor/`
walked, decoded UTF-16 tolerant (try utf-16, utf-8-sig, utf-8, then
latin-1 fallback; NUL heuristic), then case-insensitive substring
search per target over all lines. Forms covered by the bare-HID
substring: `ACPI\<HID>`, any-prefix `\<HID>` (e.g. QCMS/ADSP), plain
bare HID, Models HardwareIDs and CompatibleIDs lines, comment lines,
and `VEN_QCOM&DEV_<suffix>` forms via suffix patterns `DEV_2466`
(QCOM2466) / `DEV_24A5` (QCOM24A5) plus bare suffix variants `2466` /
`24A5` / `TAS256`. A hit line was additionally classified HWID when
the part after the first comma contains `\`. Zero-hit targets therefore
have no HardwareID, CompatibleID, VEN/DEV, or even comment mention.

## 3. Per-HID verdict table (primary unbound set)

| HID (scopes) | DRIVGAP1 verdict | Evidence (live scan, 112 INFs) | INBOX12 disposition (restated) |
|---|---|---|---|
| `ACPI0007` (CPU0–CPU7, 8) | NO-INF-ANYWHERE | 0 hit lines / 0 HWID lines / 0 files in 112 INFs | inbox-expected (inferred, LOW) — standard ACPI processor ID, no local named class |
| `ACPI000E` (PRTC, 1) | NO-INF-ANYWHERE | 0 hit lines / 0 HWID lines / 0 files in 112 INFs | unknown — no local named inbox class proven |
| `ACPI000C` (AGR0, 1) | NO-INF-ANYWHERE | 0 hit lines / 0 HWID lines / 0 files in 112 INFs | unknown — pseudo-device, PEP0-fed in DSDT, no external consumer evidenced |
| `ACPI0011` (BTNS, 1) | NO-INF-ANYWHERE | 0 hit lines / 0 HWID lines / 0 files in 112 INFs | inbox-expected (MEDIUM) — named inbox `HidInterrupt.sys` via PM01/QCOM1430 |
| `QCOM2466` + CID `PNP0D40` (SDC2, 1) | NO-INF-ANYWHERE | `QCOM2466` 0, `DEV_2466`/`2466` 0, `PNP0D40` 0 — 0 files in 112 INFs | inbox-expected (bind HIGH / runtime MEDIUM) — Microsoft SDA contract, sample `sdhc.inx` model `ACPI\PNP0D40`, `sdhc.sys` |

Verdict counts (distinct primary HID rows): INF-FOUND-MISSED 0,
NO-INF-ANYWHERE 5, AMBIGUOUS 0. No quoted INF line exists to quote for
the NO-INF-ANYWHERE rows — absence was searched over INF_SCANNED_COUNT
112 files, all lines, case-insensitive, forms in §2.

INBOX12 restated without re-opening: needs-external-driver 0 proven
(NEEDS-EXTERNAL-PROVEN 0). Absence of a vendor INF alone proves no
external driver is required; inbox-expected groups are expected to
have 0 vendor tokens.

## 4. External-trio control (searched live, already accounted)

Not part of the 12-scope primary set; searched as control to prove the
scan would have found a hit if present:

| HID (scope) | Live vendor result | Quoted line / note |
|---|---|---|
| `STFT556A` (TSC1) | FOUND-KNOWN (not missed) | `vendor/drivers/fingertips556a/FingerTipS556A.inf:40`: `%DeviceDesc% = FingerTipS556A, ACPI\STFT556A` (HWID line; also comment :13 devcon example). 1 file. Already DEVSWEEP external tier, 110th INF. |
| `TAS256X` (SPK1) | NO-INF in vendor (known external) | 0 hits incl. `TAS256` variant in 112 INFs. External `tas256X_win.inf` not staged in vendor — known gap vs vendor, not a missed on-disk INF. |
| `QCOM24A5` (UFS0) | NO-INF in vendor (known external) | 0 hits incl. `DEV_24A5`/`24A5` variants in 112 INFs. External `uke_ufs.inf` patches only, not staged — known gap vs vendor, not missed. |

External controls: FOUND-KNOWN 1 (`STFT556A`), NO-INF-VENDOR 2
(`TAS256X`, `QCOM24A5`). The `STFT556A` positive control proves the
UTF-16-tolerant text scan detects a real `ACPI\` Models line.

## 5. Excluded-by-design (restated, not re-opened)

Per PILWIN/DEVSWEEP, restated only — this lane does not re-open:

- QWLN no-HID: `\_SB.AMSS.QWLN` has no `_HID` (`_ADR` holder inside
  AMSS); WLAN child `QCMS\VEN_QCOM&DEV_142B` is driver-created by
  qcsubsys and binds via `qcwlan7150.inf` SEC×2. Live DSL re-check:
  QWLN Device line present, no HID claimed.
- 6 no-HID scopes total: `UFS0.DEV0`, `URS0.USB0`, `URS0.USB0.RHUB`,
  `URS0.USB0.RHUB.PRT1`, `GPU0.MON0`, `AMSS.QWLN` (95−89=6) — child/
  holder nodes, not HID gaps.
- VENUS / MODEM / SLPI / GFXSUC / MBA: no ACPI Device scope in merged8
  (PILWIN negatives). Live re-check this lane: 0 Device lines and 0
  occurrences of each token `VENUS`, `MODEM`, `SLPI`, `GFXSUC`, `MBA`
  as device names in the DSL. Not unbound HIDs; no hunt applies.

## 6. Gaps

- Missed INFs on disk: **none**. INF-FOUND-MISSED_COUNT 0 across the
  primary unbound set; AMBIGUOUS_COUNT 0 (no candidate INFs at all).
- Unknown-residual (unchanged from INBOX12): PRTC `ACPI000E` and AGR0
  `ACPI000C` (2 scopes) lack any local named inbox class; whether
  Windows binds them inbox cannot be proven from local evidence.
  CPU0–CPU7 `ACPI0007` inbox path is inferred LOW. SDC2 `QCOM2466`/
  `PNP0D40` bind contract is HIGH but generic-driver runtime on MSM
  SDCC is untested on device.
- Not-staged externals (known, not missed): SPK1 `TAS256X` and UFS0
  `QCOM24A5` have no INF anywhere under live `vendor/` (112 scanned);
  staging their external INFs remains a coordinator decision outside
  this report-only lane. No patches proposed or applied this lane.

## 7. Harness / seed / cleanup

`scripts/test-drivgap1.py` (stdlib, `nice -n 10`): asserts audit
verdict/count tokens (counts and verdicts in §Verdicts/§3, HID and
path tokens, quoted `STFT556A` line, exclusion tokens QWLN/VENUS/
MODEM/SLPI/GFXSUC/MBA, `HidInterrupt.sys`, arithmetic) with regex
guards on key counts; live spot-check re-scans every `.inf` under
`vendor/` (UTF-16 tolerant, case-insensitive) for one primary HID —
`QCOM2466` incl. `DEV_2466` must yield 0 files (NO-INF-ANYWHERE live
re-check) — and the `STFT556A` control must be found in
`fingertips556a/FingerTipS556A.inf`.

- Normal: PASS rc0 (`logs/phase-drivgap1-harness.log`).
- Seed `--seed`: copy of audit in `tmp/phase-drivgap1/seed-audit.md`
  with count token flipped 112→113 (all occurrences in copy):
  FAIL rc1 expected (`logs/phase-drivgap1-seed.log`); seed copy
  self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-drivgap1-harness-postclean.log`), seed FAIL rc1
  (`logs/phase-drivgap1-seed-postclean.log`), scratch absent verified
  (`logs/phase-drivgap1-cleanup.log`, incl. tmpimage339 absent).

Deliverables only: this audit, `scripts/test-drivgap1.py`,
`logs/phase-drivgap1-*.log`.
