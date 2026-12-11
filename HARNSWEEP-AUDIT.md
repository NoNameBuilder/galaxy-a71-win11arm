# HARNSWEEP-AUDIT

Post-cleanup sweep of every `scripts/test-*.py`: inventory by header read, default-mode run
of the static-safe classes only (no `--seed` args passed by the sweep; harness-internal
default-mode seed sub-checks are each harness's own design), 120s timeout each, cwd = project
root, continue past failures. Host-only subprocess runs; no device ops; no existing script edited.

## Counts (sweep snapshot)

| metric | n |
|---|---:|
| total (scripts/test-*.py at sweep glob, excl. deliverable test-harnsweep.py) | 198 |
| run | 187 |
| pass (rc=0) | 117 |
| fail (rc!=0 incl. rc=2 BLOCKED and timeout-kill) | 70 |
| skip (build-sim / clone-live, header-read, never run blind) | 11 |
| elapsed | 803.2s |

Live-count note: concurrent lanes were adding harnesses during this session
(194 at session start -> 198 at sweep glob -> 202+ at audit write). The sweep snapshot is
the 198 names in `logs/phase-harnsweep-rc.log`; `scripts/test-harnsweep.py` embeds this
snapshot and deliberately does not assert the live count.

## Classification (header/docstring read)

| class | n | disposition |
|---|---:|---|
| static | 163 | run (default mode) |
| clone-mode-postcleanup | 23 | run (clone absent -> post-cleanup static/embedded fallback; external DT/MU reads read-only) |
| build-sim | 10 | 9 skipped; test-prodreh.py misclassified static by heuristic, ran, timed out (see skip table note) |
| clone-live | 2 | skipped (default git-clones on demand/fresh, network) |
| flash (device op in default) | 0 | none found: heimdall invoked only as version/help/info in test-flashready.py/test-readback.py (both static, run); all other flash/fastboot/adb tokens are documentation asserts |

Borderline runs, header-verified before running: test-fd10-stack.py clean-fail probe
(missing MERGED6_DSDT exits 1 before any copy by script guard order), test-fd11prep.py
(heap2 live probe skipped because patches/memmap-heap2-fix.patch is present),
test-heap2int.py (mini-script gate simulation only, no live script run).

## FAIL categories

| category | n | meaning |
|---|---:|---|
| stale-token | 58 | embedded expected sha/count/token/commit vs live value differs (quoted in evidence) |
| missing-fixture/env | 8 | absent input file/fixture, missing env (ISO), or harness crash on missing file |
| timeout | 2 | outer 120s kill |
| other | 2 | neither quoted stale pair nor missing fixture (see table) |

## Top stale list (prioritized)

1. `test-boot11.py` -> payload_fd_sha=5989059b… != expected_fd_sha=b6444567… (live out/SILICIUM_UEFI-windows11.fd)
2. `test-fd11iasl.py` -> embedded FD sha 5989059b… != live b6444567…; FVMAIN_COMPACT free ==1504392 got 1504608
3. `test-audint.py` -> stage-drivers sha db6c118e… != patched 269a2ea5…; SEC07150 lines 20 != 19
4. `test-audstack.py` -> live stage-drivers sha db6c118e… != baseline 070ccd46…; vendor SEC want 17 got 20
5. `test-amssrecover.py / test-pilextrecover.py / test-pilpgmrecover.py` -> historical manifest 10 patched/17 SEC != live 13/20
6. `test-push18.py..test-push26.py` -> stage-drivers-sha-git-show-HEAD live db6c118e… != recorded older sha
7. `test-push2.py, test-push4..8.py` -> recorded-sha/head-is-commit 6ae2fbbf… != live HEAD (HEAD moved)
8. `test-push27.py..test-push36.py, test-docpush.py` -> excluded-absent-tree/whitelist: expected absent!=live HEAD tree (later lanes pushed)
9. `test-pit.py` -> a71-winpe.img size == 67108864 != live 1677721600
10. `test-cleanup.py` -> tmp_total=12660523279 !< embedded_before=4126837138

## FAIL table (70)

| harness | rc | category | evidence (1 line) |
|---|---:|---|---|
| test-amssrecover.py | 1 | stale-token | FAIL historical manifest 10 patched INFs/17 SEC lines: 13/20 |
| test-audint.py | 1 | stale-token | FAIL stage-drivers sha db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831 != patched 269a2ea556143ff50493ba3e0ae6bbf390a45f3eb24b89d1bf7046b4a8ed157a |
| test-audio-acpi.py | 1 | missing-fixture/env | FAIL merged5 exists: acpi/merged5/a71-merged5.dsl |
| test-audstack.py | 1 | stale-token | FAIL live stage-drivers sha db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831 != baseline 070ccd46f3af7bd1695320f2f11d23d7493fad68747a72ad298c2365cd54949d nor patched |
| test-audwin.py | 1 | stale-token | FAIL qcacsp7150 vendor unexpectedly has SEC07150 |
| test-boot11.py | 1 | stale-token | FAIL FD bytes after BootShim prefix == chosen FD :: payload_fd_sha=5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1 expected_fd_sha=b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82 |
| test-chksum2.py | 1 | stale-token | FAIL  windows11 sha256 pinned  b6444567515dec19... |
| test-cleanup.py | 1 | stale-token | FAIL tmp total < 4126837138: tmp_total=12660523279 !< embedded_before=4126837138 |
| test-docpush.py | 1 | stale-token | FAIL HEAD commit contains whitelist changed paths (git show --name-only) missing=['README.md', 'TEST-GUIDE.md', 'FD10-REPORT.md', 'BOOT10-AUDIT.md', 'CLEANUP-AUDIT.md', 'STOCKBOOT-AUDIT.md', 'README-STATUS-AUDIT.md', 'acpi/HANG-AUDIT.md', 'scripts/test-boot10.py', 'scripts/test-c |
| test-dxepost.py | 1 | stale-token | FAIL FD11 sha256 == recorded b6444567515dec19 (embedded FD11_SHA=5989059b2c50f770...) |
| test-espdest.py | 1 | other | FAIL token-guide:dest UNKNOWN, skip if unknown, do not invent (guide dest token form unmapped by harness) |
| test-fd11iasl.py | 1 | stale-token | FAIL FD sha256 == embedded 5989059b...  b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82 (+ FVMAIN_COMPACT free == 1504392 got 1504608) |
| test-fd11prep.py | 1 | stale-token | FAIL  GCD BLOCKED comment verbatim |
| test-fdmemmap.py | 1 | stale-token | FAIL FD11 live sha out/SILICIUM_UEFI-windows11.fd (audit embeds 5989059b2c50, live=b6444567515dec19...) |
| test-gpu-imm.py | 2 | missing-fixture/env | FAIL missing-input /home/signalss/galaxy-a71-win11arm/acpi/merged5/a71-merged5.dsl |
| test-heap2int.py | 1 | stale-token | FAIL  (d) gate fail dry-only wording |
| test-image-rehearsal.py | 1 | stale-token | FAIL  esp-manifest-sha256  extracted=d6c7b6677f6cbe8598592ecb0177f2117f34ebaeb193a950f33bd22dc993865b input=6a8325ed8b9bd1fa4296fc480263bb9c6f9c3162e2d2efd34c1fca0da2b143e2 |
| test-mcfg.py | 1 | stale-token | FAIL vendor mcfg: vendor snapshot SEC07150 must be 0 (residual) |
| test-merge8.py | 1 | stale-token | FAIL checker sha v8 1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48 (embedded v8 checker sha differs) |
| test-merged6.py | 1 | missing-fixture/env | FAIL merged5 exists (base/validator comparison) |
| test-muperfect.py | 1 | missing-fixture/env | FileNotFoundError: [Errno 2] No such file or directory: '/home/signalss/galaxy-a71-win11arm/scripts/fd-build-windows8.sh' (traceback crash, no FAIL lines) |
| test-pilextrecover.py | 1 | stale-token | FAIL historical manifest 10 patched/17 SEC/109 INF APPLIED: {'inf_total': 109, 'pil_ext_patch': 'APPLIED', 'aud_patch': 'APPLIED', 'mcfg_patch': 'APPLIED', 'patched_inf_count': 13, 'sec07150_subsys_lines': 20, 'checklist_total': 59, 'ready_count': 55, 'gap_count': 1, 'no_inf_coun |
| test-pilpgmrecover.py | 1 | stale-token | FAIL historical manifest 10 patched INFs/17 SEC lines: 13/20 |
| test-pilwin.py | 1 | stale-token | FAIL SEC07150 count == 0: Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf (got 1) |
| test-pit.py | 1 | stale-token | FAIL a71-winpe.img size == 67108864 (64 MiB) :: 1677721600 |
| test-prodreh.py | TIMEOUT | timeout | outer 120s timeout kill (build-sim wrapper misclassified static by header heuristic; subprocess builders in tmp only) |
| test-push18.py | 1 | stale-token | FAIL stage-drivers-sha-git-show-HEAD db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831 |
| test-push19.py | 1 | stale-token | FAIL stage-drivers-sha-git-show-HEAD db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831 |
| test-push2.py | 1 | stale-token | FAIL recorded-sha-is-head 6ae2fbbf5baa0df17917800cea6f9a20d434dcc3 |
| test-push20.py | 1 | stale-token | FAIL stage-drivers-sha-git-show-HEAD db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831 |
| test-push21.py | 1 | stale-token | FAIL stage-drivers-sha-git-show-HEAD db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831 |
| test-push22.py | 1 | stale-token | FAIL stage-drivers-sha-git-show-HEAD db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831 |
| test-push23.py | 1 | stale-token | FAIL stage-drivers-sha-git-show-HEAD db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831 |
| test-push24.py | 1 | stale-token | FAIL stage-drivers-sha-git-show-HEAD db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831 |
| test-push25.py | 1 | stale-token | FAIL stage-drivers-sha-git-show-HEAD db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831 |
| test-push26.py | 1 | stale-token | FAIL stage-drivers-sha-git-show-HEAD db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831 |
| test-push27.py | 1 | stale-token | FAIL excluded-absent-tree bad=['VERIFY3-AUDIT.md', 'acpi/CPUDXE-AUDIT.md', 'acpi/DXEASSERT-AUDIT.md', 'acpi/ENVDXE-AUDIT.md', 'acpi/R01TRACE-AUDIT.md', 'acpi/R0911TRACE-AUDIT.md', 'acpi/REPRO8-AUDIT.md', 'scripts/test-cpudxe.py', 'scripts/test-dxeassert.py', 'scripts/test-envdxe. |
| test-push28.py | 1 | stale-token | FAIL excluded-absent-tree bad=['VERIFY3-AUDIT.md', 'acpi/DXEASSERT-AUDIT.md', 'acpi/ENVDXE-AUDIT.md', 'acpi/R01TRACE-AUDIT.md', 'acpi/R1214TRACE-AUDIT.md', 'acpi/REPRO8-AUDIT.md', 'acpi/ROWSTRIAGE-AUDIT.md', 'scripts/test-dxeassert.py', 'scripts/test-envdxe.py', 'scripts/test-r01 |
| test-push29.py | 1 | stale-token | FAIL excluded-absent-tree bad=['MANIFEST-AUDIT.md', 'acpi/DXEASSERT-AUDIT.md', 'acpi/ENVDXE-AUDIT.md', 'acpi/R01TRACE-AUDIT.md', 'acpi/R1214TRACE-AUDIT.md', 'acpi/REPRO8-AUDIT.md', 'acpi/ROWSTRIAGE-AUDIT.md', 'scripts/test-dxeassert.py', 'scripts/test-envdxe.py', 'scripts/test-ma |
| test-push30.py | 1 | stale-token | FAIL excluded-absent-tree bad=['MANIFEST-AUDIT.md', 'READBACK-AUDIT.md', 'README3-AUDIT.md', 'acpi/DXEASSERT-AUDIT.md', 'acpi/ENVDXE-AUDIT.md', 'acpi/R01TRACE-AUDIT.md', 'acpi/ROWSTRIAGE-AUDIT.md', 'scripts/test-dxeassert.py', 'scripts/test-envdxe.py', 'scripts/test-manifest.py', |
| test-push31.py | 1 | stale-token | FAIL excluded-absent-tree bad=['GUIDE5-AUDIT.md', 'README3-AUDIT.md', 'acpi/APCENSUS-AUDIT.md', 'acpi/DEVSWEEP-AUDIT.md', 'acpi/DXEASSERT-AUDIT.md', 'acpi/GPUWIN-AUDIT.md', 'acpi/R08TRACE-AUDIT.md', 'scripts/test-apcensus.py', 'scripts/test-devsweep.py', 'scripts/test-dxeassert.p |
| test-push32.py | 1 | stale-token | FAIL excluded-absent-tree bad=['GUIDE5-AUDIT.md', 'README3-AUDIT.md', 'acpi/APCENSUS-AUDIT.md', 'acpi/DEVSWEEP-AUDIT.md', 'acpi/GPUWIN-AUDIT.md', 'acpi/HANGSYNTH-AUDIT.md', 'acpi/PAGEASSERT-AUDIT.md', 'scripts/test-apcensus.py', 'scripts/test-devsweep.py', 'scripts/test-gpuwin.py |
| test-push33.py | 1 | stale-token | FAIL excluded-absent-tree bad=['GUIDE5-AUDIT.md', 'acpi/APCENSUS-AUDIT.md', 'acpi/DEVSWEEP-AUDIT.md', 'acpi/HANGSYNTH-AUDIT.md', 'acpi/PAGEASSERT-AUDIT.md', 'scripts/test-apcensus.py', 'scripts/test-devsweep.py', 'scripts/test-guide5.py', 'scripts/test-hangsynth.py', 'scripts/tes |
| test-push34.py | 1 | stale-token | FAIL excluded-absent-tree bad=['GUIDE5-AUDIT.md', 'acpi/DEVSWEEP-AUDIT.md', 'acpi/FALSEASSERT-AUDIT.md', 'acpi/FBSERIAL-AUDIT.md', 'acpi/HOBPOOL-AUDIT.md', 'acpi/PAGEASSERT-AUDIT.md', 'acpi/WLANWIN-AUDIT.md', 'scripts/test-devsweep.py', 'scripts/test-falseassert.py', 'scripts/tes |
| test-push35.py | 1 | stale-token | FAIL excluded-absent-tree bad=['BISECTFIX-AUDIT.md', 'acpi/CNTVCT-AUDIT.md', 'acpi/DEVSWEEP-AUDIT.md', 'acpi/FALSEASSERT-AUDIT.md', 'acpi/HOBPOOL-AUDIT.md', 'acpi/WLANWIN-AUDIT.md', 'scripts/test-cntvct.py', 'scripts/test-devsweep.py', 'scripts/test-falseassert.py', 'scripts/test |
| test-push36.py | 1 | stale-token | FAIL excluded-absent-tree bad=['ASSERTSCANFIX-AUDIT.md', 'GUIDE3FIX-AUDIT.md'] |
| test-push4.py | 1 | stale-token | FAIL head-is-commit 6ae2fbbf5baa |
| test-push5.py | 1 | stale-token | FAIL head-is-commit 6ae2fbbf5baa |
| test-push6.py | 1 | stale-token | FAIL head-is-commit 6ae2fbbf5baa |
| test-push7.py | 1 | stale-token | FAIL head-is-commit 6ae2fbbf5baa |
| test-push8.py | 1 | stale-token | FAIL head-is-commit 6ae2fbbf5baa |
| test-scriptdiff.py | 1 | stale-token | FAIL: live script untouched (merged6 default still live) |
| test-sdslot-acpi.py | 1 | missing-fixture/env | FAIL input /home/signalss/galaxy-a71-win11arm/acpi/merged5/a71-merged5.dsl MISSING |
| test-sensors-acpi.py | 1 | missing-fixture/env | FAIL fixture exists: acpi/devicegap-fixture.json |
| test-taswimfix.py | 1 | stale-token | fresh-apply rc=1 patch -p1 (cwd=tmp/phase-taswimfix/test/apply-root) patching file scripts/stage-drivers.py; FAIL patch-apply-rc0 (patch context stale vs live stage-drivers) |
| test-taswimint.py | 1 | stale-token | FAIL  live-post-sha  db6c118eeafac471... |
| test-testguide-push.py | 1 | other | FAIL scripts/test-testguide.py PASS (cascade: subprocess test-testguide FAIL, missing ~/Downloads/Win11_ARM64.iso + referenced audit paths) |
| test-testguide.py | 1 | missing-fixture/env | FAIL [guide] referenced path exists: /home/signalss/Downloads/Win11_ARM64.iso |
| test-touchhunt.py | 1 | stale-token | FAIL bsp-vendor-census infs=110 hidclass=['fingertips556a/FingerTipS556A.inf', 'Drivers/SOC/LED/qchwnled7150.inf'] |
| test-touchint.py | 1 | stale-token | FAIL  live-post-sha  db6c118eeafac471... |
| test-touchwin.py | 1 | missing-fixture/env | FAIL input perfect3 not found: /home/signalss/galaxy-a71-win11arm/acpi/perfect3/a71-perfect3.dsl |
| test-ukeint.py | 1 | stale-token | FAIL  live-post-sha  db6c118eeafac471... |
| test-val6035.py | 1 | stale-token | FAIL stacked has exactly one -vw 6035 |
| test-vendorpop.py | 1 | stale-token | AssertionError: INF count 110 != 109 |
| test-verify2.py | 1 | stale-token | FAIL  live-sha-070ccd46  db6c118eeafac471... |
| test-verify3.py | 1 | stale-token | FAIL  real-verify-out-stale-3delta  rc=0 |
| test-verifydrv.py | 1 | stale-token | AssertionError: INF count 110 != 109 |
| test-winpebuild.py | TIMEOUT | timeout | outer 120s timeout kill (static parse of 1600MiB out/a71-winpe.img; sha/size/header checks passed before timeout) |
| test-winpechk.py | 1 | stale-token | FAIL  builder-no-reverse-synth-bootmgfw |
| test-winpeploy.py | 1 | stale-token | FAIL  token-guide:mkpart pe fat32 <End - 4GB> <End> |

## SKIP table (11 + 1 misclassified run)

| harness | class | reason |
|---|---|---|
| test-dwc3-hunt.py | clone-live | default git-clones sparse repos on demand into tmp/phase-dwc3 when clone cleaned/absent (network) |
| test-preinjected-wim.py | build-sim | default runs wim-stage.py + make-production-image.py chain (+e2e regression) |
| test-prodimg.py | build-sim | default smoke-runs make-gpt.py builder into tmp scratch (64MiB GPT) - not static |
| test-production-e2e.py | build-sim | default runs make-production-image.py + wim-stage chain on fixtures |
| test-production-image.py | build-sim | default runs scripts/make-production-image.py builder on fixtures (768MiB image) |
| test-uke-port2.py | clone-live | default fresh git clone into tmp/phase-uke2/harness-clone every run (network) |
| test-wim-stage.py | build-sim | default runs wim-stage.py apply/inject/update (+production-image regression) |
| test-winimg.py | build-sim | default runs scripts/make-winpe-image.py builder on fake PE fixture |
| test-winpe-image.py | build-sim | default runs scripts/make-winpe-image.py builder on fixture tree |
| test-winpeint.py | build-sim | default runs live scripts/make-winpe-image.py builder on fixture trees |
| test-winpesynth.py | build-sim | default runs patched make-winpe-image.py builder on fixture trees |
| test-prodreh.py | build-sim (ran) | MISCLASSIFIED static by sweep header heuristic; header read post-hoc: wrapper runs production builder + test-wim-stage/test-preinjected-wim/test-production-e2e subprocesses (tmp scratch only). Timed out at 120s; rc counted fail/timeout above. No device/out writes by header. |

## PASS list (117)

```
test-apcensus.py, test-assertscan.py, test-audiostk.py, test-bdswin.py
test-binsize.py, test-bisect-pack.py, test-bisectproto.py, test-bisectready.py
test-boot10.py, test-boot12pack.py, test-camp.py, test-cap128.py
test-checkfix.py, test-checkint.py, test-chksum.py, test-cntvct.py
test-cpudxe.py, test-debugcap.py, test-devsweep.py, test-dispdxe.py
test-dwc3vendor.py, test-dxeassert.py, test-dxeseq.py, test-envdxe.py
test-exchandler.py, test-falseassert.py, test-fbserial.py, test-fd10-stack.py
test-fd10fv.py, test-fd11build.py, test-fd11build2.py, test-fd11defint.py
test-fd11vendor.py, test-fd9.py, test-flashready.py, test-fvsize.py
test-gap529.py, test-gccbcr.py, test-gcd.py, test-gcd2357.py
test-gpuwin.py, test-guide2.py, test-guide3.py, test-guide4.py
test-guide5.py, test-hakiosdiff.py, test-hang.py, test-hangsynth.py
test-hobpool.py, test-hobsrc.py, test-hobzero.py, test-inbox12.py
test-iort-sid.py, test-isohunt.py, test-isospec.py, test-manifest.py
test-mcfgint.py, test-mcfgstack.py, test-memprot.py, test-memprot2.py
test-memprot3.py, test-merged7.py, test-mmualoc.py, test-muperfect2.py
test-pack9.py, test-pageassert.py, test-pepwin.py, test-pilfw.py
test-ppc3.py, test-prodimg2.py, test-push10.py, test-push11.py
test-push12.py, test-push13.py, test-push14.py, test-push15.py
test-push16.py, test-push17.py, test-push3.py, test-push9.py
test-q6afe.py, test-r01trace.py, test-r08trace.py, test-r0911trace.py
test-r1214trace.py, test-readback.py, test-readme-status.py, test-readme2.py
test-readme3.py, test-recoveryalt.py, test-repro8.py, test-rowstriage.py
test-rtcflash.py, test-seclog.py, test-secmain.py, test-secphit.py
test-sectouch.py, test-spkamp.py, test-stockboot.py, test-stockhunt.py
test-subsys.py, test-tasadapt.py, test-tasdefaults.py, test-tasstage.py
test-taswin.py, test-touchstage.py, test-touchvendor.py, test-ufswin.py
test-ukebuild.py, test-ukefix.py, test-ukerebase.py, test-ukestage.py
test-ukewinbuild.py, test-valmem.py, test-vendrv.py, test-winhostspec.py
test-wlanwin.py
```

## Logs / harness

- `logs/phase-harnsweep-rc.log` — one rc line per harness (pass/fail/skip, duration bucket, class, last stdout line).
- `logs/phase-harnsweep-sweep.log` — sweep summary, skip reasons, final FAIL categories with evidence.
- `scripts/test-harnsweep.py` — stdlib harness embedding the snapshot counts + PASS/FAIL/SKIP name lists; `--seed` flips a PASS name token and must FAIL.
- Scratch `tmp/phase-harnsweep/` (runner, per-harness outputs) removed at end of lane. Harnesses used their own `tmp/phase-*/` scratch by design.
