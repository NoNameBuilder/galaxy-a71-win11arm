# GPU12INFFW1-AUDIT — DXKM INF CopyFiles census for 7150 .mbn firmware

Lane GPU12INFFW1. LIGHT, read-only INF/staged-hash spot, no builds/
device/network/QEMU. Python stdlib read/grep only, `nice -n 10`, ≤30s/run.
Prior: `GPUFW1-AUDIT.md` (staged paths/shas; INF CopyFiles lines
:60/:61/:310/:311 quoted there), `GPU1-AUDIT.md` (INF binds
qcdx/qciommu/qcsmmu), `GPU3MBN1-AUDIT.md` (DXKM `.sys` `.mbn` tables
other-SoC only, no 7150 entry).
Scratch only `tmp/phase-gpu12inffw1/` (removed, verified absent).
Logs: `logs/phase-gpu12inffw1-census.log` (+ harness logs §3).

## Verdict: GPU12INFFW-DESTS-NAMED

INF names both 7150 `.mbn` files in CopyFiles and gives them a named
DestinationDirs target (§2). Contrast GPU3MBN1: the `.sys` filename
tables are other-SoC only — the 7150 names live in the INF, not in a
`.sys` literal table. Load execution itself stays unproven (GPUFW1).

## 1. INF identity + token census (live, CI)

INF (staged, GPUFW1/GPU1 path):
`vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf`,
77110 B, sha256 `f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b`,
UTF-16LE BOM, 369 decoded lines.
Pristine spot (same relative path under
`tmp/phase-drivers2/moorea-pristine/Drivers/Graphics/DXKM/`):
77692 B, `94734ad4cef055d9e2445eca0509a102611821dea78d6437609b9cfac560e3c1`
— differs from staged (GPUFW1 §1 note); its `.mbn` lines are the same
names at :60/:61 and CopyFiles :309/:310 in `[QCDX.Files.NTarm_11]`.

Token counts (case-insensitive substring, decoded INF; count / hit lines):

| Token | Count | Hit lines |
|---|---|---|
| `.mbn` | 4 | 4 (:60, :61, :310, :311) |
| `qcvss` | 2 | 2 (:60, :310) |
| `suc` | 2 | 2 (:61, :311) |
| `firmware` | 0 | 0 |
| `CopyFiles` | 5 | 5 (:112, :118, :124, :130, :136) |

`.mbn` hit lines verbatim (stripped):

```inf
:60  qcvss7150.mbn              = 0,,
:61  qcdxkmsuc7150.mbn          = 0,,
:310 qcvss7150.mbn,,,            0x00004000
:311 qcdxkmsuc7150.mbn,,,        0x00004000
```

Staged `.mbn` spot (live, matches GPUFW1): `qcvss7150.mbn` 1159200 B
`da69392bbbb13acb6bb1cf339a449a04f23341cbdf841b3c681ee00adebcaf1d`;
`qcdxkmsuc7150.mbn` 14272 B
`7f0744e28c89aaaa27d02c5314ceb7555d080cdc5a3a1e9183f62285a4734771`.

## 2. CopyFiles / DestinationDirs (firmware-ish lines)

`[DestinationDirs]` :23-33 (verbatim set):

```inf
:29 QCDX.Files.NTarm_13   = 13
:30 QCDX.Files.NTarm_11   = 11
:31 QCDX.Files.NTarm_10   = 10, SysWow64
:32 QCDX.Files.NTarm_10_2 = 10, SysArm32
:33 QCDX.Files.NTarm_10_3 = 10, SyChpe32
```

INF's own legend :25: `; 11 = system32` (:27: `13 = ...DriverStore`).

`CopyFiles` directives :112/:118/:124/:130/:136 (5 install sections,
identical list): `QCDX.Files.NTarm_13, QCDX.Files.NTarm_11,
QCDX.Files.NTarm_10, QCDX.Files.NTarm_10_2, QCDX.Files.NTarm_10_3`.

Firmware-ish file lines — the only `.mbn` lines in the INF (4 total):

| Line | Section | Verbatim | Destination |
|---|---|---|---|
| :60 | `[SourceDisksFiles]` (:38) | `qcvss7150.mbn              = 0,,` | source-disk declaration |
| :61 | `[SourceDisksFiles]` (:38) | `qcdxkmsuc7150.mbn          = 0,,` | source-disk declaration |
| :310 | `[QCDX.Files.NTarm_11]` (:307) | `qcvss7150.mbn,,,            0x00004000` | NTarm_11 → DIRID 11 (`system32`) |
| :311 | `[QCDX.Files.NTarm_11]` (:307) | `qcdxkmsuc7150.mbn,,,        0x00004000` | NTarm_11 → DIRID 11 (`system32`) |

7150-named `.mbn` entries present: **Y** — exact:
`qcvss7150.mbn` Y (:60, :310); `qcdxkmsuc7150.mbn` Y (:61, :311).
No other `.mbn` name occurs in this INF; `.mbn` files appear in no
`NTarm_13`/`NTarm_10*` CopyFiles section (those hold `.sys`/DLLs).

Service bind context (pattern lines; `AddService` x5 at
:243/:246/:249/:252/:255, `ServiceBinary` x1):

```inf
:243 AddService = QCDX, 0x00000002, QCDX_Service,
:262 ServiceBinary = %13%\qcdxkm7150.sys
```

So install dest for the firmware payloads is DIRID 11 via the
`NTarm_11` CopyFiles section, while the kernel `.sys` itself is
`%13%` (DriverStore/FileRepository per :27) — firmware and driver
destinations differ by INF design, both named.

## 3. Harness

`scripts/test-gpu12inffw1.py` (stdlib only, `nice -n 10`, ≤30s/run):
live INF size/sha + UTF-16 decode (369 lines), CI token counts
(`.mbn` 4, `qcvss` 2, `suc` 2, `firmware` 0, `CopyFiles` 5) with exact
hit-line sets, DestinationDirs :29-33 mapping incl. `NTarm_11 = 11`,
section ownership (`[SourceDisksFiles]` :60/:61, `[QCDX.Files.NTarm_11]`
:310/:311), 7150 entries Y/Y, ServiceBinary/AddService counts, staged
`.mbn` size/sha spot (both, §1), pristine INF size/sha + `.mbn` lines
:60/:61/:309/:310, this audit's tokens (verdict, all shas).
`--seed` flips the INF sha prefix in a tmp copy under
`tmp/phase-gpu12inffw1/` → FAIL rc1 (expected). Scratch self-cleaned in
all modes; post-cleanup default run PASS rc0 with scratch absent.
Logs: `logs/phase-gpu12inffw1-harness.log`,
`logs/phase-gpu12inffw1-harness-seed.log`,
`logs/phase-gpu12inffw1-harness-postcleanup.log`.
