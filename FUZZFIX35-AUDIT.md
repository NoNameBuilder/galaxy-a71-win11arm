# FUZZFIX35-AUDIT — fix FUZZ35 bugs in `scripts/rehearse-flash.py`

Caps: LIGHT only, `nice -n 10`, per-case ≤2s, rerun wall ≤45s,
NO EMULATION/QEMU, NO builds/devices, NO real heimdall (stub flash
0 throughout), synthetic PITs/imgs scratch only. Scratch only
`tmp/phase-fuzzfix35/`, removed post-run (see Harness).
Deliverables only: `FUZZ35-AUDIT.md`, this file,
`scripts/test-fuzzfix35.py`, `logs/phase-fuzzfix35-*.log`, fixed
`scripts/rehearse-flash.py`.

## Targets, pre/post shas, contract

- Pre-fix `scripts/rehearse-flash.py` `52a994d9343713030477e2a221f1fcaa620c4e7ec549419df392f3bef0d48e3d`
- Post-fix `scripts/rehearse-flash.py` `0b030ad4126a40421351c545388e6deb3919692051780372c7ff726958de6999`
- `scripts/pit-parse.py` (unchanged) `b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930`
- `scripts/flash-plan.py` (unchanged) `0009fe0fd5af7351ead7ff1e3615581c4628a96b1ca0defc4234d7aa0bd4a034`
- `scripts/flash-a71-boot.sh` (unchanged) `12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5`
- Real img spots unchanged: boot15
  `d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed`,
  boot16 `daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a`,
  bisect `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82`.

Oracle quoted: `Exit: 0 REHEARSAL-PASS, 1 REHEARSAL-FAIL / REFUSE (clean, no traceback)`.
Gate-agreement unsafe direction = rehearsal PASS when parser /
flash-plan refuse or PIT value ≠16384 (see FUZZ35-AUDIT.md).

## Fixes per group (minimal, `scripts/rehearse-flash.py` 222→254 lines)

- F1 GATE-DIVERGE false PASS (B18/B19/B21/B22, 4 cases): leg2
  substring checks replaced with anchored exact-line regexes
  `^BOOT_bytes=parsed_int\*4096=67108864$` and
  `^PIT-GO BOOT_bytes=67108864 img=\d+$` (multiline `(?m)`).
  Prefix (`671088640`) and echoed-forgery (same line as
  `Block Count:` token, not anchored line start) no longer pass.
- F2 TRACEBACK surrogate workdir (A45, 1 case): outer handler
  widened `except (OSError, UnicodeError, ValueError, RuntimeError)`
  and early `workdir.resolve()` / `is_file()` guarded with the same
  tuple → clean `REFUSE rc1`, no Traceback.
- F3 ESCAPE inner symlink/hardlink (A75/A77-A86, 11 cases): new
  `_bad_link(p)` helper (symlink, or regular file `st_nlink > 1`)
  checked at every write point before writing: `bin`, stub,
  `stub.log`, `pit.txt`, `junk-pit.txt`, `flipped` dir + flipped
  copy. Refuse rc1 before following the link outside workdir.
- F4 ESCAPE stub shell injection (A59/A60, 2 cases): stub template
  `LOG="__LOG__"` → `LOG=__LOG__` with `shlex.quote(str(stublog))`
  substitution, so `$(...)`/backtick/`$HOME` in workdir segments
  stay literal single-quoted text. Dollar/backtick workdirs now
  PASS legitimately with no `pwned` sentinel created.

No other behavior changed: legs/stub/exit contract, `--help` rc0,
preseeded-stub reuse (seed mechanism for FLASHREHEARSE1), stub
`kind=flash` still 0.

## Rerun, same seed (`logs/phase-fuzzfix35-rerun.log`)

seed 20261247, same fuzzer/cases/oracle. Pre-fix was
`logs/phase-fuzzfix35-run.log` (`VERDICT VIOLATIONS-FOUND`):

```
FUZZ35 seed=20261247 cases=141 groupA=87 groupB=45 groupC=9 violations_total=0 violating_cases=0 stub_flash_total=0 wall_s=32.5
violations_by_kind none
img_hash_spots_unchanged=1 scripts_unchanged=1
VERDICT NONE-FOUND
max_case_s=0.58 gate_agree=45 gate_disagree=0 (of 45)
```

Former violators now clean: B18/B19/B21/B22 rc1 leg2 FAIL (parser
values 163840/1638400/1000 no longer PASS), A45 surrogate-workdir
rc1 clean REFUSE no Traceback, A59/A60 injection workdirs PASS
rc0 with pwn sentinel absent, A75/A77-A86 symlink/hardlink cases
rc1 REFUSE with sentinel snapshots unchanged. Counts token:
`cases=141 violations_total=0 stub_flash_total=0 wall_s=32.5`.

## Baselines verbatim (fixed script)

- FLASHREHEARSE1 (`scripts/test-flashrehearse1.py`,
  `logs/phase-fuzzfix35-baseline-flashrehearse1.log`): legs1-5
  live `REHEARSAL-PASS legs=5 stub_printpit=1 stub_detect=1 stub_flash=0 stub_other=0`;
  `RESULT PASS: 0 failure(s), 16 checks` (outside-tmp refuse rc1
  not-created, missing-img rc1 clean, img+script shas untouched).
- FLASHREHEARSE1 `--seed` (`logs/phase-fuzzfix35-baseline-flashrehearse1-seed.log`):
  stub token flipped 16384→16385 in tmp copy → `REHEARSAL-FAIL leg2`
  rc1, `BOOT_bytes=67112960` seen, no Traceback, stub flash still 0;
  `RESULT FAIL (seed): 0 harness failure(s), 10 checks - expected (seeded rehearsal failure detected)`.
- FUZZFIX15 flash-script agreement spot (`scripts/test-fuzzfix15.py`,
  `logs/phase-fuzzfix35-baseline-fuzzfix15.log`): junk-pit rc2
  `REFUSE rc2` stub flash 0, boot16 dry-pass `KNOWN MATCH` rc0,
  flash-plan `table_match=true` agrees; ends `PASS`.

## Harness

`scripts/test-fuzzfix35.py`: validates FUZZ35-AUDIT.md +
FUZZFIX35-AUDIT.md tokens and the phase-fuzzfix35 logs; live spots —
valid-PIT rehearsal rc0 `REHEARSAL-PASS` + `stub_flash=0` token with
measured wall, junk389-PIT rehearsal clean FAIL rc1 leg2 (no
Traceback, no PASS, stub flash 0), parser-agreement spot
(`pit-parse` valid rc0 `parsed_int=16384` + junk rc2, flash-plan
boot16 `table_match=true`); `--seed` flips tokens in tmp copies
(audit counts token + live stub BOOT token 16384→16385), rerun must
FAIL rc1 — exits 1 by design (`logs/phase-fuzzfix35-seed.log`);
default run requires scratch absent and PASSes post-cleanup
(`logs/phase-fuzzfix35-harness-postclean.log`). Scratch
`tmp/phase-fuzzfix35/` removed and verified absent at lane end.

New sha token: `0b030ad4126a40421351c545388e6deb3919692051780372c7ff726958de6999`.
