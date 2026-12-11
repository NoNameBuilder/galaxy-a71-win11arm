# _SUB/PSUB completeness across A71 DSDT — NEGATIVE (zero gaps)

Lane BL (host-only, no device). Scratch `tmp/phase-subsys/` only,
cleaned at lane end. Deliverables: `patches/subsys-complete.patch`
(comment-only NEGATIVE), `scripts/test-subsys-acpi.py`,
`logs/phase-subsys-*.log`. No DSL edited (hashes in
`logs/phase-subsys-snapshot.log` / `-rebase.log` unchanged).

**Verdict: patch is NEGATIVE.** Every device present in
`a71-perfect2.dsl` / `a71-perfect3.dsl` / `a71-merged2.dsl` whose
staged INF carries a `SUBSYS_SEC07150` Models line already resolves
`_SUB = SEC07150`. Zero `GAP-NEEDS-ALIAS`, zero `CONFLICT`, zero
duplicate `_SUB`. Harness PASS exit 0; seed (PILC Alias removed in
temp merged2 copy) FAIL exit 1 naming `PILC(QCOM14DF)=GAP-NEEDS-ALIAS`.

## Snapshot decision

At lane start `acpi/perfect3/a71-perfect3.dsl` already exists
(sha256 `9ce93a37…`, `logs/phase-subsys-snapshot.log`), so BJ's
perfect3 had landed. Per task preference the patch base stays
**perfect2** (`92d797f3…`). perfect3 differs from perfect2 only at
lines 284/383 (`Alias (\_SB.SVMJ, _HRV)` → `Name (_HRV, 0x0001)`);
the `_SUB`/`PSUB` table is identical (40 devices, same forms).
The comment hunk anchors on the PSUB block (lines 12–16, identical
in both), so it rebases onto perfect3 at **offset 0** — verified
by applying to a temp perfect3 copy + iasl 0 errors
(`logs/phase-subsys-rebase.log`).

## Method / INF-need derivation

- DSDT parse (harness + independent scan, agree): brace-aware
  `Device()` blocks, nested devices excluded from parent body,
  `Scope(\_SB.X)` `_SUB` methods folded in. Forms counted:
  `Alias(\_SB.PSUB,_SUB)`, `Name(_SUB,"…")`, `Method(_SUB,…)`.
  `PSUB` = `Name (PSUB, "SEC07150")` in all three DSDTs.
- SEC-needing HID set decoded from **staged INF Models in
  `out/driver-manifest.json`** (retained record; BSP clones are
  scratch-cleaned): every `hid_models`/`subsys_lines` entry
  matching `DEV_xxxx&SUBSYS_SEC07150` → codes
  `{141D, 141E, 1423, 142B, 143A, 1471, 14DC, 14DF}` (32 SEC
  model/subsys lines; manifest summary counts 17 SEC07150
  `subsys_lines` across 9 patched INFs). These are exactly the
  BT/WLAN/GPU/AMSS/PIL-ext lines added by
  `patches/moorea-a71-subsys.patch`, `moorea-amss-subsys.patch`,
  `moorea-pil-pgm.patch`, `moorea-pil-ext-subsys.patch`
  (DRIVERS-AUDIT bind matrix: only `QCOM143A` of these binds in
  perfect2; the rest are ahead of perfect2, present in merged2).
- A present device **needs** `_SUB=SEC07150` iff its HID code is
  in that SEC set. All other present devices' INFs (where a BSP
  INF exists) carry plain-HID Models only → `OK-NO-SUBSIDY-NEEDED`
  (an `_SUB` alias there is harmless: PnP also generates a
  `&SUBSYS_SEC07150` ID that matches no INF line).
- Sister analogs: Silicium-ACPI@d95abf4 clone in scratch,
  surya (`Platforms/Xiaomi/surya`, PSUB `IDP07150`) primary,
  a52q (`Platforms/Samsung/a52q`, PSUB `IDP07180`) same `_SUB`
  shapes with `QCOM0xxx` SM7125 HID spellings (not Moorea-binding).

## Counts

| DSDT | devices | OK-ALIAS-SEC | OK-LITERAL-SEC | OK-NO-SUBSIDY-NEEDED | GAP | CONFLICT |
|---|---|---|---|---|---|---|
| perfect2 | 40 | 1 (GPU0) | 0 | 39 | 0 | 0 |
| perfect3 | 40 | 1 (GPU0) | 0 | 39 | 0 | 0 |
| merged2 | 53 | 5 (GPU0, BTH0, AMSS, PILC, PDSR) | 0 | 48 | 0 | 0 |

No literal `_SUB` (`Name (_SUB, "…")`) exists in any A71 DSDT;
the only Method-form `_SUB` is PEP0 (`Return (\_SB.PSUB)`, plain-HID
INF, classed `OK-NO-SUBSIDY-NEEDED`). Duplicate `_SUB` forms per
device: 0 everywhere.

