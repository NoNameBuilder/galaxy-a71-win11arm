# A71 sensor-hub ACPI audit beyond SEN2 (phase-sensors)

Host-only audit. No existing DSL edited; only new files:
`acpi/extra-sensors.dsl` (zero-scope negative fragment),
`scripts/test-sensors-acpi.py`, this audit, `logs/phase-sensors-*.log`.
Sister DSDTs: Silicium-ACPI `tmp/phase-sensors/Silicium-ACPI`
@ `d95abf48088db3ee186d9c218d924fdfecd0673d` (surya SM7150, a52q SM7125).
Moorea BSP: `tmp/phase-sensors/moorea`
@ `3a2f39bc612f648c1e12c6dfa38821229b0e95c7` (109 INFs, UTF-16 decoded).
DT sources (host checkout `../a71-mainline`, not cloned in-lane — stock
tree already present locally, so no sparse clone was needed):
mainline `sm7150.dtsi` + `sm7150-samsung-a715f`
(`sm7150-samsung-a71.dts`), stock
`sm7150-sec-a71-eur-overlay-r07.dts` on `sdmmagpie.dtsi` base.
Scratch `tmp/phase-sensors/` removed at lane end (harness falls back
to `out/driver-manifest.json`, then embedded constants — mode printed).

Context rows: `acpi/AUDS-AUDIT.md` SEN2 (QCOM149F/_CID QCOM146C via
qcSensors7150.inf, _DEP restored full in merged6
`acpi/merged6/a71-merged6.dsl:2483-2488`), `INVENTORY.md:106-109`
(a96t3x6@21/sub@20, ssc_core; "no Windows sensor drivers on any
sister"), `acpi/DEVICE-GAP-AUDIT.md:105,196-197` (SEN2
PRESENT-MISSING-ACPI there, now in merged6; SLPI 0 hits, SSC on ADSP).

## Verdict summary

| Candidate | Verdict | Sister ACPI | Moorea INF | DT chip |
|---|---|---|---|---|
| SEN2 | ALREADY-IN-MERGED6 | surya QCOM149F/_CID QCOM146C; a52q QCOM089F/QCOM086C | qcSensors7150.inf `ACPI\QCOM146C` via _CID (HID 149F: 0 INFs) | ssc_core overlay r07:5698 (stock only) |
| ACCEL | NEGATIVE-SSC-HOSTED | none | virtual `accel` under SEN2 only | no node in any DT (0 hits) |
| GYRO | NEGATIVE-SSC-HOSTED | none | virtual `gyro`, `gyro_cal` under SEN2 only | no node in any DT (0 hits) |
| MAG | NEGATIVE-SSC-HOSTED | none | virtual `mag`, `mag_cal` under SEN2 only | no node in any DT (0 hits) |
| A96T3X6 | NEGATIVE-NO-WINDOWS-DRIVER | none | none (A96T 0/109 INFs); virtual `ambient_light`/`proximity` under SEN2 | ABOV a96t3x6@21, I2C-gpio i2c@17 cell 0x11, reg 0x21 (stock r07:5663-5675) |
| A96T3X6-SUB | NEGATIVE-NO-WINDOWS-DRIVER | none | none (same) | a96t3x6_sub@20, reg 0x20, same bus (r07:5677-5689) |
| HALL | NEGATIVE-NO-WINDOWS-DRIVER | none | none; virtual `lid_angle` under SEN2 only | GPIO keys TLMM91/TLMM93 (mainline a71:728-756; stock r07:6435-6453) |
| BARO | NEGATIVE-NO-DT-CHIP | none | none active (`pressure` only in INF comment list :95, not registry :94) | no node in any DT (0 hits) |

Fragment verdict: **zero-scope NEGATIVE** — `extra-sensors.dsl` emits
no `Device()`. No ADD-FRAGMENT row exists beyond SEN2, because every
ADD would need (a) a sister ACPI shape, (b) a DT-traced `_CRS`, and
(c) a Moorea INF HID bind; no candidate beyond SEN2 has even one of
the three, except A96T3X6 which has DT only (no sister shape, no INF).

## Sensor population per source

