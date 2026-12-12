# FLASHPLAN1-AUDIT — ordered device-session flash plan printer

Caps compliance: `scripts/flash-plan.py` is Python stdlib only, runs under
`nice -n 10`, well under 60s/run, NO EMULATION/QEMU, NO builds, **executes
NOTHING** — no `heimdall`/`adb` subprocess at all (reads files only, streams
sha256 internally). Harness `scripts/test-flashplan1.py` likewise stdlib,
scratch only `tmp/phase-flashplan1/`, self-cleaned every exit, verified
absent (`exists=False` in every harness log; final `ls` confirms).

Live state read (actual, lane start): `out/Mu-a71-boot-bisect.img`
1517568 B sha `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82`
(matches `BISECT-PROTOCOL.md` stage-1 FD2-first row);
`out/Mu-a71-boot15-fd15.img` 1564672 B sha
`d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed`
(`FD15BUILD-AUDIT.md`); `out/Mu-a71-boot16-fd16.img` 1564672 B sha
`daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a`
(`FD16BUILD-AUDIT.md`). `DEVSESS-LIVE-AUDIT.md`: phone NOT-IN-DOWNLOAD
(detect rc1, PIT gate STOP) — plan step (a)/(b) exists for exactly that;
this lane ran no device command.

## Design

`flash-plan.py IMG [--json]`:

1. Verify IMG is a regular file; sha256 streamed in 1 MiB chunks; size from
   `stat`. Missing / non-regular → `PLAN-REFUSE rc1`, clean (no Traceback).
2. Known-sha gate: basename must be in the parsed table **and** live sha
   must equal its `EXPECTED` value; otherwise
   `PLAN-REFUSE unknown-sha rc1` (detail distinguishes not-in-table vs
   sha-mismatch), exit 1.
