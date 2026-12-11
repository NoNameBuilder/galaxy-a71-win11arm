# PIL firmware-loading semantics — Windows qcpil/qcsubsys/TFTP (phase-pilfw)

Lane DY. Host-only, no device. Audit only — no patch deliverable;
firmware deployment is image-side (DC builder integration noted
in §WinPE). Checklist: `ESPFW-CHECKLIST.md` (repo root).
Harness: `scripts/test-pilfw.py`. Raw extraction:
`logs/phase-pilfw-extract.log`.

Sources: Moorea BSP shallow clone `tmp/phase-pilfw/moorea` @
`3a2f39bc612f648c1e12c6dfa38821229b0e95c7` (removed after run;
recreate: `git clone --depth 1
https://github.com/Project-Aloha/windows_silicon_qcom_moorea
tmp/phase-pilfw/moorea && git -C tmp/phase-pilfw/moorea checkout
3a2f39b`). Strings via python stdlib (ASCII + UTF-16LE printable
runs, <40-char excerpts below). Prior lanes read at lane start:
`acpi/PILC-AUDIT.md` (PGCM unknown, `_SUB` SEC07150),
`acpi/PIL-AUDIT.md` (modem winner `0x8D000000+0x8C00000`, PGCM
size `0xCF00000` untraced), `acpi/WIFI-AUDIT.md` (MSA
`0x9A700000`, PIL/TZ loader unproven), `patches/moorea-pil-pgm.patch`,
`INVENTORY.md:77-81`, `out/driver-manifest.json` (qcpil/qcpilEXT
SEC07150, `pil_ext_patch: APPLIED`).

Provenance note (live tree changed mid-lane): the lane-start
`acpi/merged6/` snapshot and the audits/patches above were
removed by parallel lanes during this session and superseded by
`acpi/merged7/a71-merged7.dsl`. Live re-verification this lane:
merged7 PILC `Device (PILC)` :1502, `_HID "QCOM14DF"` :1504,
`Alias (\_SB.PSUB, _SUB)` :1505 (PSUB=`SEC07150`); modem winner
constant corroborated live by `INVENTORY.md:78`. Harness parses
merged6 if present, else merged7 successor, else embedded
constants (stated in its log).

## Verdicts (answers first)

1. **Loading mechanism (traced):** Windows drivers do **not**
   read firmware from ESP, a modem partition, or a FAT `pe`
   partition. INF `CopyFiles` installs single-image `.mbn` files
   to `%13%` (`System32\drivers`) at driver-install time;
   registry `*ImagePath`/`Local` values point there; qcsubsys
   reads those values and drives the load through qcpil's
   PIL-TZ interface; the in-driver TFTP server (`QcTftpKmdf`)
   separately serves RFS-path files (modem FS, WLAN remote
   image, ADSP/CDSP PD `.so`s) from host mappings. No `.mdt`
   segment files anywhere in the BSP.
2. **PGCM:** modem-region reading **disproven** (size/address
   duplication, §PGCM). Pool/relocatable reading consistent
   with strings but allocation algorithm **UNKNOWN-proof**:
   no string/config distinguishes pool allocation inside the
   PGCM window from TZ-assigned placement. Keep pristine
   `0xCF00000`-window values until disassembly/device test —
   do not resize PGCM to the modem winner alone.
3. **TZ:** no qctz driver, no `tz.mbn` (0 binary hits). TZ is
   bootloader-resident; Windows calls it via qcpil PIL-TZ
   interface + SCM (`qcscm7150`, QCOM140B). Nothing to deploy.
4. **WinPE:** with no injected drivers/files/registry, modem/
   ADSP/CDSP/WLAN/BT are dead in PE; UEFI boot unaffected
   (firmware loader path is post-boot OS drivers only).

## Per-subsystem loading chain

