# FEEDWEB3 audit — a71 UniXNU device repository via web (lane FEEDWEB3)

FEEDWEB3_VERDICT=GENERIC-ONLY

Caps: NO EMULATION/QEMU, NO builds, NO clone (websearch/webfetch only, fetches = 3),
NO binaries. Python harness only (`nice -n 10`, ≤60s runs).
Scratch ONLY `tmp/phase-feedweb3/` (deleted at end, verified absent).
No git ops. Deliverables only: this audit, `scripts/test-feedweb3.py`,
`logs/phase-feedweb3-*.log`.

## 0. Local tokens first + sibling snapshots

- `FEEDWEB2-AUDIT.md`: verdict `DEVICE-LIST-ONLY`; no devices dir upstream
  (devices-dir-absent); device-named entries `devices.toml` and
  `examples/device`; `-D`/`UNIXNU_DEVICE` absent in fetched pages F1–F4 of
  that lane (arg-form-absent-in-fetched-pages, scoped to its 4 fetches;
  `devices.toml` contents NOT fetched there, a71 inside UNVERIFIED there).
  Local cross-check quote there: "pass -D DIR (or set UNIXNU_DEVICE)".
- `FEEDRESTORE2-AUDIT.md` snapshot (now present, read this lane):
  `FEEDRESTORE2_VERDICT=STOP-NEGATIVE-NO-A71-DEVICE-TOKEN-FETCH-NOT-ATTEMPTED`,
  `FETCH_ATTEMPT=0`. Clone claim: `devices.toml` (5777 lines) 410 entries,
  names containing `a71` = [], no `name = "a71"` entry; `SM7150` only for
  Redmi `sweet` entries (`CrackerCat/UniXNU-sweet`). No a71 token in clone.
- FEEDTOML sibling snapshot-or-absent: `FEEDTOML-AUDIT.md` ABSENT at this
  lane's first bounded check; PRESENT at recheck mid-lane (337 lines,
  `FEEDTOML_VERDICT=A71-ABSENT`, clone `devices.toml` census: 5777 lines,
  410 entries, `a71` hits = 4 `revision =` hashes only); `tmp/phase-feedtoml/`
  PRESENT (in-flight, `diag.py`/`diag2.py`/`gen_audit.py`). Snapshot state
  only; primary evidence below is this lane's web results, not the sibling.

## 1. Websearches (queries verbatim, hits recorded)

Full log: `logs/phase-feedweb3-fetch.log`.

1. `UniXNU a71 device github` — top hits: `UniXNU/UniXNU` (repo main),
   `Devices | UniXNU` at `https://unixnu.com/devices/`,
   `devices.toml` at `https://github.com/UniXNU/UniXNU/blob/main/devices.toml`.
   Non-UniXNU a71 hits also returned (see §6):
   `samsung-sm6150-devs/android_device_samsung_a71` and
   `rvbeakz/AxionAOSP-OTA` with row "| **Galaxy A71 4G** | `a71` |".
   No UniXNU a71 device repository URL in the returned hits.
2. `UniXNU devices.toml device repository` — top hits: `devices.toml`
   (`UniXNU/UniXNU/blob/main/devices.toml`),
   `Device repository | UniXNU` at `https://unixnu.com/porting/device-repository`
   (search snippet shows generic layout `UniXNU-<device>/`),
   `Repository layout | UniXNU` at `https://unixnu.com/contributing/repository`,
   `Devices | UniXNU` at `https://unixnu.com/devices/`.
   No a71 entry or a71 repository in the returned snippets.
3. `NoNameBuilder UniXNU a71 SM-A715F` — top hits: `UniXNU/UniXNU` (main,
   generic README device-repository prose only), LineageOS a71 pages
   (`SM-A715F`, SoC `SM7150-AA Snapdragon 730`), /e/OS Galaxy A71 thread.
   No `NoNameBuilder` UniXNU a71 repository in the returned hits
   (NoNameBuilder appears in fetched `devices.toml` only for `gta4l`, §5).

## 2. Webfetches (3 attempts, URL + status)

| # | URL | Status |
|---|---|---|
| F1 | `https://unixnu.com/devices/` | PRESENT (content returned, full device list) |
| F2 | `https://raw.githubusercontent.com/UniXNU/UniXNU/main/docs/building.md` | PRESENT (content returned) |
| F3 | `https://raw.githubusercontent.com/UniXNU/UniXNU/main/devices.toml` | PRESENT (5777 lines; preview truncated, full text grep-checked) |

## 3. F1 devices page (`https://unixnu.com/devices/`)

Verbatim lines:
- "Find device documentation and porting records by codename."
- Officially maintained row: Xiaomi Pad 6S Pro (sheng), codename `sheng`,
  SoC `SM8550`, repository `UniXNU/UniXNU-sheng` (only officially
  maintained device repository listed).
- SM7150 family row (only SM7150 row in the full list):
  "[Redmi Note 10 Pro](/devices/models/sweet) | sweet | SM7150 | 2"

- a71 codename row present? NO — no `a71` row, no `SM-A715F` model text in
  F1 (a71-repo-absent-in-fetched-pages, scoped to F1–F3 below).
- Device-repository mechanism on F1: codename-keyed device pages plus the
  official `UniXNU/UniXNU-sheng` repository link; no a71 repository URL.

## 4. F2 building doc (`docs/building.md` raw) — `-D` mechanism, no a71 value

