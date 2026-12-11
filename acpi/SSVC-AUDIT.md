# A71 SSVC audit (phase-ssvc, lane CU)

Host-only audit. No existing DSL edited; only the new fragment
proposal `acpi/extra-ssvc.dsl`. Sister DSDTs cloned to scratch
`tmp/phase-ssvc/Silicium-ACPI` @ `d95abf48088db3ee186d9c218d924fdfecd0673d`
and Moorea BSP to `tmp/phase-ssvc/moorea`
@ `3a2f39bc612f648c1e12c6dfa38821229b0e95c7` (109 INFs decoded;
logs `logs/phase-ssvc-clone.log`, `logs/phase-ssvc-sister.log`,
`logs/phase-ssvc-infs.log`, `logs/phase-ssvc-dt.log`,
`logs/phase-ssvc-{harness,seed,iasl}.log`; scratch clones removed
at lane end). Harness: `scripts/test-ssvc-acpi.py` (stdlib;
PASS/FAIL + exit code; `--seed` = renamed-_DEP-target negative run).
Classification source: `acpi/DEVICE-GAP-AUDIT.md` SSVC row
(`UNKNOWN` there; this lane resolves it to ADD-FRAGMENT on the
INF + merged5-_DEP evidence below).

Scope: only `\_SB.SSVC`. QDIG/IPC0 are mentioned only as its
sister `_DEP` targets (already in merged5).

## Verdict summary

| Path | Verdict | HID (fragment) | Moorea INF | In `extra-ssvc.dsl`? |
|---|---|---|---|---|
| \_SB.SSVC | ADD-FRAGMENT | QCOM1491 | qcshutdownsvc.inf plain `ACPI\QCOM1491`, user-mode UMDF `qcshutdownsvc.dll` (service `ShutdownSvc`) | yes, header-only, _DEP {IPC0,QDIG}, no _CRS/_STA/_DSM |

No DT per-service node exists (proven by search counts below);
that is the same firmware-service shape the DBUS lane documented
for its six modem/diag services, and it does not block a
header-only fragment whose sister form claims no resources.

## Sister evidence (verbatim)

Silicium-ACPI @d95abf4, surya `Platforms/Xiaomi/surya/Decompiled/DSDT.dsl:41326-41338`
(SM7150 family; full extract in `logs/phase-ssvc-sister.log`):

```asl
        Device (SSVC)
        {
            Name (_DEP, Package (0x02)  // _DEP: Dependencies
            {
                \_SB.IPC0,
                \_SB.QDIG
            })
            Name (_HID, "QCOM1491")  // _HID: Hardware ID
            Alias (\_SB.PSUB, _SUB)
            Name (_CID, "ACPIQCOM1491")  // _CID: Compatible ID
            Name (_UID, Zero)  // _UID: Unique ID
        }
```

a52q `Platforms/Samsung/a52q/Decompiled/DSDT.dsl:52167-52179`:
identical shape with SM7125 spellings `_HID "QCOM0491"`,
`_CID "ACPIQCOM0491"` — not used (matches no Moorea 7150 INF).
Neither sister carries `_CRS`, `_STA`, or `_DSM` on SSVC; the
device sits directly under `Scope (\_SB)` (surya:74) as
`\_SB.SSVC`. Fixture cross-check (`acpi/devicegap-fixture.json`):
surya SSVC hid QCOM1491 cid [ACPIQCOM1491] uid Zero line 41326;
a52q hid QCOM0491 — harness asserts both.

## DT search log

Files: mainline `sm7150.dtsi` (2968 lines) and
`sm7150-samsung-a71.dts` (2262), stock `sdmmagpie.dtsi` (3473),
`stock-a71.dts` (19217) — full log `logs/phase-ssvc-dt.log`.
Machine-checked counts, identical in all four files:
`\bssvc\b` = 0, `shutdown[_-]?svc` = 0, `1491` = 0,
`qcom1491` = 0; compatible strings containing
`shutdown|svc` = 0. Absence is proven by those counts, not by
skipping the search. The only `shutdown` word hits are unrelated
and are **not** claimed as a trace: the MPSS PIL interrupt name
`"qcom,shutdown-ack"` (sm7150.dtsi:2612, sdmmagpie.dtsi:2665,
stock-a71.dts:4940), `qcom,pil-force-shutdown`
(sdmmagpie.dtsi:3132, stock-a71.dts:5417), and a tas2562 comment
(a71.dts:1936).

Transport trace (the firmware channel the device runs over, via
its `_DEP` chain IPC0/QDIG → GLNK → MPSS): mainline
`sm7150.dtsi:2601` `remoteproc_mpss: remoteproc@4080000`, its
modem `glink-edge` at :2630 (`label = "modem"` at :2632),
enabled for A71 at `sm7150-samsung-a71.dts:2009`
(`&remoteproc_mpss`). Stock
corroboration: `pil_modem: qcom,mss@4080000` (sdmmagpie.dtsi:2619,
stock-a71.dts:4913). Consequence for `_CRS`: sister SSVC has
none and DT offers no window/IRQ to validate, so the fragment
emits no `_CRS` — the DT-subset check is vacuous, stated openly
rather than copied SM7125 values.

## INF table (Moorea @3a2f39b, UTF-16 decoded)

| INF | Models line | Service / binary | SUBSYS line for 1491? |
|---|---|---|---|
| `Drivers/Shutdown/qcshutdownsvc.inf` | :39 `ACPI\QCOM1491` (plain) | UMDF user-mode: `UmdfService = ShutdownSvc` (:73), `ServiceBinary = %13%\qcshutdownsvc.dll` (:82), `Include = WUDFRD.inf` (:47) | none (109-INF scan 0 hits; manifest `subsys_lines` []) |

