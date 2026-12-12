# FUZZFIX33-AUDIT — fixes for FUZZ33 groups G1–G4

Caps: LIGHT only, `nice -n 10`, fuzz wall ≤45s, per-case 2s except
25 valid-chain/expected-pass cases at a stated 10s timeout, NO
emulation/QEMU/builds/real ISO or images, children only on scratch
copies, real `out/` never written. Scratch only
`tmp/phase-fuzzfix33/` (removed post-run; verified absent below).
Pre-fix detail: FUZZ33-AUDIT.md. Target only:
`scripts/rehearse-winpe-deploy.py`.

Start sha256 `32f918bee2ecbd1b348bcda61a674ae1a59a2acaed305f400dca62e1c9e89d3a`
(= FUZZFIX10 end sha), end sha256
`e593f2d6e1f0800472f023a36535d2a857983a436b724cfe92516375b02edcc0`.
Child end shas (live): make-gpt
`8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff`,
deploy `b7f676dfbbcf8ed57da80f22c042e042a381b60f3b72e3236049f59c0363be7b`,
push `0a1a38acd711c1026efe29be7c0b598af44e97217c8701871b3a8b9b6a83b9b8`,
prodimg `24ad2d4334c9c62850addd8477e066d7db62b2aa0c3c913211a6b1219690abb7`.
Push differed from its start sha (`b3de2539b38b3cedf7144b77d2742c24c320f9b9cf35ded8de379d3427f055ca`)
by external edit during this lane (not a lane fix; rerun and
rehearse1 baselines passed against the end sha).
Real `out/` sentinel `out/Mu-a71-boot15-fd15.img`
`d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed`
unchanged start→pre-fix run→rerun.

## Fixes (all in `scripts/rehearse-winpe-deploy.py`)

- F1 `expanduser` before try → clean step0 refuse. Wrap
  `Path(a.workdir).expanduser().resolve()` in try/except returning
  rc1 `REHEARSAL-FAIL step0 rc=1 workdir refused: {a.workdir!r} ({e})`
  (lines 129–133), mirroring FUZZFIX10 mkdir/load-in-try. `~nosuchuser33/x`
  now: `REHEARSAL-FAIL step0 rc=1 workdir refused: '~nosuchuser33/x' (Could not determine home directory.)`
- F2 col0 PASS-token spoof → refuse/escape. Resolved workdirs
  containing line-break chars (`\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029`)
  refuse pre-creation (line 137, condition line 141) and the refuse
  line prints `{workdir!r}` so the raw break cannot forge a line
  (lines 142–143). GPT `ENTRY` names print unicode-escaped
  (`name.encode('unicode_escape','backslashreplace').decode('ascii',...)`,
  line 217), so an entry named `ESP\nREHEARSAL-PASS steps=5` prints
  `ESP\nREHEARSAL-PASS steps=5` as literal `\n` text, never col0.
- F3 surrogate child traceback → child encoding hardened. `run()`
  passes `errors="backslashreplace"` to `subprocess.run` and
  `PYTHONIOENCODING=utf-8:backslashreplace` in the child env
  (lines 64–66; `os` import line 22). make-gpt and siblings then
  print surrogate paths escaped instead of dying with a quoted
  `UnicodeEncodeError`; fresh surrogate-inside chains PASS clean
  (minimize G3 post-fix rc0, no Traceback) — hardening, no
  intended-behavior change for normal paths.
- F4 preseeded `disk.img` link escapes → refuse before any write.
  When `os.path.lexists(image)`: a symlink resolving outside
  `--workdir`, or `st_nlink > 1` (hardlink/inode shared), fails at
  step1 before make-gpt/deploy can touch the outside target
  (lines 153–160; broken symlink included via `lexists`, closing
  the `exists()==False` create-outside path). Same guard for a
  preseeded `disk.img.bak-gpt` at step2 (lines 179–186). Symlinks
  resolving inside the workdir and ordinary fresh/preseeded
  regular files are unchanged.

## Verification

Minimized repros (`logs/phase-fuzzfix33-minimize.log` pre-fix →
`logs/phase-fuzzfix33-verify.log` post-fix): G1 tilde-nosuch rc1
no Traceback; G2 newline-out / newline-inside-corrupt /
evil-entry-name rc1 with zero col0 `REHEARSAL-PASS` lines; G3
surrogate-inside rc0 `REHEARSAL-PASS steps=5` no Traceback; G4
symlink/hardlink `outside_region_changed=False`, broken-link
`outside_target_created=False`, all rc1 clean step1 refuses.

Same-seed rerun (`logs/phase-fuzzfix33-rerun.log`, seed 20261245):

```
seed 20261245
cases=139 violations=0 wall_s=38.7
rc_dist={'1': 115, '0': 24}
violations_by_group={}
out_sentinel_before=d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed after=d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed match=True
max_case_s=1.633
real_scratch_exists_at_end=False
VERDICT NONE-FOUND
```

Pre-fix (`logs/phase-fuzzfix33-run.log`): `cases=139 violations=10
wall_s=38.4`, `VERDICT VIOLATIONS-FOUND` (G1×1, G2×5, G3×1, G4×3).

Baselines (`logs/phase-fuzzfix33-baseline-rehearse1.log`):
`scripts/test-rehearse1.py` PASS — `CHECKS 30 FAILURES 0`,
`HARNESS-PASS`; fresh chain twice `REHEARSAL-PASS steps=5` rc0
with 5-step tokens and unchanged entry hash
`15604720fdd3302374f782443dfc13d8af26c19443710604b5fae77e64971244`
(ESP [34,262177], userdata [262178,458785], pe [458786,2097117]).

Harness `scripts/test-fuzzfix33.py`: validates this audit +
FUZZ33-AUDIT + phase logs; live spots — real-script workdir
under `ROOT/out/` refuses rc1 no Traceback creating nothing;
copyroot with deploy child missing → clean
`REHEARSAL-FAIL step0` rc1 no Traceback (loader import guard);
complete copyroot
fresh chain rc0 `REHEARSAL-PASS steps=5` (wall printed);
`--seed` flipped tmp copy must FAIL rc1; default PASS requires
`tmp/phase-fuzzfix33/` absent post-cleanup (harness removes its
own spot scratch and verifies).

## Cleanup / limits

`tmp/phase-fuzzfix33/` removed and verified absent;
`tmp/phase-rehearse1/` absent after baselines. Broken-pipe on
closed stdout stays out of scope (no claim; not in FUZZ33 case
classes). Lying-zero-exit children remain out of contract as
stated in FUZZ33-AUDIT. No other files changed by this lane.
