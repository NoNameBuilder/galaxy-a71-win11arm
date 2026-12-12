# GPUFW1-AUDIT — GMU firmware staging census (follow-up GPU1/GMUOVERLAP1)

Lane GPUFW1. Census only, read-only trees, no staging writes, no
builds/device/QEMU/network. Python stdlib census, `nice -n 10`,
≤45s/run. Evidence: `GPU1-AUDIT.md` (§2-§3, §5 G5), `GMUOVERLAP1-AUDIT.md`,
`WIFI2-AUDIT.md` (§1 staged-tree method), `scripts/test-gpuw1.py`.
Logs: `logs/phase-gpuw1-census.log`, `logs/phase-gpuw1-census2.log`.
Scratch only `tmp/phase-gpuw1/` (removed, verified absent at end).

## Verdict: GPUFW-GAP-NAMED

Both GPU1-claimed `.mbn` files are staged on disk, byte-identical to
the Moorea pristine source (per-file `staged-ok`, §1). Gap is load
evidence + stock comparison, not staging: no same-named stock file
located (`STOCK-UNAVAILABLE`/`NOT-LOCATED`, §2), and no on-disk token
names the 7150 `.mbn` files inside `qcdxkm7150.sys` or maps them to a
PIL subsystem — PIL load execution remains unproven, same blocker
class as WIFI1 `WIFI-BLOCKED-PIL` (§3-§4).

## 1. Staged census vs GPU1 claims (live re-hash)

Staged tree (WIFI2 method): `vendor/drivers/Drivers/Graphics/DXKM/`
is the live staged copy. `scripts/stage-drivers.py` source
`tmp/phase-drivers2/moorea-pristine/` present live; its output
`tmp/phase-drivers2/staging` ABSENT live; `vendor/firmware/` ABSENT
live. DXKM dir holds 31 files incl. `.sys/.cat/.inf`, both `.mbn`,
ARM64/x86 UM DLLs.

| File (staged path) | Size B | sha256 (live) | GPU1/WIFI2 claim | Status |
|---|---|---|---|---|
| `vendor/drivers/Drivers/Graphics/DXKM/qcdxkmsuc7150.mbn` | 14272 | `7f0744e28c89aaaa27d02c5314ceb7555d080cdc5a3a1e9183f62285a4734771` | 14272 B (GPU1 §3); same sha (WIFI2 §1) | MATCH |
| `vendor/drivers/Drivers/Graphics/DXKM/qcvss7150.mbn` | 1159200 | `da69392bbbb13acb6bb1cf339a449a04f23341cbdf841b3c681ee00adebcaf1d` | 1159200 B (GPU1 §3); same sha (WIFI2 §1) | MATCH |
| `…/DXKM/qcdxkm7150.sys` | 2875504 | `02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c` | 2875504 B (GPU1 §3) | MATCH |
| `tmp/phase-drivers2/moorea-pristine/Drivers/Graphics/DXKM/qcdxkmsuc7150.mbn` | 14272 | `7f0744e28c89aaaa27d02c5314ceb7555d080cdc5a3a1e9183f62285a4734771` | stage source | MATCH staged |
| `tmp/phase-drivers2/moorea-pristine/Drivers/Graphics/DXKM/qcvss7150.mbn` | 1159200 | `da69392bbbb13acb6bb1cf339a449a04f23341cbdf841b3c681ee00adebcaf1d` | stage source | MATCH staged |

`.cat` also identical staged/pristine (893233 B,
`049e703b7251c7501b15f4cf7570a434f3c27cc2e8c449d0a15c158b507f3970`).
Note: staged `qcdx7150.inf` (77110 B,
`f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b`)
differs from pristine INF (77692 B,
`94734ad4cef055d9e2445eca0509a102611821dea78d6437609b9cfac560e3c1`);
firmware/`.sys`/`.cat` hashes above are unaffected. All 10 `*.mbn`
under `vendor/drivers/` = identical 10-file set+hashes in pristine
(census log).

## 2. Stock-side comparison (read-only): NOT-LOCATED

Same-named files (`qcvss7150.mbn`, `qcdxkmsuc7150.mbn`,
case-insensitive filename walk, `.git`/`Build` dirs pruned):

| Scan root | Files seen | Hits |
|---|---|---|
| `/home/signalss/a71/hakios` | 1781 | 0 |
| `/home/signalss/a71/hakios-devices` | 1728 | 0 |
| `/home/signalss/a71-mainline` | 183294 | 0 |
| `/home/signalss/a71/uefi` | 18946 | 0 |
| `/home/signalss/a71/artifacts` | 5 | 0 |

Result per file: `qcvss7150.mbn` stock `STOCK-UNAVAILABLE` /
`NOT-LOCATED`; `qcdxkmsuc7150.mbn` stock `STOCK-UNAVAILABLE` /
`NOT-LOCATED`. No sha match/mismatch verdict possible vs Android
stock — no same-named source exists in scanned trees (scope as
table; e.g. `/home/signalss/a71/tmp` not scanned). Hakios GPU fw
uses different names (live quote, `hakios-devices/a71/board.dts:201`:
`gmu-legacy; // GEN1: flat <=0x8000 GMU fw to ITCM; a618_gmu.bin tried, then a630_gmu.bin`;
zap `a615_zap.mdt` :197) — different-OS lane, not Windows `.mbn` set,
same class as WIFI2 §2 staged(Moorea)≠stock(Android) note but here
even the names differ.

## 3. PIL/GMU load evidence (tokens only)

INF (`vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf`, live decode;
`inf_total=110`, `gmu_token_hits_all_infs=0` reproduced):