Generic device mechanism verbatim (placeholders only):
- "DEVICE_REPOSITORY=https://github.com/your-org/UniXNU-myboard"
- "git clone --recurse-submodules "$DEVICE_REPOSITORY" UniXNU-device"
- "./unixnu defconfig "$DEFCONFIG" -D ../UniXNU-device"
- "./unixnu defconfig <name> -D ../UniXNU-<device>"
- "./unixnu defconfig bootstrap_defconfig -D "$DEVICE_DIR""
- "| `-D DIR` | Device repository. Remembered after the first use. |"
- "The environment variables `UNIXNU_DEVICE`, `UNIXNU_OUT`, `UNIXNU_UEFI`, `UNIXNU_EDK2`, `UNIXNU_KERNELCACHE`, `UNIXNU_DTB`, `UNIXNU_IPSW`, `UNIXNU_UNIQUE_CHIP_ID` and `JOBS` supply the same values."

Scope note: FEEDWEB2's F1–F4 had no `-D` token; this lane's F2 (a page
FEEDWEB2 did not fetch) does document the generic `-D DIR` / `UNIXNU_DEVICE`
form. No `-D` example with an a71 value, no `a71` token at all in F2
(no-a71-D-value-in-fetched-pages).

## 5. F3 `devices.toml` raw (5777 lines, `schema_version = 2`)

SM7150 family — the only SM7150 entries, verbatim (lines 5113–5139):
- "name = "sweet""
- "repository = "CrackerCat/UniXNU-sweet""
- "title = "Redmi Note 10 Pro (sweet)""
- "soc = "SM7150""
- "name = "sweet-zeroninevibedslop""
- "repository = "zeroninevibedslop/UniXNU-sweet""

NoNameBuilder — only hit, verbatim (lines 1587–1598):
- "name = "gta4l""
- "repository = "NoNameBuilder/UniXNU-gta4l""
- "title = "Samsung Galaxy Tab A7 10.4 (gta4l)""
- "soc = "SM6115""

a71 family hunt in F3 (full-text grep of the fetched file):
- No `name = "a71"` entry, no `SM-A715` / `SM-A715F` line.
- The only `a71` substrings are inside four `revision =` hashes, e.g.
  "revision = "65ac5fa6d0c370661187770e2a71dbb4209c2104"" (line 2201;
  same four hash lines L262/L1526/L2201/L3501 as the FEEDTOML snapshot).

## 6. Non-UniXNU a71 hits disentangled (search results only, not fetched)

- `samsung-sm6150-devs/android_device_samsung_a71`: Android/Lineage device
  tree (default branch `lineage-21` in snippet), not a UniXNU device repo.
- `rvbeakz/AxionAOSP-OTA`: AOSP OTA device list row
  "| **Galaxy A71 4G** | `a71` |", maintainer "Galaxy A71 4G" — not UniXNU.
- LineageOS a71 (Q3 result): models `SM-A715F` / `SM-A715F/DS`, SoC
  "SM7150-AA Snapdragon 730" — Android codename/SoC facts, not a UniXNU
  device repository and not a `-D` value.
- `NoNameBuilder/UniXNU-gta4l` (§5): Samsung Galaxy Tab A7 10.4 (`gta4l`,
  `SM6115`), not Galaxy A71. Q3's `NoNameBuilder` + `a71` pairing is
  unsupported by any fetched page.

## 7. Verdict

FEEDWEB3_VERDICT=GENERIC-ONLY

Rationale: the generic device mechanism is quoted from fetched pages
(F1 codename list + `UniXNU-scoped` official repo link, F2 `-D DIR` /
`UNIXNU_DEVICE` placeholders, F3 `repository = "owner/UniXNU-<device>"`
entries), but no a71/SM-A715F device repository URL, no a71-family
`devices.toml` entry, and no `-D` usage example with an a71 value appear
in F1–F3 or in the 3 recorded searches (a71-repo-absent-in-fetched-pages,
no-a71-D-value-in-fetched-pages). Not upgraded to a repo-found verdict:
the only SM7150 repositories fetched are the two Redmi `sweet` entries.

This lane proposes evidence only; coordinator decides use. No clone/fetch
this lane beyond the 3 webfetches above.

## 8. Harness

`scripts/test-feedweb3.py` (stdlib, bounded reads): asserts audit tokens —
all 3 search queries verbatim, verdict word GENERIC-ONLY, all 3 fetch URLs,
F1 sweet/SM7150 row, F2 `-D` placeholder lines + `UNIXNU_DEVICE` sentence,
F3 `sweet` / `sweet-zeroninevibedslop` / `gta4l` lines, revision-hash a71
example, absent tokens a71-repo-absent-in-fetched-pages and
no-a71-D-value-in-fetched-pages, §6 disentangled hits, FEEDWEB2 /
FEEDRESTORE2 / FEEDTOML snapshot tokens.
`--seed`: flip verdict GENERIC-ONLY → A71-REPO-FOUND in a tmp audit copy
under `tmp/phase-feedweb3/`; seeded verify must FAIL rc1, production audit
untouched (sha before/after), seed copy removed by the harness.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-feedweb3.py` | PASS rc0 | `logs/phase-feedweb3-harness.log` |
| `nice -n 10 python3 scripts/test-feedweb3.py --seed` | FAIL rc1 expected | `logs/phase-feedweb3-seed.log` |
| post-cleanup harness | PASS rc0 | `logs/phase-feedweb3-harness-postclean.log` |
| post-cleanup `--seed` | FAIL rc1 expected | `logs/phase-feedweb3-seed-postclean.log` |

Cleanup: `tmp/phase-feedweb3/` deleted, verified absent (`logs/phase-feedweb3-cleanup.log`).
Deliverables only: this audit, `scripts/test-feedweb3.py`, `logs/phase-feedweb3-*.log`.
No clone, no build, no QEMU, no git ops performed.