| Source | Accel/gyro IMU | Magnetometer | ALS/proximity | Hall | Barometer | Hub |
|---|---|---|---|---|---|---|
| Mainline `sm7150.dtsi` (3199 lines) | — (lsm6/bmi/bma/mpu 0 hits) | — (magnet 0) | — (a96t 0) | — | — (baro/bmp 0) | no ssc/slpi/sns node (0 hits each); `remoteproc_adsp` present (1) |
| Mainline a715f board DTS | — | — | — | gpio-hall-sensor: TLMM91 `SW_LID`, TLMM93 certify (`:737-755`) | — | — |
| Stock overlay r07 (9200 lines) | — (accel/gyro/lsm6/bmi/mpu literal 0) | — (magnet/compass/akm 0) | `a96t3x6@21` reg `<0x21>`, `a96t3x6_sub@20` reg `<0x20>`, on `i2c@17` `compatible="i2c-gpio"` cell-index `<0x11>`, fw `abov/a96t356_a71.bin` / `_sub.bin`, rails pm6150l_l11 / pm6150_l16 (`:5650-5689`) | `hall` gpio 0x5b=91, `certify_hall` 0x5d=93 (`:6435-6453`) | — (baro/bmp 0) | `ssc_core { compatible="ssc_core"; ssc_core,mst_gpio }` (`:5698-5702`); sibling `qcom,lpass@62400000 sensor_vdd-supply` (`:5692-5696`) |
| Stock `sdmmagpie.dtsi` base | — | — | — | — | — | ADSP PAS `qcom,ssctl-instance-id=<0x14>`, `qcom,firmware-name="adsp"` (`:2455-2457`); CDSP 0x17, modem 0x12 — no SLPI PAS instance |
| Moorea `qcSensors7150.inf` registry (:94) | `accel`, `gyro`, `gyro_cal`, `gravity`, `rotv`, `game_rv`, `xyz`, `resampler`, `threshold` | `mag`, `mag_cal` | `ambient_light`, `proximity` | `lid_angle` | absent from active list (`pressure` only in :95 comment complete-list, with `hall`, `rgb`, `humidity`, …) | single Sensor-class device, `SensorsDllPath=%13%\libadsprpc.dll` (:93) |

Notes on addresses/interrupts: a96t3x6 reg cells are literal
(`0x21`/`0x20`) and bus cell-index `0x11` is literal, but the
decompiled overlay flattens phandles to `<0xffffffff …>`, so
`interrupts = <0x4 0xc4 0x0 0x2>` and `a96t3x6,irq_gpio = <… 0x5 0x1>`
(main) / `<… 0x6 0x1>` (sub) cannot be resolved to a GIC SPI from
this text. No accel/gyro chip name (LSM6DSO/BMI160/…) appears in any
DT searched — on stock Android those chips are owned by the ADSP SSC
firmware over ADSP-side I2C, which is exactly why the AP DT carries
only `ssc_core` glue + `sensor_vdd`, and why mainline (playing AP
driver) simply omits them (plus the a96 chips) entirely.

## Sister-vs-A71 device map

Complete sensor device set in both sisters (machine parse of
`acpi/devicegap-fixture.json` + fresh clone grep,
`logs/phase-sensors-sister.log`): **SEN2 only**. Zero
`SNS*`/`SHUB*`/`ALS*`/`ACC*`/`GYR*` devices in surya or a52q.

| Sister device | surya (SM7150) | a52q (SM7125) | A71 disposition |
|---|---|---|---|
| SEN2 | `QCOM149F`, `_CID QCOM146C`, `_DEP {IPC0,ADSP,ARPC}`, no `_CRS`/`_STA` (surya:42221-42232) | `QCOM089F`, `_CID QCOM086C`, same shape (a52q:53034-53045) | Already in merged6 verbatim surya form (merged6:2483-2488). a52q HIDs unused (no Moorea 7150 INF). |
| (none) ALS/proximity | — | — | NEGATIVE above. HWN0/HWN1/HWNS are LED/haptic-adjacent (`qchwnled7150.inf` QCOM146D), not sensors — excluded, see DEVICE-GAP HWN rows UNKNOWN. |

## Per-device evidence

### SEN2 — ALREADY-IN-MERGED6 (no ADD)

