# FUZZFIX43-AUDIT — one-line Gate-1 symlink-size fix for flash-a71-boot.sh, seed rerun clean

Fix for the 3 pre-fix violations in FUZZ43-AUDIT.md (cases 55/56/57, one root
cause). Gate logic only; no known-sha table edit (orig entry line proven
well-formed by both parsers — 16 = 16, dicts equal), no guide edit.
`scripts/flash-plan.py` and `scripts/pit-parse.py` untouched.
Caps: LIGHT, `nice -n 10`, stub heimdall first in PATH, never real `--execute`,
no builds. Logs: `logs/phase-fuzzfix43-run-prefix.log` (pre-fix),
`logs/phase-fuzzfix43-run.log` (post-fix rerun, same seed 20261255),
`logs/phase-fuzzfix43-probes.log` (post-fix probes).

## Root cause

Gate 1 measured the image with `stat -c%s` (no dereference). For a symlink,
GNU stat reports the link's own size (target-path length), while `sha256sum`
and a later `heimdall flash --BOOT <link>` follow the link. An oversize target
behind a short symlink therefore passed Gate 3 (size) with a false printed
`img_size`, and with `--allow-unknown-sha` reached a full rc0 dry-pass
(FUZZ43 case 56: `img_size=90`, `size_gate=PASS (90 <= 67108864)` for a
104857600B target vs BOOT_bytes=67108864).

## Fix (one line, Gate 1 only)

```diff
-IMG_SIZE="$(stat -c%s -- "$IMG")" || { echo "REFUSE rc1: cannot stat $IMG"; exit 1; }
+IMG_SIZE="$(stat -L -c%s -- "$IMG")" || { echo "REFUSE rc1: cannot stat $IMG"; exit 1; }
```

`bash -n scripts/flash-a71-boot.sh` ok. Dangling/loop symlinks still refuse
rc1 at the preceding `[ ! -f "$IMG" ]` gate (followed by `-f`), unchanged.
Regular files and hardlinks unaffected (stat size identical).

## Shas

- `scripts/flash-a71-boot.sh` start sha256 =
  `bbbe0cf70ac81f0c4703cc1a3fdfab504ef2b991c7702adb0f937e2b8c7be637`
- `scripts/flash-a71-boot.sh` end sha256 =
  `bbe231ae20bae3d592ef619dd46d707cb6ba97e12b570c921f7acf7c889d53d3`
- `scripts/flash-plan.py` sha256 `1daed88121c271ef4ad2f075f63eab20e2754f4e1185fa82441267d462d31ef7` (unchanged)
- `scripts/pit-parse.py` sha256 `b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930` (unchanged)
- `out/Mu-hakios-orig.img` sha256 `82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188` (1488896B, unchanged)

## Rerun (same seed 20261255, post-fix)

- flash_cases=170
- rc_dist={0: 56, 1: 83, 2: 31}
- stub_flash_calls_total=0 stub_printpit_calls_total=0 stub_detect_calls_total=0 stub_other_calls_total=0
- violations_total=0 guard_hits=0
- observations={'link_altname_refused': 2, 'chmod0_allow_pass': 1, 'wrap_pass': 2, 'wrap_false_stop': 1, 'help_rc0': 3, 'empty_positional_rc0': 1}
- agreement_probes=27 agreement_failures=0
- table_bash_entries=16 table_plan_entries=16 table_dicts_equal=1
- real_files_unchanged=1 wall_s=13.5
- VERDICT NONE-FOUND

The 3 pre-fix cases now: symlink same-basename orig prints
`img_size=1488896` rc0 KNOWN MATCH; symlink→sparse-100MiB unknown+allow rc1
`REFUSE rc1: oversize img_size=104857600 > BOOT_bytes=67108864`;
symlink→sparse-100MiB known-basename rc1 oversize (same token).
Baselines verbatim post-fix (probes log): orig KNOWN rc0, flipped-renamed rc1
`unknown sha`, oversize rc1, junk389 rc2 `BOOT-SIZE-NOT-FOUND`/`REFUSE rc2`
(HAKIOSPREP1 legs + FUZZ15 minimized junk-PIT). Parser agreement 27/27
includes symlink-oversize known-basename now refusing oversize on both sides.
FLASH-CLEAN-PROVEN reaffirmed at the 16-entry table post-fix.

## Deliverables

`FUZZ43-AUDIT.md`, `FUZZFIX43-AUDIT.md` (this file), fixed
`scripts/flash-a71-boot.sh`, `scripts/test-fuzzfix43.py`,
`logs/phase-fuzzfix43-*.log`. Scratch `tmp/phase-fuzzfix43/` removed and
verified absent post-cleanup.