- `:16` `Class = Display`; `:102` `ACPI\QCOM143A` (GPU0 bind, GPU1 §2)
- `:60` `qcvss7150.mbn = 0,,`; `:61` `qcdxkmsuc7150.mbn = 0,,`
- `:262` `ServiceBinary = %13%\qcdxkm7150.sys`
- `:307` `[QCDX.Files.NTarm_11]` → `:310` `qcvss7150.mbn,,, 0x00004000`,
  `:311` `qcdxkmsuc7150.mbn,,, 0x00004000` (the `_13` section :292
  lists `.sys`/DLLs, no `.mbn`). Counts in INF: each `.mbn` name ×2.

DXKM sys (`qcdxkm7150.sys`, 2875504 B, sha §1) strings:

- ASCII `Gmu` ×20, e.g. `GmuPwrStart`, `GmuPwrRequestPowerOn`,
  `GmuPwrQueryGxPowerState`, `GmuPwrGxBwVote`, `GmuDCacheOp`,
  `GmuGetMemInit`, `GmuGateLock` — DXKM handles GMU power internally.
- ASCII PIL ×9, e.g. `FATAL:IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET failed in VedPilLoadAndReset`,
  `Calling IOCTL_PIL_TZ_LOAD_IMAGE`, `FATAL:IOCTL_PIL_TZ_LOAD_IMAGE failed in VedPilLoad`
  — a PIL-TZ load path exists in the driver binary.
- **Named gap:** `qcvss7150.mbn` ×0 ASCII and ×0 UTF-16LE;
  `qcdxkmsuc7150.mbn` ×0/×0; `GFXSUC` ×0/×0; UTF-16 `.mbn` strings
  name only other SoCs (`qcvss850.mbn`, `qcvss8180.mbn`,
  `qcdxkmsuc850.mbn`, … ×18 total). No token connects the staged
  7150 filenames to the `VedPil*` path; selection mechanism unproven
  statically (absence stated, no speculation beyond tokens).

PIL reservation (`vendor/drivers/Extensions/HexagonLoader/qcpilEXT7150.inf`):

- `:47` `HKR, SubsystemLoad\GFXSUC, MemoryAlignment, %REG_DWORD%, 0x00001000`
- `:57` `HKR, SubsystemLoad\GFXSUC, MemoryReservation, %REG_DWORD%, 0x00005000`

All-INF `SubsystemLoad` census: MBA/WCNSS/VENUS/IPA/GFXSUC (qcpilEXT)
+ ADSP/CDSP/MODEM ext INFs. No INF maps `qcvss7150.mbn`/
`qcdxkmsuc7150.mbn` to any subsystem (only `qcdx7150.inf` names them,
CopyFiles above). ACPI context (GMUOVERLAP1): v2 patch
`patches/merged10-gpu0-crs-v2.patch` header `NOT-APPLIED`, GMU
fragments `0x05060000+0x2D000` etc., checker PASS on scratch only —
merged9 repo DSL still lacks the GMU window, so DXKM resource start
is itself unproven (GPU1 G1/G5), independent of fw staging.

## 4. Gap table vs wifi PIL pattern

| Item | GPU (this lane) | WiFi (WIFI1/WIFI2) | Shared? |
|---|---|---|---|
| Staged fw present+hash | `staged-ok` both `.mbn` (§1), = pristine | `staged-ok` `WLANMDSP.MBN`+`bdwlan.bin`, = pristine; `bdwlan30.bin`/`regdb.bin` missing | Present-file class only |
| Stock same-name | `missing` / `NOT-LOCATED` both (§2) | present but sha MISMATCH vs staged | No — GPU stricter (absent) |
| Loader token chain | INF CopyFiles + DXKM `GmuPwr*`/`VedPil*`; no 7150 filename or `GFXSUC` string in `.sys` | qcsubsys `WlanPathMapping` remote path → PIL-TZ → TFTP RFS; WCNSS reservation = MSA size | Same class (PIL load), different chain; GPU chain has a literal-token hole wifi lacks |
| Load proven on device | No (GPU1 G5 stands) | No (`WIFI-BLOCKED-PIL` stands) | **Yes — shared blocker: PIL load execution unproven on A71** |

Per-file verdict: `qcvss7150.mbn` = `staged-ok` (stock `NOT-LOCATED`,
load `GAP-NAMED`); `qcdxkmsuc7150.mbn` = `staged-ok` (stock
`NOT-LOCATED`, load `GAP-NAMED`). No `source-mismatch` file on the
Windows side (staged = pristine); no staging action spec'd here.

## 5. Harness

`scripts/test-gpuw1.py` (stdlib only, `nice -n 10`, ≤30s/run): live
re-hash staged+pristine both `.mbn` + `.sys` (exact size/sha §1,
staged==pristine), INF tokens (CopyFiles ×2 each, `ServiceBinary`,
`gmu_token_hits_all_infs=0` over 110 INFs), sys tokens (`Gmu` ×20,
`VedPilLoadAndReset`, `IOCTL_PIL_TZ_LOAD_IMAGE`, 7150 `.mbn` ×0 both
encodings, `GFXSUC` ×0), qcpilEXT `GFXSUC` :47/:57 tokens, hakios+
hakios-devices filename walk 0 hits, census-log tokens, this audit's
tokens (verdict `GPUFW-GAP-NAMED`, all shas). `--seed` flips the
`qcvss7150.mbn` sha prefix in a tmp copy of this audit under
`tmp/phase-gpuw1/` → FAIL rc1 (expected). Scratch self-cleaned in
all modes; post-cleanup default run PASS rc0 with scratch absent.
Logs: `logs/phase-gpuw1-harness.log`,
`logs/phase-gpuw1-harness-seed.log`,
`logs/phase-gpuw1-harness-postcleanup.log`.
