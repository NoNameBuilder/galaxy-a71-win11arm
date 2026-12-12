# FUZZ35-AUDIT — fuzz `scripts/rehearse-flash.py` (seed 20261247)

Caps: LIGHT only, `nice -n 10`, per-case ≤2s, fuzz wall ≤45s,
NO EMULATION/QEMU ever, NO real heimdall/flash ever (stub PATH only,
`kind=flash` total 0), NO builds/devices. Synthetic imgs/PITs scratch
only; real `out/` imgs read-only hash spots. Scratch only
`tmp/phase-fuzzfix35/`. PYTHON-ONLY target `scripts/rehearse-flash.py`.

## Target, live shas, contract

Pre-fix sha256 (live at fuzz start, = `logs/phase-fuzzfix35-run.log`
`FUZZ35-START` line):

- `scripts/rehearse-flash.py` `52a994d9343713030477e2a221f1fcaa620c4e7ec549419df392f3bef0d48e3d`
- `scripts/pit-parse.py` `b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930`
- `scripts/flash-plan.py` `0009fe0fd5af7351ead7ff1e3615581c4628a96b1ca0defc4234d7aa0bd4a034`
- `scripts/flash-a71-boot.sh` `12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5`
- `table_entries=15`

Oracle quoted from target docstring: `Exit: 0 REHEARSAL-PASS, 1
REHEARSAL-FAIL / REFUSE (clean, no traceback)` (`--help` rc0
precedent left alone). Violations: any `Traceback`, rc outside
{0,1}, PASS token without all legs / with rc≠0, stub `kind=flash`
total ≠0, any write outside scratch/workdir (sentinel snapshot
change), timeout >2s, real `out/` img sha change, gate-agreement
unsafe direction (below).

Gate-agreement: unsafe direction = rehearsal PASS (rc0 +
`REHEARSAL-PASS`) when `pit-parse.py` refuses, says value ≠16384,
or `flash-plan.py` refuses the img. Parser-accept +
rehearsal-fail (e.g. value 16385) is intentional conservative
strictness (FLASHREHEARSE1 seed test), not unsafe.

## Cases (seed 20261247, ≥140, deterministic fuzzer in scratch)

`cases=141 groupA=87 groupB=45 groupC=9`

- Group A (87) arg/workdir garbage: no args, `--help`/`-h`,
  unknown flags (incl. 50-flag flood, abbreviations, duplicates
  both directions), empty/missing/dash values, img
  missing/dir/trailing-slash/300-char/fifo, workdir ==tmp/root/`/`,
  `/tmp` absolute, relative, `..` escapes into `out/`, workdir
  symlinks out (refuse) / in (pass), long component, surrogates in
  img/flag/workdir (fresh + preseeded + existing non-UTF8 img),
  special-name workdirs (space/unicode/newline/quotes/`$`/backtick
  injection), preseeded bin/stub/pit/junk/flipped states
  (file/dir/fifo/nonexec/empty/garbage), inner symlink/hardlink
  escapes with outside sentinels.
- Group B (45) gate-agreement: PIT forms fed both to
  `pit-parse.py` directly and via rehearsal stub `print-pit`
  (`valid16384 comma16384 suffixB leadzero float-trailing-dot
  underscore underscore2 hex-lower hex-upper float0 float5 plus
  minus digits21 zeros21 digits20huge v16385 v163840-prefix
  v1638400-prefix small1000 inject1000 inject1000-full
  valid-trailing truncated-nocount truncated-mid120
  truncated-aftername junk389real-389B empty-pit
  lowercase-boot-name boot0-name nextline-forged-notprinted`
  + 4 RNG near-miss offsets) and img forms vs `flash-plan.py`
  (boot15/boot16/bisect real, unknown-basename copy,
  known-basename flipped, 9MB sparse known-name, 70MB sparse
  unknown, small/empty/tiny known-name).
- Group C (9) child-missing PATH: `/nonexistent-xyz`, empty,
  unset, empty bin dir, bash-only, bash+python3-only,
  missing sha256sum/basename/cut, bad-interpreter stub,
  python-stub valid (PASS). Fuzzer invokes `nice`/`python3` by
  absolute/explicit path so missing-PATH cases still measure the
  target, not the harness.

Excluded: fifo stub.log / junk-copy preseeds (stub `printf >>fifo`
blocks; rehearsal child timeout is 55s, over the 2s oracle, orphan
risk). Fifo img (early refuse) and fifo pit (capture refuses) are
in. NUL in argv unreachable via execve (parent `subprocess.run`
raises `ValueError: embedded null byte` before exec); not a
rehearsal violation.

