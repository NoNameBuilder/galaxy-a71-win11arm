# SUBSYS audit — SEC07150 INF-models strategy (host-only static)

Lane SUBSYS. Scratch `tmp/phase-subsys/` only (own shallow clone, deleted
at lane end). No device ops, no git ops on the project. Deliverables:
this file, `patches/subsys-strategy.patch` (**NEGATIVE**, comment-only),
`scripts/test-subsys.py`, `logs/phase-subsys-*.log`.

## Sources

- BSP clone (own scratch): `https://github.com/Project-Aloha/windows_silicon_qcom_moorea`
  @ `3a2f39bc612f648c1e12c6dfa38821229b0e95c7` (URL from
  `acpi/UFSWIN-AUDIT.md:20-21`; depth-1 clone, checked out at that commit).
- `acpi/UFSWIN-AUDIT.md` §3 (90 `&SUBSYS_` lines / 21 files / 0 SEC07150;
  uke format), `INVENTORY.md:72-76` (WLAN/BT SUBSYS rows),
  `patches/moorea-a71-subsys.patch` (5 added lines, 4 files),
  `patches/uke-wiring-fix.patch:90-102` (INF part, 2 added lines).
- `acpi/merged8/a71-merged8.dsl`: `Name (PSUB, "SEC07150")` :35; code
  `_SUB` definitions = **58** (57 `Alias (\_SB.PSUB, _SUB)` + 1
  `Method (_SUB…)` on PEP0 :47; comment-only mentions excluded).