| Subsystem | Image file(s) (traced) | Host driver reading it | Transport / auth | Memory config | State |
|---|---|---|---|---|---|
| MODEM (MPSS) | `qcmpss7150.mbn` + `RAMS.bin` + `modemuw.jsn`/`modemr.jsn` | qcsubsys (AMSS, QCOM141E) via `AmssSwImagePath` reg | PIL-TZ interface (GUID `E2EB84C1…`, qcsubsys INF:498) to qcpil; TFTP+RFS for modem FS | `SubsystemLoad\MODEM` addr+reservation in ext_mpss only (patched winner `0x8D000000+0x8C00000`); pristine `0x8B000000+0x8400000` | chain traced; load unproven on A71 |
| ADSP | `qcadsp7150.mbn` + 3 `.jsn`; PD `.so` set (38 files) | qcsubsys via `AdspImagePath` reg | PIL-TZ + FastRPC + GLINK (qcsubsys INF:372); PD `.so`s via RFS/FastRPC mappings | reservation only (`0x1E00000`, ext_adsp:177; winner-map size `0x2800000` mismatch preserved from PIL-AUDIT) — no address | traced |
| CDSP | `qccdsp7150.mbn` + `RCDS.bin` + `cdspr.jsn`; PD `.so` set (25) | qcsubsys via `CdspImagePath` reg | PIL-TZ + FastRPC + GLINK (qcsubsys INF:375) | reservation only (`0x1E00000`, size OK both maps) — no address | traced |
| WLAN (WCNSS PD) | `WLANMDSP.MBN` (remote RFS) + `bdwlan.bin` (board data) | qcsubsys resolves `WlanPathMapping`; qcwlan (QCMS child DEV_142B) reads board data over SNOC | modem loads WLAN PD via RFS remote path `\rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn`; host hash-maps `Local %13%\WLANMDSP.MBN` | MSA `0x9A700000+0x180000` is QWLN `_CRS`/DXE carve-out (WIFI-AUDIT), separate from PIL image memory; qcpilEXT WCNSS reservation `0x180000` | traced; `bdwlan.bin` vs sys-hardcoded `bdwlan30.bin` variant UNKNOWN |
| BT (UART) | `apbtfw10/11.tlv`, `crbtfw11/20/21.tlv` + `apnv*`/`crnv*` `.bin` | qcbtfmuart (QCOM1471) directly over UART | no PIL/TZ; TZ only for firmware decryption abort path in sys strings | n/a (UART rampatch) | traced; sys-only names `crbtfw10/30/32.tlv`, `rampatch_tlv_3.*` UNKNOWN (absent BSP/INF) |
| TZ | — none — | qcpil (PILC QCOM14DF) publishes PIL-TZ; SCM `qcscm7150` (QCOM140B) | TZ resident, bootloader-loaded; Windows requests unlock/define via SCM/PIL-TZ | PGCM window (§PGCM) | no file to load from Windows |
| VENUS/IPA/GFXSUC/MBA | — none in BSP for these — | qcpil subsystem table (`VENUS`,`GFXSUC`) + qcpilEXT alignments | PIL-TZ presumably | qcpilEXT reservations only, no addresses, no files | UNKNOWN — named in loader, no BSP image traced |

## Strings evidence (file + offset, excerpts <40 chars)

qcpil7150.sys (180496 B, sha256[:16] `5d760a69765b459e`):

- A@0x1ac00 `"Request to unlock subsystem memory, TZ"` (truncated
  excerpt; full: `…TZ processor ID: %d failed… for image %s`)
- A@0x1ac70 `"define relocatable subsystem memory"`
- A@0x1cf98/0x1cfb8/0x1d008 `"MODEM"` / `"WCNSS"` / `"CDSP"`
  (+ `ADSP` @0x1cfa8, `VENUS`, `GFXSUC` — loader subsystem table)
- A@0x25f18 `"PIL-TZ Interface published"`
- U@0x1bb50 `"PGCM"`; U@0x25e68 `"SubsystemLoad"`;
  U@0x1a740/0x1a788 `"MemoryReservation"` / `"MemoryAddress"`

qcsubsys7150.sys (784600 B, `ec282849a4fced12`):

- U@0xb6e78 `"\SystemRoot\system32\qcadsp.mbn"` — hardcoded
  fallback-style path (**conflict preserved:** differs from INF
  `%13%\qcadsp7150.mbn` installs; which wins when both exist is
  UNKNOWN from strings)
- U@0xb76d8 `"\SystemRoot\system32\qccdsp.mbn"` (same note)
- U@0x36e50 `"\DriverData\QUALCOMM\TFTP\rfs\"` (ramdumps)
- A@0x37550 `"Wlan firmware path is not found during "`
- A@0x36d58 `"msm/modem/wlan_pd"` (WLAN PD name, qcsubsys INF:505)

QcTftpKmdf.sys (251608 B, `6f908cd04f7337ff`) — TFTP server is
**in-driver**:

- A@0x1d680 `"\DriverData\Qualcomm\TFTP"`
- A@0x1d740 `"server\src\tftp_server.c"` (build path)
- A@0x1f2d0/0x1f2e0 `"/rfs/msm/mpss"` / `"/rfs/msm/adsp"`
  (+ `/rfs/mdm/mpss`, `/rfs/apq/gnss`)
- INF:34 binds ACPI `QCOM148B` (merged7 `TFTP` device shape)

INF registry/config evidence (decoded UTF-16LE line numbers):

