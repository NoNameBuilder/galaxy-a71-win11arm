# R09FD3 audit — V-R09only retry, feed-consistency fix only: STOP NEGATIVE (no FD/img)

Lane R09FD3 (successor to stopped R09FD2). Host-only build lane, NO QEMU/emulation ever, no flash/device ops, no git ops on project repo.
Original Mu tree `/home/signalss/a71/uefi` COPY-ONLY (rsync-copy to scratch; sentinel shas before/after below; change would be STOP — none).
Scratch only `tmp/phase-r09fd3/` (deleted at end, verified absent).
Variant V-R09only per `R09SPEC-AUDIT.md` / `R09RESOLVE-AUDIT.md`: omit step207 only, 208 re-anchored reserved-minus-fwregions, heap-fix neutralized head semantic (U1 set), heap2 neutralized U2-A `if false; then`, WLAN present, expect 87 both methods, Heap 2/1.
Coordinator approval (main agent, this lane prompt): R09RESOLVE literals UNCHANGED (U1 head+absence set, U1b excluded, U2 `if false; then` 229–232 verbatim); approval delta = consistent-feed mode ONLY per `GENFWDIAG-AUDIT.md`. NO other improvisation; unexpected rc1 beyond R09SPEC tree (208 literal / 221 heap-fix handled) = STOP NEGATIVE exact lines.
Logs: `logs/phase-r09fd3-*.log`.

**HEADLINE: STOP NEGATIVE — MODE-B consistent in-tree feed did NOT cure the ScmDxeLA failure; no FD/img produced.** Config feed absent (PRE-GATE A below) forced MODE-B pure in-tree. Patch phase applied exactly as approved, but EDK2 build failed rc1 and the verbose diag repeats the exact ScmDxe line (`File Type 'PE32' of File ScmDxe.efi ... is not same with file type 'DXE_DEPEX'`). Per coordinator instruction: STOP NEGATIVE, no second attempt, no FDF/INF/platform edits. Pack/verify-FD not run; `out/Mu-a71-boot-r09rev.img` ABSENT before and after (no overwrite; it did not exist from any partial).

## Feed mode decision — MODE-B (evidence, `logs/phase-r09fd3-gate.log`)

PRE-GATE A: python `os.listdir` bounded check ONLY (no recursive scans):
- `/home/signalss/a71` entries: `['artifacts', 'hakios', 'hakios-devices', 'tmp', 'uefi', 'xnu-12377-hakios', 'xnu-12377-hakios-deps']`; UniXNU* names = `[]`.
- Config feed `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` exists=False; its `BaseTools/Source/C/bin/GenFw` exists=False exec=False.
- In-tree `/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw` exists=True exec=True size=335744; `git rev-parse HEAD` (GENFWDIAG method, read-only in in-tree feed dir, not project repo) = `b4c49a7fbd6172980d61960cb5a8eea5832b1fae` (rc0), matching GENFWDIAG token — sentinel method verified as stated.
- **MODE-B pure in-tree chosen** (config feed absent with GenFw → MODE-A unavailable). MODE-A (config feed, `MU_EDK2_DIR`/`EDK_TOOLS_PATH`=config feed) was NOT used. Mixed mode forbidden and not used: zero config-feed references in build log (no `UniXNU` token; see Build).
- Disk gate: free 10099458048 B (`statvfs`; `df -B1` Available 10099449856 B) ≥ 7441920000 B PASS; SRC `/home/signalss/a71/uefi` 2.0G.
- MODE-B staging (`logs/phase-r09fd3-prestage.log`): ENTIRE tree rsync-copied `/home/signalss/a71/uefi/` → `tmp/phase-r09fd3/uefi/` (`rsync -a --exclude Build --exclude .git --exclude __pycache__`, canonical excludes, rc0, 21.6s, scratch copy 796M); scratch `Mu_Basecore/BaseTools/Source/C/bin/GenFw` exec OK (335744 B). Build invocation then exported `MU_EDK2_DIR=$PWD/tmp/phase-r09fd3/uefi/Mu_Basecore`; script exports `EDK_TOOLS_PATH="$MU_EDK2_DIR/BaseTools"` (canonical line 296), so both are the scratch in-tree feed. The canonical script's own rsync (line 159, same excludes) re-copied SRC→scratch `$UEFI` after deleting the pre-staged copy — feed remained scratch in-tree throughout.

