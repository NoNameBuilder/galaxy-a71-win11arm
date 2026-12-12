# PITGATE54-AUDIT — PIT dump gate refresh (report only, static)

Lane PITGATE54. Report only: NO device ops, NO heimdall execution, NO flash,
NO builds, NO emulation/QEMU ever in this lane. Python harness only
(`nice -n 10`, ≤60s); `scripts/pit-parse.py` run on existing dump file only.
Scratch ONLY `tmp/phase-pitgate54/`, removed and verified absent at end.
Git read-only only.

Sources read: `PITGATE53-AUDIT.md` (dump 389B rc2 `BOOT-SIZE-NOT-FOUND`, STOP MATCH),
`DEVSESS56-AUDIT.md` (`SPEC-CURRENT` @`897e79cd00d160359fec77611728cadb8a8714a5`, short `897e79c`, token `897e79cd`),
`STOCKSESS58-AUDIT.md` (`SPEC-CURRENT` @`f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`, short `f48f69e`, token `f48f69ed`),
`STATUS220-AUDIT.md` sibling snapshot-or-absent (below),
`scripts/pit-parse.py`, `PITPARSE5-AUDIT.md` §sha.

## Verdict in one line

Flash STOP unchanged: live dump still 389B junk, parser rc2
`BOOT-SIZE-NOT-FOUND`, no `parsed_int`, `BOOT_bytes` unknown → STOP all
candidates. Web BOOT `67108864` clears every candidate size arithmetically
but does not govern — measured-dump-governs rule: only a same-session
measured device dump governs the ≤ compare.

## 1. Live dump + parser (verbatim)

`tmp/phase-flash-pit.txt` stat (live, this lane):

```text
size=389 mtime_ns=1797012606081462440 mode=0o100644
content contains: Heimdall v2.2.2 / ERROR: Protocol initialisation failed!
Entry # blocks: 0 (389 B junk, failed Heimdall log, no usable PIT dump on host)
```

Run: `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`
(via `nice -n 10` in `logs/phase-pitgate54-live.log`)

```text
rc=2
stdout='BOOT-SIZE-NOT-FOUND\n'
stderr='BOOT-SIZE-NOT-FOUND\n'
```

Exit-2 contract (`PITGATE53-AUDIT.md` §1, `DEVSESS56-AUDIT.md` row 13):
`BOOT-SIZE-NOT-FOUND`, exit 2, no `parsed_int`. `parsed_int` semantics
unchanged: parser performs no multiplication and no unit conversion;
success would print `BOOT raw_token={raw_tok} parsed_int={value}` and
the operator states `BOOT_bytes = parsed_int × F` with `F` stated from
the raw BOOT entry unit before any ≤ compare. No `parsed_int` here →
`F` unknown, `BOOT_bytes` unknown → STOP. Eyeball of raw junk for report
does not unlock a flash GO. Dump unchanged vs PITGATE53/DEVSESS56:
same `size=389`, same `mtime_ns=1797012606081462440`, same 0 `Entry #`.

## 2. Parser sha

Live `scripts/pit-parse.py` sha256 (6666 B):

```text
d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572
```

Token shorthand `d3ed18c8…271b572`.

- vs `PITPARSE5-AUDIT.md`: full sha quoted there is byte-identical
  to live sha above → MATCH (count 1 for the full sha string in
  PITPARSE5 this lane, `logs/phase-pitgate54-live.log`).

## 3. Sibling snapshot-or-absent

- `STATUS220-AUDIT.md` PRESENT at live probe in this lane
  (`logs/phase-pitgate54-live.log`). Snapshot-or-absent: PRESENT here;
  ABSENT only if gone at later probe; PRESENT here.
  Snapshot only, folds no gate flip. STATUS220 PIT token still absent:
  `tmp/phase-flash-pit.txt` size=389, 0 `Entry #`, BOOT size UNKNOWN.
  Prior sibling `STATUS219-AUDIT.md` PRESENT in this lane.
- `DEVSESS56-AUDIT.md` PRESENT at live probe in this lane
  (`logs/phase-pitgate54-live.log`). Snapshot-or-absent: PRESENT here;
  ABSENT only if gone at later probe; PRESENT here.
- `STOCKSESS58-AUDIT.md` PRESENT at live probe in this lane
  (`logs/phase-pitgate54-live.log`). Snapshot-or-absent: PRESENT here;
  ABSENT only if gone at later probe; PRESENT here.