- modem: ext_mpss:65 `"AmssSwImagePath" + `"%13%\qcmpss7150.mbn"``;
  :68 `BinaryPath %13%\RAMS.bin`; :77-85 `SubsystemLoad\MODEM`
- adsp: ext_adsp:157 `"AdspImagePath" + `"%13%\qcadsp7150.mbn"``;
  :177 reservation `0x1E00000`, no address
- cdsp: ext_cdsp:129 `"CdspImagePath" + `"%13%\qccdsp7150.mbn"``;
  :141 `BinaryPath %13%\RCDS.bin`; :153 reservation, no address
- wlan: qcwlan:95 `Local,, %13%\WLANMDSP.MBN`;
  qcsubsys:464 `\rfs\msm\mpss\readonly\firmware\` + `wlanmdsp.mbn`
  (excerpt truncated mid-path in log; remote name ends `wlanmdsp.mbn`)
- bt: qcbtfmuart INF:24-33 CopyFiles list (10 files, checklist);
  sys A@0x4b5b0 `"crbtfw11.tlv"` etc.
- interfaces: qcsubsys INF:402 AMSS `TFTP, PIL_TZ, GLINK`;
  :372/:375 ADSP/CDSP `PIL_TZ, FASTRPC, GLINK`

Negatives (scoped binary/config search, this lane):

- `*.mdt`: **0 files** in full BSP tree; no `.mdt` string in
  qcpil/TFTP/qcsubsys/qcwlan `.sys`/`.inf`.
- `tz.mbn`, `qctz`: **0 hits** in all BSP `.sys/.inf/.dll`
  (ASCII + UTF-16LE). No file named `*tz*` in tree (TrEE dir is
  `Drivers/SOC/TrEE/`, trusted-app service, separate).
- ESP: `\EFI\` = 0 hits in qcpil/TFTP/qcsubsys/qcwlan `.sys`.
  No loader path to ESP FAT or stock modem partition found.
- BSP firmware inventory (traced): `.mbn` — qcmpss7150,
  qcadsp7150, qccdsp7150, WLANMDSP, fingerpr/hdcp*/rtic (TrEE),
  qcdxkm/qcvss (graphics/video, out of scope); `.tlv`/`.bin` BT
  set (checklist); `.elf` only camera-ICP + IPA (out of scope).

## PGCM verdict

Pristine values (qcpil7150.inf:107-108, the **only** PGCM
occurrence in the BSP): `BaseAddress 0x8B000000`, `Size
0xCF00000`, window end `0x97F00000`.

Disproof of "PGCM = modem reserved region":

1. Modem already has an explicit region in ext_mpss INF
   (`SubsystemLoad\MODEM MemoryAddress/MemoryReservation`,
   pristine `0x8B000000+0x8400000`). A second modem-only
   base+size in qcpil would be redundant duplication.
2. Sizes disagree with every traced modem region: PGCM
   `0xCF00000` vs base-DTB `0x8400000` vs winner
   `0x8C00000` (PIL-AUDIT truth table: PGCM matches NONE;
   end `0x97F00000` = r07 ADSP start).
3. qcpil loader handles 6+ subsystems (MODEM/ADSP/WCNSS/
   VENUS/GFXSUC/CDSP strings) while ADSP/CDSP/WCNSS ext INFs
   give alignment+reservation but **no MemoryAddress** —
   something must place relocatable images (qcpil string
   `"define relocatable subsystem memory, TZ"`).

UNKNOWN-proof for the pool reading: strings label PGCM only
as a registry key beside `PilConfig`/`MSAL`/`IMEM`/`DPOP`
(no "pool", no per-subsystem split, no allocation order).
Both "driver allocates each relocatable image inside PGCM
window" and "TZ assigns placement, PGCM is outer window
declaration" fit all traced strings. **Verdict: PGCM is not
the modem region (resolved negative); PGCM-as-loader-pool
remains UNKNOWN pending qcpil disassembly or device test.**
Consequence (unchanged from PILC-AUDIT): the ext_mpss MODEM
winner patch is safe under either reading; resizing PGCM to
`0x8D000000+0x8C00000` (end `0x95C00000`) is the risky half —
it could starve ADSP/CDSP/WCNSS relocatable loads that have
no explicit address. Recommendation: keep pristine PGCM
until semantics proven.

## TZ loading

No Windows TZ image loading exists in this BSP. Chain:
bootloader already loaded TZ → SCM driver (`qcscm7150`,
ACPI QCOM140B, sys strings `Z:\b\WP\SCM\rel\10.5\TZ.c`,
`qcom.tz.winsecapp`) → qcpil opens TrEE/PIL-TZ target
(sys: `"Tree Io-Target open failed"`, `"Received GUID_TREE_SK_INTERFACE"`) →
publishes PIL-TZ interface → qcsubsys clients send
unlock/define-relocatable requests with TZ processor IDs.
So "tz.mbn from boot partition" is **negative for Windows**:
nothing in the Windows driver stack loads TZ. (Whether the
A71 stock TZ build accepts SM7150 PIL requests at the
winner/PGCM addresses is the remaining device-test gate.)

## ESP / WinPE firmware placement (see ESPFW-CHECKLIST.md)

Traced deployable set: **23 files** (modem 4, adsp 4,
cdsp 3, wlan 2, bt 10) + 2 PD `.so` groups (ADSP 38,
CDSP 25 files). Source = BSP tree paths in checklist.
Destination = `%13%` (`System32\drivers`) in the installed
image — achieved by offline driver injection (DISM
`/Add-Driver` against the mounted Windows/PE image runs the
INFs' CopyFiles + registry). ESP FAT copy: **none traced,
do not expect a loader to read ESP**.

WinPE consequence: a stock WinPE has no PnP-installed
qcsubsys/qcpil/TFTP registry state, so even with files
present subsystems stay dead; a purpose-built PE test image
must carry (a) drivers injected so files land in PE
`X:\Windows\System32\drivers\` (+ `ADSP\`/`CDSP\` subdirs),
(b) the INF registry values (`*ImagePath`, `Local`/`Remote`
hash mappings, `json\* path`, PGCM/SubsystemLoad) — i.e.
drivers installed, not merely copied, (c) a writable
`\DriverData\Qualcomm\TFTP\` RFS root (PE ramdisk satisfies
writability), and (d) PILC/AMSS `_SUB=SEC07150` ACPI +
patched ext INFs so the right sections bind. Absent any of
(a)–(d): modem/WLAN/ADSP/CDSP/BT dead in PE, UEFI boot and
PE shell/storage still work (loader is OS-driver side only).

## UNKNOWN / preserved conflicts

1. PGCM allocation algorithm (above) — UNKNOWN-proof.
2. qcsubsys hardcoded `\SystemRoot\system32\qcadsp.mbn` /
   `qccdsp.mbn` (no `7150`, no `\drivers`) vs INF
   `%13%\qcadsp7150.mbn` — which path wins UNKNOWN.
3. WLAN board data: INF `bdwlan.bin` vs sys-hardcoded
   `\DRIVERS\bdwlan30.bin` + `%sbdwlan.b%s` pattern — A71
   variant UNKNOWN.
4. BT sys-only `.tlv` names (`crbtfw10/30/32`,
   `rampatch_tlv_3.0/3.2`) — no BSP file/INF entry; UNKNOWN.
5. VENUS/IPA/GFXSUC/MBA loader subsystems — no BSP image
   traced; UNKNOWN whether A71 Windows needs them.
6. Stock Android modem-partition firmware (`modem.mbn` etc.
   on device partitions): no Windows loader string traced
   reading it — treated as unused by Windows drivers, but
   stock partition contents were not extracted this lane;
   claim scoped to BSP strings/config only.
7. ADSP reservation size `0x1E00000` (ext INF) vs winner-map
   `0x2800000` (PIL-AUDIT) — preserved, not patched here.

## Harness

`scripts/test-pilfw.py` (stdlib): BSP clone strings extraction
(live `tmp/phase-pilfw/moorea`, else
`tmp/phase-drivers2/moorea-pristine`, else stated fixture
constants fallback); asserts every traced checklist filename
∈ extracted strings of its subsystem files; PGCM constants
(`PGCM`, `0x8B000000`, `0xCF00000`) ∈ qcpil set; negatives
(no `*.mdt`, no `tz.mbn`/`qctz`); PILC parse (merged6 →
merged7 successor → embedded constants, PSUB `SEC07150`,
modem winner `0x8D000000+0x8C00000` embedded).
Seed `--seed-badfw`: invented `wlan999.mdsp` row → FAIL
exit 1. Logs: `logs/phase-pilfw-extract.log`,
`phase-pilfw-harness.log`, `phase-pilfw-seed.log`,
`phase-pilfw-harness-fallback.log` (post-cleanup rerun).
Scratch `tmp/phase-pilfw/` removed at lane end.

DC-builder integration note (audit only, no patch here):
image builder must inject the 5 driver packages
(qcpil+ext, qcsubsys+ext_mpss/adsp/cdsp, qcwlan, qcbtfmuart,
QcTftpKmdf, qcglink, qcscm) via DISM offline servicing so
CopyFiles/registry land; ESPFW-CHECKLIST.md is the file
manifest to verify against the serviced image
(`%13%` = `Windows\System32\drivers` in-image).