Sister shape, INF bind and DT `ssc_core` trace are established in
AUDS-AUDIT.md (SEN2 row) and re-verified here: merged6 snapshot parse
(harness) finds exactly one `\_SB.SEN2`, HID QCOM149F, _CID
[QCOM146C], no `_CRS`, `_DEP` targets IPC0/ADSP/ARPC all present in
merged6. Moorea clone re-scan: `QCOM146C` occurs in exactly 1/109
INFs (`Drivers/Sensors/SSC/qcSensors7150.inf:44`, Class=Sensor
{5175D334-…}); `QCOM149F` in 0/109 (bind is via _CID only);
`QCOM089F`/`QCOM086C` in 0/109. No `&SUBSYS_` line in qcSensors7150.inf.

Why SEN2 alone suffices for accel/gyro/mag/ALS/prox surface:
qcSensors7150.inf:94 registers the virtual sensor list (table
above) on the single SEN2 devnode, talks to ADSP via
`libadsprpc.dll` FastRPC (:93, :34), via SensorsCx
(`UmdfExtensions=SensorsCx0102` :83). ADSP hosting is corroborated
Moorea-side: `qcsubsys_ext_adsp7150.inf` maps the `sensor` PD to
`\Device\SUBSYS_ADSP` and FastRPC-maps `chre_app_sensor_cfg.so`
into ADSP. Three-way agreement (sister ACPI shape + Moorea INF +
DT: `remoteproc_adsp` in mainline sm7150.dtsi, `adsp` PAS 0x14 in
stock sdmmagpie.dtsi, zero SLPI anywhere) ⇒ motion sensors are
ADSP-SSC-hosted; AP ACPI gets exactly one endpoint, SEN2.

### ACCEL / GYRO / MAG — NEGATIVE-SSC-HOSTED

- DT: no chip node, no compatible literal, in mainline (dtsi+board)
  or stock (overlay+sdmmagpie base). Counts machine-parsed by
  harness (`logs/phase-sensors-dt.log`): lsm6/bmi*/bma*/mpu*/accel/
  gyro/magnet = 0 in all four files.
- Sister: no per-chip or per-function ACPI device in surya/a52q.
- INF: no HID for any IMU/magnetometer chip (`LSM6` 0/109,
  `accelerometer`/`gyroscope` 0/109; `BMI` hits are substring
  false positives in battery/cellular INFs). Only the SEN2 virtuals.
- Adding an I2C-child ACPI device (e.g. under an I2C controller
  with `I2CSerialBus(0x6A…)`) would invent both chip address and
  HID; it would bind no INF and is rejected by the harness seed
  detector by construction.

### A96T3X6 / A96T3X6-SUB — NEGATIVE-NO-WINDOWS-DRIVER

- DT (stock only): real AP-visible chips, bus/addr above. Mainline
  a715f omits them (0 hits) — no AP Linux driver in either tree
  text searched for Windows purposes.
- Sister: no ALS/proximity ACPI device in surya/a52q (their SEN2
  virtuals `ambient_light`/`proximity` are the whole Windows
  surface there too).
- INF: `A96T` 0/109, no ABOV INF, no candidate HID at all.
- Risk stated plainly: unlike the IMU (ADSP-bus), the a96 chips sit
  on an AP bitbang I2C bus, so it is **unproven** that A71's ADSP SSC
  firmware sources `ambient_light`/`proximity` virtuals from them.
  If it does not, ALS/proximity are dead in Windows on A71 no
  matter what ACPI says — the fix would be a Windows a96 driver +
  its INF HID (new lane), not an ACPI device invented here. An
  ACPI-only device would enumerate an unknown devnode and change
  nothing.

### HALL — NEGATIVE-NO-WINDOWS-DRIVER

GPIO switch in both DTs (TLMM91 hall, TLMM93 certify; stock gpio
cells 0x5b/0x5d agree). No sister hall device (BTNS is buttons,
already in merged6, not hall), no INF. Windows surface, if any, is
the SEN2 `lid_angle` virtual; flip-cover blanking on AP side has no
Moorea consumer. Zero ACPI device.

### BARO — NEGATIVE-NO-DT-CHIP

0 baro/bmp hits in all DTs; `pressure` absent from the active
REGISTERED_SENSORS registry (qcSensors7150.inf:94) though present
in the :95-96 comment complete-list. Either the chip is absent on
EUR A71, or it is SSC-present but unregistered in the 7150 INF.
AP ACPI can fix neither. Zero device; revisit trigger is an INF
registry/HID change, not ACPI.

## Consequence (what works / stays dead)

