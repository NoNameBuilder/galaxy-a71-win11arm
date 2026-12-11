# _DEP dependency-chain completeness audit — Galaxy A71 (merged5), lane DA

Host-only, no device. No DSL edited. Deliverables only:
`patches/dep-complete.patch` (PROPOSED vs `acpi/merged5/a71-merged5.dsl`),
`scripts/test-dep-chain.py`, this file, `logs/phase-dep-*.log`.
Scratch `tmp/phase-dep/` (Silicium-ACPI clone @`d95abf4`, work copies)
removed at lane end.

## Method

Scope-aware parse of **every** `_DEP` in merged5 (53 owners: `Name`
form + `Method` form for TZ1/3/5/9/15/18/40) and in both sister DSDTs
(Silicium-ACPI clone @`d95abf48088db3ee186d9c218d924fdfecd0673d`,
`logs/phase-dep-clone.log`; surya 135 devices / 79 _DEP owners,
a52q 139 / 84). Matching is by full namespace path (`\_SB.X[.Y]`).
surya (SM7150) is the primary sister; a52q (SM7125) is secondary —
where they differ the row says so. Parser notes: sister `PRTC._DEP`
target is the quoted string `"\\_SB.PMAP"` (surya:429, a52q:503);
harness captures quoted targets (same target as merged5's reference
form). Target existence = a `Device`/`ThermalZone`/`Processor` path
with that name exists in merged5 (89 device paths).

## Verdict summary

Main table = 54 rows (53 merged5 _DEP owners + GPU0, whose _DEP exists
only in sisters). Counts (CAMP counted COMPLETE vs primary sister
surya; see its row):

| Verdict | Count | Devices |
|---|---|---|
| COMPLETE | 45 | below, incl. JPGE/MPCS (merged5 restores verified) |
| TRIMMED-GAP (patched) | 5 | AMSS, MMU0, I2C8, TZ15, TZ18 |
| TARGET-ABSENT | 1 | GPU0 (IMM0/IMM1) |
| EXTRA | 3 | UFS0 (justified), SPI2, SP07 (no sister name) |

Plus: 35 merged5 devices with no `_DEP` in merged5 **or** either
sister (negative rows, listed after main table) → checked total
**89 devices**. Baseline dangling targets in merged5: **none** —
every merged5 `_DEP` target resolves (harness asserts the dangling
list equals `[]`, this audit).

Notation: `{PEP0}` = `{\_SB.PEP0}` etc. "✓" in *targets exist?* means
every target of that set is a merged5 device. Sister column gives
surya set, `≠a52q:` when a52q differs.

## Main table (54)