- `PITGATE53-AUDIT.md` PRESENT at live probe in this lane
  (`logs/phase-pitgate54-live.log`). Snapshot-or-absent: PRESENT here;
  ABSENT only if gone at later probe; PRESENT here.
- `DEVSESS56-AUDIT.md` gate tokens live: verdict `SPEC-CURRENT` at HEAD
  `897e79cd00d160359fec77611728cadb8a8714a5` (`897e79c`, token `897e79cd`),
  `BOOT_bytes = parsed_int × F`, `F = 4096` `APPLICABLE-4096`,
  `16384 × 4096 = 67108864` B, `PIT-BOOT-OVERSIZE`, exit 2 contract.
  Prior retained `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` (`f48f69e`),
  `48c32e66559a0783056b7e75e84bec406b473792` (`48c32e6`, token `48c32e66`),
  `24345ae1435fedf1264af37af4244d9eeec4c22a` (`24345ae`),
  `7dade916729b866e0e002ee50d21e131d666a44c` (`7dade91`),
  `7564aa7ec437ca04f751583c3fcf84a77c224c98` (`7564aa7`, token `7564aa7e`),
  `451ba728982b6820e2fc14e4eb093ed23d8ac89c` (`451ba72`).
  Spec-current ≠ dump landed ≠ flash GO.
- `STOCKSESS58-AUDIT.md` gate tokens: verdict `SPEC-CURRENT` at
  HEAD `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` (`f48f69e`, token `f48f69ed`),
  `≤ BOOT` gates preserved (bisect img `1517568` B
  must be ≤ BOOT size else STOP). Prior retained
  `48c32e66559a0783056b7e75e84bec406b473792` (`48c32e6`, token `48c32e66`),
  `7564aa7ec437ca04f751583c3fcf84a77c224c98` (`7564aa7`, token `7564aa7e`),
  `451ba728982b6820e2fc14e4eb093ed23d8ac89c` (`451ba72`),
  `897e79cd00d160359fec77611728cadb8a8714a5` (`897e79c`, token `897e79cd`).
  Stock-spec-current ≠ PIT dump landed ≠ flash GO.
- `PITGATE53-AUDIT.md` agrees: dump 389B rc2 `BOOT-SIZE-NOT-FOUND`,
  STOP all, web `67108864` clears arithmetically but
  measured-dump-governs. 389B rc2 STOP MATCH.

Live git HEAD (read-only snapshot, this lane): `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` (`f48f69e`, token `f48f69ed`) — concurrent sibling commits may advance HEAD; snapshot only, no gate token asserted on it beyond snapshot.

## 4. Candidate sizes vs web BOOT + GO/STOP table restated

Candidate img sizes from `out/` stat only (live, this lane):

| Candidate img | Size B (out/ stat) |
|---|---:|
| `out/Mu-a71-boot-pristine.img` | 1488896 |
| `out/Mu-a71-boot-bisect.img` | 1517568 |
| `out/Mu-a71-boot10.img` | 1533952 |
| `out/Mu-a71-boot-seclog.img` | 1542144 |
| `out/Mu-a71-boot12-fd12.img` | 1564672 |
| `out/Mu-a71-boot-r09rev.img` | 1564672 |
| `out/Mu-a71-boot-r08rev.img` | 1564672 |
| `out/Mu-a71-boot-r11rev.img` | 1564672 |

Web BOOT: `16384 × 4096 = 67108864` B (`F = 4096`, `APPLICABLE-4096`, DEVSESS56 row 16).
Arithmetic: `67108864 ≥ 1564672 ≥ 1542144 ≥ 1533952 ≥ 1517568 ≥ 1488896`
— web value clears every candidate size-only. Measured-dump-governs:
web PIT is not a device dump; a web/size-GO value never substitutes for
a same-session measured dump. Live measured dump = 389B junk above →
`BOOT_bytes` unknown.

GO/STOP table restated from `PITGATE53-AUDIT.md` §4 (`GO*` = size-GO only;
branch/photo gates must also pass; STOP = do not flash):

