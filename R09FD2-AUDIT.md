# R09FD2 audit — V-R09only prebuild: STOP NEGATIVE (no FD/img)

Lane R09FD2. Host-only build lane, NO QEMU/emulation ever, no flash/device ops, no git ops on project repo.
Original Mu tree `/home/signalss/a71/uefi` COPY-ONLY (script rsync-copies to scratch; sentinel shas before/after below; change would be STOP — none).
Scratch only `tmp/phase-r09fd2/` (deleted at end, verified absent).
Variant V-R09only per `SPLITSPEC-AUDIT.md` / `R09SPEC-AUDIT.md`: omit step207 only (R09 fwregions), 208 re-anchored reserved-minus-fwregions, heap-fix neutralized head semantic (U1 set), heap2 neutralized U2-A `if false; then`, WLAN present, expect 87 both methods, Heap 2/1.
Coordinator approval (main agent, this lane prompt): U1 resolved as head+absence set with conditional U1b (Upper in-script grep) EXCLUDED as resolved; U2 resolved MEMMAPFD `if false; then` form lines229–232. Approval covers ONLY `R09RESOLVE-AUDIT.md` recommended literals — no improvisation beyond them; unexpected rc1 beyond R09SPEC decision-tree expected points (208 literal / 221 heap-fix rc1-handled) = STOP NEGATIVE with exact lines.
Logs: `logs/phase-r09fd2-*.log`.

**HEADLINE: STOP NEGATIVE — EDK2 feed missing/mismatched, no FD/img produced.** Patch phase applied exactly as approved, but EDK2 build failed rc1 before any FD existed (exact lines under Build). Per coordinator instruction this unexpected rc1 (beyond 208-literal / 221-heap-fix handled points) is STOP NEGATIVE, not a re-pin/retry with invented literals. Pack/verify not run; `out/Mu-a71-boot-r09rev.img` ABSENT.

## Caps

- NO EMULATION/QEMU ever. Compile ONLY `MAKEFLAGS=-j2`, EDK2 tmp copy `-n 2`, `nice -n 10`, `timeout 1500`, this lane ONLY (gate log: no concurrent build).
- Script-ignores note (R08FD2/R11FD2 J2 parity): canonical EDK2 `build` line 304 hardcodes `-n 4` and ignores `MAKEFLAGS` for EDK2 jobs (BootShim `make` line 293 is the only `MAKEFLAGS` consumer). Tmp copy sets EDK2 `-n 2` with `# R09FD2 cap: EDK2 -n 2 (canonical -n 4 ignores MAKEFLAGS)`. **J2 used: yes** (MAKEFLAGS=-j2 exported + EDK2 -n 2 + nice -n 10).

## Safety gate / G0–G10 checklist — pre-build PASS (`logs/phase-r09fd2-gate.log`, `logs/phase-r09fd2-depprobe.log`, `logs/phase-r09fd2-scriptdiff.log`)

Copy-semantics proof (gate log): canonical script line 159 `rsync -a --exclude Build --exclude .git --exclude __pycache__ "$SRC/" "$UEFI/"`; `patch --batch -p1 -d "$UEFI"` (line 166) applies only under scratch `$UEFI`. Tmp copy re-guards `SCRATCH` to `tmp/phase-r09fd2` only and final FD `cp` to scratch `out-fd/` (canonical `out/SILICIUM_UEFI-windows11.fd` never overwritten).