## Caps

- NO EMULATION/QEMU ever. Compile ONLY `MAKEFLAGS=-j2`, EDK2 tmp copy `-n 2`, `nice -n 10`, `timeout 1500`, this lane ONLY (no concurrent build at gate; pgrep self-match only).
- Script-ignores note (R08FD2/R09FD2 parity): canonical EDK2 `build` line 304 hardcodes `-n 4` and ignores `MAKEFLAGS` for EDK2 jobs (BootShim `make` line 293 is the only `MAKEFLAGS` consumer). Tmp copy sets EDK2 `-n 2` with `# R09FD3 cap: EDK2 -n 2 (canonical -n 4 ignores MAKEFLAGS)`. **J2 used: yes** (MAKEFLAGS=-j2 exported + EDK2 -n 2 + nice -n 10; verbose diag rerun same caps/env).

## Safety gate / G0–G10 checklist — pre-build PASS (`logs/phase-r09fd3-gate.log`, `logs/phase-r09fd3-depprobe.log`, `logs/phase-r09fd3-scriptdiff.log`, `logs/phase-r09fd3-prestage.log`)

| # | Gate | Result (evidence) |
|---|---|---|
| G0 | Coordinator approval (this retry) | PASS — main-agent approval in lane prompt: R09RESOLVE literals UNCHANGED (U1 head+absence set, U1b excluded, U2 `if false; then` 229–232); delta = consistent-feed mode ONLY per GENFWDIAG; unexpected rc1 beyond 208/221 handled points = STOP NEGATIVE |
| G1 | Sentinel-before | PASS — 6 pins == pristine (gate log): MemoryMapLib.c `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99`, a71.dsc `ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53`, a71.fdf `1d943f434b078f9ef73dc78ab02ba135d7cba278f75472c126061879d096687f`, DXE.inc `80118fd8ebe510beb1e9b1685477fc74c4fc850d7062f240c56bbab2cb94dac3`, APRIORI.inc `44be34747174be651f55b379a536f8af00121af72571d88e2417ed2fd56ba55a`, SiliciumPkg.dsc.inc `8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132`; in-tree Mu_Basecore HEAD `b4c49a7fbd6172980d61960cb5a8eea5832b1fae` (GENFWDIAG method) + GenFw 335744 B exec; canonical FD `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82` 3145728 B before |
| G2 | Script verbatim | PASS — live lines 206/207/208/209, 221/222, 228–232, 304 match R09SPEC §1 quotes exactly (gate log) |
| G3 | SRC + disk (MODE-B disk gate) | PASS — SRC `/home/signalss/a71/uefi` 2.0G (<5 GB); disk free 10099458048 B statvfs (df 10099449856 B) ≥ 7441920000 B required |
| G4 | Depprobe replay | PASS — pristine tmp copy (`logs/phase-r09fd3-depprobe.log`): start 71, 206 rc0 (→73), literal 208 dry-run rc1 expected, 208-reanchored rc0 (→76) exact §1 descriptors (`PIL IPA FW 0x9A880000+0x00010000`, `PIL IPA GSI 0x9A890000+0x00005000`, `PIL GPU 0x9A895000+0x00002000`, `DXE Heap Upper 0x9A897000+0x012F9000`), 209 rc0 (→87), modem rc0; heap-fix literal rc1 and heap2 literal rc1 expected (both rc1 observed); WLAN present throughout, CDSP/ADSP/NPU absent |
| G5 | U1 literal in hand | PASS — R09RESOLVE §1.2 set verbatim in tmp-copy plan/scriptdiff: commented 221, head grep `{"DXE Heap", 0x97700000, 0x03000000`, CDSP/ADSP/NPU absence greps; no in-script Upper grep (U1b excluded per approval) |
| G6 | U2 literal in hand | PASS — R09RESOLVE §2.2 U2-A verbatim: line228 replaced by two MEMMAPFD comment lines + `if false; then`, lines229–232 verbatim |
| G7 | Tmp-copy guards + MODE-B feed | PASS — `ROOT` pinned to project, `SCRATCH` hard-guarded to `tmp/phase-r09fd3` only, 207 omitted with `# OMIT R09 step207 memmap-fwregions (a71pkg-memmap-fwregions.patch omitted, V-R09only)`, `PATCH_RES` → tmp `a71pkg-memmap-reserved-minus-fwregions.patch`, final FD → scratch `out-fd/SILICIUM_UEFI-r09rev.fd`; MODE-B: whole-tree pre-stage rsync to scratch (prestage log rc0, scratch GenFw exec) + `MU_EDK2_DIR` exported scratch in-tree, `EDK_TOOLS_PATH` script-derived scratch, `UNIXNU_PACKAGES` unset, zero config-feed references |
| G8 | J2 caps staged | PASS — `MAKEFLAGS=-j2`, tmp EDK2 `-n 2`, `nice -n 10`, `timeout 1500`; no concurrent build lane at gate |
| G9 | Defaults | PASS — merged8 DSDT default via `env -u MERGED8_DSDT -u MERGED7_DSDT -u MERGED6_DSDT -u FD11_ALLOW_NO_HEAP2 -u FD11_SCRATCH -u FD_BUILD_TYPE`, DWC3 on (canonical `dwc3-host` step kept, applied in build log), `FD11_ALLOW_NO_HEAP2` unset |
| G10 | Syntax + diff gate | PASS — `bash -n` tmp copy PASS; scriptdiff (`logs/phase-r09fd3-scriptdiff.log`) shows only intended lines: header comment, ROOT/SCRATCH pins, PATCH_RES re-anchor, SCRATCH guard, 207 omit, §1.2 U1 set, §2.2 U2-A, `-n 2` cap comment+line, out-fd redirect. Build log shows no executed heap-fix/heap2 apply and expected else-WARN marker |

