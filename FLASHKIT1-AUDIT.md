# FLASHKIT1 audit — scripts/flash-a71-boot.sh, PIT-gated flash tool (dry-run default)

Lane FLASHKIT1. Tool + harness only: NO heimdall flash execution ever
in this lane (`--execute` never invoked, not even in refusal form —
harness checks its ordering statically). No builds, no QEMU/emulation,
no device ops. Python stdlib only (`nice -n 10`, ≤60s/run). Scratch
only `tmp/phase-flashkit1/` (self-cleaned by harness, removed and
verified absent at end; `tmp/phase-bisectready1/` from the stopped
prior lane also verified absent). Logs `logs/phase-flashkit1-*.log`.

## Spec compliance

Usage: `flash-a71-boot.sh <boot.img> [--pit FILE] [--execute] [--allow-unknown-sha]`

1. **Exists gate (rc1):** refuses rc1 unless img exists (regular file,
   `stat` size taken). Missing image → `REFUSE rc1: image not found`.
2. **PIT gate (rc2 on junk):** runs `python3 scripts/pit-parse.py <pitfile>`
   (default project-root `tmp/phase-flash-pit.txt`). Parser contract
   quoted from `scripts/pit-parse.py`: success prints
   `BOOT raw_token=<tok> parsed_int=<value>` plus `BOOT line:` /
   `BOOT size_line:`; exit 0 found. Absent/unreadable/not-found prints
   `BOOT-SIZE-NOT-FOUND`, exit 2. Parser performs NO multiplication or
   unit conversion (docstring: "this is a documented tolerant line-scan",
   `parsed_int` semantics per `PITGATE54-AUDIT.md`). This script applies
   `BOOT_bytes=parsed_int*4096=67108864` arithmetic
   (`BOOT_bytes = parsed_int × 4096`, block count × 4096 B per history:
   web-proven SM-A715F PIT BOOT block count `16384 × 4096 = 67108864` B,
   `F = 4096` `APPLICABLE-4096` in `PITGATE54-AUDIT.md §3-4` — WEB
   evidence only; on-device dump gate still STOP per `PITGATE54-AUDIT.md`
   until a same-session measured dump lands; this tool does not weaken
   it, it enforces it in code). Parser rc≠0 (incl. current 389B junk
   dump, rc2 `BOOT-SIZE-NOT-FOUND`) → refuse rc2. Gate line:
   Gate: image size must be ≤ BOOT size else STOP — do not flash.
3. **Size gate (rc1):** `img_size ≤ BOOT_bytes` else refuse rc1 oversize.
4. **Hash gate (rc1):** embedded known-sha table (11 candidates below).
   Known basename must live-match its sha256; unknown basename → refuse
   rc1 unless `--allow-unknown-sha`.
5. **Dry-run (default):** prints all gate values + exact
   `heimdall flash --BOOT <img>`, exit 0, executes NOTHING.
   `--execute`: prints command first, then requires env `PITGO=1` else
   refuse rc1; only then `exec heimdall flash --BOOT "$IMG"`. This lane
   never ran `--execute`.

## Known-sha table (11) + sources

All live-verified this lane (`sha256sum` coreutils in script;
harness/manual python recompute equal). Sources quoted:

| Basename | sha256 | Size B | Source |
|---|---|---|---|
| `Mu-a71-boot-bisect.img` | `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` | 1517568 | `BISECT-PROTOCOL.md` artifacts table Stage 1; `BISECTREADY-AUDIT.md` artifact table |
| `Mu-a71-boot-pristine.img` | `d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7` | 1488896 | `BISECT-PROTOCOL.md` Stage 1.5 |
| `Mu-a71-boot-seclog.img` | `75bfa64ccfa38ca780d7d000f40a3a114162e1b4cef5cac44bc36ddb5dd979e3` | 1542144 | `BISECT-PROTOCOL.md` Stage 1.5-S |
| `Mu-a71-boot10.img` | `ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032` | 1533952 | `BISECT-PROTOCOL.md` Stage 0 |
| `Mu-a71-boot11.img` | `592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17` | 1564672 | `BISECT-PROTOCOL.md` Stage 2 |
| `Mu-a71-boot12.img` | `81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5` | 1564672 | `BISECT-PROTOCOL.md` Stage 2-C |
| `Mu-a71-boot12-fd12.img` | `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` | 1564672 | `FD12BUILD-AUDIT.md` Pack table (img sha `5b82dc20…ae5db15`, FD `853c87ce…bb9dd7`); `BISECT-PROTOCOL.md` Stage 3-FD12 |
| `Mu-a71-boot-memmaprev.img` | `731d8033f04e418cb1a4f73328b027abd5a79d0d06ec2c8b8823d28077fe01d4` | 1564672 | `BISECT-PROTOCOL.md` Stage 2-B |
| `Mu-a71-boot-r08rev.img` | `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb` | 1564672 | `BISECT-PROTOCOL.md` Stage 2-B1a; `R08FD2-AUDIT.md` Pack table |
| `Mu-a71-boot-r11rev.img` | `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b` | 1564672 | `BISECT-PROTOCOL.md` Stage 2-B1b; `R11FD2-AUDIT.md` Pack table |
| `Mu-a71-boot-r09rev.img` | `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` | 1564672 | `BISECT-PROTOCOL.md` Stage 2-B1c; `R09FD4-AUDIT.md` Pack table |