| # | Gate | Result (evidence) |
|---|---|---|
| G0 | Coordinator approval | PASS — main-agent approval in lane prompt (U1 head+absence set, U1b excluded; U2-A `if false; then` lines229–232; only R09RESOLVE literals) |
| G1 | Sentinel-before | PASS — 6 pins == pristine (gate log): MemoryMapLib.c `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99`, a71.dsc `ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53`, a71.fdf `1d943f434b078f9ef73dc78ab02ba135d7cba278f75472c126061879d096687f`, DXE.inc `80118fd8ebe510beb1e9b1685477fc74c4fc850d7062f240c56bbab2cb94dac3`, APRIORI.inc `44be34747174be651f55b379a536f8af00121af72571d88e2417ed2fd56ba55a`, SiliciumPkg.dsc.inc `8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132`; canonical FD `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82` 3145728 B noted before |
| G2 | Script verbatim | PASS — live lines 206/207/208/209, 221/222, 228–232, 304 match R09SPEC §1 quotes exactly (gate log) |
| G3 | SRC + disk | PASS — SRC `/home/signalss/a71/uefi` 2.0G (<5 GB); disk free at gate 10086973440 B (`df -B1`, 98%); ASSETS2 snapshot reference recorded: 13989396480B at its snapshot (record only, not this host now) |
| G4 | Depprobe replay | PASS — pristine tmp copy (`logs/phase-r09fd2-depprobe.log`): 206 rc0 (71→73), literal 208 dry-run rc1 expected, 208-reanchored rc0 (→76) exact §1 descriptors (`PIL IPA FW 0x9A880000+0x00010000`, `PIL IPA GSI 0x9A890000+0x00005000`, `PIL GPU 0x9A895000+0x00002000`, `DXE Heap Upper 0x9A897000+0x012F9000`), 209 rc0 (→87), modem rc0; heap-fix literal rc1 and heap2 literal rc1 expected (both rc1 observed; rc0 would be STOP NEGATIVE); WLAN present throughout |
| G5 | U1 literal in hand | PASS — R09RESOLVE §1.2 set verbatim in tmp-copy plan: commented 221, head grep `{"DXE Heap", 0x97700000, 0x03000000`, CDSP/ADSP/NPU absence greps; no in-script Upper grep (U1b excluded per approval) |
| G6 | U2 literal in hand | PASS — R09RESOLVE §2.2 U2-A verbatim: line228 replaced by two MEMMAPFD comment lines + `if false; then`, lines229–232 verbatim |
| G7 | Tmp-copy guards | PASS — `ROOT` pinned to project, `SCRATCH` guard → `tmp/phase-r09fd2` only, 207 omitted with `# OMIT R09 step207 memmap-fwregions (a71pkg-memmap-fwregions.patch omitted, V-R09only)`, `PATCH_RES` → tmp `a71pkg-memmap-reserved-minus-fwregions.patch`, final FD → scratch `out-fd/SILICIUM_UEFI-r09rev.fd` |
| G8 | J2 caps staged | PASS — `MAKEFLAGS=-j2`, tmp EDK2 `-n 2`, `nice -n 10`, `timeout 1500`; no concurrent build lane at gate |
| G9 | Defaults | PASS — merged8 DSDT default via `env -u MERGED8_DSDT -u MERGED7_DSDT -u MERGED6_DSDT -u FD11_ALLOW_NO_HEAP2 -u FD11_SCRATCH -u FD_BUILD_TYPE`, DWC3 on (canonical `dwc3-host` step kept, applied in build log), `FD11_ALLOW_NO_HEAP2` unset |
| G10 | Syntax + diff gate | PASS — `bash -n` tmp copy PASS; scriptdiff (`logs/phase-r09fd2-scriptdiff.log`) shows only intended lines: header comment, ROOT/SCRATCH pins, PATCH_RES re-anchor, SCRATCH guard, 207 omit, §1.2 U1 set, §2.2 U2-A, `-n 2` cap comment+line, out-fd redirect. Build log (below) shows no executed heap-fix/heap2 apply and expected else-WARN marker |

## Dependency probe — PASS (`logs/phase-r09fd2-depprobe.log`)