| Device (merged5 _DEP line) | A71 merged5 _DEP | Sister _DEP | Targets exist in merged5? | Verdict |
|---|---|---|---|---|
| \_SB.PEP0 (:1524, Scope form) | {PMIC} | {PMIC} | ✓ | COMPLETE |
| \_SB.ABD (:71) | {PEP0} | {PEP0} | ✓ | COMPLETE |
| \_SB.PMIC (:129) | {SPMI} | {SPMI} | ✓ | COMPLETE |
| \_SB.PM01 (:168) | {PMIC} | {PMIC} | ✓ | COMPLETE |
| \_SB.PMAP (:196) | {PMIC,ABD,SCM0} | {PMIC,ABD,SCM0} | ✓ | COMPLETE |
| \_SB.PRTC (:214) | {PMAP} | {PMAP} (quoted form) | ✓ | COMPLETE |
| \_SB.MMU0 (:304) | {PEP0} | {MMU1} | sister MMU1 ✓ (@397) | **TRIMMED-GAP → patched {PEP0,MMU1}** |
| \_SB.MMU1 (:403) | {PEP0} | {PEP0} | ✓ | COMPLETE |
| \_SB.UFS0 (:428) | {PEP0,GIO0} | {PEP0} (≠a52q: none) | ✓ | **EXTRA GIO0, justified** — A71 _CRS `GpioIo` reset on `\_SB.GIO0` TLMM119 (:443-445, GPIO-AUDIT); keep |
| \_SB.SDC2 (:459) | {PEP0,GIO0} | {PEP0,GIO0} | ✓ | COMPLETE |
| \_SB.UCS0 (:487) | {PEP0} | {PEP0} | ✓ | COMPLETE |
| \_SB.URS0 (:513) | {PEP0,UCS0} | {PEP0,UCS0} | ✓ | COMPLETE |
| \_SB.UARD (:600) | {PEP0} | {PEP0} | ✓ | COMPLETE |
| \_SB.SPI2 (:622) | {PEP0,MMU0} | — no such name in either sister | A71 targets ✓ | **EXTRA** — A71 SE2 name (DT-mapped, :616); targets resolve. Analog note below |
| \_SB.I2C3 (:643) | {PEP0} | {PEP0} (≠a52q: absent) | ✓ | COMPLETE |
| \_SB.SP07 (:664) | {PEP0,MMU0} | — no such name in either sister | A71 targets ✓ | **EXTRA** — A71 SE6 name (:658); analog note below |
| \_SB.I2C1 (:686) | {PEP0} | surya: absent; a52q {PEP0} | ✓ | COMPLETE vs a52q name-match (analog note below) |
| \_SB.I2C8 (:706) | {PEP0} | surya: absent; a52q {PEP0,QGP1} (:38488) | sister QGP1 ✓ (@2664) | **TRIMMED-GAP → patched {PEP0,QGP1}** |
| \_SB.IC10 (:726) | {PEP0} | {PEP0} | ✓ | COMPLETE |
| \_SB.GPU0 (:745, no _DEP) | — none — | {MMU0,MMU1,IMM0,IMM1,PEP0,PMIC,PILC,RPEN,TREE,SCM0} (surya:30033/a52q:41618) | 8/10 ✓; **IMM0,IMM1 absent** | **TARGET-ABSENT — not patched** (see below) |
| \_SB.ADC1 (:785) | {SPMI,PMIC} | {SPMI,PMIC} | ✓ | COMPLETE |
| \_SB.ADC2 (:918) | {SPMI,PMIC} | {SPMI,PMIC} | ✓ | COMPLETE |
| \_SB.UAR4 (:1152) | {PEP0,MMU0} | {PEP0,MMU0} | ✓ | COMPLETE |
| \_SB.BTH0 (:1176) | {PEP0,PMIC,UAR4} | {PEP0,PMIC,UAR4} | ✓ | COMPLETE |
| \_SB.AMSS (:1205) | {PEP0} | {GLNK,PILC,RFS0,RPEN,SSDD} (surya:29382/a52q:40885) | all 5 ✓ | **TRIMMED-GAP → patched {PEP0,GLNK,PILC,RFS0,RPEN,SSDD}** (detailed below) |
| \_SB.AMSS.QWLN (:1222) | {PEP0,MMU0} | {PEP0,MMU0} | ✓ | COMPLETE |
| \_SB.GLNK (:1312) | {RPEN} | {RPEN} | ✓ | COMPLETE |
| \_SB.IPC0 (:1340) | {GLNK} | {GLNK} | ✓ | COMPLETE |
| \_SB.PDSR (:1363) | {PEP0,GLNK,IPC0} | {PEP0,GLNK,IPC0} | ✓ | COMPLETE |
| \_SB.TFTP (:1372) | {IPC0} | {IPC0} | ✓ | COMPLETE |
| \_SB.SSDD (:1381) | {GLNK,PDSR,TFTP} | {GLNK,PDSR,TFTP} | ✓ | COMPLETE |
| \_SB.RFS0 (:1391) | {IPC0} | {IPC0} | ✓ | COMPLETE |
| \_SB.TZ1 (:1983 Method) | {PEP0} | {PEP0} | ✓ | COMPLETE |
| \_SB.TZ3 (:2003 Method) | {PEP0} | {PEP0} | ✓ | COMPLETE |
| \_SB.TZ5 (:2024 Method) | {PEP0} | {PEP0} | ✓ | COMPLETE (_TZD downgrade is separate, not _DEP) |
| \_SB.TZ9 (:2046 Method) | {PEP0} | {PEP0} | ✓ | COMPLETE (same note) |
| \_SB.TZ15 (:2071 Method) | {PEP0} | {PEP0,ADC1,ADC2} (surya:43041/a52q:53961) | ADC1 ✓ (@783), ADC2 ✓ (@916) | **TRIMMED-GAP → patched Method {PEP0,ADC1,ADC2}** |
| \_SB.TZ18 (:2095 Method) | {PEP0} | {PEP0,ADC1,ADC2} (surya:43196/a52q:54116) | ✓ as TZ15 | **TRIMMED-GAP → patched Method {PEP0,ADC1,ADC2}** |
| \_SB.TZ40 (:2116 Method) | {PEP0} | {PEP0} | ✓ | COMPLETE |
| \_SB.ARPC (:2302) | {MMU0,GLNK,SCM0} | {MMU0,GLNK,SCM0} | ✓ | COMPLETE |
| \_SB.ADSP (:2312) | {PEP0,PILC,GLNK,IPC0,RPEN,SSDD,ARPC} | identical | ✓ | COMPLETE |
| \_SB.CDSP (:2332) | {PEP0,PILC,GLNK,IPC0,RPEN,SSDD,ARPC} | identical | ✓ | COMPLETE |
| \_SB.QSM (:2400) | {GLNK,IPC0,PILC,RPEN} | identical | ✓ | COMPLETE |
| \_SB.SEN2 (:2425) | {IPC0,ADSP,ARPC} | identical | ✓ | COMPLETE |
| \_SB.GSI (:2496) | {PEP0} | {PEP0} | ✓ | COMPLETE |
| \_SB.IPA (:2528) | {PEP0,RPEN,TREE,MMU0,GSI,GLNK,IPC0} | identical | ✓ | COMPLETE |
| \_SB.LLC (:2688) | {PEP0} | {PEP0} | ✓ | COMPLETE |
| \_SB.GPS (:2795) | {GLNK} | {GLNK} | ✓ | COMPLETE |
| \_SB.CAMP (:2880) | {PEP0,PMIC} | surya {PEP0,PMIC}; ≠a52q {PEP0,PMIC,PML0} | PML0 **absent** in merged5 | COMPLETE vs surya; TARGET-ABSENT vs a52q-only (TA-1) — not patched |
| \_SB.JPGE (:3087) | {CAMP,MMU0} | {CAMP,MMU0} | ✓ | COMPLETE (MERGE5-REPORT restore verified) |
| \_SB.MPTM (:3242) | {AMSS} | {AMSS} | ✓ | COMPLETE |
| \_SB.QDCI (:3255) | {GLNK} | {GLNK} | ✓ | COMPLETE |
| \_SB.QDIG (:3262) | {GLNK} | {GLNK} | ✓ | COMPLETE |
| \_SB.MPCS (:3270) | {CAMP} | {CAMP} | ✓ | COMPLETE (MERGE5-REPORT restore verified) |

