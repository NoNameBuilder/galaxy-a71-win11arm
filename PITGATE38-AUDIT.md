# PITGATE38-AUDIT — PIT dump gate refresh (report only, static)

Lane PITGATE38. Report only: NO device ops, NO heimdall execution, NO flash,
NO builds, NO emulation/QEMU in this lane. Python harness only
(`nice -n 10`, ≤60s); `scripts/pit-parse.py` run on existing dump file only.
Scratch ONLY `tmp/phase-pitgate38/`, removed and verified absent at end.
Git read-only only.

Sources read: `PITGATE37-AUDIT.md` (dump 389B rc2 `BOOT-SIZE-NOT-FOUND`, STOP MATCH),
`DEVSESS40-AUDIT.md` (`SPEC-CURRENT` @`cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502`, short `cc7d3b7`),
`STOCKSESS41-AUDIT.md` (`SPEC-CURRENT` @`665422da681519d4ce2d3dd39496efdf21e08213`, short `665422d`),
`STATUS178-AUDIT.md` sibling snapshot-or-absent (below),
`scripts/pit-parse.py`, `PITPARSE5-AUDIT.md` §sha.

## Verdict in one line

Flash STOP unchanged: live dump is still 389B junk, parser rc2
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
(via `nice -n 10` in `logs/phase-pitgate38-live.log`)

```text
rc=2
stdout='BOOT-SIZE-NOT-FOUND\n'
stderr='BOOT-SIZE-NOT-FOUND\n'
```

Exit-2 contract (`PITGATE37-AUDIT.md` §1, `DEVSESS40-AUDIT.md` row 13):
`BOOT-SIZE-NOT-FOUND`, exit 2, no `parsed_int`. `parsed_int` semantics
unchanged: parser performs no multiplication and no unit conversion;
success would print `BOOT raw_token={raw_tok} parsed_int={value}` and
the operator states `BOOT_bytes = parsed_int × F` with `F` stated from
the raw BOOT entry unit before any ≤ compare. No `parsed_int` here →
`F` unknown, `BOOT_bytes` unknown → STOP. Eyeball of raw junk for report
does not unlock a flash GO. Dump unchanged vs PITGATE37/DEVSESS40:
same `size=389`, same `mtime_ns=1797012606081462440`, same 0 `Entry #`.

## 2. Parser sha

Live `scripts/pit-parse.py` sha256 (6666 B):

```text
d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572
```

Token shorthand `d3ed18c8…271b572`.

- vs `PITPARSE5-AUDIT.md`: full sha quoted there is byte-identical
  to live sha above → MATCH (count 1 for the full sha string in
  PITPARSE5 this lane, `logs/phase-pitgate38-live.log`).

## 3. Sibling snapshot-or-absent

- `STATUS178-AUDIT.md` snapshot-or-absent: PRESENT at live probe
  (`logs/phase-pitgate38-live.log`, 53482 B at that probe). Snapshot-or-absent both stated:
  PRESENT here; ABSENT only if a later probe finds the file gone
  (harness prints snapshot-only). Snapshot only, folds no gate flip.
  STATUS178 snapshot HEAD was `665422da681519d4ce2d3dd39496efdf21e08213`
  (`665422d`); its token form as found includes that full SHA.
- `DEVSESS40-AUDIT.md` PRESENT at live probe in this lane
  (`logs/phase-pitgate38-live.log`). Snapshot-or-absent: PRESENT here;
  ABSENT only if a later probe finds it gone (harness prints snapshot-only).
- `STOCKSESS41-AUDIT.md` PRESENT at live probe in this lane
  (`logs/phase-pitgate38-live.log`). Snapshot-or-absent: PRESENT here;
  ABSENT only if a later probe finds it gone (harness prints snapshot-only).
- `PITGATE37-AUDIT.md` PRESENT at live probe in this lane
  (`logs/phase-pitgate38-live.log`). Snapshot-or-absent: PRESENT here;
  ABSENT only if a later probe finds it gone (harness prints snapshot-only).
- `DEVSESS40-AUDIT.md` gate tokens live: verdict `SPEC-CURRENT` at HEAD
  `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` (`cc7d3b7`),
  `BOOT_bytes = parsed_int × F`, `F = 4096` `APPLICABLE-4096`,
  `16384 × 4096 = 67108864` B, `PIT-BOOT-OVERSIZE`, exit 2 contract.
  Prior retained `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` (`feb60d1`, DEVSESS39),
  `0a1a50d0490fe816f3232a587f84af70e4927d56` (`0a1a50d`, DEVSESS38).
  Spec-current ≠ dump landed ≠ flash GO.