Tmp-only re-anchored patch `tmp/phase-r09fd2/a71pkg-memmap-reserved-minus-fwregions.patch` (scratch only, never `patches/`): replaces post-206 `{"DXE Heap Upper", 0x9A880000, 0x01380000, …Conv…}` with lane comment prose (non-semantic, per R09SPEC §1) + exactly `{"PIL IPA FW", 0x9A880000, 0x00010000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN}`, `{"PIL IPA GSI", 0x9A890000, 0x00005000, …Reserv…}`, `{"PIL GPU", 0x9A895000, 0x00002000, …Reserv…}`, `{"DXE Heap Upper", 0x9A897000, 0x012F9000, …Conv…}`. Replay: 206 rc0 →73, literal 208 rc1 (decision-tree expected), re-anchored 208 rc0 →76 exact descriptors, 209 rc0 →87, modem rc0 (fuzz 2, offset in probe copy), heap-fix/heap2 literal dry-run rc1 both expected. WLAN MSA present after 206 and throughout; CDSP/ADSP/NPU absent.

## Build — STOP NEGATIVE rc1 (`logs/phase-r09fd2-build.log`, `logs/phase-r09fd2-stop.log`, `logs/phase-r09fd2-edk2diag.log`)

Tmp copy `tmp/phase-r09fd2/fd-build-r09rev2.sh`: omit ONLY step207, PATCH_RES re-anchor above, §1.2 U1 set, §2.2 U2-A, canonical otherwise (merged8 default, DWC3 on).

```
export MAKEFLAGS=-j2
timeout 1500 nice -n 10 env -u MERGED8_DSDT -u MERGED7_DSDT -u MERGED6_DSDT \
  -u FD11_ALLOW_NO_HEAP2 -u FD11_SCRATCH -u FD_BUILD_TYPE \
  MU_EDK2_DIR=/home/signalss/a71/uefi/Mu_Basecore \
  bash tmp/phase-r09fd2/fd-build-r09rev2.sh > logs/phase-r09fd2-build.log 2>&1
# BUILD_RC=1 (see exact lines below)
```

Build deviations (environment only; no script literal beyond approved set changed):

1. First attempt (canonical `config/a71.env`): rc1 pre-copy at canonical script line 135 — gate is `[ -f "$MU_EDK2_DIR/BaseTools/Source/C/bin/GenFw" ] || fail "GenFw missing under $MU_EDK2_DIR (build BaseTools first)"`, MU_EDK2_DIR=`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` ABSENT on host now (no `/home/signalss/a71/UniXNU` dir). Logged in `logs/phase-r09fd2-gate.log` ENV NOTE; failed before copy, sentinel-before already PASS, nothing copied/applied in attempt 1.
2. Retry with `MU_EDK2_DIR=/home/signalss/a71/uefi/Mu_Basecore` exported (env wins over config per script; sole on-host GenFw found by find/glob search): patch phase applied rc0 exactly as approved (build log lines 3–45: windows-acpi, mu-sister-sync, fv-trim-fix, moorea-fixed-acpi, memmap-msa, memmap-reserved=re-anchored tmp patch, memmap-reserved2, gic-timer-fix, memmap-modem; NO `memmap-fwregions` applying line; U1 greps passed → `PATCH xhci-input applied`; U2 else-WARN marker line 35 `WARN heap2-gate: memmap-heap2-fix.patch absent, FD11_ALLOW_NO_HEAP2=1 dry testing only (backward-compat override, never a real build)`; NO executed memmap-heap-fix/heap2-fix apply; dwc3-host applied). EDK2 then failed (`- Failed -`, build log lines 449–454: `BLOCKED: EDK2 build failed (see log above)` / `BUILD_RC=1`). Verbose diag (`logs/phase-r09fd2-edk2diag.log:1601`, same caps/env, scratch tree only): `File Type 'PE32' of File ScmDxe.efi in Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf is not same with file type 'DXE_DEPEX' from Rule in FDF`. In-tree Mu_Basecore HEAD is `b4c49a7fbd6172980d61960cb5a8eea5832b1fae` ≠ feed `mu_basecore-8f10084c` (feed commit object absent in in-tree repo; brotli/libspdm DEC include dirs also absent in-tree, build log lines 422–423 warnings). No other GenFw/feed copy found on host (a71/a71-work searches empty).