Counting method (reproduces UFSWIN §3 exactly): UTF-16-decoded INFs,
model ID tokens = RHS tokens containing `\` on `%desc% = Install, ID`
lines; `;` comments stripped. Logs: `phase-subsys-census.log`,
`phase-subsys-scan1.log`, `phase-subsys-apply.log`.

## 1. BSP Models format census (109 INFs, 315 model tokens)

### 1a. Shapes — only one SUBSYS shape exists

| Shape (prefix\rest) | n | Sample (file:line) |
|---|---|---|
| `ACPI\QCOMxxxx` plain | 168 | `Drivers/Audio/Orientation/AudioService7150.inf:36` `ACPI\QCOM14D2` |
| `ACPI\VEN_QCOM&DEV_xxxx&SUBSYS_<val>` | 58 | `Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf:44` `…&DEV_1471&SUBSYS_IDP07150` |
| `QCMS\VEN_QCOM&DEV_xxxx&SUBSYS_<val>` | 18 | `Drivers/WLAN/qcwlan7150.inf:31` `…&DEV_142B&SUBSYS_IDP07150` |
| `AUDD\…&SUBSYS_…` / `ADCM\…&SUBSYS_…` / `ADSP\…&SUBSYS_…` | 7 / 5 / 2 | `qcauddev7150.inf:46` `AUDD\VEN_QCOM&DEV_1437&SUBSYS_QRD07150`; `qcacsp7150.inf:61` `ADSP\…&SUBSYS_CLS07150` |
| `ACPI\VEN_QCOM&DEV_xxxx` plain (no qualifier) | 5 | `Drivers/Battery/BatteryCurrentLimiter/qcfgbcl7150.inf:43` `…&DEV_147F` |
| `QCMS\VEN_QCOM&DEV_142B` plain | 1 | `qcwlan7150.inf:30` |
| `ACPI\VEN_QCOM&DEV_xxxx&REV_<val>` | 4 | `qcdx7150.inf:104-105` `&REV_0D13`/`&REV_0912`; `qcsmmu7150.inf:44,47` `&REV_0001` (only `&REV_0001` tokens in BSP: 2) |
| other-prefix plain `QCOMxxxx` (AUDD5 ADCM3 ADSP2 QCMS2 DBUS1) | 13 | `qcauddev7150.inf:42` `ADCM\QCOM1425` |
| non-QCOM bus ids (USBFN19, URS3, SWC incl. `&PLAT_7150` ×3, DEADCODE, …) | 34 | `QCListenSM_swc7150.inf:34` `SWC\VEN_QCOM&DEV_QCListenSoundModel&PLAT_7150` |

Shapes searched for and **absent (n=0)** in all 109 INFs: `ACPI\QCOMxxxx&SUBSYS_…`
(no `VEN_QCOM&DEV_`), `ACPI\SECxxxxx…` / any `SEC` token, combined
`&SUBSYS_…&REV_…` or `&REV_…&SUBSYS_…` on one token, `&SUBSYS_SEC07150`
(0/90). Every one of the 90 SUBSYS lines is the single shape
`<prefix>\VEN_QCOM&DEV_xxxx&SUBSYS_<val8>`, prefix ∈ {ACPI 58, QCMS 18,
AUDD 7, ADCM 5, ADSP 2}. SUBSYS values: IDP07150×29, QRD07150×28,
IDPA7150×14, QRDA7150×13, QSIP7150×3, CLS07150×2, CLSA7150×1; DEV ids:
14DF, 141E, 14B3, 14DC, 1471, 1425, 1437, 142B, 147F, 141D, 1423, 142C,
143A, 1424, 1489.

### 1b. Moorea DSDT `_SUB` in the BSP tree — absent, indirect only

The BSP tree ships **no DSDT source at all**: `.dsl/.asl/.aml` count = 0
(795 files: 109 INF, 109 CAT, 83 SYS, …). The only `_SUB`/`PSUB` evidence
in-tree is `docs/PLATIDs.md`: platform `_SUB` strings IDP07150/IDPA7150/
QRD07150/QRDA7150 matched against `\ _SB.PSUB` + SOID/PLST for DT-overlay
selection. So per-device `_SUB` in Moorea's own (external firmware) DSDT
cannot be censused from the BSP — a stated limitation, not inferred.

Indirect evidence both ways:

- BSP side: 90 SUBSYS-shaped Models lines presuppose `_SUB` returning
  those values on their devices in the DSDT paired with this BSP
  (otherwise the lines are never generated as hardware IDs).
- A71 side: merged8 (sister-derived) carries `_SUB` on 58 devices; the
  HID overlap with BSP SUBSYS DEV ids is exactly 7 —
  141D (ADSP), 141E (AMSS), 1423 (CDSP), 143A (GPU0), 1471 (BTH0),
  14DC (PDSR), 14DF (PILC). For those 7, BSP shapes present:
  143A all shapes (plain/VEN/REV/SUBSYS); 141D/141E/1423 plain base +
  SUBSYS (141E both in CombinedSubsystem); 1471 SUBSYS-only;
  14DC/14DF SUBSYS-only (extensions). The other 8 BSP SUBSYS DEVs
  (1424, 1425, 142B WLAN-child, 142C, 1437, 147F, 1489, 14B3) have no
  merged8 `_SUB` device — device absent or child device — so no
  Moorea-DSDT shape claim is made for them here.

## 2. Does plain `ACPI\QCOMxxxx` bind an `_HID`+`_SUB SEC07150` device?

**Yes for binding, with a BSP-intent caveat (below).** Evidence only
from INFs + in-tree audits, no external PnP documentation invoked:

Co-occurrence census (per INF, same-DEV plain vs SUBSYS):

- **5/21** SUBSYS-bearing INFs carry a same-DEV plain line in the same
  file: `qcdx7150.inf` (plain `ACPI\QCOM143A` + `VEN…&DEV_143A`, then
  REV, then SUBSYS lines 102-107), `qcwlan7150.inf` (plain
  `QCMS\VEN…&DEV_142B` + 4 SUBSYS), `qcsubsys7150.inf` Combined
  (`ACPI\QCOM141E` plain at :59/:77 alongside AMSS SUBSYS lines),
  `qcauddev7150.inf` (`ADCM\QCOM1425`/`AUDD\QCOM1437` plain + SUBSYS),
  `qcauddev_ext7150.inf` (plain `ADCM\QCOM1425` + SUBSYS).
  On IDP/QRD boards these devices carry `_SUB`=IDP…/QRD… yet the plain
  lines are kept as functioning fallback entries in the same INF —
  i.e. BSP design treats plain as binding a `_SUB`-carrying device,
  with SUBSYS lines as the more specific/ranked entries
  (DXKM: SUBSYS lines even select a different, IDP install section).
- **16/21** SUBSYS INFs are SUBSYS-only (every `Extensions/*`,
  `Services/*`, `Libraries/Cellular/*` file, plus BT base
  `qcbtfmuart7150.inf` — 4 SUBSYS lines, zero plain, `ExcludeFromSelect=*`).
  There the BSP authors gated binding to the listed platforms;
  nothing in those files relies on plain matching. Family-level split
  example: BatteryCurrentLimiter base is plain-only
  (`ACPI\QCOM147F` + VEN plain), its extension is SUBSYS-only.
- Merged8 in-tree comments state the same rule for A71 devices carrying
  the SEC07150 `_SUB` alias: plain HID binds, `_SUB` never consulted
  (`a71-merged8.dsl:27-30` header, :2690-2694 ARPC, :3044-3047
  RMNT…GPS); 88/109 BSP INFs have no SUBSYS line at all and bind plain.
  `UFSWIN-AUDIT.md:108-109`: "Plain `ACPI\QCOM24A5` alone already
  matches UFS0 `_HID` as a compatible ID; the SUBSYS line only improves
  ranking."

Rule for staging therefore: plain-suffices **iff the same INF already
carries a same-DEV plain line**. Where the INF family is SUBSYS-only,
follow the family pattern and add the SEC07150 SUBSYS line — do not
invent a plain line the BSP authors deliberately omit (it changes
platform gating and, for extensions, the intended applicability).

## 3. Our patches audit — wrong-format count 0

Format test = token matches a §1a census shape byte-for-byte in shape
(prefix preserved per file). Apply-test (`logs/phase-subsys-apply.log`):
`moorea-a71-subsys.patch` applies **rc=0** on UTF-8-decoded,
CRLF-kept copies of the 4 BSP INFs @3a2f39b (adds exactly the 5 SEC
lines); on pristine UTF-16 INFs `git apply` fails on encoding only —
staging must decode/re-encode, that is not a format error.

| Added line | Format | Binding verdict |
|---|---|---|
| BT base `ACPI\VEN_QCOM&DEV_1471&SUBSYS_SEC07150` | valid (ACPI shape, siblings :44-47) | **SUBSYS-needed** — file has no plain fallback |
| BT ext `ACPI\VEN_QCOM&DEV_1471&SUBSYS_SEC07150` | valid (siblings :20-23) | **SUBSYS-needed** — extension SUBSYS-only pattern |
| WLAN `QCMS\VEN_QCOM&DEV_142B&SUBSYS_SEC07150` ×2 (ndi + NMODEM.ndi) | valid (QCMS shape, siblings in same file) | redundant-if-plain-binds — plain `QCMS\…&DEV_142B` same installs; same install sections as siblings, ranking-neutral |
| DXKM `ACPI\VEN_QCOM&DEV_143A&SUBSYS_SEC07150` | valid (siblings :106-107) | redundant-if-plain-binds for binding (plain lines :102-103) — **but install-selecting**: SEC match routes to `QCDX_Inst_IDP_7150` instead of generic `QCDX_Inst`; staging decision, not format |
| uke `ACPI\VEN_QCOM&DEV_24A5&SUBSYS_SEC07150` | valid (ACPI shape) | redundant-if-plain-binds (plain `ACPI\QCOM24A5` kept, same install) — ranking-up only |
| uke `ACPI\VEN_QCOM&DEV_24A5&REV_0001` | valid shape (qcsmmu exact token) | match-unproven/inert — UFS0 has no `_HRV` (UFSWIN §1); not a SUBSYS line |

**Proven wrong-format lines: 0** (0/5 moorea SUBSYS + 0/1 uke SUBSYS;
uke REV line shape-valid).

## 4. Verdict + staging strategy (for VENDRV lane)

`patches/subsys-strategy.patch` is **NEGATIVE** (comment-only, zero
hunks): the POSITIVE condition — a proven wrong-format line in our
patches needing a fix — does not hold (count 0 above). No INF token
changes. Per-family staging table:

| INF family (BSP examples) | Plain suffices? | SEC07150 SUBSYS line |
|---|---|---|
| BT UART base + ext (1471) — patched | No (no plain line exists) | **Needed** — stage both patched lines |
| WLAN base (142B) — patched | Yes (plain same install) | Optional, harmless, keep |
| Graphics DXKM (143A) — patched | Yes (generic install) | Stage only if IDP-install GPU config wanted on A71 (sisters: GPU ❌, `INVENTORY.md:32-34`); else drop at staging |
| uke UFS (24A5, non-BSP) | Yes (plain kept) | Keep (ranking) |
| CombinedSubsystem base (141D/141E/1422/1423) | Yes (plain `ACPI\QCOM…` lines) | Not needed for base binding |
| Subsystems/HexagonLoader extensions (141D/141E/1423/14DF/14DC) | No (SUBSYS-only pattern) | **Needed if extensions staged** — future VENDRV additions, same `VEN&DEV&SUBSYS_SEC07150` shape; not in current patch |
| Audio Device base (1425/1437) | Yes (plain per-prefix lines) | Optional |
| Audio/PMIC/Cellular extensions (1424/1425/142C/1437/147F/14B3/1489) | No (SUBSYS-only, except qcauddev_ext plain) | Needed per pattern **plus device must exist** in merged8 (14B3/1489/etc. absent — line alone insufficient) |
| All other 88 BSP INFs | Yes (plain only, no SUBSYS pattern) | None — do not invent |

## 5. Harness

`python3 scripts/test-subsys.py` (stdlib only):

- **BSP mode** (`--bsp tmp/phase-subsys/moorea`): 109 INFs, 315 tokens,
  shape counts (168/58/18/…), 90 SUBSYS lines / 21 files, values
  census, 0 SEC07150, 0 combined SUBSYS+REV, `&REV_0001`==2 (qcsmmu),
  co-occurrence 5 both / 16 SUBSYS-only, BT SUBSYS-only + DXKM
  co-occurrence samples, no `.dsl/.asl/.aml` in BSP, PLATIDs PSUB.
  Log: `logs/phase-subsys-test-bsp.log` (PASS).
- **Static mode** (default, post-cleanup): embedded census vs
  `moorea-a71-subsys.patch` + `uke-wiring-fix.patch` (6 SUBSYS lines,
  0 wrong-format), strategy patch NEGATIVE/no-hunks, merged8 58 `_SUB`
  defs + PSUB, audit contents. Log: `phase-subsys-test-static.log`.
- **Seed** (`--seed --bsp <clone>`): flips `IDP07150→SEC07150` in a tmp
  INF-only copy tree under `tmp/phase-subsys/seed-moorea/` → census
  assert FAILs, exit 1. Log: `phase-subsys-seed.log`.

Recreate scratch (deleted at lane end, verified empty):
```sh
mkdir -p tmp/phase-subsys
git clone --depth 1 https://github.com/Project-Aloha/windows_silicon_qcom_moorea tmp/phase-subsys/moorea
git -C tmp/phase-subsys/moorea checkout 3a2f39bc612f648c1e12c6dfa38821229b0e95c7
python3 scripts/test-subsys.py --bsp tmp/phase-subsys/moorea
python3 scripts/test-subsys.py --seed --bsp tmp/phase-subsys/moorea  # expect FAIL/exit1
python3 scripts/test-subsys.py                                       # static PASS anytime
```
