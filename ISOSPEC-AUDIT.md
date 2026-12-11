# ISOSPEC-AUDIT — TEST-GUIDE Windows 11 ARM64 ISO download spec exactness (lane ISOSPEC)

Host-only docs edit. No device ops, no downloads, no network ISO fetch.
Only existing file edited: `TEST-GUIDE.md` (ISO sections only).
Scratch only `tmp/phase-isospec/` (cleaned at lane end, see below).

## 1. `scripts/validate.py` ISO check — exact (code quotes)

`load_env()` reads **only** `config/a71.env`, never the process environment
(`scripts/validate.py:17-26`):

```python
def load_env():
    vals = {}
    env = ROOT / "config" / "a71.env"
    if env.exists():
        for line in env.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                vals[k.strip()] = v.strip()
    return vals
```

The whole ISO check (`scripts/validate.py:49-51`):

```python
    iso = vals.get("WIN11ARM_ISO", "")
    check("iso-present", bool(iso) and Path(iso).exists(),
          iso or "WIN11ARM_ISO unset (expected until user supplies ISO)")
```

Facts:

- Env var name: `WIN11ARM_ISO`, sourced from `config/a71.env` (current
  file has 4 lines and no `WIN11ARM_ISO` line — live `validate.py` run
  below still FAILs `iso-present` on exactly that).
- Path handling: `Path(iso).exists()` only. No absolutisation, no
  repo-relative resolution in this check.
- **No name pattern, no extension check, no size check, no magic/PVD
  check.** Any existing path passes `iso-present`. Content correctness
  is enforced only later, by the production builder (below).
- Live run this lane (`logs/phase-isospec-validate.log`): sole FAIL is
  `FAIL  iso-present  WIN11ARM_ISO unset (expected until user supplies ISO)`,
  rc 1; `drivers-present` PASSes. Matches `ISOHUNT-AUDIT.md:8-10`.

Builder contrast (`scripts/make-production-image.py`): the builder
**does** read the process environment — `:242`
`iso_raw = a.iso or os.environ.get("WIN11ARM_ISO")`, `:244`
`FAIL  WIN11ARM_ISO unset (set env WIN11ARM_ISO=/path/to/Win11_ARM64.iso or pass --iso)`,
existence at `:283-285`, then content gates: `bootmgfw.efi` required
(`:307-312`), `sources/install.wim` required (`:313-321`, `.esd`
explicitly unsupported). So "env var" wording is true for the builder
and false for `validate.py` — both settings lines are needed.

## 2. Repo evidence for tokens (nothing invented)

- `ISOHUNT-AUDIT.md`: name filters `win11`, `windows`, `arm64`, `2441`,
  `26100` (§ filters); `>500MiB` (`>524288000` B) dedup threshold;
  plausible-by-name = **0**; placeholder pattern `Win11_ARM64.iso`,
  canonical Microsoft filename UNKNOWN in audits; real MS name with
  Win11/Windows + ARM64, e.g. a `26100` build name, also matches
  (its §"User download spec": place at
  `/home/signalss/Downloads/Win11_ARM64.iso`, export line, same line in
  `config/a71.env` because validate reads config not process env,
  rerun `python3 scripts/validate.py`; must contain
  `EFI/Microsoft/Boot/bootmgfw.efi` + `sources/install.wim`,
  `.esd`/`.swm` fail clean, convert via `wimlib-imagex export`).
- `WINDOWS-HOST-GUIDE.md`: no `.iso` / `WIN11ARM_ISO` mention at all
  (grep: zero hits). Its `26100` tokens are WDK/SDK `10.0.26100.0`
  versions, **not** an ISO build spec — not used as ISO evidence here.
- `README.md`: generic only — user-supplied Win11 ARM ISO via
  `WIN11ARM_ISO` env var, "fails cleanly when ISO or drivers are
  absent; never downloads them" (:298-299). No filename, build token,
  export line, or placement.
- URL grep (whole repo, `microsoft`/`windows` download URLs): **no
  Microsoft Windows download URL verbatim in repo docs.** Only hits
  are unrelated `github.com/Project-Aloha/windows_*` BSP repos.
  Therefore no link was added; guide says "official Microsoft
  download page" in words only.

