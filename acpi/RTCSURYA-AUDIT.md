# RTCSURYA audit — sister-device (surya + SM7150 WoA) RTC driver evidence in project records (host-only)

Lane RTCSURYA. Sources (read-only): `acpi/PMICRTC-AUDIT.md`,
`acpi/PRTC2-AUDIT.md`, `INVENTORY.md` sister rows, repo-wide `*.md` grep
for `surya`/`luana`/`ACPI000E`/`PRTC`/`RTCFLASH`, plus (Task 2) a shallow
clone of the one full-URL sister WoA driver-pack recorded verbatim in
project files. No device ops, no project git ops, no staging. Scratch
`tmp/phase-rtcsurya/` only, clone deleted at lane end, verified empty.
Harness `scripts/test-rtcsurya.py` (stdlib); logs
`logs/phase-rtcsurya-*.log`.

## Verdicts (answers first)

| # | Question | Verdict | Evidence |
|---|---|---|---|
| 1 | New record hits for `ACPI000E`/`PRTC`/`RTCFLASH` outside PRTC2/PMICRTC/INBOX12/DEVSWEEP | 6 files, 43 lines, occurrences `ACPI000E`=11 `PRTC`=38 `RTCFLASH`=5; only `MERGE2-REPORT.md:75` is new-ish, rest restates PEPWIN §4 / RTCFLASH; PUSH37/38/39 hits are `PRTC2` lane-name/commit prose, no RTC driver evidence | §1 verbatim |
| 2 | Sister WoA driver-pack clone | Full URL recorded for Samsung A52sxq pack → cloned, 23 INFs, **0 hits** all tokens. Surya-specific pack recorded **only as shorthand** (`remtrik-stuff/windows_oem_xiaomi_surya@6ea85c2f243`), no full `https://` URL anywhere → **not cloned, no URL invented** | §2, `logs/phase-rtcsurya-clone.log` |
| 3 | Known WoA RTC driver exists-in-records? | **NO.** Sister DSDTs ship the `ACPI000E` PRTC device, but no record names any INF/`Class`/`.sys` binding it (Moorea 0/110 PRTC2; A52sxq clone 0/23 here). **No package spec** (no INF name + HID) exists for a later staging lane | §2–§3 |
| 4 | A71 impact | Time/alarm dead without an `ACPI000E` client driver — PRTC `_GRT`/`_SRT` never invoked from Windows (PMICRTC §4) | §3 |

Overall grep scope (live, this lane): 240 `*.md` files excluding `tmp/`,
`.git/`, `vendor/`, and this audit. Whole-scope counts (case-sensitive
except surya/luana case-insensitive): `surya` 233 occurrences / 27 files,
`luana` **0 / 0**, `ACPI000E` 39 / 7, `PRTC` 117 / 10, `RTCFLASH` 28 / 5. Harness re-grep
excludes this audit file itself (self-exclusion, as PRTC2's pre-audit
snapshot excludes PRTC2 files); counts above are the live expected set.

## Sister rows — INVENTORY.md vs records

- `INVENTORY.md`: `surya` **0**, `luana` **0** occurrences (live harness
  assert). INVENTORY has no surya sister row; its generic "sister"
  mentions (GPU/display/speakers status, INVENTORY.md:33,88,95) name no
  surya RTC state. The surya Windows-✅ status lives elsewhere:
- `RESEARCH.md:52-55`: "- **surya** (Poco X3 NFC, SM7125): Active,
  Windows Boot ✅. Windows: storage/SD/buttons/battery/USB host/WLAN/
  CPU/touch/BT/GPS/mobile data/display ✅; charging/NFC/USB device ⚠️;
  GPU/camera/speakers/mic/vibration/sensors/fingerprint ❌." — RTC/time
  is **absent** from the ✅ list (and from ❌ list): unlisted, not proven.
- `TEST-GUIDE.md:14-15`: "its surya sister is Windows-PE/UEFI-only in
  the same sense" — characterization conflict with RESEARCH's ✅ boot
  preserved, not resolved here; neither source names an RTC driver.
- `luana`: **0 hits in all 240 `*.md`** (excluding this audit) — records silent on
  luana RTC entirely.

