# FEEDWEB4 audit — sweet UniXNU device repository URL (lane FEEDWEB4)

FEEDWEB4_VERDICT=SWEET-REPO-FOUND

Caps: NO EMULATION/QEMU, NO builds, NO clone/fetch of the sweet repository
(webfetch only, fetches = 3 of ≤4), NO git ops. Python reads only
(`nice -n 10`, ≤60s). Scratch ONLY `tmp/phase-feedweb4/` (deleted at end,
verified absent). Deliverables only: this audit, `scripts/test-feedweb4.py`,
`logs/phase-feedweb4-*.log`. No clone this lane regardless of verdict.

## 0. Prior audits read

- FEEDWEB3-AUDIT.md: verdict `GENERIC-ONLY`; sweet = Redmi SM7150
  (`[Redmi Note 10 Pro](/devices/models/sweet) | sweet | SM7150 | 2`);
  generic `-D` forms only there (`./unixnu defconfig <name> -D ../UniXNU-<device>`,
  `| `-D DIR` | Device repository. Remembered after the first use. |`).
- FEEDTOML-AUDIT.md: verdict `A71-ABSENT`; sweet entry block quoted there
  (its §3, L5113–L5124): `repository = "CrackerCat/UniXNU-sweet"`,
  `soc = "SM7150"`; no `path` field in the entry-key union.
- FEEDTOML2-AUDIT.md: verdict `DEVICE-INDEPENDENT-FEED`; fetch spec
  `-D ../UniXNU-sweet`; board.toml requirement (verbatim form there):
  `raise Error(f'{self.device} has no board.toml')`; feeds.toml override
  caveat: a device repo's own `feeds.toml`/`local.toml` entry for
  `('refer', 'edk2')` would overwrite the root entry (`feeds.py:57,60`);
  prerequisites there: sweet repo at `/home/signalss/a71/UniXNU-sweet`
  containing `board.toml`, pre-fetch check for an `edk2` override.

## 1. Local `devices.toml` sweet re-read (python, sweet block only)

Path: `/home/signalss/a71/UniXNU/devices.toml` (5777 lines). Bounded python
line scan + `tomllib` parse of the two sweet-named entries only
(`logs/phase-feedweb4-diag.log`).