Copy-semantics proof: canonical script line 159 `rsync -a --exclude Build --exclude .git --exclude __pycache__ "$SRC/" "$UEFI/"`; `patch --batch -p1 -d "$UEFI"` (line 166) applies only under scratch `$UEFI`. Tmp copy re-guards `SCRATCH` to `tmp/phase-r09fd3` only and final FD `cp` to scratch `out-fd/` (canonical `out/SILICIUM_UEFI-windows11.fd` never overwritten).

## Dependency probe — PASS (`logs/phase-r09fd3-depprobe.log`)

Tmp-only re-anchored patch `tmp/phase-r09fd3/a71pkg-memmap-reserved-minus-fwregions.patch` (scratch only, deleted at cleanup; text preserved in depprobe records): replaces post-206 `{"DXE Heap Upper", 0x9A880000, 0x01380000, …Conv…}` with lane comment prose (non-semantic, per R09SPEC §1) + exactly `{"PIL IPA FW", 0x9A880000, 0x00010000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN}`, `{"PIL IPA GSI", 0x9A890000, 0x00005000, …Reserv…}`, `{"PIL GPU", 0x9A895000, 0x00002000, …Reserv…}`, `{"DXE Heap Upper", 0x9A897000, 0x012F9000, …Conv…}`. Replay: 206 rc0 →73, literal 208 rc1 (decision-tree expected), re-anchored 208 rc0 →76 exact descriptors, 209 rc0 →87, modem rc0 (fuzz 2, offset in probe copy), heap-fix/heap2 literal dry-run rc1 both expected. WLAN MSA present after 206 and throughout; CDSP/ADSP/NPU absent.

## Build — STOP NEGATIVE rc1 (`logs/phase-r09fd3-build.log`, `logs/phase-r09fd3-edk2diag.log`, `logs/phase-r09fd3-stop.log`)

Tmp copy `tmp/phase-r09fd3/fd-build-r09rev3.sh`: omit ONLY step207, PATCH_RES re-anchor above, §1.2 U1 set, §2.2 U2-A, canonical otherwise (merged8 default, DWC3 on); sole approval delta = MODE-B consistent feed (below).

```
export MAKEFLAGS=-j2
timeout 1500 nice -n 10 env -u MERGED8_DSDT -u MERGED7_DSDT -u MERGED6_DSDT \
  -u FD11_ALLOW_NO_HEAP2 -u FD11_SCRATCH -u FD_BUILD_TYPE -u UNIXNU_PACKAGES \
  MU_EDK2_DIR=$PWD/tmp/phase-r09fd3/uefi/Mu_Basecore \
  bash tmp/phase-r09fd3/fd-build-r09rev3.sh > logs/phase-r09fd3-build.log 2>&1
# BUILD_RC=1 (exact lines below); EDK_TOOLS_PATH = $MU_EDK2_DIR/BaseTools (script line 296)
```

