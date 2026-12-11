# PILC `_SUB` wiring — REAL `_SUB=SEC07150` required (phase-pilc)

Lane: replacement parallel lane AD. Host-only, no device.
No DSL fragment, FD file, or other lane's script/patch edited
(`acpi/extra-amss-deps.dsl` read-only; patch is proposed only).
Deliverables: `patches/amss-pilc-subsys.patch`,
`scripts/test-pilc-subsys.py`, this audit, `logs/phase-pilc-*.log`.

**Verdict: REAL.** PILC binding of the extension INFs requires
`_SUB` in ACPI. Sister PILC carries a `_SUB` Method whose default
branch returns `\_SB.PSUB`; on A71 that is `SEC07150`
(`acpi/a71.dsl:12`). The proposed patch adds exactly
`Alias (\_SB.PSUB, _SUB)` to PILC — the same form as every other
device in `extra-amss-deps.dsl` — and nothing else (sisters have
no PILC `_CRS`/`_DSM`/`_DEP`). Harness
`scripts/test-pilc-subsys.py` → **PASS** exit 0
(`logs/phase-pilc-harness.log`, iasl 0 errors, AML 3947 bytes);
seed `--seed-corrupt` → **FAIL** exit 1
(`logs/phase-pilc-seed.log`). Patch sha256
`375c3c62945c36268635d7e19ab272dcd8fbc57393970dcd74cbcabd39eac122`.

Sources (cloned shallow into `tmp/phase-pilc/`, removed after run;
recreate: `git clone --depth 1 https://github.com/Project-Silicium/Silicium-ACPI tmp/phase-pilc/silicium && git -C tmp/phase-pilc/silicium checkout d95abf48088db3ee186d9c218d924fdfecd0673d`;
`git clone --depth 1 https://github.com/Project-Aloha/windows_silicon_qcom_moorea tmp/phase-pilc/moorea` @ `3a2f39bc612f648c1e12c6dfa38821229b0e95c7`).
Raw quotes: `logs/phase-pilc-extract.log`.

## Sister PILC quotes (verbatim)

surya (`Platforms/Xiaomi/surya/Decompiled/DSDT.dsl`, SM7150-family
PSUB): `Name (PSUB, "IDP07150")` :76, `Name (SOID, 0xFFFFFFFF)` :77.

```
29197  Device (PILC)
29198  {
29199      Name (_HID, "QCOM14DF")  // _HID: Hardware ID
29200      Method (_STA, 0, NotSerialized)
29201      {
29202          Return (0x0F)
29203      }
29204  }
...
29636  Scope (\_SB.PILC)
29637  {
29638      Method (_SUB, 0, NotSerialized)  // _SUB: Subsystem ID
29639      {
29640          If ((\_SB.SOID == 0x01EF))
29641          {
29642              Return ("IDPA7150")
29643          }
29644
29645          Return (\_SB.PSUB)
29646      }
29647  }
```

a52q (`Platforms/Samsung/a52q/Decompiled/DSDT.dsl`, SM7125):
`Name (PSUB, "IDP07180")` :115, `Name (SOID, 0xFFFFFFFF)` :116;
`Device (PILC)` :40704-40707 = HID `"QCOM04DF"` only (no `_STA`);
`Scope (\_SB.PILC)` :41197-41208 = same shape, conditional
`Return ("IDPA7180")`, default `Return (\_SB.PSUB)`.

Facts established by quote + programmatic brace-match:

- Sister `_SUB` values are **descriptive board strings**, not
  numeric hardware SUBSYS IDs: default `\_SB.PSUB` =
  `"IDP07150"` (surya) / `"IDP07180"` (a52q); conditional
  `"IDPA7150"` / `"IDPA7180"`. These strings are exactly the
  `&SUBSYS_<string>` suffixes in the Moorea extension-INF Models
  lines below — that is the binding mechanism.
- The conditional branch is **dead in both decompiled sisters**:
  `SOID` is only ever `Name (SOID, 0xFFFFFFFF)` (:77/:116) plus
  comparisons; no assignment to `\_SB.SOID` exists anywhere in
  either DSDT (full-text scan). Effective sister `_SUB` is
  therefore always the PSUB default.
- `\_SB.SOID` is **absent from `acpi/a71.dsl` and
  `acpi/a71-perfect.dsl`** (grep: 0 hits). Copying the sister
  Method verbatim would break the merged compile; the AMSS lane
  correctly omitted the Method but also omitted `_SUB` entirely
  (`extra-amss-deps.dsl:66-73` current PILC = HID + `_STA` only).
  `Alias (\_SB.PSUB, _SUB)` reproduces the sister default branch
  with the A71-traced PSUB — identical effective value, no SOID
  needed. The `IDPA7150` branch is the APQ/no-modem variant
  (cf. PIL-AUDIT ext_mpss analysis); A71 has a modem, so the
  MSM/`SEC07150` substitution is the correct one.