STOP reason (exact, `logs/phase-r09fd2-stop.log`): EDK2 feed missing/mismatched — canonical config feed absent, sole substitute in-tree Mu_Basecore rejected by platform FDF (ScmDxeLA PE32/DXE_DEPEX line above). This rc1 is beyond R09SPEC decision-tree expected points (208 literal rc1 and 221 heap-fix rc1-handled were both observed exactly as expected in depprobe; no unexpected patch rc1 occurred). Per coordinator instruction: **STOP NEGATIVE**. No improvisation (no FDF/INF/platform edits, no feed reconstruction, no git ops) attempted beyond the approved literals.

Sentinel-after == before (`logs/phase-r09fd2-sentinel-after.log`): all 6 pins identical to gate; canonical FD untouched `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82` 3145728 B before and after.

## Verify — NOT RUN (no FD)

Expected (R09SPEC §3, for a future re-run with correct feed): descriptor count 87 both methods (source 8-field regex + FD parse stride `0x48` from `SEC DEBUG/LOG`); FD size 3145728; raw Heap 2/1 (`DXE Heap\0` 2 / `DXE Heap Upper` 1), parsed Heap 1 `0x97700000+0x03000000` Conv / Upper 1 `0x9A897000+0x012F9000` Conv; WLAN MSA present raw+parsed 1; CDSP/ADSP/NPU 0; shifted IPA present. Actual: **none produced** (build rc1 at EDK2 metadata/FDF stage, no FD file). Deviation = headline STOP above; count/Heap/WLAN deviation is “not observed”, not re-pinned.

## Pack — NOT RUN

BOOT12PACK method (`scripts/pack-bootimg.py`, header v1, gzip mtime=0) not invoked: no FD to pack. `out/Mu-a71-boot-r09rev.img` absent (verified in sentinel-after log + harness). No size/sha, no embedded byte-equal claim.

## State

B1-split asset only (intended V-R09only): flash gated on B-branch photos in sequence (R08→R11→R09 per OUTCOME/SPLITSPEC). **NOT a fix** — no asset produced this lane, no device evidence. Heap Upper present known (spec expect Heap 2/1; tail Upper kept by head-semantic design — not observed in FD this lane because build stopped).

## Harness

`scripts/test-r09fd2.py` (stdlib, STOP mode): asserts img absent, canonical FD sha/size pinned, canonical script line207 untouched, audit tokens (incl. `STOP NEGATIVE`, GenFw/feed tokens, U1 head `0x97700000, 0x03000000`, `if false; then`, Heap 2/1 expect, 87 both methods expect), gate/depprobe/build/scriptdiff/stop/sentinel-after log evidence (probe PASS + literal rc1s, patch-phase applied lines, no fwregions/heap applied lines, U2 WARN marker, `BUILD_RC=1`, exact ScmDxeLA line), live sentinel shas == pristine pins.
Seed `--seed`: audit copied to `tmp/phase-r09fd2/seed-audit.md`, token `STOP NEGATIVE` flipped to `STOP POSITXVE` in copy, seeded audit-token verify must FAIL rc1; production audit untouched (sha before/after), seed copy removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-r09fd2.py` | PASS (rc0), pre-cleanup | `logs/phase-r09fd2-harness.log` |
| `python3 scripts/test-r09fd2.py --seed` | FAIL as required (rc1) | `logs/phase-r09fd2-seed.log` |
| post-cleanup rerun | PASS (rc0) | `logs/phase-r09fd2-harness-postclean.log` |

## Cleanup

Scratch only `tmp/phase-r09fd2/` (build tree, probe dir, tmp script/patches, pack work dir none, seed copies); deleted entirely, verified absent (`logs/phase-r09fd2-cleanup.log`), harness re-run PASS post-cleanup, sentinel-after == before (`logs/phase-r09fd2-sentinel-after.log`). No other paths written besides this audit, `scripts/test-r09fd2.py`, and `logs/phase-r09fd2-*.log` (NO `out/Mu-a71-boot-r09rev.img` — STOP). Canonical FD and original Mu tree untouched. No QEMU, no git ops on project repo, no flash.