3. Table-match → print 8 ordered steps with real values interpolated
   (img arg verbatim, live sha/size): (a) user: power off → Download mode
   VolDn+Power from off, photograph FIRST if old assert screen still shows;
   (b) `heimdall detect` expect rc0; (c)
   `scripts/capture-pit.sh --img IMG` expect `PIT-GO BOOT_bytes`
   (= parsed_int×4096, same-session dump); (d)
   `scripts/flash-a71-boot.sh IMG` dry-run REVIEW gate lines
   (pit_file/parsed_int/BOOT_bytes, `size_gate=PASS`, `sha_gate=KNOWN MATCH
   expected=<sha>`, `heimdall flash --BOOT IMG`, dry-run nothing executed);
   (e) user review gate STOP; (f)
   `PITGO=1 scripts/flash-a71-boot.sh IMG --execute` (exact `--execute`
   spelling read from the script's actual CLI, lines 25/31/120–126);
   (g) boot phone, photograph ALL screen text → `PHOTO-INTAKE.md` fields;
   (h) recovery if hang: VolDn+Power ~10s power-off.
4. Size line: `img_size=<size> vs BOOT_bytes=unknown-until-capture`
   (dump rule: same-session capture-pit PIT-GO must show BOOT_bytes ≥ img
   size else STOP) plus labelled hint `WEB-EVIDENCE-NOT-DUMP`
   web `BOOT_bytes=67108864B` (16384×4096) — hint only, never a dump.
5. `--json`: `{img, sha256, size, table_match, steps}` (`steps` = the 8
   plan strings) to stdout, rc0. Refusals under `--json` emit the same
   shape with `table_match=false`, empty steps, `error` field, rc1.
   Usage/table-parse errors: rc2 clean (argparse stderr / `PLAN-ERROR rc2`),
   no Traceback (top-level guard).

## Table parse method + actual entries

Method: read `scripts/flash-a71-boot.sh` text (located relative to the
planner's own file: `<root>/scripts/flash-a71-boot.sh`, not cwd, not
hardcoded) and regex-scan the case-table lines
`^\s*(<basename>.img)\)\s+EXPECTED="([0-9a-f]{64})"`; conflicting duplicate
basenames or zero parsed entries → rc2. **15 entries parsed** (actual):

| basename | EXPECTED sha256 |
|---|---|
| Mu-a71-boot-bisect.img | `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` |
| Mu-a71-boot-pristine.img | `d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7` |
| Mu-a71-boot-seclog.img | `75bfa64ccfa38ca780d7d000f40a3a114162e1b4cef5cac44bc36ddb5dd979e3` |
| Mu-a71-boot10.img | `ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032` |
| Mu-a71-boot11.img | `592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17` |
| Mu-a71-boot12.img | `81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5` |
| Mu-a71-boot12-fd12.img | `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` |
| Mu-a71-boot13-fd13.img | `704d003cf7feb28baba9137b7f0622a360a0791ba3faae7637764590a5b369be` |
| Mu-a71-boot14-fd14.img | `f648208b3a8d3ebebef13dc915da9d1ec3399240dd5b4e46d5c7421ddeb0cd51` |
| Mu-a71-boot15-fd15.img | `d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed` |
| Mu-a71-boot16-fd16.img | `daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a` |
| Mu-a71-boot-memmaprev.img | `731d8033f04e418cb1a4f73328b027abd5a79d0d06ec2c8b8823d28077fe01d4` |
| Mu-a71-boot-r08rev.img | `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb` |
| Mu-a71-boot-r11rev.img | `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b` |
| Mu-a71-boot-r09rev.img | `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` |

(`FLASHREHEARSE1-AUDIT.md` listed 14 entries pre-boot16; the live script
now carries boot13/14/15/16 — all four verified against FD13–FD16 build
audits / live `sha256sum` for boot15/boot16 above.)

## Plan sample for bisect (actual, rc0; `logs/phase-flashplan1-plan-bisect.log`)

```text
FLASH-PLAN printer-only: executes NOTHING (no heimdall/adb run by this script)
img=out/Mu-a71-boot-bisect.img
img_size=1517568
sha256=c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82
table_match=true basename=Mu-a71-boot-bisect.img expected=c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82 (15 entries parsed from scripts/flash-a71-boot.sh)
size_note: img_size=1517568 vs BOOT_bytes=unknown-until-capture (same-session PIT dump governs; dump rule: capture-pit PIT-GO BOOT_bytes must be >= img size else STOP) WEB-EVIDENCE-NOT-DUMP web hint BOOT_bytes=67108864B (16384*4096 web value, NOT a dump, do not flash on the hint)
steps:
1. user: power phone off, then phone->Download mode (hold VolDn+Power from off until blue SM-A715F Download screen); if screen still shows old assert/frozen text, photograph FIRST (whole screen) before pressing any button
2. heimdall detect (expect rc0 / device detected; STOP if rc!=0, do not proceed)
3. scripts/capture-pit.sh --img out/Mu-a71-boot-bisect.img (expect PIT-GO BOOT_bytes=<parsed_int*4096> from same-session dump; STOP on PIT-STOP/PIT-STOP-TOO-SMALL/PIT-STOP-HEIMDALL)
4. scripts/flash-a71-boot.sh out/Mu-a71-boot-bisect.img (dry-run default, executes NOTHING; REVIEW output gate lines: pit_file/parsed_int/BOOT_bytes, size_gate=PASS (1517568 <= BOOT_bytes), sha_gate=KNOWN MATCH expected=c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82, heimdall flash --BOOT out/Mu-a71-boot-bisect.img, dry-run: nothing executed)
5. user review gate STOP: review dry-run gate lines (PIT/sha/size) above; do not proceed without explicit go-ahead
6. PITGO=1 scripts/flash-a71-boot.sh out/Mu-a71-boot-bisect.img --execute (only after step 5 gate; exact --execute flag spelling per flash-a71-boot.sh CLI; require rc0 / BOOT upload successful)
7. boot phone, photograph ALL screen text whole-screen top-to-bottom as soon as it freezes; transcribe every visible line (hex verbatim, last line first) into PHOTO-INTAKE.md fields
8. recovery if hang: hold VolDn+Power ~10s to power off; then stop and report (photo + transcription + exact host outputs); do not reflash blindly
```

## Tests (actual)

Harness `scripts/test-flashplan1.py` default — **RESULT PASS, 20 checks**,
rc0 (`logs/phase-flashplan1-harness.log`, reproduced post-cleanup in
`logs/phase-flashplan1-harness-postclean.log`):

- bisect img: rc0, exact sha present, exact
  `PITGO=1 scripts/flash-a71-boot.sh out/Mu-a71-boot-bisect.img --execute`
  line, photograph step (`PHOTO-INTAKE.md`), capture-pit/PIT-GO step,
  `heimdall detect` step, `unknown-until-capture` + `WEB-EVIDENCE-NOT-DUMP`
  67108864 size line, no Traceback.
- boot16 img: rc0, exact sha `daf48e92…c398a`, no Traceback.
- scratch flipped copy (`Mu-a71-boot-bisect-flipped.img`, byte0 XOR 0xFF,
  sha `db879893…05b26`): rc1 `PLAN-REFUSE unknown-sha`, no Traceback.
- `--json`: rc0, `json.loads` OK, `table_match=true`, sha/size exact,
  8 steps incl. photograph + PITGO steps.
- nonexistent img: rc1 clean, no Traceback. No-arg usage: rc2 clean
  (`logs/phase-flashplan1-usage.log`).
- production files (both imgs, planner, flash script) sha-unchanged.

Seed (`--seed`, `logs/phase-flashplan1-seed.log`): planner + flash script
copied into scratch tree `tmp/phase-flashplan1/seedtree/scripts/`; bisect
sha-prefix token flipped `c4ff708b → 04ff708b` in the scratch table copy
only; scratch planner on production bisect img →
`PLAN-REFUSE unknown-sha rc1: sha mismatch … expected=04ff708b…`
**rc1** (harness exits 1, expected; 0 harness failures, 5 checks).
Post-cleanup default rerun PASSes (above).

## Limits

Printer executes nothing by design: it never runs `heimdall detect`,
`capture-pit.sh`, or `flash-a71-boot.sh` — it only prints their exact
commands with live img/sha/size interpolated. BOOT size stays
unknown-until-capture by construction (no dump read, no web-value
substitution; 67108864 B is labelled WEB-EVIDENCE-NOT-DUMP). Table parse
is regex over the script's case lines — if that table's format changes,
the parse fails closed (rc2 / fewer entries), never silently passes an
unknown sha. Device state (NOT-IN-DOWNLOAD per DEVSESS-LIVE) is not probed
by this lane.

## Deliverables

`FLASHPLAN1-AUDIT.md` (this file), `scripts/flash-plan.py`,
`scripts/test-flashplan1.py`, `logs/phase-flashplan1-plan-bisect.log`,
`logs/phase-flashplan1-harness.log`, `logs/phase-flashplan1-seed.log`,
`logs/phase-flashplan1-harness-postclean.log`,
`logs/phase-flashplan1-usage.log`. Scratch `tmp/phase-flashplan1/`
removed and verified absent.