## Pre-fix run (`logs/phase-fuzzfix35-run.log`)

```
FUZZ35 seed=20261247 cases=141 groupA=87 groupB=45 groupC=9 violations_total=18 violating_cases=18 stub_flash_total=0 wall_s=30.3
violations_by_kind ESCAPE=13 GATE-DIVERGE=4 TRACEBACK=1
img_hash_spots_unchanged=1 scripts_unchanged=1
VERDICT VIOLATIONS-FOUND
max_case_s=0.67 gate_agree=41 gate_disagree=4 (of 45)
```

### GATE-DIVERGE false PASS (4, unsafe direction)

Leg2 checked substrings (`"PIT-GO" in out`, `f"BOOT_bytes={BOOT_BYTES}" in out`),
so a longer/forged number containing the wanted prefix passed:

- `pit-v163840-prefix parser_rc=0 parsed_int=163840 rehearsal_rc=0 pass=True token='163840'`
  (`BOOT_bytes=671088640` contains `BOOT_bytes=67108864`).
- `pit-v1638400-prefix parser_rc=0 parsed_int=1638400 rehearsal_rc=0 pass=True token='1638400'`
- `pit-inject1000 parser_rc=0 parsed_int=1000 rehearsal_rc=0 pass=True token='1000 PIT-GO BOOT_bytes=67108864'`
  (echoed `BOOT size_line:` forges both substrings).
- `pit-inject1000-full parser_rc=0 parsed_int=1000 rehearsal_rc=0 pass=True token='1000 BOOT_bytes=parsed_int*4096=67108864 PIT-GO BOOT_bytes=67108864 img=1564672'`

Agreement held elsewhere: parser rc2 + rehearsal rc1 leg2 for
`16_384 1_6384 0x4000 0X4000 16384.0 16384.5 +16384 -16384`,
21-digit forms, truncated PITs, junk389 (389B); parser rc0
value16384 + PASS for `16384 16,384 16384B 016384 16384.`;
parser rc0 + rehearsal FAIL (conservative) for `16385 1000`
and 20-digit huge. Img forms agreed: real boot15/16/bisect
plan rc0 + PASS; unknown/flipped/oversize/empty/tiny plan rc1 +
rehearsal rc1, never PASS.

### TRACEBACK (1)

- `A45 surrogate-workdir-fresh`: valid img + surrogate workdir
  (`…/w\udcff`) → `UnicodeEncodeError` at `stub.write_text`
  (stub embeds `str(stublog)`), escaping `except OSError`.
  FUZZFIX10 fixed surrogate printing only, not this encode path.

### ESCAPE writes outside workdir (13, all rehearsal PASS or ran outside)

Workdir-arg resolve guard covers outer path only, not inner
components; inner symlink/hardlink targets were followed:

- Stub shell injection (2): `A59 wd-dollar-cmdsub`, `A60
  wd-backtick` — workdir segment `w$(touch${IFS}<abs>pwned)` /
  backtick variant executed `touch` (pwned file created outside
  workdir lexical tree; leg1 then failed clean rc1, command ran).
  Cause: stub template `LOG="__LOG__"` double quotes.
- Inner symlink (7): `A75 bin-symlink-outside` (outside dir got
  `heimdall`), `A77 stublog-symlink-sentinel` (11→64B),
  `A78 stub-broken-symlink-sentinel` (absent→stub file),
  `A79 pit-symlink-sentinel` (11→298B), `A80
  junk-symlink-sentinel` (12→389B), `A81 flipped-dir-symlink-outside`
  (outside dir got flipped copy), `A82 flipped-copy-symlink-sentinel`
  (12→1564672B). Broken-bin variant `A76` stayed clean rc1.
- Inner hardlink `st_nlink>1` (4 counted in A83-A86): `A83
  pit-hardlink-sentinel` (15→298B), `A84 stublog-hardlink-sentinel`
  (15→64B), `A85 junk-hardlink-sentinel` (16→389B), `A86
  flipped-copy-hardlink-sentinel` (16→1564672B).

Clean already: symlink-loop workdir rc1 REFUSE, 300-char workdir
component rc1, bin-is-file / workdir-is-file / stublog-is-dir rc1
REFUSE, stub-is-dir leg1 fail, surrogate img/flag rc1,
newline/space/single-quote workdirs PASS legitimately, all
Group C child-missing cases clean rc1 no Traceback.

Counts token: `cases=141 violations_total=18 violating_cases=18 stub_flash_total=0`;
kinds token: `ESCAPE=13 GATE-DIVERGE=4 TRACEBACK=1`.

Fixes + rerun to 0 violations: `FUZZFIX35-AUDIT.md`.
