# PITGATE47-AUDIT — PIT dump gate refresh (report only, static)

Lane PITGATE47. Report only: NO device ops, NO heimdall execution, NO flash,
NO builds, NO emulation/QEMU ever in this lane. Python harness only
(`nice -n 10`, ≤60s); `scripts/pit-parse.py` run on existing dump file only.
Scratch ONLY `tmp/phase-pitgate47/`, removed and verified absent at end.
Git read-only only.

Sources read: `PITGATE46-AUDIT.md` (dump 389B rc2 `BOOT-SIZE-NOT-FOUND`, STOP MATCH),
`DEVSESS49-AUDIT.md` (`SPEC-CURRENT`),
`STOCKSESS51-AUDIT.md` (`SPEC-CURRENT` @`22f5a8287764be60913a0e1199ef5286bfdf9cb9`, short `22f5a82`),
`STATUS202-AUDIT.md` sibling snapshot-or-absent (below),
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
(via `nice -n 10` in `logs/phase-pitgate47-live.log`)

```text
rc=2
stdout='BOOT-SIZE-NOT-FOUND\n'
stderr='BOOT-SIZE-NOT-FOUND\n'
```

Exit-2 contract (`PITGATE46-AUDIT.md` §1, `DEVSESS49-AUDIT.md` row 13):
`BOOT-SIZE-NOT-FOUND`, exit 2, no `parsed_int`. `parsed_int` semantics
unchanged: parser performs no multiplication and no unit conversion;
success would print `BOOT raw_token={raw_tok} parsed_int={value}` and
the operator states `BOOT_bytes = parsed_int × F` with `F` stated from
the raw BOOT entry unit before any ≤ compare. No `parsed_int` here →
`F` unknown, `BOOT_bytes` unknown → STOP. Eyeball of raw junk for report
does not unlock a flash GO. Dump unchanged vs PITGATE46/DEVSESS49:
same `size=389`, same `mtime_ns=1797012606081462440`, same 0 `Entry #`.

## 2. Parser sha

Live `scripts/pit-parse.py` sha256 (6666 B):

```text
d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572
```

Token shorthand `d3ed18c8…271b572`.

- vs `PITPARSE5-AUDIT.md`: full sha quoted there is byte-identical
  to live sha above → MATCH (count 1 for the full sha string in
  PITPARSE5 this lane, `logs/phase-pitgate47-live.log`).

## 3. Sibling snapshot-or-absent

- `STATUS202-AUDIT.md` ABSENT at live probe in this lane
  (`logs/phase-pitgate47-live.log`). Snapshot-or-absent: ABSENT here;
  PRESENT only if a later probe finds it landed (harness prints snapshot-only).
  Snapshot only, folds no gate flip.
- `DEVSESS49-AUDIT.md` PRESENT at live probe in this lane
  (`logs/phase-pitgate47-live.log`). Snapshot-or-absent: PRESENT here;
  ABSENT only if gone at later probe; PRESENT here.
- `STOCKSESS51-AUDIT.md` PRESENT at live probe in this lane
  (`logs/phase-pitgate47-live.log`). Snapshot-or-absent: PRESENT here;
  ABSENT only if gone at later probe; PRESENT here.
- `PITGATE46-AUDIT.md` PRESENT at live probe in this lane
  (`logs/phase-pitgate47-live.log`). Snapshot-or-absent: PRESENT here;
  ABSENT only if gone at later probe; PRESENT here.
- `DEVSESS49-AUDIT.md` gate tokens live: verdict `SPEC-CURRENT` at HEAD
  `78804753edcc5090b748c4ad85ee2f88d1893a62` (`7880475`),
  `BOOT_bytes = parsed_int × F`, `F = 4096` `APPLICABLE-4096`,
  `16384 × 4096 = 67108864` B, `PIT-BOOT-OVERSIZE`, exit 2 contract.
  Prior retained `2651c077c5e64a976ab8f81b47167e13b2d0c94b` (`2651c07`),
  `052739acc5e0033be362b0cd9f55ceedf240a307` (`052739a`),
  `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (`1e2bc1a`),
  `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (`c4c2eed`),
  `efb36023bb45727d245b83479d39736c3a5250cd` (`efb3602`),
  `3e1bd6fa3311565dfdea996cb86f5771c17e11ce` (`3e1bd6f`),
  `02b8b911b30f575552769d24127ce2cc0b00c618` (`02b8b91`).
  Spec-current ≠ dump landed ≠ flash GO.
- `STOCKSESS51-AUDIT.md` gate tokens: verdict `SPEC-CURRENT` at
  HEAD `22f5a8287764be60913a0e1199ef5286bfdf9cb9` (`22f5a82`),
  `≤ BOOT` gates preserved (bisect img `1517568` B
  must be ≤ BOOT size else STOP). Prior retained
  `5a9f9a653b970576cb4b732a6039686bdcc1090d` (`5a9f9a6`),
  `1da7ca692e6807399931b205906b8fea4625cb73` (`1da7ca6`),
  `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` (`e28abd0`),
  `052739acc5e0033be362b0cd9f55ceedf240a307` (`052739a`),
  `2651c077c5e64a976ab8f81b47167e13b2d0c94b` (`2651c07`),
  `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (`1e2bc1a`),
  `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (`c4c2eed`),
  `efb36023bb45727d245b83479d39736c3a5250cd` (`efb3602`),
  `90108f5aabf8acbd276bb27956e3c9510a58f085` (`90108f5`),
  `02b8b911b30f575552769d24127ce2cc0b00c618` (`02b8b91`),
  `a054e7cbd894af1e6326720647ec171a6dc00c55` (`a054e7c`),
  `168450908fcc009dd38e9354535186e448ae90c5` (`1684509`).
  Stock-spec-current ≠ PIT dump landed ≠ flash GO.