## Device table — perfect2/perfect3 (40; identical _SUB in both)

`_SUB` = form in perfect2 (perfect3 same). INF need from manifest
Models. Sister = surya analog form.

| Device | HID | _SUB form/value | INF SEC-need | Class | Sister (surya) analog |
|---|---|---|---|---|---|
| PEP0 | QCOM1419 | Method `Return(\_SB.PSUB)` → SEC07150 | no (plain) | OK-NO-SUBSIDY-NEEDED | Method in Device :559 |
| ABD | QCOM1427 | Alias PSUB → SEC07150 | no | OK-NO-SUBSIDY-NEEDED | Alias :253 |
| SPMI | QCOM140C | — absent | no | OK-NO-SUBSIDY-NEEDED | Alias :39056 (A71 diverges, harmless: plain INF) |
| SCM0 | QCOM140B | — absent | no | OK-NO-SUBSIDY-NEEDED | Alias :39018 (same note) |
| PMIC | QCOM142E | Alias → SEC07150 | no | OK-NO-SUBSIDY-NEEDED | Alias :275 |
| PM01 | QCOM1430 | Alias → SEC07150 | no | OK-NO-SUBSIDY-NEEDED | Alias :316 |
| PMAP | QCOM142F | Alias → SEC07150 | no | OK-NO-SUBSIDY-NEEDED | Alias :392 |
| PRTC | ACPI000E | — absent | no (no QCOM INF) | OK-NO-SUBSIDY-NEEDED | none :426 |
| GIO0 | QCOM140D | Alias → SEC07150 | no | OK-NO-SUBSIDY-NEEDED | Alias :39088 |
| MMU0 | QCOM1409 | Alias → SEC07150 | no (REV_0001-only INF; see Residuals) | OK-NO-SUBSIDY-NEEDED | Alias :29700 |
| MMU1 | QCOM1409 | Alias → SEC07150 | no (same) | OK-NO-SUBSIDY-NEEDED | Alias :29950 |
| UFS0 | QCOM24A5 | Alias → SEC07150 | no BSP INF (inbox storage) | OK-NO-SUBSIDY-NEEDED | Alias :110 |
| DEV0 | — none | — absent | no | OK-NO-SUBSIDY-NEEDED | none :136 |
| SDC2 | QCOM2466 | Alias → SEC07150 | no BSP INF | OK-NO-SUBSIDY-NEEDED | Alias :206 |
| UCS0 | QCOM14A9 | Alias → SEC07150 | no | OK-NO-SUBSIDY-NEEDED | none :42658 (A71 adds, harmless) |
| URS0 | QCOM1497 | Alias → SEC07150 | no (role suffix) | OK-NO-SUBSIDY-NEEDED | Alias :42234 |
| USB0 | — none | — absent | no | OK-NO-SUBSIDY-NEEDED | none :42257 |
| RHUB | — none | — absent | no | OK-NO-SUBSIDY-NEEDED | none :42284 |
| PRT1 | — none | — absent | no | OK-NO-SUBSIDY-NEEDED | none :42287 |
| UARD | QCOM1418 | Alias → SEC07150 | no | OK-NO-SUBSIDY-NEEDED | Alias :27161 |
| SPI2 | QCOM140F | Alias → SEC07150 | no | OK-NO-SUBSIDY-NEEDED | no device by name in surya (HID-class analogs alias) |
| I2C3 | QCOM1411 | Alias → SEC07150 | no | OK-NO-SUBSIDY-NEEDED | Alias :27199 |
| SP07 | QCOM140F | Alias → SEC07150 | no | OK-NO-SUBSIDY-NEEDED | no device by name in surya |
| I2C1 | QCOM1411 | Alias → SEC07150 | no | OK-NO-SUBSIDY-NEEDED | no surya device by name; a52q I2C1 Alias |
| I2C8 | QCOM1411 | Alias → SEC07150 | no | OK-NO-SUBSIDY-NEEDED | no surya device by name; a52q I2C8 Alias |
| IC10 | QCOM1411 | Alias → SEC07150 | no | OK-NO-SUBSIDY-NEEDED | Alias :27231 |
| GPU0 | QCOM143A | Alias → SEC07150 | **YES** `qcdx7150.inf` SEC line | **OK-ALIAS-SEC** | Alias :30018–30021 verbatim pattern |
| MON0 | — none | — absent | no | OK-NO-SUBSIDY-NEEDED | none :30025 |
| ADC1 | QCOM1412 | Alias → SEC07150 | no | OK-NO-SUBSIDY-NEEDED | Alias :43754 |
| ADC2 | QCOM1412 | Alias → SEC07150 | no | OK-NO-SUBSIDY-NEEDED | Alias :43887 |
| AGR0 | ACPI000C | — absent | no | OK-NO-SUBSIDY-NEEDED | none :42722 |
| BTNS | ACPI0011 | Alias → SEC07150 | no | OK-NO-SUBSIDY-NEEDED | Alias :43585 |
| CPU0–CPU7 | ACPI0007 | — absent (×8) | no | OK-NO-SUBSIDY-NEEDED | none |