## 1. Task 1 — every `*.md` hit for `ACPI000E`/`PRTC`/`RTCFLASH` outside PRTC2/PMICRTC/INBOX12/DEVSWEEP (verbatim lines)

Excluded files: `acpi/PRTC2-AUDIT.md`, `acpi/PMICRTC-AUDIT.md`,
`acpi/INBOX12-AUDIT.md`, `acpi/DEVSWEEP-AUDIT.md` (plus this audit, self).
Remaining hit files: `MERGE2-REPORT.md` (`ACPI000E`=0 `PRTC`=1
`RTCFLASH`=0, 1 line), `PUSH37-AUDIT.md` (0/2/0, 2 lines),
`PUSH38-AUDIT.md` (0/4/0, 4 lines), `PUSH39-AUDIT.md` (1/4/0, 4 lines;
landed mid-lane, folded into the live expected set),
`acpi/PEPWIN-AUDIT.md` (5/8/3, 14 lines), `acpi/RTCFLASH-AUDIT.md`
(5/19/2, 18 lines). Totals: `ACPI000E`=11, `PRTC`=38, `RTCFLASH`=5
(43 lines). Verbatim:

```text
MERGE2-REPORT.md:75: | new | ABD `PEP0.FLD0` vs perfect2 | no collision: perfect2's only `FLD0` is `PRTC.FLD0` (different scope); `ABD.ROP1` exists in base |
PUSH37-AUDIT.md:45: - Not staged/committed: PRODREHEARSE/PAGETBL/CAP128/PEPWIN/GCD2357/PRTC2
PUSH37-AUDIT.md:54:   SCRIPTDIFF/AUDSTACK/BDSWIN/CAP128/GCD2357/PEPWIN/PRTC2 audits + tests
PUSH38-AUDIT.md:48: - Not staged/committed: PRODREHEARSE/PAGETBL/HARNSWEEP/PRTC2/SECASSERT/
PUSH38-AUDIT.md:50:   PILPGMRECOVER/SCRIPTDIFF/AUDSTACK/BDSWIN/PRODREH/PRTC2); `config/a71.env`;
PUSH38-AUDIT.md:58:   SCRIPTDIFF/AUDSTACK/BDSWIN/PRTC2 audits + tests incl
PUSH38-AUDIT.md:74:   (incl. PRODREHEARSE/PAGETBL/HARNSWEEP/PRTC2/SECASSERT/PRISTINEBUILD/
PUSH39-AUDIT.md:7: - Subject: `work: PRTC ACPI000E residue (no driver evidence), push38 record`
PUSH39-AUDIT.md:27: whitelist worktree size (largest `acpi/PRTC2-AUDIT.md` 11,378 bytes;
PUSH39-AUDIT.md:34: | acpi/PRTC2-AUDIT.md | new |
PUSH39-AUDIT.md:50:   PRTC2 is whitelist in this push (removed from excluded tokens).
acpi/PEPWIN-AUDIT.md:1: # PEPWIN audit — PEP0 platform-extension bind + AGR0 wake path + PRTC addendum (host-only static)
acpi/PEPWIN-AUDIT.md:5: :1316-1321, PRTC :212-269), `vendor/drivers/**.inf` (110 INFs,
acpi/PEPWIN-AUDIT.md:8: `acpi/RTCFLASH-AUDIT.md`. No device ops, no git ops. Scratch
acpi/PEPWIN-AUDIT.md:19: | PRTC | vendor tokens **0**; Windows inbox RTC class **UNKNOWN** from repo only (unchanged from INBOX12) | §4 |
acpi/PEPWIN-AUDIT.md:57: from PRTC's `FLD0, 192` @0x0002/0x18 (:229-239).
acpi/PEPWIN-AUDIT.md:108: ## 4. PRTC addendum (bounded)
acpi/PEPWIN-AUDIT.md:110: DSL block (:212-269, unchanged): `_HID "ACPI000E"`, `_DEP {\_SB.PMAP}`,
acpi/PEPWIN-AUDIT.md:116: Vendor INF tokens (110 INFs): `ACPI000E` **0**, `PRTC` **0**,
acpi/PEPWIN-AUDIT.md:124: repo audits/reports finds `ACPI000E` only in `DEVSWEEP-AUDIT.md`,
acpi/PEPWIN-AUDIT.md:125: `INBOX12-AUDIT.md`, `RTCFLASH-AUDIT.md`; `Class = RTC` 0 hits in
acpi/PEPWIN-AUDIT.md:127: `RTCFLASH-AUDIT.md`:130-133 states inbox binding of `ACPI000E`
acpi/PEPWIN-AUDIT.md:151: AGR0 `_PUR`/`_OST` tokens + absences, PRTC tokens + absences.
acpi/PEPWIN-AUDIT.md:156: (`platext`, `pepsubsys`, `PNP0D80`, `DEV_1419&SUBSYS`, `ACPI000E`,
acpi/PEPWIN-AUDIT.md:157: `ACPI000C`, `PRTC`, `PNP0B00`, word `RTC`, `Class = RTC`). Audit
acpi/RTCFLASH-AUDIT.md:19: `RTCFLASH_DTDIR` env overrides the DT root.
acpi/RTCFLASH-AUDIT.md:29: (DEVICE-GAP-AUDIT.md:70), not UNKNOWN. RTC (`PRTC`) and vibrator
acpi/RTCFLASH-AUDIT.md:30: hardware produce no sister-only row at all: PRTC is already in the
acpi/RTCFLASH-AUDIT.md:37: PRTC/PMAP/ABD verified present in merged7 (PRTC line 212) and the
acpi/RTCFLASH-AUDIT.md:40: `acpi/merged6/a71-merged6.dsl`: `\_SB.PRTC` present once
acpi/RTCFLASH-AUDIT.md:41: (PRTC is PMAP's sibling, not its child — PMAP closes first;
acpi/RTCFLASH-AUDIT.md:43: (line 213, HID `ACPI000E`, `_STA 0x0B`, `_DEP {\_SB.PMAP}`,
acpi/RTCFLASH-AUDIT.md:49: PRTC; `PNP0B00` 0 hits; no `HWNL`/`HWNH` names; `PM02` absent
acpi/RTCFLASH-AUDIT.md:55:   QCOM142F, PRTC:426 ACPI000E (body identical to merged6 incl. I2C
acpi/RTCFLASH-AUDIT.md:63:   QCOM082F, PRTC:500 ACPI000E, HWN0:52181 QCOM086D, HWNS:53134
acpi/RTCFLASH-AUDIT.md:69:   in either sister. SM7150 has no CMOS; the only RTC surface is PRTC.
acpi/RTCFLASH-AUDIT.md:73: - `ACPI000E`: in **0/109** INFs. No BSP INF binds the RTC device.
acpi/RTCFLASH-AUDIT.md:89: | RTC-PRTC | ALREADY-IN-MERGED6 | DT: `pm6150.dtsi:145` rtc@6000 `qcom,pm8941-rtc` reg 0x6000/0x6100 IRQ `<0 0x61 1 EDGE_RISING>`; `sm7150-samsung-a71.dts:1549` `&pm6150_rtc` okay; stock-a71.dts:4291 `qcom,qpnp-rtc` rw@6000 reg 0x6000/0x100, alarm@6100 IRQ `<0 0x61 0x01 0>`; overlay r07: RTC word 0 hits (base inherits). Sisters ship identical \_SB.PRTC (above); merged6 carries it verbatim. No `_CRS` on PRTC anywhere (transport = ABD GenericSerialBus field, not DT SPMI regs — `_CRS ⊆ DT` vacuous). | Time/alarm ride PRTC `_GRT`/`_SRT` over the ABD field. If ABD/PEP0 region fails at runtime, no usable RTC device: Windows Time falls back to network sync only, RTC alarm wake dead. Not boot-blocking (sisters ship the same device). Re-adding PRTC would duplicate merged6. |
acpi/RTCFLASH-AUDIT.md:101: candidate is either already in merged6 (RTC-PRTC) or negative
acpi/RTCFLASH-AUDIT.md:104: merged6 PMAP/PRTC/ABD trio intact (PRTC `_DEP` and ABD field are
acpi/RTCFLASH-AUDIT.md:114: - `acpi/RTCFLASH-AUDIT.md` (this file)
acpi/RTCFLASH-AUDIT.md:130: - Whether Windows binds `ACPI000E` via an inbox driver cannot be
acpi/RTCFLASH-AUDIT.md:132:   only that both sisters and merged6 ship PRTC identically with no
```

Reading of the new-evidence set (outside the four excluded audits):

- `MERGE2-REPORT.md:75` — only non-audit file; a scope-collision note
  (`PRTC.FLD0` vs `PEP0.FLD0`), no driver claim.
- `PUSH37-AUDIT.md` / `PUSH38-AUDIT.md` / `PUSH39-AUDIT.md` — all 10
  lines are the `PRTC2` lane name (substring `PRTC` inside `PRTC2`;
  PUSH39:7 also carries one `ACPI000E` in its subject string), commit
  staging prose; zero RTC driver evidence.
- `acpi/PEPWIN-AUDIT.md:116,124-127` — restates the negative: vendor
  INF tokens `ACPI000E` **0**, `PRTC` **0**; "`Class = RTC` 0 hits".
- `acpi/RTCFLASH-AUDIT.md:55,63,73,89,130-132` — the actual sister
  evidence (below); no file in this set names a binding INF.

## 2. Task 2 — sister WoA driver-pack clone (URL recorded verbatim only)

URL audit (all `*.md`, verbatim `https://github.com/...` lines):

- **Surya-specific pack: NO full URL recorded.** The surya Windows OEM
  pack appears only as owner/repo shorthand in `acpi/TOUCHWIN-AUDIT.md`:
  :51 "`remtrik-stuff/windows_oem_xiaomi_surya` + `_vayu`", :70
  "`remtrik-stuff/windows_oem_xiaomi_surya@6ea85c2f243` |
  `Drivers/Touch/nt36xxx.inf` | `ACPI\NTTS36672C`, HIDClass", :104
  "`remtrik-stuff/windows_oem_xiaomi_surya`, fw bins alongside". No
  `https://github.com/remtrik-stuff/...` line exists in any `*.md`
  (harness-counted: full-URL regex hits for `remtrik` = 0). Per brief
  (no web search, no invented URL) that repo was **not cloned**. Its
  TOUCHWIN-recorded content is a touch INF only
  (`Drivers/Touch/nt36xxx.inf` → `ACPI\NTTS36672C`); no RTC INF is
  recorded for it either way.
- **Full URL recorded (cloned):**
  `https://github.com/Project-Aloha/windows_oem_samsung_a52sxq`
  verbatim at `TOUCHVENDOR-AUDIT.md:26` ("- Repo:
  `https://github.com/Project-Aloha/windows_oem_samsung_a52sxq`"),
  `TOUCHVENDOR-AUDIT.md:104` and `acpi/TOUCHSTAGE-AUDIT.md:281` (clone
  commands), `acpi/TOUCHSTAGE-AUDIT.md:38` (Source). Samsung sister WoA
  OEM driver-pack; recorded commit `@da4c28f26ea` matches clone HEAD.
- Shallow clone (own scratch only):
  `git clone --depth 1 https://github.com/Project-Aloha/windows_oem_samsung_a52sxq tmp/phase-rtcsurya/a52sxq`
  → HEAD `da4c28f26ea886c66691537d0c432cd2377d2309` (288 files).
  INF-token grep only (UTF-16/UTF-8 decoded, `*.inf`, 23 INFs:
  Drivers 4, Extensions 3, Platform 12, Settings 1, Setup 2,
  Signature 1), full log `logs/phase-rtcsurya-clone.log`:
  - `ACPI000E`: **0 lines** in 0 files (no file paths, no Models lines).
  - `PRTC`: **0 lines** in 0 files.
  - `RTC` word on Models lines (`ACPI\` present): **0 lines**.
    RTC-adjacent any-line (`RtcAlarm` / word `RTC`): **0 lines**.
    INF filenames containing `RTC`: **[]**.
- Other full-URL packs recorded but not cloned this lane: Moorea BSP
  `https://github.com/Project-Aloha/windows_silicon_qcom_moorea`
  (`acpi/SUBSYS-AUDIT.md:10` etc.) — its exact tree is already vendored
  in-repo as `vendor/drivers/` and was scanned by PRTC2 (110 INFs,
  `ACPI000E`/`PRTC` 0, `Class = RTC` 0); Silicium-ACPI
  (`https://github.com/Project-Silicium/Silicium-ACPI`, `ACPI-CHECK.md:22`)
  ships DSDTs not driver INFs, and RTCFLASH already clone-verified the
  surya/a52q PRTC blocks from it (below).

Sister-device shape (records, RTCFLASH-AUDIT): surya DSDT
`Platforms/Xiaomi/surya/Decompiled/DSDT.dsl` PRTC:426 `ACPI000E`
"body identical to merged6 incl. I2C field on `\_SB.ABD.ROP1`"
(RTCFLASH:54-56); a52q PRTC:500 `ACPI000E` (RTCFLASH:62-63);
"`PNP0B00`: 0 hits in both DSDTs. RTC identifier (`\bRTC\b`,
`RtcAlarm`): 0 hits in both" (RTCFLASH:67-69). Deviceless ≠
driver-bound: both sisters enumerate PRTC, neither record set binds it.

## 3. Task 3/4 — verdict + A71 impact

- **Known WoA RTC driver exists-in-records: NO.** Every record-level
  and clone-level check is negative: Moorea BSP 0/110 INFs (PRTC2 §2–3,
  RTCFLASH:73 "in **0/109** INFs. No BSP INF binds the RTC device"),
  A52sxq pack clone 0/23 INFs (§2), surya pack recorded content is
  touch-only (TOUCHWIN:70), surya Windows ✅ subsystem list omits RTC
  (RESEARCH:52-55), luana 0 record hits. RTCFLASH:130-132 stands:
  "Whether Windows binds `ACPI000E` via an inbox driver cannot be
  proven from BSP/sister evidence alone".
- **Package spec for a later staging lane: NONE** — no INF name + HID
  pair exists to stage (clone hit = none, so the "sufficient specimen"
  branch does not trigger). Nothing staged this lane.
- **A71 impact (1 line, from PMICRTC):** without an `ACPI000E` client
  driver, Windows time/alarm are dead — PRTC `_GRT`/`_SRT` are never
  invoked and the alarm is dead at ACPI+INF-config level (PMICRTC §4;
  boot impact UNKNOWN, LOW sister-parity only).

## 4. Harness

`python3 scripts/test-rtcsurya.py` (stdlib): live `*.md` re-grep
(excluding `tmp/`, `.git/`, `vendor/`, this audit) — per-file expected
set for the 6 Task-1 files (`MERGE2-REPORT.md` 0/1/0,
`PUSH37-AUDIT.md` 0/2/0, `PUSH38-AUDIT.md` 0/4/0,
`PUSH39-AUDIT.md` 1/4/0, `acpi/PEPWIN-AUDIT.md` 5/8/3,
`acpi/RTCFLASH-AUDIT.md` 5/19/2; totals `ACPI000E`=11 `PRTC`=38
`RTCFLASH`=5, no extra hit files),
whole-scope `surya`=233/27 files, `luana`=0/0, `INVENTORY.md`
`surya`=0/`luana`=0, full-URL `remtrik` = 0 vs shorthand present,
`https://github.com/Project-Aloha/windows_oem_samsung_a52sxq`
verbatim present, audit-token asserts on this file (incl. seed token
`ACBPI000E`, commit `da4c28f26ea886c66691537d0c432cd2377d2309`).
Seed: tmp copy of `acpi/PEPWIN-AUDIT.md` under `tmp/phase-rtcsurya/seed/`
with first `ACPI000E` flipped to `ACBPI000E` must FAIL the expected
grep set (normal run asserts this discriminator; `--seed-only` exits 1,
expected). Scratch self-removed; clone deleted separately and verified
empty (`tmp/phase-rtcsurya/` absent post-cleanup). Logs:
`logs/phase-rtcsurya-census.log`, `phase-rtcsurya-clone.log`,
`phase-rtcsurya-harness.log`, `phase-rtcsurya-seed.log`,
`phase-rtcsurya-harness-postcleanup.log`,
`phase-rtcsurya-seed-postcleanup.log`, `phase-rtcsurya-final-check.log`.