Known-sha count: 11. (`Mu-a71-boot.img` / `Mu-a71-boot9.img` on disk
are NOT in the table → unknown-sha refuse unless flag; boot9 flash is
forbidden by `BISECT-PROTOCOL.md` regardless.)

## Tests a-d (live, harness + manual logs agree)

- test (a) junk PIT → refuse rc2: default `tmp/phase-flash-pit.txt`
  (389B failed-Heimdall log) + boot12-fd12 → rc2,
  `BOOT-SIZE-NOT-FOUND` ×2 (stdout+stderr), `REFUSE rc2`.
  Log: `logs/phase-flashkit1-a-junkpit.log`.
- test (b) synthetic valid PIT + boot12 dry-run → PASS rc0: synthetic
  dump (`--- Entry #1 ---` / `Partition Name: BOOT` /
  `Partition Block Count: 16384`) parses
  `BOOT raw_token=16384 parsed_int=16384` → `BOOT_bytes=parsed_int*4096=67108864`;
  prints exact command, executes nothing.
  Log: `logs/phase-flashkit1-b-dryrun-boot12.log`.
- test (c) oversize → refuse rc1: sparse synthetic 67108865 B in
  scratch vs `BOOT_bytes=67108864`, `--allow-unknown-sha` isolates the
  size gate → `REFUSE rc1: oversize img_size=67108865 > BOOT_bytes=67108864`.
  Log: `logs/phase-flashkit1-c-oversize.log`.
- test (d) unknown sha → refuse rc1: synthetic 4096B `small.img`,
  valid PIT, no flag → `REFUSE rc1: unknown sha …`.
  Log: `logs/phase-flashkit1-d-unknown.log`.
- Extra: missing image → rc1 `image not found` (in harness).

Exact dry-run output for boot12 (`logs/phase-flashkit1-b-dryrun-boot12.log`):

```text
BOOT raw_token=16384 parsed_int=16384
BOOT line: Partition Name: BOOT
BOOT size_line: Partition Block Count: 16384
img=out/Mu-a71-boot12-fd12.img
img_size=1564672
img_sha256=5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15
sha_gate=KNOWN MATCH expected=5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15
pit_file=tmp/phase-flashkit1/valid-pit.txt
parsed_int=16384
BOOT_bytes=parsed_int*4096=67108864
size_gate=PASS (1564672 <= 67108864)
heimdall flash --BOOT out/Mu-a71-boot12-fd12.img
dry-run: nothing executed (pass --execute with PITGO=1 to flash).
```

## Harness / seed / cleanup

- `scripts/test-flashkit1.py` (stdlib only): tests a-d live in
  scratch + missing-img extra + static `--execute` ordering
  (print < `PITGO=1` check < `exec heimdall`; never executes it) +
  audit-token asserts (11 known shas, rc2/oversize/unknown wording,
  `BOOT_bytes=parsed_int*4096=67108864`, exact boot12 command).
  Scratch self-cleaned every exit.
- Seed `--seed`: copies this audit to `tmp/phase-flashkit1/`, flips
  last char of boot12-fd12 sha token `5b82dc20…ae5db15` in the copy,
  token asserts on copy FAIL rc1 expected; production audit untouched.
- Runs: normal PASS rc0 (`logs/phase-flashkit1-harness.log`),
  seed FAIL rc1 (`logs/phase-flashkit1-seed.log`), post-cleanup
  reruns PASS/FAIL-as-required (`logs/phase-flashkit1-harness-postclean.log`,
  `logs/phase-flashkit1-seed-postclean.log`), cleanup absent-verify
  (`logs/phase-flashkit1-cleanup.log`).
- Cleanup: `tmp/phase-flashkit1/` removed, verified absent;
  `tmp/phase-bisectready1/` (stopped prior lane) verified absent.

Deliverables only: this audit, `scripts/flash-a71-boot.sh`,
`scripts/test-flashkit1.py`, `logs/phase-flashkit1-*.log`.
Nothing flashed; no `--execute` run; no device ops.