## Device table — merged2-only devices (13; perfect2-subset rows unchanged, +10 line offset)

| Device | HID | _SUB form/value | INF SEC-need | Class | Sister (surya) analog |
|---|---|---|---|---|---|
| UAR4 | QCOM1418 | Alias → SEC07150 | no | OK-NO-SUBSIDY-NEEDED | Alias :27122 |
| BTH0 | QCOM1471 | Alias → SEC07150 | **YES** BT UART + ext INFs | **OK-ALIAS-SEC** | Alias :43718–43721 |
| AMSS | QCOM141E | Alias → SEC07150 | **YES** `qcsubsys7150.inf` + ext_mpss | **OK-ALIAS-SEC** | Device none; `Scope(\_SB.AMSS)` Method _SUB :29649 default `Return(\_SB.PSUB)` |
| QWLN | — none (nested in AMSS) | — absent | n/a (see WLAN row below) | OK-NO-SUBSIDY-NEEDED | none :29403 (nested in AMSS) |
| COEX | QCOM145F | Alias → SEC07150 | no | OK-NO-SUBSIDY-NEEDED | Alias :29508 |
| RPEN | QCOM14E0 | Alias → SEC07150 | no | OK-NO-SUBSIDY-NEEDED | Alias :29191 |
| GLNK | QCOM148D | Alias → SEC07150 | no | OK-NO-SUBSIDY-NEEDED | Alias :39168 |
| IPC0 | QCOM140E | Alias → SEC07150 | no | OK-NO-SUBSIDY-NEEDED | Alias :39158 |
| PILC | QCOM14DF | Alias → SEC07150 | **YES** ext INFs (pil-ext/pgm/adsp/cdsp) | **OK-ALIAS-SEC** | Device none; `Scope(\_SB.PILC)` Method _SUB :29636 default `Return(\_SB.PSUB)` (PILC-AUDIT) |
| PDSR | QCOM14DC | Alias → SEC07150 | **YES** ext INFs | **OK-ALIAS-SEC** | Alias :29582 |
| TFTP | QCOM148B | Alias → SEC07150 | no | OK-NO-SUBSIDY-NEEDED | Alias :29626 |
| SSDD | QCOM1422 | Alias → SEC07150 | no (plain model in qcsubsys INF) | OK-NO-SUBSIDY-NEEDED | Alias :29560 |
| RFS0 | QCOM1417 | Alias → SEC07150 | no | OK-NO-SUBSIDY-NEEDED | Alias :39233 |

PILC/AMSS note (pattern proof, no fix needed): sisters carry the
`_SUB` as a Scope Method whose `SOID==0x01EF → "IDPA7150"` branch
is dead (SOID never assigned; absent in A71 DSDTs) and whose
default returns `\_SB.PSUB`. merged2's `Alias (\_SB.PSUB, _SUB)`
reproduces that default with A71 `SEC07150` — the precedent patch
`patches/amss-pilc-subsys.patch` already landed in merged2
verbatim (merged2 header: "extra-amss-deps (verbatim + amss-pilc-
subsys temp patch)"). AMSS alias additionally feeds the QCMS bus
child ID (merged2 `extra-wlan-bt` comment at AMSS device).

## SEC-needing HIDs with no ACPI device (not GAP-NEEDS-ALIAS)

A `GAP-NEEDS-ALIAS` requires a present device missing `_SUB`.
These codes have no device to alias — adding an Alias would
require inventing a device, out of scope here:

| Code | Device | perfect2/3 | merged2 | Disposition |
|---|---|---|---|---|
| 1471 | BTH0 (BT) | absent | present, OK-ALIAS-SEC | complete via merged2 |
| 141E | AMSS (modem) | absent | present, OK-ALIAS-SEC | complete via merged2 |
| 14DF | PILC | absent | present, OK-ALIAS-SEC | complete via merged2 |
| 14DC | PDSR | absent | present, OK-ALIAS-SEC | complete via merged2 |
| 142B | WLAN (QCMS bus child) | absent | absent as ACPI device (by design: qcsubsys creates `QCOM142B` child from AMSS parent; AMSS `_SUB=SEC07150` propagates; sisters likewise have no ACPI QCOM142B, QWLN has no HID) | no ACPI device exists to alias; propagation unproven on device |
| 141D | ADSP | absent | absent (device exists in surya: HID-only + Scope Method _SUB :29667 `Return(\_SB.PSUB)`) | **residual absent-device**: ext INF SEC lines inert until an ADSP device is added by its owner lane |
| 1423 | CDSP | absent | absent (surya: Alias in Device :29606) | **residual absent-device**: same |