### Negative rows — no `_DEP` on either side (35 devices, COMPLETE-negative)

`\_SB.SPMI, SCM0, GIO0, UFS0.DEV0, URS0.USB0, URS0.USB0.RHUB,
URS0.USB0.RHUB.PRT1, GPU0.MON0, AGR0, BTNS, CPU0–CPU7, COEX, RPEN,
PILC, AUDS, TREE, BAM1, BAME, QGP0, QGP1, RMNT, MBRG, RMAT, CCID,
RVRM, DBUS, DPLB, QCDB` — no `_DEP` in merged5 and no `_DEP` under
the same path in surya or a52q (parser-verified). Nothing to restore;
notably RPEN/PILC are dep *targets* with no deps of their own in all
three DSDTs, and QGP0/QGP1 are likewise dep-less everywhere (relevant
to the GENI analog note below).

## AMSS detailed verdict (CR patch vs merged5)

**CR is CORRECT against merged5; its hunk is rebased into
`patches/dep-complete.patch` and supersedes `patches/wifi-complete.patch`
for merged6.**

- Merged5 AMSS (:1200-1205) is byte-identical in the hunk region to
  merged4 (stale "trimmed… TODO" comment + `{PEP0}`). Dry-run:
  path-rebased `wifi-complete.patch` applies to merged5 with
  `Hunk #1 succeeded at 1195 (offset 9 lines)` (git apply --check).
