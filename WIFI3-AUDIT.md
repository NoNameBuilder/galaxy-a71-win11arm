# WIFI3 audit — provenance hunt for WIFI2 gaps (phase-wifi3)

Lane WIFI3. Spec/census only. No staged-tree writes, no builds, no
device, no network, no QEMU. Python stdlib census/hash only
(`nice -n 10`, ≤60s). Evidence: `WIFI2-AUDIT.md` (staged shas/sizes,
stock mismatch, variant verdict), `WIFI1-AUDIT.md` (bdwlan30 hardcode,
regdb tokens), `scripts/stage-drivers.py`,
`/home/signalss/a71/hakios/userland/README.md:16,91-109`. Harness:
`scripts/test-wifi3.py`. Logs: `logs/phase-wifi3-*.log`. Scratch only
`tmp/phase-wifi3/` (census script + seed copy, self-cleaned, verified
absent after).

## Verdict (answer first)

**WIFI3-GAP-NAMED** overall. Per file: `WLANMDSP.MBN` —
**WIFI3-SOURCE-NAMED** (source = Moorea pristine copy, already staged;
hakios stock copy is NOT the correct staging source, §3).
`bdwlan30.bin` — **NOT-ON-DISK** in quoted scope (§1), UNLOCATED.
`regdb.bin` — **NOT-ON-DISK** in quoted scope (§1), UNLOCATED.
Staging correction needed: none for `WLANMDSP.MBN`/`bdwlan.bin`;
`bdwlan30.bin`+`regdb.bin` have no source to stage from (§2).

## 1. Disk census by filename

Method: `fd --no-ignore -i -t f '<pattern>' <scope>` per pattern
(`^bdwlan30\.bin$`, `^regdb\.bin$`, `^wlanmdsp\.mbn$`,
`^bdwlan.*\.bin$`), hashes via stdlib sha256; log
`logs/phase-wifi3-census.log`. Supplementary `--hidden` repeat over
the same scopes returned the identical 6 hits. Scope (file counts =
live `fd --no-ignore -t f .` per tree):

| Scope | Files |
|---|---|
| `/home/signalss/galaxy-a71-win11arm` | 31335 |
| `/home/signalss/a71-mainline` | 176666 |
| `/home/signalss/a71/uefi` (excl. `Build`, `.git`) | 18800 |
| `/home/signalss/a71/hakios` | 1799 |
| `/home/signalss/a71/hakios-devices` | 1723 |
| `/home/signalss/a71/artifacts` | 5 |
| `/home/signalss/a71/UniXNU` | 13835 |
| `/home/signalss/a71/UniXNU-sweet` | 59 |
| `/home/signalss/a71/xnu-12377-hakios` | 11455 |
| `/home/signalss/a71/xnu-12377-hakios-deps` | 8716 |

Total scoped files: 264393. Not in scope: `/home/signalss/a71/tmp`
(scratch trees, never a WIFI1/WIFI2-referenced stock tree).

| # | Path | Size B | sha256 |
|---|---|---|---|
| 1 | `vendor/drivers/Drivers/WLAN/WLANMDSP.MBN` | 3983056 | `74a3040c1399b99abeed4b60e87af72682c3395f29fb1c2155e930d655bfcd8e` |
| 2 | `tmp/phase-drivers2/moorea-pristine/Drivers/WLAN/WLANMDSP.MBN` | 3983056 | `74a3040c1399b99abeed4b60e87af72682c3395f29fb1c2155e930d655bfcd8e` |
| 3 | `/home/signalss/a71/hakios/userland/fw-wifi/wlanmdsp.mbn` | 3813376 | `b31f58cadb9eed493a5f5450c5d7b0969656e8f7375d019ffe3a79b8ed41fdb2` |
| 4 | `vendor/drivers/Drivers/WLAN/bdwlan.bin` | 26328 | `902d380c3a59f5af480d5e4f748a5b577dadcb99b602d27a54ddc88724fe8fd9` |
| 5 | `tmp/phase-drivers2/moorea-pristine/Drivers/WLAN/bdwlan.bin` | 26328 | `902d380c3a59f5af480d5e4f748a5b577dadcb99b602d27a54ddc88724fe8fd9` |
| 6 | `/home/signalss/a71/hakios/userland/fw-wifi/bdwlan.bin` | 26328 | `a82ac8190f8e7f7ca814b50a900005546a602d36978ec3bc1b4e2e1dc8d079ca` |

- `bdwlan30.bin`: 0 hits — **NOT-ON-DISK** (scope above).
- `regdb.bin`: 0 hits — **NOT-ON-DISK** (scope above).
- `WLANMDSP.MBN`/`wlanmdsp.mbn`: 3 hits (rows 1–3); staged = pristine,
  hakios stock mismatches (size+sha), reproducing WIFI2 §2 exactly.