Patch phase PASS exactly as approved (build log lines 6–45: windows-acpi, mu-sister-sync, fv-trim-fix, moorea-fixed-acpi, memmap-msa, memmap-reserved=re-anchored tmp patch, memmap-reserved2, gic-timer-fix, memmap-modem; NO `memmap-fwregions` applying line; U1 greps passed → `PATCH xhci-input applied`; U2 else-WARN marker line 35 `WARN heap2-gate: memmap-heap2-fix.patch absent, FD11_ALLOW_NO_HEAP2=1 dry testing only (backward-compat override, never a real build)`; NO executed memmap-heap-fix/heap2-fix apply; dwc3-host applied). Built-tree (scratch) MemoryMapLib.c source count 87, WLAN present, CDSP/ADSP/NPU absent, head+shifted Upper present (sentinel-after log) — source-side spec met, FD-side unobserved.

MODE-B feed tokens verbatim (`logs/phase-r09fd3-build.log:406-408`): `WORKSPACE = /home/signalss/galaxy-a71-win11arm/tmp/phase-r09fd3/uefi`; `PACKAGES_PATH = .../tmp/phase-r09fd3/uefi:...:/home/signalss/galaxy-a71-win11arm/tmp/phase-r09fd3/uefi/Mu_Basecore:...` (every entry under scratch, in-tree Mu_Basecore entry = scratch copy); `EDK_TOOLS_PATH   = /home/signalss/galaxy-a71-win11arm/tmp/phase-r09fd3/uefi/Mu_Basecore/BaseTools`. No `UniXNU` token anywhere in build log (zero config-feed references; grep recorded in stop log). DEC warnings on brotli/libspdm includes persist in-tree (build log 422/435) as in R09FD2 — record only.

EDK2 failed rc1 (`- Failed -`, build log lines 449–454: `BLOCKED: EDK2 build failed (see log above)` / `BUILD_RC=1`, total 00:00:07). Verbose diagnostic rerun on the same patched scratch tree, same caps/env, no edits (R09FD2 precedent; an initial diag invocation with a wrong env path exited rc127 before build start, corrected invocation is the logged diag — no literal changed, no FD-producing second attempt) repeats the exact ScmDxe failure (`logs/phase-r09fd3-edk2diag.log:1598-1602`):

```
Trying to apply common rule RULE.COMMON.DXE_DRIVER.BINARY for INF Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf
Want To Find Rule Name is : RULE.COMMON.DXE_DRIVER.BINARY
Packing binaries from inf file : Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf
File Type 'PE32' of File ScmDxe.efi in Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf is not same with file type 'DXE_DEPEX' from Rule in FDF
```

STOP reason (exact, `logs/phase-r09fd3-stop.log`): MODE-B pure in-tree feed still rejected by platform FDF (ScmDxeLA PE32/DXE_DEPEX line above) — feed *consistency* (single scratch copy, zero config-feed refs) does not cure it; the in-tree commit `b4c49a7fbd6172980d61960cb5a8eea5832b1fae` itself mismatches, unlike the absent config feed `mu_basecore-8f10084c` used by R08/R11. This refutes the mixing-only hypothesis for this symptom (GENFWDIAG fix spec §4 expected the diag to vanish only on the restored `8f10084c` feed). This rc1 is beyond R09SPEC decision-tree expected points (208 literal rc1 and 221 heap-fix rc1-handled were both observed exactly as expected in depprobe; no unexpected patch rc1 occurred). Per coordinator instruction: **STOP NEGATIVE, no second attempt**. No improvisation (no FDF/INF/platform edits, no feed reconstruction, no config edits, no git ops on project repo) attempted beyond approved literals + MODE-B delta.

Sentinel-after == before (`logs/phase-r09fd3-sentinel-after.log`): all 6 pins identical to gate; canonical FD untouched `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82` 3145728 B before and after.

## Verify — NOT RUN on FD (no FD); source-side observed pre-cleanup

