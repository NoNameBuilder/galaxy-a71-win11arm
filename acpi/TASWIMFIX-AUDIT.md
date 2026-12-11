# TASWIMFIX — stage-drivers --verify EXTRA trap fix for tas256X_win

Lane TASWIMFIX (host-only tmp-copy patch work, no device ops, no image
build beyond fixture, no git ops, live `scripts/wim-stage.py` untouched).
Scratch `tmp/phase-taswimfix/` only, deleted at lane end (post-cleanup
harness rerun covers it).
Deliverables: `patches/wim-stage-tasfix.patch`, this audit,
`scripts/test-taswimfix.py`, `logs/phase-taswimfix-*.log`.

**Trap site correction (evidence first):** the `--verify` EXTRA trap does
**not** live in `wim-stage.py`. That script has only
`apply/inject/update` subcommands (:192-210), 0 hits for `verify`
(`logs/phase-taswimfix-baseline.log`, `...-repro.log`: live
`wim-stage.py --verify` → argparse rc=2). The trap is
`scripts/stage-drivers.py:577-602` `cmd_verify`, EXTRA at :589-590 —
exactly as spec'd in `acpi/TASSTAGE-AUDIT.md:197-205` §3b workaround 2
("`cmd_verify` flags any INF in the tree missing from the
Moorea-generated manifest as `EXTRA` (:589-590) → FAIL"). Per task
rule, `stage-drivers.py` is therefore the patched file; the patch file
keeps the mandated name `patches/wim-stage-tasfix.patch` and touches
only `scripts/stage-drivers.py` (a/b paths).

## 1. Trap reproduction (live script, fixture)

Fixture (`logs/phase-taswimfix-repro.log`): drivers tree with
`QcomPkg/qcomtest.inf` (`ACPI\QCOM00AB`, listed in a Moorea-only
manifest with correct size/sha256) +
`tas256X_win/tas256X_win.inf` (minimal stub, `ACPI\TAS256X`,
`CatalogFile = tas256X_win.cat` per TASSTAGE §1a, **not** in manifest).

```
$ python3 scripts/stage-drivers.py --verify <fixture-tree> --manifest <moorea-only-manifest>
VERIFY FAIL: 1 mismatch(es) in ...
  EXTRA tas256X_win/tas256X_win.inf
rc=1
```

Token: `EXTRA tas256X_win/tas256X_win.inf`, rc=1. Root cause chain
(TASSTAGE §3b): `HWID_RE` (`stage-drivers.py:87-89`) requires
`QCOM`+4hex or `VEN_QCOM&DEV_…`, so the tas INF is parser-invisible
(`parse_hwids` → `([], [])`); a Moorea-generated manifest can never
list it; `cmd_verify` (:586-590) set-diffs tree vs manifest and flags
every unlisted INF as EXTRA. The builder (`make-production-image.py`)
does not run `--verify` on the vendor tree — this trap bites any
manual `--verify` over `vendor/drivers` **after** the tas trio is
copied in (TASSTAGE §4 order: Moorea stage+verify → `cp -a` → tas).

## 2. Fix options, evidence-ranked

| Opt | Change | Verdict |
|---|---|---|
| **A** `--verify` ignores non-QCOM (parser-invisible) INFs | decode + `parse_hwids` each EXTRA INF in `cmd_verify` | **Rejected.** `cmd_verify` today never decodes INFs — only `scan_infs` + hash/size (:583-595). (A) couples verify to the QCOM parser, adds per-INF decode, and silently passes *any* accidental non-QCOM extra (e.g. a mis-staged unknown package), weakening EXTRA. A non-QCOM unknown-dir seed would wrongly PASS. |
| **B** explicit allowlist, exact path `tas256X_win/tas256X_win.inf` | one condition in the EXTRA branch; print `EXTRA-IGNORED <rel> (allowlisted tas256X_win)` | **Chosen.** Minimal diff (+9/−2 lines in one hunk, `cmd_verify` only), no parsing, matches the single known parser-invisible package from TASSTAGE §3a/§3b, and EXTRA stays armed for every other path — QCOM-bearing *and* non-QCOM unknown dirs (both seeded in harness). Upgrade path noted in-code (`ponytail:` comment): list a second package's exact path if one is ever staged; do not generalize. |
| **C** builder `--drivers-dir` required-check (silent-absence) | see §3 | **NEGATIVE for C (spec-only, no code).** |

Chosen = **B**. Exact-path (not `tas256X_win/*` glob, not dir-name
match): smallest blast radius; the staged package is exactly
`vendor/drivers/tas256X_win/tas256X_win.inf` (TASSTAGE §3a).

## 3. Silent-absence (C) disposition — NEGATIVE, documented

Evidence: `make-production-image.py:351-372` — with `--drivers-dir`/
`DRIVERS_DIR` absent the builder self-runs `stage-drivers.py` into its
work `drivers-staging` = Moorea-only → tas silently absent (TASSTAGE
§3a trap row).

- **Fail variant rejected:** making `--drivers-dir` mandatory breaks
  the legitimate Moorea-only default path exercised by
  `test-production-image.py` (full PASS on the patched mini-root,
  `logs/phase-taswimfix-wimstage-patched.log`). Per task rule this
  would be an expected-behavior break → NEGATIVE for C.
- **Warn-only variant not taken:** it would be a third file
  (`make-production-image.py`) outside this patch's scope, and it
  false-positives today: the tas trio does not exist until the
  Windows-host WDK build returns it (TASSTAGE §4), so a warning fires
  on every current legitimate build = noise. The correct gate is the
  build-launch checklist already spec'd in TASSTAGE §4 ("builder
  (tas present only via `--drivers-dir vendor/drivers`)"), once the
  trio exists. No code change in this lane.

Expected-change note for landing B: `scripts/test-prodimg.py:26-29`
pins `stage-drivers.py` sha256 `5eddbd19…`. Landing the patch changes
it to `01e368c6a3d828f9f1d1786a7714f697eab9a90e32d7ef3d8f1fe438a2e1ece3`
(tokens `HWID_RE`/`--verify`/etc. unchanged, still present). That one
EXPECTED pin must be updated by the landing lane; live (unpatched)
`test-prodimg.py` rc=0 (`logs/phase-taswimfix-prodimg-live.log`).

## 4. Patch + verification

`patches/wim-stage-tasfix.patch`: unified diff, `a/scripts/stage-drivers.py`
→ `b/scripts/stage-drivers.py`, one hunk in `cmd_verify` (:582ff):
`bad, ignored = [], []`; EXTRA branch allowlists exact
`tas256X_win/tas256X_win.inf` into `ignored` (printed as
`EXTRA-IGNORED …`); all other EXTRA/MISSING/HASH-MISMATCH unchanged.
Fresh-tmp apply: `patch -p1` rc=0, second fresh copy byte-equal
(sha `01e368c6…`), patched compiles.

| Check | Result | Log |
|---|---|---|
| Trap repro, live `--verify` tas fixture | rc=1, `EXTRA tas256X_win/tas256X_win.inf` | `phase-taswimfix-repro.log` |
| `scripts/test-taswimfix.py` (patched fixture PASS, QCOM-only PASS, HASH-MISMATCH detected, live untouched) | ALL PASS rc=0 | `phase-taswimfix-harness.log` |
| Seed: unknown extra dir (QCOM-bearing) on patched | verify rc=1 `EXTRA UnknownPkg/unknown.inf` → harness PASS | `phase-taswimfix-seed.log` (+ harness) |
| Seed variant: unknown extra, no QCOM HWID, on patched | verify rc=1 EXTRA → harness PASS (B exact-path, not blanket-ignore) | `phase-taswimfix-harness.log` |
| `test-wim-stage.py` on patched mini-root copy (patched stage-drivers + unchanged wim-stage; incl. `test-production-image.py` regression) | ALL PASS rc=0 | `phase-taswimfix-wimstage-patched.log` |
| `test-prodimg.py` live (pre-landing baseline) | ALL PASS rc=0; pin update needed post-landing (§3) | `phase-taswimfix-prodimg-live.log` |
| Post-cleanup rerun of `test-taswimfix.py` | ALL PASS rc=0 | `phase-taswimfix-harness-postcleanup.log` |

Mini-root note: `test-wim-stage.py` derives ROOT from its own path, so
it was run from a scratch copy-tree
(`tmp/phase-taswimfix/root/scripts/{wim-stage,stage-drivers(patched),
make-production-image,make-gpt,test-wim-stage,test-production-image}.py`
+ FD symlink) — the genuine patched-copy run, deleted with scratch.

## Evidence index

- Baseline shas + wim-stage verify-absence: `logs/phase-taswimfix-baseline.log`
  (live stage-drivers `5eddbd19…` = test-prodimg pin; wim-stage `1d4825c7…`).
- Repro: `logs/phase-taswimfix-repro.log`.
- Harness/seed: `logs/phase-taswimfix-{harness,seed,harness-postcleanup}.log`.
- Patched-copy wim-stage harness: `logs/phase-taswimfix-wimstage-patched.log`.
- Prodimg pin baseline: `logs/phase-taswimfix-prodimg-live.log`.
- Cleanup proof: `logs/phase-taswimfix-cleanup.log` (scratch absent).