- Sister set (both, identical): surya:29382-29389 / a52q:40885-40892
  `{GLNK,PILC,RFS0,RPEN,SSDD}`.
- All CR targets exist as devices in merged5: PEP0 (@42, its own
  `_DEP {PMIC}` via Scope @1524), GLNK (@1310), PILC (@1351),
  RFS0 (@1389), RPEN (@1300), SSDD (@1377). SSDD/RPEN present ✓
  (extra-amss-deps fragment, merged5:1279+). Their own deps resolve
  too (SSDD `{GLNK,PDSR,TFTP}`, GLNK `{RPEN}`, RFS0 `{IPC0}`).
- Patched set `{PEP0,GLNK,PILC,RFS0,RPEN,SSDD}` = sister ∪ proven
  PEP0 entry (cumulative per AMSS-AUDIT.md step 2 / WIFI-AUDIT.md).
  Enumeration ≠ start caveat stands (PIL/TZ/TFTP loader chain
  unproven) — unchanged by this lane.

## TRIMMED-GAP notes (patched rows)

- **MMU0** {PEP0} → {PEP0,MMU1}: sisters both `{MMU1}` (surya:29706,
  a52q:41267) on identical SMMU windows (SMMU7150-AUDIT.md §2; A71
  MMU1 = Adreno SMMU @397 `{PEP0}`). Patch is **cumulative** (keeps
  proven PEP0; pure-sister `{MMU1}` is the alternative — PEP0 stays
  reachable transitively via MMU1→PEP0 either way). Risk flag:
  MMU0 enumeration now also waits for MMU1 presence; confirm at
  merged6 device test. Divergence was previously audited
  (SMMU7150-AUDIT.md:197), never patched.
- **TZ15/TZ18** (Method _DEP): sisters `{PEP0,ADC1,ADC2}` for the
  cpuss zones in both DSDTs; A71 trimmed to `{PEP0}` (thermal lane
  kept the sister `_TZD` shape but not the ADC deps). ADC1/ADC2
  exist and resolve. Patch changes only the `Return` package
  (0x01→0x03) — hunks carry TZ-identifying context (`_PSV` TPSV
  line, next-zone comment) because all seven TZ Method bodies are
  otherwise identical.
- **I2C8** {PEP0} → {PEP0,QGP1}: a52q-only sister evidence (surya
  has no I2C8 device; its SE7 is a different function). QGP1 (@2664)
  exists. Single-sister patch — weakest of the five; flagged here
  so merged6 can drop this hunk independently if device test
  disagrees. Acceptable risk is low (QGP1 is a dep-less wrapper
  device that enumerates unconditionally).

## TARGET-ABSENT

### TA-1 — A71 device present, sister dep target absent in merged5

| Device | Absent sister target(s) | Owning lane / ref |
|---|---|---|
| \_SB.GPU0 | IMM0, IMM1 (8/10 sister targets exist: MMU0,MMU1,PEP0,PMIC,PILC,RPEN,TREE,SCM0 — PILC/RPEN/TREE *do* exist in merged5 now, contra the stale merged5:764-766 comment) | GPU/DOD lane: IMM0/IMM1 devices must be added by a GPU fragment first (GPU-AUDIT.md:27, GPU0CRS-AUDIT.md:198-205 "no subset _DEP invented"). Not patched here |
| \_SB.CAMP | PML0 (a52q only; SM7150 surya set matches A71 exactly) | No A71 lane: \_SB.PML0 is an SM7125-only a52q device (_DEP {IC10}, a52q:358). Counted COMPLETE vs primary sister |

### TA-2 — sister _DEP owners absent as devices in merged5 (38)

These are device-gap items, not _DEP patches. "Targets?" = sister
targets that exist in merged5. Lane ref = DEVICE-GAP-AUDIT.md class
where present, else the owning audit.