## 3. Pre-edit mismatches → edits mapping

| # | Mismatch (pre-edit TEST-GUIDE vs reality) | Edit |
|---|---|---|
| M1 | Step 3 said ISO via `WIN11ARM_ISO` env var / `--iso` — true for builder, but `validate.py` reads `config/a71.env` only; exporting alone still FAILs `iso-present` | Step 3 pointer sentence + §3 bullet: validate "does **not** read the process environment — it reads `config/a71.env`"; same assignment added there (no `export` prefix) |
| M2 | No `export WIN11ARM_ISO=...` line anywhere in guide | Exact line `export WIN11ARM_ISO=/home/signalss/Downloads/Win11_ARM64.iso` in §3 bullet |
| M3 | Placement only implied by example path; no outside-repo instruction for ISO | "Keep the file **outside this repo**, e.g. in `~/Downloads/`"; placeholder path marked example-only, use actual downloaded path |
| M4 | Build/edition unspecified: no `26100`/`2441` tokens, no filename-identification guidance | ISOHUNT filters cited: Win11/Windows + ARM64 name, e.g. `26100` build name; `2441`/`26100` tokens, `>500MiB` class |
| M5 | Validate strictness unstated (reader could assume name/size checked) | Plain sentence: validate makes "**no filename, size, or magic check**"; any existing path passes, content must be a Win11 ARM64 ISO for later builder stages; kept `bootmgfw.efi`/`install.wim` + `.esd`/`.swm` fail-clean note |
| M6 | No post-download verification step | "Then rerun `python3 scripts/validate.py`; the `iso-present` check should now PASS" |
| M7 | No download source guidance; no URL exists in repo to cite | "official Microsoft download page (no download URL is recorded in this guide)" — words only, no invented link |

Preserved: `Win11_ARM64.iso` placeholder token (required by
`scripts/test-guide2.py`), `~/Downloads/Win11_ARM64.iso` example,
`sha256sum`-on-arrival instruction, content tokens above.

## 4. Harnesses

- New `scripts/test-isospec.py` (stdlib only): 21 guide tokens
  (export line, exact config line, config-vs-env statement, rerun cmd,
  no-name/size/magic sentence, `26100`/`2441`/`>500MiB` tokens,
  placement, words-only source, content tokens, absent
  `microsoft.com`) + live `validate.py` source quotes (config path,
  `vals.get("WIN11ARM_ISO", "")`, `Path(iso).exists()`, iso block has
  no `st_size`/`suffix`/`.name`). Live: **PASS 27/27 rc0**
  (`logs/phase-isospec-harness.log`).
- Seed: `--seed` strips the export line in
  `tmp/phase-isospec/seed-guide.md` copy → sole FAIL is the export-line
  check, `expectedFAIL=YES` rc1 (`logs/phase-isospec-seed.log`).
- Existing TEST-GUIDE harnesses, pre- and post-edit identical
  (`logs/phase-isospec-pre-guide.log`, `logs/phase-isospec-post-guide.log`):
  `test-guide2.py` rc0 32/32; `test-guide4.py` rc0 21/21;
  `test-guide3.py` rc1 36/37, sole FAIL `ESP dest UNKNOWN skip` —
  pre-existing stale token (GUIDE4 replaced that line with
  "ESP slice — **not deployed anywhere.**", and test-guide4 explicitly
  asserts the old token absent), untouched by this lane and identical
  before/after. (BISECTFIX sweep likewise recorded guide2's ASSERT
  token as semantically stale but PASSing; no ISO regression either way.)

## 5. Deliverables and cleanup

- `TEST-GUIDE.md` — ISO sections only (Step 3 pointer + §3 Downloads bullet).
- `ISOSPEC-AUDIT.md` — this file.
- `scripts/test-isospec.py` — harness above.
- `logs/phase-isospec-{pre-guide,post-guide,harness,seed,validate,postcleanup}.log`.
- Scratch `tmp/phase-isospec/` removed after seed log; harness re-run
  post-cleanup must PASS (`logs/phase-isospec-postcleanup.log`).