Key lines verbatim (line numbers from this lane's re-read):

- L5113: [[device]]
- L5114: name = "sweet"
- L5115: repository = "CrackerCat/UniXNU-sweet"
- L5116: title = "Redmi Note 10 Pro (sweet)"
- L5120: soc = "SM7150"
- L5122: repository_id = 1427736295
- L5123: revision = "d3dd6fdf9e889f08b2564d92f7fef5b5c913263e"
- L5124: board = "sweet"

Full block L5113–L5124:

```toml
[[device]]
name = "sweet"
repository = "CrackerCat/UniXNU-sweet"
title = "Redmi Note 10 Pro (sweet)"
title_zh = "Redmi Note 10 Pro（sweet）"
format = 1
legacy_page = "preserve"
soc = "SM7150"
summary = "Independent iOS 16 UFS/userland/display results; GPU acceleration pending"
repository_id = 1427736295
revision = "d3dd6fdf9e889f08b2564d92f7fef5b5c913263e"
board = "sweet"
```

Fields (verbatim presence): `repository` field PRESENT as owner/repo string
`CrackerCat/UniXNU-sweet` (L5115). No `url` field and no `path` field in the
sweet block: parsed sweet keys are
`['board', 'format', 'legacy_page', 'name', 'repository', 'repository_id', 'revision', 'soc', 'summary', 'title', 'title_zh']`
(no `path`, no `url`). The full URL is therefore the GitHub construction
`https://github.com/CrackerCat/UniXNU-sweet`, confirmed live by F1 below.

Secondary entry (disentangled, NOT fetched): L5127
`name = "sweet-zeroninevibedslop"`, L5128
`repository = "zeroninevibedslop/UniXNU-sweet"`, L5136 `soc = "SM7150"`,
L5139 `record_state = "missing"`. Exact `name = "sweet"` maps to CrackerCat;
the zeroninevibedslop entry is a different `name`.

Local target check (python `Path.exists`): `target_exists False` for
`/home/signalss/a71/UniXNU-sweet` at this lane's check.

## 2. Web fetches (3 attempts, cap ≤4; no websearch needed)

Full log: `logs/phase-feedweb4-fetch.log`. Toml `repository` field present,
so the toml branch applies: fetch repo main directly (no websearch used).

| # | URL | Status |
|---|---|---|
| F1 | `https://github.com/CrackerCat/UniXNU-sweet` | PRESENT (repo main page returned) |
| F2 | `https://raw.githubusercontent.com/CrackerCat/UniXNU-sweet/main/board.toml` | PRESENT (raw `board.toml` returned) |
| F3 | `https://raw.githubusercontent.com/CrackerCat/UniXNU-sweet/main/feeds.toml` | 404: `StatusCode: non 2xx status code (404 GET https://raw.githubusercontent.com/CrackerCat/UniXNU-sweet/main/feeds.toml)` |

## 3. F1 repo main (`CrackerCat/UniXNU-sweet`)

Repo URL verbatim: `https://github.com/CrackerCat/UniXNU-sweet`

About line verbatim: "UniXNU device port for Redmi Note 10 Pro (sweet, SM7150 / Adreno 618). Bring-up in progress."

Branch/commit tokens verbatim: `main`;
`[6 Commits](/CrackerCat/UniXNU-sweet/commits/main/)`.
(F1 exposed no HEAD SHA, so HEAD == catalog `revision` is NOT claimed here.)

Root tree listing (F1 "Folders and files", main): directories
`.github/workflows`, `configs`, `docs`, `drivers`, `firmware`,
`kernel-overrides`, `kits/AdrenoFirmware`, `scripts`, `tests`; files
`.gitignore`, `AGENTS.md`, `LICENSE`, `NEXT_AGENT.md`, `NOTES.md`,
`README.md`, `upstream.json`, and
`[board.toml](/CrackerCat/UniXNU-sweet/blob/main/board.toml "board.toml")`.

- `board.toml` at root: PRESENT in F1 tree listing (see F2 content §4).
- feeds.toml ABSENT at root: no `feeds.toml` and no `local.toml` name in the
  F1 root listing (scoped to F1 main listing; corroborated by F3 404, §5).

README (rendered on F1) verbatim lines:

- "# UniXNU on Redmi Note 10 Pro (sweet)"
- "## Device repository integration"
- "python3 ../UniXNU/unixnu defconfig sweet_defconfig -D . --out out/driver"
- "python3 ../UniXNU/unixnu status -D . --out out/driver"
- "`board.toml` intentionally omits those unqualified stages."

## 4. F2 `board.toml` raw — root presence + content quotes

`board.toml` at root confirmed by content (F2). First/board lines verbatim:

```
# Platform-stage device port. Read NOTES.md before building a phone image.
[board]
name = "sweet"
soc = "SM7150"
description = "Xiaomi Redmi Note 10 Pro"
kit = "sweet"

[kernel]
defconfig = "sweet_defconfig"
```

This satisfies the FEEDTOML2 board requirement form
(`raise Error(f'{self.device} has no board.toml')` when `<DIR>/board.toml`
is missing) for a clone at the §6 target.

## 5. F3 `feeds.toml` — pin override risk

- feeds.toml ABSENT at root (F1 tree listing + F3 404, scoped to `main`):
  F3 error verbatim: `StatusCode: non 2xx status code (404 GET https://raw.githubusercontent.com/CrackerCat/UniXNU-sweet/main/feeds.toml)`.
- No root `local.toml` either (F1 listing, §3).
- Pin override risk at root on current `main`: none observed. FEEDTOML2
  caveat stands as a pre-gate: a device `feeds.toml`/`local.toml` entry for
  `('refer', 'edk2')` would overwrite the root pin (`feeds.py:57,60`), so
  FEEDRESTORE4 must recheck post-clone (§6 pre-gate 3). `upstream.json` is
  present at root (F1 listing) but was not fetched this lane.

## 6. Verdict + FEEDRESTORE4 clone spec (spec only, NOT executed)

FEEDWEB4_VERDICT=SWEET-REPO-FOUND

Rationale: exact `name = "sweet"` entry (L5114–L5115) gives
`repository = "CrackerCat/UniXNU-sweet"`; F1 at
`https://github.com/CrackerCat/UniXNU-sweet` returned PRESENT with matching
About/title/SM7150 text and a root `board.toml`; F2 raw confirms root
`board.toml` content (`name = "sweet"`, `soc = "SM7150"`); root `feeds.toml`
absent (F1 listing + F3 404), so no override observed on `main`.
Secondary `sweet-zeroninevibedslop` entry is a different name/repo (§1).

FEEDRESTORE4 clone spec — coordinator approves separately; no clone this lane:

Pre-gates (python reads, before any clone/fetch in that lane):

1. Target absent recheck: `/home/signalss/a71/UniXNU-sweet` absent
   (`target_exists False` this lane; recheck, STOP if present/nonempty).
2. Post-clone root `board.toml` exists at the clone target (F2 form above).
3. Post-clone root `feeds.toml`/`local.toml`: absent, or no
   `('refer', 'edk2')` override entry; an override with different git/commit
   than the UniXNU root pin means STOP and reassess (FEEDTOML2 §2/§6).
4. Record clone HEAD and compare/report vs catalog
   `revision = "d3dd6fdf9e889f08b2564d92f7fef5b5c913263e"` (equality not
   claimed this lane; F1 exposed no HEAD SHA).

Spec commands (separate approved lane only):

```
git clone https://github.com/CrackerCat/UniXNU-sweet /home/signalss/a71/UniXNU-sweet
cd /home/signalss/a71/UniXNU
./unixnu fetch -D ../UniXNU-sweet
```

## 7. Harness

`scripts/test-feedweb4.py` (stdlib, bounded reads): asserts audit tokens —
verdict word SWEET-REPO-FOUND, sweet URL token
`https://github.com/CrackerCat/UniXNU-sweet`, local toml L5113–L5124 sweet
lines (repository/revision/board, no `path`/`url` field), secondary
zeroninevibedslop entry, target_exists False, all 3 fetch URLs + F3 404
error, F1 About/tree/README `-D` lines, F2 board.toml quotes, feeds.toml
ABSENT tokens, FEEDTOML2 board/override caveat tokens, FEEDRESTORE4 spec
+ pre-gates. `--seed`: flip verdict SWEET-REPO-FOUND → NOT-FOUND in a tmp
audit copy under `tmp/phase-feedweb4/`; seeded verify must FAIL rc1,
production audit untouched (sha before/after), seed copy removed by harness.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-feedweb4.py` | PASS rc0 | `logs/phase-feedweb4-harness.log` |
| `nice -n 10 python3 scripts/test-feedweb4.py --seed` | FAIL rc1 expected | `logs/phase-feedweb4-seed.log` |
| post-cleanup harness | PASS rc0 | `logs/phase-feedweb4-harness-postclean.log` |
| post-cleanup `--seed` | FAIL rc1 expected | `logs/phase-feedweb4-seed-postclean.log` |

Cleanup: `tmp/phase-feedweb4/` deleted, verified absent (`logs/phase-feedweb4-cleanup.log`).
Deliverables only: this audit, `scripts/test-feedweb4.py`, `logs/phase-feedweb4-*.log`.
No clone, no build, no QEMU, no git ops performed.