- `STOCKSESS41-AUDIT.md` gate tokens: verdict `SPEC-CURRENT` at
  HEAD `665422da681519d4ce2d3dd39496efdf21e08213` (`665422d`),
  `≤ BOOT` gates preserved (bisect img `1517568` B
  must be ≤ BOOT size else STOP). Prior retained
  `264f7b626ea32d810e3d61b95503499060a5b7e9` (`264f7b6`, STOCKSESS40),
  `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` (`cc7d3b7`),
  `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` (`f84f38c`),
  `0a1a50d0490fe816f3232a587f84af70e4927d56` (`0a1a50d`).
  Stock-spec-current ≠ PIT dump landed ≠ flash GO.
- `PITGATE37-AUDIT.md` agrees: dump 389B rc2 `BOOT-SIZE-NOT-FOUND`,
  STOP all, web `67108864` clears arithmetically but
  measured-dump-governs.

Live git HEAD (read-only snapshot, this lane): `6fcbe888d16a76a77953317f0918697dbc47a608` (`6fcbe88`) — concurrent sibling commits advance HEAD; snapshot only, no gate token asserted on it.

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

Web BOOT: `16384 × 4096 = 67108864` B (`APPLICABLE-4096`, DEVSESS40 row 16).
Arithmetic: `67108864 ≥ 1564672 ≥ 1542144 ≥ 1533952 ≥ 1517568 ≥ 1488896`
— web value clears every candidate size-only. Measured-dump-governs:
web PIT is not a device dump; a web/size-GO value never substitutes for
a same-session measured dump. Live measured dump = 389B junk above →
`BOOT_bytes` unknown.

GO/STOP table restated from `PITGATE37-AUDIT.md` §4 (`GO*` = size-GO only;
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

- `scripts/test-pitgate38.py` (stdlib only, `nice -n 10` ≤60s):
  asserts audit tokens — `BOOT-SIZE-NOT-FOUND`, `67108864`, `16384`,
  `APPLICABLE-4096`, `1488896`, `1517568`, `1533952`, `1542144`,
  `1564672`, `parsed_int`, `BOOT_bytes = parsed_int × F`,
  `PIT-BOOT-OVERSIZE`, `SPEC-CURRENT`,
  `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502`, `cc7d3b7`,
  `665422da681519d4ce2d3dd39496efdf21e08213`, `665422d`,
  `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b`, `feb60d1`,
  `264f7b626ea32d810e3d61b95503499060a5b7e9`, `264f7b6`,
  `0a1a50d0490fe816f3232a587f84af70e4927d56`, `0a1a50d`,
  `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`, `f84f38c`,
  `6fcbe888d16a76a77953317f0918697dbc47a608`, `6fcbe88`,
  `STATUS178-AUDIT.md`, `ABSENT`, `PRESENT`,
  `DEVSESS40-AUDIT.md`,
  `STOCKSESS41-AUDIT.md`, `PITGATE37-AUDIT.md`,
  full parser sha
  `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`,
  `size=389`, `mtime_ns=1797012606081462440`, `measured-dump-governs`, `exit 2`, `389B` — plus live checks:
  dump stat size 389 + 0 `Entry #`, parser rc2 verbatim stdout/stderr,
  parser sha256 match vs PITPARSE5 token, `out/` stat sizes for the 8
  candidates above, `16384 × 4096 = 67108864` arithmetic.
  Scratch only `tmp/phase-pitgate38/`, self-cleaned every exit.
- Seed `--seed`: copies audit into `tmp/phase-pitgate38/`, flips token
  `67108864` → `67108865` in the copy, runs same asserts against copy
  → FAIL rc1 expected; production audit untouched. Seed also flips the
  BOOT size token in a tmp dump copy: copies live dump to
  `tmp/phase-pitgate38/seed-dump.txt` and appends a BOOT entry
  (`Partition Block Count: 16384` before `Partition Name: BOOT`);
  parser on flipped copy rc=0
  (`BOOT raw_token=16384 parsed_int=16384`) — differs from live rc2.
  State rc: flipped rc0 vs live rc2 differ, as required (parser rc differs).
- Logs: `logs/phase-pitgate38-live.log`,
  `logs/phase-pitgate38-harness.log` (PASS rc0),
  `logs/phase-pitgate38-seed.log` (FAIL rc1 expected), plus
  post-cleanup reruns (`logs/phase-pitgate38-harness-postclean.log`,
  `logs/phase-pitgate38-seed-postclean.log`) and
  `logs/phase-pitgate38-cleanup.log` (scratch absent).

Deliverables only: this audit (`PITGATE38-AUDIT.md`),
`scripts/test-pitgate38.py`, `logs/phase-pitgate38-*.log`.