| Owner | Sister _DEP | Targets in merged5? | Lane ref |
|---|---|---|---|
| \_SB.ADSP.ADCM | {MMU0} | ✓ | DEFERRED-BY-DESIGN, audio lane (DEVICE-GAP) |
| \_SB.ARPD | {ADSP,ARPC} | ✓ | UNKNOWN (DEVICE-GAP) |
| \_SB.BAT | {I2C5} (a52q only) | ✗ I2C5 absent | charger lane — CHARGER-AUDIT (populations deliberately unpicked) |
| \_SB.BCL1 | {PMIC} | ✓ | DEFERRED-BY-DESIGN (DEVICE-GAP) |
| \_SB.CAMF, \_SB.CAMS | {MPCS} | ✓ | DEFERRED-BY-DESIGN, camera lane (CAMP-AUDIT) |
| \_SB.CDI | {PILC,RPEN} | ✓ | UNKNOWN (DEVICE-GAP) |
| \_SB.FMSL | {PEP0,BTH0} | ✓ | UNKNOWN (DEVICE-GAP) |
| \_SB.GPU0.AVS0 | {MMU0,IMM0,VFE0} | ✗ IMM0,VFE0 absent | GPU lane (GPU-AUDIT.md:28) |
| \_SB.HWN1 | {PMIC} | ✓ | UNKNOWN (DEVICE-GAP) |
| \_SB.I2C5, \_SB.IC12 | {PEP0} (a52q only) | ✓ (PEP0) | a52q-only buses; no A71 lane |
| \_SB.IRL1 | {PEP0,GIO0,SP12} (surya only) | ✗ SP12 absent | UNKNOWN; GENI/sensor lane (SP12 = surya SE name) |
| \_SB.PM3P | {I2C5,IC12} (a52q only) | ✗ both absent | charger lane (CHARGER-AUDIT) |
| \_SB.PMBM, \_SB.PMGK, \_SB.PML0 | {PMGK} / {GLNK,ABD} / {IC10} (a52q only) | PMBM ✗ (PMGK absent); others ✓ | SM7125-only PMIC devices; no A71 lane |
| \_SB.QCSP | {GLNK,TREE,SPSS} (a52q only) | ✗ SPSS absent | a52q-only; no A71 lane |
| \_SB.QDSS | {PEP0,MMU0} | ✓ | DEFERRED-BY-DESIGN (DEVICE-GAP) |
| \_SB.QWPP | {PEP0} | ✓ | DEFERRED-BY-DESIGN (DEVICE-GAP) |
| \_SB.SDC1 | {PEP0} | ✓ | A71-HARDWARE-ABSENT (DEVICE-GAP) — no second slot on A71 |
| \_SB.SP12, \_SB.SPI1 | {PEP0,QGP1,MMU0} / {PEP0,QGP0,MMU0} (surya only) | ✓ all exist | GENI/bus lane — surya SE names; see analog note |
| \_SB.SPK1 | {GIO0,IC10} (surya only) | ✓ | UNKNOWN (DEVICE-GAP) |
| \_SB.SPSS | {PEP0,PILC,RPEN} (a52q only) | ✓ | a52q-only; no A71 lane |
| \_SB.SSM | {GLNK,TREE} | ✓ | DEFERRED-BY-DESIGN (DEVICE-GAP) |
| \_SB.SSVC | {IPC0,QDIG} | ✓ both exist in merged5 | SSVC lane: SSVC-AUDIT.md ADD-FRAGMENT (`acpi/extra-ssvc.dsl` proposed, not in merged5); dep forward-satisfied per MERGE5-REPORT — no dangling risk when it lands |
| \_SB.TSC1 | surya {PEP0,GIO0,SPI1} / a52q {GIO0,I2C8,PEP0} | surya ✗ SPI1; a52q ✓ | touch lane (TOUCH-AUDIT.md) |
| \_SB.TZ0, TZ2, TZ7 | {PEP0} (Method) | ✓ | DEFERRED-BY-DESIGN (DEVICE-GAP/THERMAL-AUDIT) — zones not in A71 set |
| \_SB.TZ16, TZ17, TZ19, TZ22, TZ23 | {PEP0,ADC1,ADC2} (Method) | ✓ | DEFERRED-BY-DESIGN (same) |
| \_SB.TZ99 | {PEP0} (Method) | ✓ | DEFERRED-BY-DESIGN (same) |
| \_SB.VFE0 | {MMU0,PEP0,CAMP} | ✓ | VFE lane: VFE0-AUDIT.md NEGATIVE zero-scope (BW deliberately absent) |

