# FEEDRESTORE3 audit — ONE unixnu fetch with clone-local device DIR (lane FEEDRESTORE3)

FEEDRESTORE3_VERDICT=STOP-FETCH-RC1
FETCH_ATTEMPT=1
FETCH_RC=1

Caps: NO EMULATION/QEMU ever, NO build, NO config repoint. Shell timeouts ≤1500s,
`nice -n 10`. Python verification only (bounded reads). `/home/signalss/a71/uefi`
COPY-ONLY (sentinel recheck only, §P5). Scratch ONLY `tmp/phase-feedrestore3/`
(deleted at end, verified absent). Clone `/home/signalss/a71/UniXNU` KEPT (never
delete). Deliver ONLY: this audit, `scripts/test-feedrestore3.py`,
`logs/phase-feedrestore3-*.log`.

Prior audits read: FEEDTOML2-AUDIT.md (DEVICE-INDEPENDENT-FEED; dir =
sha1(git+commit)[:8]; pin feeds.toml:42-44 git microsoft/mu_basecore.git commit
cfb93724… → mu_basecore-8f10084c; fetch spec `-D ../UniXNU-sweet` documented form,
bare name needs board.toml; sweet-repo feeds.toml override caveat + pre-gate),
FEEDTOML-AUDIT.md (sweet entry soc SM7150 fields), FEEDWEB2-AUDIT.md
(examples/device listing), FD12SPEC3-AUDIT.md (MODE-A Gate 3A-GenFds tokens).

## Pre-gates P1–P5 (STOP NEGATIVE any fail)

### P1 Device DIR — PASS

Candidate = `/home/signalss/a71/UniXNU/examples/device` (listdir names:
`.github`, `.gitignore`, `AGENTS.md`, `README.md`, `board.toml`, `configs`,
`dts`, `feeds.toml`, `local.toml.example`, `package`, `patches`, `porting.toml`,
`proprietary-files.txt`, `scripts`). `board.toml` present, size 2925 B (≤512KB).
Quoted name/soc fields verbatim:
```
board.toml:1: schema_version = 2
board.toml:3: [board]
board.toml:5: name = "example"
board.toml:6: soc = "SM8550"
board.toml:7: soc_source = "sm8550"
```
Device DIR used: `examples/device` (absolute `/home/signalss/a71/UniXNU/examples/device`).

### P2 Pin safety — PASS

Clone root pin verbatim:
```
feeds.toml:42: git = "https://github.com/microsoft/mu_basecore.git"
feeds.toml:43: ref = "release/202608"
feeds.toml:44: commit = "cfb93724a06ff86ff5ba971413368a7809ee42a5"
```
Device DIR `feeds.toml` (206 B) quoted in full:
```
[[source]]
name = "sm8550"
kind = "soc"
git = "https://github.com/UniXNU/UniXNU-sm8550-common"
# Replace with a reviewed 40-character commit from the selected SoC repository.
commit = "REQUIRED_SOC_COMMIT"
```
Override check: device `feeds.toml` contains NO `edk2` entry, NO `mu_basecore`,
NO `cfb93724` → no `('refer', 'edk2')` override; absent override PASS (not
pin-differ, no STOP PIN-OVERRIDE). Note recorded, not a P2 fail: the device
`sm8550` soc commit is the placeholder `REQUIRED_SOC_COMMIT` quoted above.

### P3 Disk — PASS

Live `shutil.disk_usage(/home/signalss/a71/UniXNU)`:
`total=502393774080, used=467369795584, free=9428668416`.
Arithmetic: `9428668416 >= 2000000000` PASS.

### P4 Feed dir absent before — PASS

Before fetch: clone `out/` absent (listdir: no `out`); hence feed dir
`mu_basecore-8f10084c` absent. PASS.

### P5 Sentinel before — PASS

In-tree GenFw `/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw`
size 335744 B (≤10MB), sha256 prefix before = `2055ecdee465e3e4`
(full `2055ecdee465e3e4c803c66fb3f0268c38bd0dc1c60c0e1b80e7350f12bb39bd`).
COPY-ONLY recheck only; nothing written under `/home/signalss/a71/uefi`.