- No `_CRS`, `_DSM`, or `_DEP` on sister PILC: brace-matched
  Device and Scope blocks contain none; every other PILC
  occurrence in both DSDTs is a `_DEP` reference inside another
  device. Patch adds none.
- a52q HID `QCOM04DF` is the SM7125 spelling and would not match
  the Moorea 7150 INFs; surya `QCOM14DF` (already in
  `extra-amss-deps.dsl:71`) is the applicable sister.

## Moorea INF binding side + registry inventory

All INFs UTF-16LE; decoded-text line numbers below.

Base driver binds by HID alone, extension INFs by SUBSYS:

| INF | PIL Models line(s) | Registry payload |
|---|---|---|
| `Drivers/SOC/HexagonLoader/qcpil7150.inf` | :44 plain `ACPI\QCOM14DF` (single line, no SUBSYS variants) | `Addreg = PILACL, SubsysReg_common, SubsysReg_7150` :51. `PilConfig` (CryptoClockAddress/Mask 0, DisableMasterMPU 0, HypProtectionEnabled 1) :100-103; `MSAL Type 1` :104; **PGCM `BaseAddress 0x8B000000` :107, `Size 0xCF00000` :108**; `IMEM BaseAddress 0x146AA000 / Offset 0x94C` :111-112; `DPOP GUID` :114. Service `qcPILC`, `ServiceBinary = %13%\qcpil7150.sys` :119/:129. |
| `Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf` | :48 `DEV_14DF&SUBSYS_IDP07150`, :49 `&SUBSYS_QRD07150` (MSM only, no IDPA) | `SubsystemLoad\MODEM`: `MemoryAlignment 0x400000` :77, `MemoryAddress 0x8B000000` :81, `MemoryReservation 0x8400000` :85. Wired :73. |
| `Extensions/HexagonLoader/qcpilEXT7150.inf` | :31-34 `&SUBSYS_IDP07150/IDPA7150/QRD07150/QRDA7150` | Alignments MBA/WCNSS/IPA `0x100000`, VENUS 0, GFXSUC `0x1000` :42-46; reservations WCNSS `0x180000`, VENUS `0x500000`, IPA `0x100000`, GFXSUC `0x5000` :50-56. No addresses. |
| `Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf` | :136-139 same 4× SUBSYS set | `SubsystemLoad\ADSP` alignment `0x100000` :173, reservation `0x1E00000` :177. |
| `Extensions/Subsystems/Compute/qcsubsys_ext_cdsp7150.inf` | :107-110 same 4× SUBSYS set | `SubsystemLoad\CDSP` alignment `0x100000` :149, reservation `0x1E00000` :153. |

Binding mechanics: with no `_SUB`, PnP generates only the plain
hardware ID, so the base INF binds and **every** extension INF
above stays inert. With `_SUB` present, the
`&SUBSYS_<value>` hardware ID is also generated: on surya
(`SEC`-equivalent default `IDP07150`) all four IDP07150 ext lines
match — that is the shipped sister configuration. On A71,
`_SUB=SEC07150` matches an ext line only where a
`&SUBSYS_SEC07150` duplicate exists. Today exactly one exists:
`patches/moorea-pil-pgm.patch` adds
`ACPI\VEN_QCOM&DEV_14DF&SUBSYS_SEC07150` to `qcsubsys_ext_mpss7150.inf`
(after :48) alongside the winner-region PGCM/MODEM values
(PIL-AUDIT). **Residual INF gap found this lane:** `qcpilEXT7150.inf`,
`qcsubsys_ext_adsp7150.inf`, and `qcsubsys_ext_cdsp7150.inf` PIL
lines have no SEC07150 duplicate in any existing patch — their
`PIL_Device_Ext` sections stay inert after `_SUB` wiring until a
follow-up INF patch duplicates `IDP07150→SEC07150` there (same
pattern as `moorea-pil-pgm.patch`). No regression vs today (they
cannot match a no-`_SUB` device either); flagged for the INF lane,
not patched here (deliverable scope is the DSL patch).

### PGCM pool-vs-modem semantics: unknown (evidence preserved)

`qcpil7150.sys` (180496 bytes) UTF-16LE strings contain only the
registry names in proximity: `PGCM`, `PILConfig`, `BaseAddress`
(×2), `SubsystemLoad`, `MemoryAddress`, `MemoryReservation`
(extract log). No string labels PGCM modem-only or a
multi-subsystem pool. This corroborates PIL-AUDIT's finding; the
pool hypothesis (PGCM window `0x8B000000+0xCF00000` ending
`0x97F00000` spanning the base-map modem..adsp run) remains a
hypothesis, and the `moorea-pil-pgm.patch` PGCM resize
(`0x8D000000+0x8C00000`) is the risky half if the pool reading is
true. `_SUB` wiring does not change PGCM semantics — PGCM values
come from the base INF, which binds by plain HID regardless —
but it is what lets the ext_mpss MODEM
`MemoryAddress`/`MemoryReservation` (also patched to winner
values) apply at all.