Semantics, evidenced by INF strings only (no acronym expansion
guessed): Abstract "INF file for installing user-mode driver
qcShutdownSvc" (:9); `DevDesc = "Qualcomm(R) Shutdown Service"`
(:102); `MediaDescription = "Qualcomm Shutdown Service Device"`
(:100); `WudfRdDisplayName = "Qualcomm(R) Shutdown Service"`
(:103). So SSVC is the Shutdown Service device whose driver is
a user-mode UMDF DLL, not a kernel `.sys`.

_Sub decision: sisters carry `Alias (\_SB.PSUB, _SUB)`; the
fragment omits it. No INF Models line for DEV_1491 carries a
`SUBSYS_` segment (clone+manifest scans, harness-asserted), so
Windows binds by plain HID and never consults `_SUB` — DBUS-lane
precedent for all seven of its devices. `_CID "ACPIQCOM1491"`
and `_UID Zero` are copied verbatim; no INF binds via the _CID,
but keeping the sister compatible ID is inert and faithful.

## merged5 premise + _DEP resolution

`acpi/merged5/a71-merged5.dsl` (3308 lines): `Device (SSVC)`
count 0 (the 3 textual SSVC mentions are comments: header :8
and QDIG note :3259); `\_SB.IPC0` present once (HID QCOM140E,
:1338) and `\_SB.QDIG` present once (HID QCOM1414, :3260,
landed by the DBUS fragment in merged5). `PSUB = "SEC07150"`
present but unused by this fragment (no `_SUB` Alias). MERGE5
already verified forward-satisfiability; this lane makes it
actual with no dangling target.

## Consequence of absence / presence

Without SSVC, `qcshutdownsvc.inf` binds nothing: the
user-mode Shutdown Service device never enumerates, so the
BSP shutdown-service component is inert on this DSDT (no boot
or data-path dependency is evidenced — it is a shutdown-path
service, reached only at shutdown/reboot). With the fragment,
the device enumerates behind IPC0+QDIG (both live in merged5)
and the UMDF driver can start when its GLINK/IPC transport is
up. No resources are claimed either way (header-only), so the
addition is inert-cheap if the service is never exercised.

## merged6 integration order

1. Base `acpi/merged5/a71-merged5.dsl` (already contains the
   DBUS fragment incl. QDIG — do not re-insert DBUS).
2. Insert `acpi/extra-ssvc.dsl` text before the `\_SB` close
   (merged5 tail convention: before the final
   `    }`/`}` pair), **after** the DBUS block. ACPI order is
   not load-bearing for `_DEP` resolution, but after-DBUS keeps
   the QDIG-before-SSVC reading order and matches this lane's
   premise.
3. No dedup needed (harness asserts SSVC absent pre-insert,
   0 duplicate paths post-insert); no `_DEP` trim/restore —
   both targets resolve verbatim.
4. Re-verify: `python3 scripts/test-ssvc-acpi.py` → PASS;
   `--seed` → FAIL (renamed QDIG target). Harness temp-compiles
   merged5+fragment with iasl 0 errors / 0 warnings.

## Harness

`scripts/test-ssvc-acpi.py` (stdlib): scope-aware parse of
merged5 + fragment (HID/_CID/_UID/_DEP/_CRS/_STA/_DSM); asserts
SSVC absent in merged5, IPC0/QDIG present once with expected
HIDs; fixture sister constants; INF HID set in three stated
modes — 1: tmp-clone UTF-16 decode of
`tmp/phase-ssvc/moorea` (109 INFs) when present (pre-cleanup);
2: `out/driver-manifest.json` `hid_codes`/`subsys_lines`;
3: embedded fallback `{"1491"}` — mode always printed; no
SUBSYS line for DEV_1491 in modes 1–2. DT asserts: 0
ssvc/shutdownsvc/1491 hits in all 4 DT files + modem channel
lines present. Positive mode: HID==QCOM1491 ∈ INF set,
CID/UID verbatim, `_DEP == {IPC0,QDIG}` ⊆ merged5+fragment,
no `_CRS` (DT subset vacuous), no `_STA`/`_DSM`, zero `_SUB`
Aliases; temp merged5+fragment iasl 0/0, no 6074/6084, dup
paths 0. Seed: fragment `_DEP` target `\_SB.QDIG` →
`\_SB.QXXX` in the temp copy → target assert FAIL exit 1
(normal mode self-checks the detector in-memory). Logs:
`logs/phase-ssvc-{clone,sister,infs,dt,harness,seed,iasl}.log`.
Post-cleanup reruns use INF mode 2 (manifest) and still pass.

## Limitations

- No per-service DT node exists; the trace is the shared MPSS
  GLINK channel beneath IPC0/QDIG, same standard as the DBUS
  lane. Per-service channel names inside MPSS are not in any
  DT searched and are not invented here.
- Header-only shape (no `_STA` override) is copied from both
  sisters; default-present semantics are assumed exactly as
  the sisters declare them. No on-device start proof is
  claimed (host-only lane; UMDF start also needs the BSP
  driver stack staged).
- `_CID ACPIQCOM1491` matches no INF Models line; kept
  verbatim for sister fidelity, inert for binding.
- SSVC function beyond the INF strings (what the UMDF service
  does over IPC0/QDIG at shutdown) is not evidenced in any
  source read here and is not guessed.

## Files

- `acpi/extra-ssvc.dsl` — fragment (SSVC only)
- `acpi/SSVC-AUDIT.md` — this file
- `scripts/test-ssvc-acpi.py` — harness
- `logs/phase-ssvc-*.log` — clone, sister extract, INF scan,
  DT search, harness PASS, seed FAIL, iasl