## FETCH — ONE attempt, exact documented form

Documented form verbatim in clone:
```
docs/porting/migration.md:270: ./unixnu fetch -D "$DEVICE_DIR"
scripts/unixnu/cli.py:20:     p.add_argument('-D', '--device', metavar='DIR', help='device repository (remembered; or UNIXNU_DEVICE)')
```
ONE attempt run from clone root (`nice -n 10`, timeout ≤1500s):
```
cd /home/signalss/a71/UniXNU && nice -n 10 ./unixnu fetch -D examples/device
```
`FETCH_RC=1` → STOP (no retry, no variant). Full log:
`logs/phase-feedrestore3-fetch.log` (5 lines, 407 B). Tail-30 verbatim
(whole log, <30 lines):
```
unixnu: on Linux the kernel step uses the toolchain of scripts/linux/setup-toolchain.py; --skip-setup and seed-data-grow need macOS hdiutil
== fetch https://github.com/UniXNU/UniXNU-sm8550-common REQUIRED_SOC
+ git -C /home/signalss/a71/UniXNU/out/feeds/UniXNU-sm8550-common-3394c251 fetch -q --depth 1 origin REQUIRED_SOC_COMMIT
fatal: couldn't find remote ref REQUIRED_SOC_COMMIT
unixnu: git failed (128)
```
Failure point: device SoC module fetch (`sm8550`, placeholder commit
`REQUIRED_SOC_COMMIT`) fails before the `edk2`/mu_basecore fetch.

## VERIFY — not run (rc≠0)

Spec: verify only if rc0. rc=1, therefore:
- feed dir token as found: `mu_basecore-8f10084c` ABSENT after attempt
  (live `out/feeds` listdir after = `['UniXNU-sm8550-common-3394c251']` only).
- PIN-MISMATCH check: NOT RUN (no mu_basecore dir to name-check).
- GenFw exec under feed: NOT RUN. Gate 3A-GenFds presence/emitter check
  (`FfsInfStatement.py` / `Section.py` tokens per FD12SPEC3 §2): NOT VERIFIED.
- Sentinel after (COPY-ONLY recheck): sha256 prefix after = `2055ecdee465e3e4`
  == before. PASS (recorded for completeness; does not cure rc1).

## STATE

Feed restored ≠ builds approved (R09/FD12 separate go). Feed
`mu_basecore-8f10084c` remains ABSENT; MODE-A Gate 3A still unverified.
No config repoint performed. Clone KEPT.

## Harness

`scripts/test-feedrestore3.py` (stdlib, bounded python reads only): tokens
(device DIR path used `examples/device`, board name/soc, root pin lines,
device-feeds no-override, P3 free arithmetic live, feed dir token as found
`mu_basecore-8f10084c` ABSENT + `UniXNU-sm8550-common-3394c251`, FETCH_RC=1,
sentinel prefix `2055ecdee465e3e4`, fetch log fatal line). `--seed`: flips
verdict token `STOP-FETCH-RC1` (append `X`) in a tmp audit copy under
`tmp/phase-feedrestore3/` (append `X`); seeded verify must FAIL rc1, production audit
untouched (sha before/after), seed copy removed by the harness.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-feedrestore3.py` | PASS rc0 | `logs/phase-feedrestore3-harness.log` |
| `nice -n 10 python3 scripts/test-feedrestore3.py --seed` | FAIL rc1 expected | `logs/phase-feedrestore3-seed.log` |
| post-cleanup harness | PASS rc0 | `logs/phase-feedrestore3-harness-postclean.log` |
| post-cleanup `--seed` | FAIL rc1 expected | `logs/phase-feedrestore3-seed-postclean.log` |

Cleanup: `tmp/phase-feedrestore3/` deleted, verified absent
(`logs/phase-feedrestore3-cleanup.log`). Clone + created soc feed dir KEPT.