## Patch (`patches/amss-pilc-subsys.patch`, proposed only)

Diff vs `acpi/extra-amss-deps.dsl` PILC block (:66-73): refresh
the stale comment (sister Method default branch cited, dead
SOID branch noted) and add one line after the `_HID`:

```
Name (_HID, "QCOM14DF")
Alias (\_SB.PSUB, _SUB)
Method (_STA, 0, NotSerialized) { Return (0x0F) }
```

No `_CRS`/`_DSM`/`_DEP` added (sister negative, above). PILC
becomes consistent with its `extra-amss-deps.dsl` neighbors
(RPEN:24, GLNK:35, IPC0:63, PDSR:79, TFTP:88, SSDD:97, RFS0:110
all `Alias (\_SB.PSUB, _SUB)`; PILC was the sole exception) and
with `a71.dsl` device convention (`Name (PSUB, "SEC07150")` :12).

## Integration recipe

1. **DSL patch (fragment owner applies):**
   `patch -p1 < patches/amss-pilc-subsys.patch` from project root
   onto `acpi/extra-amss-deps.dsl`. One line + comment; no other
   fragment touched.
2. **Merge order** (same construction `scripts/test-amss-acpi.py`
   proves, and the harness here replicates on base
   **`acpi/a71.dsl`** — the base test-amss uses; `a71-perfect.dsl`
   was not used): inside `\_SB`, `extra-wlan-bt.dsl` then patched
   `extra-amss-deps.dsl`. For the final perfect-base integration
   (MERGE-REPORT recipe) re-verify there too: perfect also defines
   `\_SB.PSUB = "SEC07150"`, so the alias resolves identically.
3. **INF application (independent file set, either order vs
   step 1; both required before ext binding works):** apply
   `patches/moorea-pil-pgm.patch` to decoded copies of
   `Drivers/SOC/HexagonLoader/qcpil7150.inf` and
   `Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf` in the
   Moorea tree, re-encode UTF-16LE+BOM/CRLF, re-sign catalogs
   (PIL-AUDIT steps). The DSL patch and INF patch touch disjoint
   files — no textual conflict in either order. Base PGCM values
   apply via plain-HID binding even before step 1; the ext_mpss
   SEC07150 MODEM values apply only after both.
4. **Follow-up INF patch (INF lane, not this deliverable):**
   duplicate `&SUBSYS_IDP07150`→`&SUBSYS_SEC07150` for PIL in
   `qcpilEXT7150.inf` :31, `qcsubsys_ext_adsp7150.inf` :136,
   `qcsubsys_ext_cdsp7150.inf` :107 if those ext sections are
   wanted on A71.
5. **Re-verify:** `python3 scripts/test-pilc-subsys.py` → PASS;
   `--seed-corrupt` → FAIL exit 1. Also re-run
   `scripts/test-amss-acpi.py` after step 1 (its merged AML grows
   by the alias; ~3947 bytes measured here vs 3938 pre-patch).

## TZ-loading residual (unchanged, not solved here)

Enumeration ≠ loading. `_SUB` wiring fixes only PnP matching so
the loader stack *can* bind. Whether PIL/TZ-authenticated
firmware loading works on Windows/SM7150-A71 remains unproven
(AMSS-AUDIT PIL/TZ section; PIL-AUDIT Unresolved #3/#5): PGCM
pool semantics unconfirmed (`qcpil7150.sys` disassembly not
done), TZ authentication mechanics, TFTP-over-GLNK transport,
and RFS0 `_CRS` absence all stand between PILC enumeration and
modem/WLAN-PD start. On-device PIL/TZ load test still required
before claiming modem start.

## Harness

`scripts/test-pilc-subsys.py` (stdlib): copies
`extra-amss-deps.dsl` to `tmp/phase-pilc/harness/tree/`, applies
the patch with `patch -p1`, builds the merged DSDT exactly as
`test-amss-acpi.py` (base `a71.dsl` snapshot — NOT
a71-perfect — `a71.dsl[:-1]` + wlan + patched deps + `}`),
asserts patch-clean apply, iasl 0 errors, PILC effective `_SUB`
parsed (Alias→PSUB / Name / Method-Return resolution) ==
`SEC07150`, PILC `_CRS`/`_DSM`/`_DEP` absence, duplicate devices
= 0, and the `DEV_14DF&SUBSYS_SEC07150` line present in
`moorea-pil-pgm.patch`. `--seed-corrupt` rewrites the temp base
copy PSUB `SEC07150→SEC99999` → FAIL exit 1. Logs:
`logs/phase-pilc-harness.log` (PASS, iasl 0 errors / 1
pre-existing SDC2 warning / 29 remarks, AML 3947 bytes),
`logs/phase-pilc-seed.log` (FAIL, expected),
`logs/phase-pilc-extract.log` (raw sister/INF/sys quotes).
Scratch clones in `tmp/phase-pilc/` removed at end of lane;
source `extra-amss-deps.dsl` verified untouched (PILC still
HID+`_STA` only in the tree file).