Expected (R09SPEC §3, for a future re-run with correct feed): descriptor count 87 both methods (source 8-field regex + FD parse stride `0x48` from `SEC DEBUG/LOG`); FD size 3145728; raw Heap 2/1 (`DXE Heap\0` 2 / `DXE Heap Upper` 1), parsed Heap 1 `0x97700000+0x03000000` Conv / Upper 1 `0x9A897000+0x012F9000` Conv; WLAN MSA present raw+parsed 1; CDSP/ADSP/NPU 0; shifted IPA present. Actual: **none produced in FD** (build rc1 at EDK2 FDF/binary-packing stage). Source-side in scratch built tree (sentinel-after log): count 87, WLAN present, CDSP/ADSP/NPU absent, head `0x97700000, 0x03000000` and shifted Upper `0x9A897000, 0x012F9000` present — matches depprobe, does not substitute for FD parse. Deviation = headline STOP above; FD count/Heap/WLAN deviation is “not observed”, not re-pinned. Expectation remains 87 both methods, Heap 2/1.

## Pack — NOT RUN

BOOT12PACK method (`scripts/pack-bootimg.py`, header v1, gzip mtime=0) not invoked: no FD to pack. `out/Mu-a71-boot-r09rev.img` absent before (gate log) and after (sentinel-after log); no overwrite occurred, no size/sha, no embedded byte-equal claim.

## State

B1-split asset only (intended V-R09only): flash gated on B-branch photos in sequence (R08→R11→R09 per OUTCOME/SPLITSPEC). **NOT a fix** — no asset produced this lane, no device evidence. Heap Upper present in source spec (expect Heap 2/1; tail Upper kept by head-semantic design — not observed in FD this lane because build stopped). Next attempt requires the restored config feed `mu_basecore-8f10084c` per GENFWDIAG fix spec §1 (coordinator-owned), not another in-tree mode.

## Harness

`scripts/test-r09fd3.py` (stdlib, STOP mode): asserts img absent, canonical FD sha/size pinned, canonical script line207 untouched, audit tokens (incl. `STOP NEGATIVE`, MODE-B, feed-absent/`UniXNU* names=[]`, in-tree HEAD `b4c49a7f…`, U1 head `0x97700000, 0x03000000`, `if false; then`, Heap 2/1 expect, 87 both methods expect, exact ScmDxe PE32/DXE_DEPEX line), gate/prestage/depprobe/build/scriptdiff/edk2diag/stop/sentinel-after log evidence (disk gate, scratch GenFw exec, probe PASS + literal rc1s, patch-phase applied lines, no fwregions/heap applied lines, U2 WARN marker, scratch-only `EDK_TOOLS_PATH`/`PACKAGES_PATH` with no `UniXNU`, `BUILD_RC=1`, exact ScmDxeLA line), live sentinel shas == pristine pins.
Seed `--seed`: audit copied to `tmp/phase-r09fd3/seed-audit.md`, token `STOP NEGATIVE` flipped to `STOP POSITXVE` in copy, seeded audit-token verify must FAIL rc1; production audit untouched (sha before/after), seed copy removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-r09fd3.py` | PASS (rc0), pre-cleanup | `logs/phase-r09fd3-harness.log` |
| `python3 scripts/test-r09fd3.py --seed` | FAIL as required (rc1) | `logs/phase-r09fd3-seed.log` |
| post-cleanup rerun | PASS (rc0) | `logs/phase-r09fd3-harness-postclean.log` |
| post-cleanup `--seed` | FAIL as required (rc1) | `logs/phase-r09fd3-seed-postclean.log` |

## Cleanup

Scratch only `tmp/phase-r09fd3/` (pre-staged+built tree, probe dir, tmp script/patches, seed copies); deleted entirely, verified absent (`logs/phase-r09fd3-cleanup.log`), harness re-run PASS post-cleanup, sentinel-after == before (`logs/phase-r09fd3-sentinel-after.log`). No other paths written besides this audit, `scripts/test-r09fd3.py`, and `logs/phase-r09fd3-*.log` (NO `out/Mu-a71-boot-r09rev.img` — STOP). Canonical FD and original Mu tree untouched. No QEMU, no git ops on project repo, no flash.