## Sister pattern quotes (verbatim, surya@d95abf4)

```
30020  Name (_HID, "QCOM143A")  // GPU0
30021  Alias (\_SB.PSUB, _SUB)
43720  Name (_HID, "QCOM1471")  // BTH0
43721  Alias (\_SB.PSUB, _SUB)
29606  Name (_HID, "QCOM1423")  // CDSP
29607  Alias (\_SB.PSUB, _SUB)
29638  Method (_SUB, 0, NotSerialized)  // Scope(\_SB.PILC):29636
29640      If ((\_SB.SOID == 0x01EF)) { Return ("IDPA7150") }
29645      Return (\_SB.PSUB)
29667  Scope (\_SB.ADSP) { Method (_SUB, …) { Return (\_SB.PSUB) } }
```
PSUB/SOID: surya `Name (PSUB, "IDP07150")` / `Name (SOID,
0xFFFFFFFF)`; a52q `IDP07180`, same shapes, conditional
`IDPA7180`. Full sister device dump: `logs/phase-subsys-sister*.log`.

## Patch rationale

`patches/subsys-complete.patch` is comment-only (one comment block
above `Name (PSUB, "SEC07150")` in perfect2, header explains the
negative). No `Alias` lines added because no present device needs
one: the single SEC-needing perfect2 device (GPU0) already aliases,
and merged2's five SEC devices already alias. Adding aliases to
plain-HID devices (SPMI/SCM0) or inventing ADSP/CDSP devices would
exceed `Alias ONLY to GAP devices (sister-pattern-traced)` scope.

## merged3 integration note

Apply nothing for `_SUB` completeness. If merged3 is built from
perfect3 + merged2 extras, the `_SUB` table carries over complete;
just re-run `python3 scripts/test-subsys-acpi.py` (it parses
perfect3 if present). The comment patch applies to perfect3 at
offset 0 against the perfect2 path (rename path or `patch -p1`
after copying); it is documentation only and may be dropped.

## Residuals (unknown SUBSYS needs — not patched here)

1. **ADSP (141D) / CDSP (1423) absent devices** — SEC ext-INF lines
   exist, no A71 ACPI device in any tree. Needs device-owner lane.
2. **WLAN 142B QCMS-child propagation** — depends on qcsubsys
   copying AMSS `_SUB` to the created child; unproven until device
   test (DRIVERS-AUDIT gap #3 context).
3. **DEV_1451-class PEP profile children** — `qcpep.*7150.inf`
   Models include plain-HID `QCOM143B…QCOM1451…` profile codes with
   no SEC line anywhere; only PEP0 itself is a DSDT device. If any
   profile driver internally requires a SUBSYS match it is unproven
   (needs device test); no SEC INF line exists to alias against.
4. **MMU0/MMU1 QCOM1409** — INF is `DEV_1409&REV_0001`-only;
   `_HRV` reconciliation (perfect2 `SVMJ=0xFFFF` alias vs perfect3
   `0x0001`) still open per DRIVERS-AUDIT gap #1. Not a `_SUB` issue.
5. **UFS0/SDC2** — no BSP INF (inbox storage, DRIVERS-AUDIT gap #2);
   `_SUB` alias present but bind claim stays `UNKNOWN`.
6. Non-SEC SUBSYS-only INF codes with no DSDT device (e.g. audio
   `1425/1437&SUBSYS_IDP07150/QRD07150`) — BSP completeness, not
   A71 bind evidence.

## Harness + seed result

`python3 scripts/test-subsys-acpi.py` → **PASS** exit 0
(`logs/phase-subsys-harness.log`): SEC set from manifest Models
== {141D,141E,1423,142B,143A,1471,14DC,14DF}, PSUB==SEC07150 in
all DSDTs, SEC-present devices resolve SEC07150 (perfect2/3: GPU0;
merged2: GPU0/BTH0/AMSS/PILC/PDSR), duplicates 0, patch applies
cleanly to temp perfect2, iasl on patched temp copy **0 errors**
(AML 5089 bytes), alias count unchanged (comment-only).
Seed `python3 scripts/test-subsys-acpi.py --seed-remove-alias` →
**FAIL** exit 1 (`logs/phase-subsys-seed.log`), sole failure
`PILC(QCOM14DF)=GAP-NEEDS-ALIAS eff=None`. Baseline iasl on
unpatched perfect2/merged2 also 0 errors
(`logs/phase-subsys-iasl-base.log`).