- `bdwlan*.bin`: 3 hits (rows 4–6, all named `bdwlan.bin`; no numeric
  variant file exists); staged = pristine, stock sha differs at equal
  size, reproducing WIFI2 §2 exactly.

## 2. Staging correction spec (no writes this lane)

| Needed file | Chosen source hit | Evidence basis (quoted tokens) | Dest staged path | Expected sha256 | Correction |
|---|---|---|---|---|---|
| `WLANMDSP.MBN` (Windows-pack correct variant) | Row 2 = row 1 (Moorea pristine / staged) | `scripts/stage-drivers.py:1` "Moorea (SM7150) WOA drivers"; `qcwlan7150.inf` CopyFiles + `Local,, %13%\WLANMDSP.MBN` pairs this file with the staged driver; `&SUBSYS_SEC07150` bind in same INF | `vendor/drivers/Drivers/WLAN/WLANMDSP.MBN` | `74a3040c1399b99abeed4b60e87af72682c3395f29fb1c2155e930d655bfcd8e` | **NONE** — already staged from named source. Do NOT swap in hakios row 3 (§3) |
| `bdwlan.bin` (generic, as staged) | Row 5 = row 4 (Moorea pristine / staged) | Same SM7150 pack + INF `bdwlanFiles` (WIFI2 §1) | `vendor/drivers/Drivers/WLAN/bdwlan.bin` | `902d380c3a59f5af480d5e4f748a5b577dadcb99b602d27a54ddc88724fe8fd9` | **NONE** as generic file; variant gap stays §3 |
| `bdwlan30.bin` | — none — | sys-hardcoded `\SystemRoot\System32\DRIVERS\bdwlan30.bin` (WIFI2 §3); 0 census hits | `vendor/drivers/Drivers/WLAN/bdwlan30.bin` (would-be) | unknown | **UNLOCATED** — no source named, no invented source (renaming row 6 not spec'd: unproven) |
| `regdb.bin` | — none — | `INVENTORY.md:72` names `vendor/firmware/wlan/qca_cld/regdb.bin`; that tree absent; 0 census hits | `vendor/drivers/Drivers/WLAN/regdb.bin` (would-be, beside `bdwlan.bin`) | unknown | **UNLOCATED** — no source named, no invented source |

## 3. Variant basis check

- **Rows 1/2/4/5 (staged + Moorea pristine): SM7150-pack provenance,
  file-level generic.** Path tokens `Drivers/WLAN/qcwlan7150.*` +
  `stage-drivers.py` "Moorea (SM7150)" + INF `&SUBSYS_SEC07150` tie
  the *pack* to SM7150/A71-subsys. No A71-board token sits on the
  firmware files themselves: `WLANMDSP.MBN` is SOURCE-NAMED as the
  Windows pack's own image (INF-paired, §2), but its A71-variant
  correctness is **UNPROVEN-VARIANT** beyond pack pairing;
  `bdwlan.bin` likewise **UNPROVEN-VARIANT** (generic name; sys
  hardcodes `bdwlan30.bin`, absent — WIFI2 §3 verdict NO stands).
- **Rows 3/6 (hakios `fw-wifi/`): proven NON-A71 provenance.**
  `/home/signalss/a71/hakios/userland/README.md:16` "POCO X5 Pro 5G
  (Snapdragon 778G)"; `:91-101` "On the phone (POCO X5 Pro 5G)" …
  "taken from the very phone it will run on, from its Android:
  `adb pull /vendor/firmware_mnt/image/wpss.{mdt,…} fw-wifi/`".
  Parent dir name `a71/` is not board evidence; the documented
  device is POCO/SD778G, not Galaxy A71/SM7150. Both files:
  **UNPROVEN-VARIANT** for A71 (provenance actively points elsewhere),
  and the staged≠stock mismatch is explained by that — stock copies
  are not a named correct source for Windows A71 staging, and no
  swap is spec'd in §2.

## 4. Harness

`scripts/test-wifi3.py` (stdlib only, `nice -n 10`, ≤30s/run): live
re-hash of all 6 census hits (exact sizes/shas from §1), staged =
pristine + staged ≠ hakios asserts for both files, `bdwlan30.bin`/
`regdb.bin` spot-absence in staged+pristine+hakios dirs, this audit's
tokens (verdict `WIFI3-GAP-NAMED`, all four distinct sha256s,
`NOT-ON-DISK`, `UNPROVEN-VARIANT`, `POCO X5 Pro`).
`--seed` flips the staged `WLANMDSP.MBN` sha prefix in a tmp copy of
this audit under `tmp/phase-wifi3/` → token check must FAIL rc1
(expected). Scratch removed on exit in all modes. Logs:
`logs/phase-wifi3-census.log`, `logs/phase-wifi3-harness.log` (PASS
rc0), `logs/phase-wifi3-seed.log` (FAIL rc1, expected),
`logs/phase-wifi3-harness-postcleanup.log` (PASS rc0 after cleanup).