| Candidate img (size) | BOOT_bytes unknown (live now) | BOOT_bytes < 1564672 | BOOT_bytes ≥ 1564672 |
|---|---|---|---|
| pristine 1488896 B | STOP | GO* iff `BOOT_bytes ≥ 1488896` | GO* |
| bisect 1517568 B (Stage 1 first) | STOP | GO* iff `BOOT_bytes ≥ 1517568` | GO* |
| boot10 1533952 B (proven-fit class) | STOP | GO* iff `BOOT_bytes ≥ 1533952` | GO* |
| seclog 1542144 B | STOP | GO* iff `BOOT_bytes ≥ 1542144` | GO* |
| boot12-fd12 / r09rev / r08rev / r11rev 1564672 B | STOP (`PIT-BOOT-OVERSIZE`) | STOP (`PIT-BOOT-OVERSIZE`) | GO* |

Live column is "unknown" for every row → STOP all. Flash STOP unchanged
if dump junk — dump is junk. Closing the size gate would also not close
`G2-NOT-LANDED`. Gate line verbatim: `Gate: image size must be ≤ BOOT size else STOP — do not flash.`

Next GO would require, in one fresh same session:
positive `heimdall detect`, print-pit rc 0 fresh capture
`heimdall print-pit > tmp/phase-flash-pit.txt`, parser
`python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` rc 0, stated `F`
next to `parsed_int`, proving `BOOT_bytes ≥ img_size`. None executed here.

## 5. Harness / seed / cleanup

- `scripts/test-pitgate54.py` (stdlib only, `nice -n 10` ≤60s):
  asserts audit tokens — `BOOT-SIZE-NOT-FOUND`, `67108864`, `16384`,
  `APPLICABLE-4096`, `1488896`, `1517568`, `1533952`, `1542144`,
  `1564672`, `parsed_int`, `BOOT_bytes = parsed_int × F`, `F = 4096`,
  `PIT-BOOT-OVERSIZE`, `SPEC-CURRENT`,
  `897e79cd00d160359fec77611728cadb8a8714a5`, `897e79c`, `897e79cd`,
  `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`, `f48f69e`, `f48f69ed`,
  `48c32e66559a0783056b7e75e84bec406b473792`, `48c32e6`, `48c32e66`,
  `7564aa7ec437ca04f751583c3fcf84a77c224c98`, `7564aa7`, `7564aa7e`,
  `451ba728982b6820e2fc14e4eb093ed23d8ac89c`, `451ba72`,
  `7dade916729b866e0e002ee50d21e131d666a44c`, `7dade91`,
  `24345ae1435fedf1264af37af4244d9eeec4c22a`, `24345ae`,
  `STATUS220-AUDIT.md`, `STATUS219-AUDIT.md`, `ABSENT`, `PRESENT`,
  `DEVSESS56-AUDIT.md`,
  `STOCKSESS58-AUDIT.md`, `PITGATE53-AUDIT.md`,
  full parser sha
  `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`,
  `size=389`, `mtime_ns=1797012606081462440`, `measured-dump-governs`, `exit 2`, `389B`,
  `Gate: image size must be ≤ BOOT size else STOP — do not flash.` — plus live checks:
  dump stat size 389 + 0 `Entry #`, parser rc2 verbatim stdout/stderr,
  parser sha256 match vs PITPARSE5 token, `out/` stat sizes for the 8
  candidates above, `16384 × 4096 = 67108864` arithmetic.
  Scratch only `tmp/phase-pitgate54/`, self-cleaned every exit.
- Seed `--seed`: copies audit into `tmp/phase-pitgate54/`, flips token
  `67108864` → `67108865` in the copy, runs same asserts against copy
  → FAIL rc1 expected; production audit untouched. Seed also flips the
  BOOT size token in a tmp dump copy: copies live dump to
  `tmp/phase-pitgate54/seed-dump.txt` and appends a BOOT entry
  (`Partition Block Count: 16384` before `Partition Name: BOOT`);
  parser on flipped copy rc=0
  (`BOOT raw_token=16384 parsed_int=16384`) — differs from live rc2.
  State rc: flipped rc0 vs live rc2 differ, as required (parser rc differs).
- Logs: `logs/phase-pitgate54-live.log`,
  `logs/phase-pitgate54-harness.log` (PASS rc0),
  `logs/phase-pitgate54-seed.log` (FAIL rc1 expected), plus
  post-cleanup reruns (`logs/phase-pitgate54-harness-postclean.log`,
  `logs/phase-pitgate54-seed-postclean.log`) and
  `logs/phase-pitgate54-cleanup.log` (scratch absent).

Deliverables only: this audit (`PITGATE54-AUDIT.md`),
`scripts/test-pitgate54.py`, `logs/phase-pitgate54-*.log`.