### GENI analog note (EXTRA rows SPI2/SP07, and I2C1)

Name-based matching finds no sister for SPI2/SP07. By MMIO/SE
position, surya's GENI SPI devices SPI1 (UID1 @0x880000) and SP12
(UID12 @0xA94000) carry an extra QGP-wrapper dep (`{PEP0,QGP0,MMU0}`
/ `{PEP0,QGP1,MMU0}`) that A71's SE devices lack — but the SE↔name
mapping differs per board (that surya SE1 address is A71's I2C1,
whose a52q name-match is `{PEP0}` = COMPLETE). SE-remapping is a
bus-lane adjudication, not proven here; **not patched**. If the
GENI lane confirms SE equivalence, SPI2/SP07/I2C1 (+QGP0/QGP1,
both dep-less and present) become TRIMMED-GAP candidates.

## Patch (`patches/dep-complete.patch`, REAL)

5 hunks vs merged5, _DEP lines + comment lines only; no device
added/removed; no other owner touched:
MMU0 (:304), I2C8 (:706), AMSS (:1205, CR rebased), TZ15 Method
(:2071), TZ18 Method (:2095). AMSS/MMU0 patched sets = sister ∪
{PEP0} (cumulative-proven-entry rule, stated in patch header);
TZ15/TZ18/I2C8 patched sets = sister exactly. Negative rows above
are the audit proof that no other _DEP changes are warranted.

## Merged6 patch order

1. **`patches/dep-complete.patch` INSTEAD OF
   `patches/wifi-complete.patch`** — it contains the CR AMSS hunk
   rebased to merged5. Do **not** apply wifi-complete first (same
   hunk would collide) and do not apply it at all for merged6;
   retire it as superseded. (If a merged4-derived branch already
   carries wifi-complete, drop its AMSS hunk before rebasing onto
   merged5, then apply dep-complete.)
2. dep-complete is independent of charger/touch/GPU patches (disjoint
   hunks: MMU0/I2C8/AMSS/TZ15/TZ18). Order among them is free;
   applying dep-complete first is simplest.
3. GPU0 _DEP stays out until the GPU lane adds IMM0/IMM1 devices
   (TA-1); SSVC _DEP arrives with the SSVC fragment (TA-2) — its
   targets IPC0+QDIG already resolve in merged5.
4. Re-run `scripts/test-dep-chain.py` on the merged6 candidate
   (expect PASS; baseline-dangling assert compares against `[]`
   for merged5 — update the constant if merged6 legitimately
   changes the _DEP owner count).

## Verification

`scripts/test-dep-chain.py` (stdlib; sister live-clone parse from
`tmp/phase-dep/Silicium-ACPI` @d95abf4, else embedded `FIXTURE_*`
constants — mode printed in INFO):

- Baseline: dangling `[]` matches this audit; 53 _DEP owners;
  GPU0 IMM-absence guard.
- Temp-apply (`git apply`, fallback `patch -p1`) on a merged5 copy
  under `tmp/phase-dep/harness-work/` (auto-removed): iasl
  **0 Errors / 0 Warnings / 95 Remarks** (same as merged5 base,
  `logs/phase-dep-iasl-base.log`), 0 duplicate device paths,
  patched sets == expected (above), all targets resolve,
  non-patched owners unchanged.
- Normal (live clone): `logs/phase-dep-harness.log` — **PASS 26/26,
  exit 0** (incl. live-vs-fixture drift check on patched owners).
- Seed: `--seed` injects `\_SB.NOSUCH0` into patched AMSS _DEP →
  `logs/phase-dep-seed.log` — **FAIL, exit 1**, exactly 1 failing
  check (`patched-all-targets-resolve`).
- Fixture fallback (clone path pointed away):
  `logs/phase-dep-harness-fallback.log` — **PASS 25/25, exit 0**.
- Clone provenance: `logs/phase-dep-clone.log`.