- `PITGATE46-AUDIT.md` agrees: dump 389B rc2 `BOOT-SIZE-NOT-FOUND`,
  STOP all, web `67108864` clears arithmetically but
  measured-dump-governs.

Live git HEAD (read-only snapshot, this lane): `22f5a8287764be60913a0e1199ef5286bfdf9cb9` (`22f5a82`) — concurrent sibling commits may advance HEAD; snapshot only, no gate token asserted on it beyond snapshot.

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

Web BOOT: `16384 × 4096 = 67108864` B (`APPLICABLE-4096`, DEVSESS49 row 16).
Arithmetic: `67108864 ≥ 1564672 ≥ 1542144 ≥ 1533952 ≥ 1517568 ≥ 1488896`
— web value clears every candidate size-only. Measured-dump-governs:
web PIT is not a device dump; a web/size-GO value never substitutes for
a same-session measured dump. Live measured dump = 389B junk above →
`BOOT_bytes` unknown.

GO/STOP table restated from `PITGATE46-AUDIT.md` §4 (`GO*` = size-GO only;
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

- `scripts/test-pitgate47.py` (stdlib only, `nice -n 10` ≤60s):
  asserts audit tokens — `BOOT-SIZE-NOT-FOUND`, `67108864`, `16384`,
  `APPLICABLE-4096`, `1488896`, `1517568`, `1533952`, `1542144`,
  `1564672`, `parsed_int`, `BOOT_bytes = parsed_int × F`,
  `PIT-BOOT-OVERSIZE`, `SPEC-CURRENT`,
  `22f5a8287764be60913a0e1199ef5286bfdf9cb9`, `22f5a82`,
  `1da7ca692e6807399931b205906b8fea4625cb73`, `1da7ca6`,
  `5a9f9a653b970576cb4b732a6039686bdcc1090d`, `5a9f9a6`,
  `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2`, `83b26d7`,
  `78804753edcc5090b748c4ad85ee2f88d1893a62`, `7880475`,
  `e28abd0a2b9e58a7cf0b262728c19a219999fe2e`, `e28abd0`,
  `052739acc5e0033be362b0cd9f55ceedf240a307`, `052739a`,
  `2651c077c5e64a976ab8f81b47167e13b2d0c94b`, `2651c07`,
  `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`, `1e2bc1a`,
  `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`, `c4c2eed`,
  `efb36023bb45727d245b83479d39736c3a5250cd`, `efb3602`,
  `90108f5aabf8acbd276bb27956e3c9510a58f085`, `90108f5`,
  `02b8b911b30f575552769d24127ce2cc0b00c618`, `02b8b91`,
  `a054e7cbd894af1e6326720647ec171a6dc00c55`, `a054e7c`,
  `168450908fcc009dd38e9354535186e448ae90c5`, `1684509`,
  `3e1bd6fa3311565dfdea996cb86f5771c17e11ce`, `3e1bd6f`,
  `STATUS202-AUDIT.md`, `ABSENT`, `PRESENT`,
  `DEVSESS49-AUDIT.md`,
  `STOCKSESS51-AUDIT.md`, `PITGATE46-AUDIT.md`,
  full parser sha
  `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`,
  `size=389`, `mtime_ns=1797012606081462440`, `measured-dump-governs`, `exit 2`, `389B`,
  `Gate: image size must be ≤ BOOT size else STOP — do not flash.` — plus live checks:
  dump stat size 389 + 0 `Entry #`, parser rc2 verbatim stdout/stderr,
  parser sha256 match vs PITPARSE5 token, `out/` stat sizes for the 8
  candidates above, `16384 × 4096 = 67108864` arithmetic.
  Scratch only `tmp/phase-pitgate47/`, self-cleaned every exit.
- Seed `--seed`: copies audit into `tmp/phase-pitgate47/`, flips token
  `67108864` → `67108865` in the copy, runs same asserts against copy
  → FAIL rc1 expected; production audit untouched. Seed also flips the
  BOOT size token in a tmp dump copy: copies live dump to
  `tmp/phase-pitgate47/seed-dump.txt` and appends a BOOT entry
  (`Partition Block Count: 16384` before `Partition Name: BOOT`);
  parser on flipped copy rc=0
  (`BOOT raw_token=16384 parsed_int=16384`) — differs from live rc2.
  State rc: flipped rc0 vs live rc2 differ, as required (parser rc differs).
- Logs: `logs/phase-pitgate47-live.log`,
  `logs/phase-pitgate47-harness.log` (PASS rc0),
  `logs/phase-pitgate47-seed.log` (FAIL rc1 expected), plus
  post-cleanup reruns (`logs/phase-pitgate47-harness-postclean.log`,
  `logs/phase-pitgate47-seed-postclean.log`) and
  `logs/phase-pitgate47-cleanup.log` (scratch absent).

Deliverables only: this audit (`PITGATE47-AUDIT.md`),
`scripts/test-pitgate47.py`, `logs/phase-pitgate47-*.log`.