- **Auto-rotate / orientation**: needs SEN2 (in merged6) live →
  ADSP PD loaded (merged6 ADSP + PILC path) → qcSensors UMDF +
  SensorsCx enumerating `accel`/`gyro`/`mag`/`rotv`/`gravity`
  virtuals. This lane adds nothing and needs nothing: the ACPI
  precondition (SEN2 with full sister _DEP) is already satisfied
  in merged6. Without SEN2, rotation sensors would be wholly dead;
  with it, remaining risk is firmware/ADSP-side, not ACPI.
- **ALS / proximity screen blanking**: ACPI-satisfied only to the
  extent the SEN2 virtuals get populated by ADSP firmware (see
  A96T3X6 risk). A96 AP-chip path has no Windows driver in Moorea;
  expect ALS/prox possibly dead until firmware-population is proven
  on device or a Windows a96 driver lane exists.
- **Hall lid**: likely dead as a Windows input (no consumer INF);
  `lid_angle` virtual is the only possible surface.
- **Barometer**: dead/absent per above; no Windows weather-altitude
  sensor from this lane.

## merged7 integration

1. **Add nothing.** `extra-sensors.dsl` is comment-only inside an
   empty `Scope (\_SB)`; including it in a merged7 build is a no-op
   and omitting it is equally correct. Preferred: omit from the
   build list, keep audit+harness as the regression guard (other
   lanes' per-chip sensor proposals must fail the seed/INF checks).
2. SEN2 stays as already merged in merged6 (surya form); do not
   re-add, do not trim _DEP (ADSP+ARPC present).
3. Revisit trigger (only): a Moorea-successor INF set containing a
   per-chip sensor HID (a96/IMU/baro) with a `SUBSYS_SEC07150` or
   plain Models line, **plus** evidence the SEN2 virtual for that
   function is unpopulated on A71. Then scope a new lane with that
   INF's HID verbatim — never an invented `QCOM9xxx`.

## Harness

`scripts/test-sensors-acpi.py` (stdlib): merged6 snapshot parse
(SEN2 sole sensor device, HID/_CID/_DEP/no-_CRS), DT ground-truth
parse (bus/addr/irq-cell presence per node — a96 reg 0x21/0x20 on
i2c-gpio cell-index 0x11, ssc_core, hall TLMM91/93, zero-count
proofs for IMU/mag/baro literals, mainline SLPI/SSC absence), sister
constants embedded + fixture cross-check (sensor set == {SEN2} in
both sisters), INF HID set (mode 1: pre-cleanup tmp clone; mode 2:
`out/driver-manifest.json`; mode 3: embedded fallback — printed),
audit classification coverage (all 8 candidates, expected verdict
tokens), fragment zero-device assertion, `_CRS ⊆ DT` generic check
(vacuous: no fragment devices; any `I2CSerialBus` address in a
future fragment must be in DT addrs {0x20,0x21}), temp
merged6+fragment iasl 0 errors/0 warnings/no 6074/6084.
Seed: `--seed` injects invented `Device(SEN9)` HID QCOM9999 into a
temp fragment copy ⇒ FAIL exit 1 (normal mode self-checks the same
detector in-memory: any fragment device, or HID ∉ INF set, fails).
Logs: `logs/phase-sensors-clone.log`, `-sister.log`, `-dt.log`,
`-inf.log`, `-harness.log`, `-seed.log`, `-iasl.log`.

## Limitations

- IMU/magnetometer chip identities (LSM6DSO vs BMI…) are **not**
  extracted: no DT text names them (ADSP-firmware-owned buses).
  Population table therefore records bus/addr only where DT states
  them (a96 chips); IMU rows are "SSC-hosted, AP-unaddressed".
- a96 IRQ GIC numbers unresolvable from flattened overlay text.
- Whether A71 ADSP SSC firmware populates `ambient_light`/
  `proximity`/`lid_angle`/`pressure` is unprovable host-side;
  stated as risk, not assumed either way.
- Camera `qcom,cam-sensor` nodes are out of scope (camera lane);
  "sensor" hits in sm7150.dtsi are thermal `tsens` only.

## Files

- `acpi/extra-sensors.dsl` — zero-scope negative fragment (no Device)
- `acpi/SENSORS-AUDIT.md` — this file
- `scripts/test-sensors-acpi.py` — harness
- `logs/phase-sensors-*.log` — clone, sister, DT, INF, harness, seed, iasl
