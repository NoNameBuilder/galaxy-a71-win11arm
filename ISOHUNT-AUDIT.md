# ISOHUNT-AUDIT — local Windows 11 ARM64 ISO hunt (lane ISOHUNT)

## Verdict: NEGATIVE — no plausible Windows 11 ARM64 ISO on host

Host-only file search. No device ops. No downloads. No git ops.
Scratch only `tmp/phase-isohunt/` (cleaned at lane end).
`WIN11ARM_ISO` env unset; `config/a71.env` has no ISO line;
`python3 scripts/validate.py` sole FAIL is `iso-present`
(`FAIL  iso-present  WIN11ARM_ISO unset (expected until user supplies ISO)`,
rc 1, `logs/phase-isohunt-validate.log`; drivers-present PASSes, 109 INFs).

## Search scope and counts (snapshot, `logs/phase-isohunt-search.log`)

Bounded search only (STOCKHUNT's 868180-file walk not redone):

| Scope | Files scanned | `.iso`/`.zip`/`.7z` any size | `>500MiB` (`>524288000` B) |
|---|---|---|---|
| `~/Downloads` depth 4 | 405 | 49 | 3 |
| `/home/signalss` (home) depth 3 | 11729 | 97 | 5 (17 stat errors, broken links) |
| project `tmp/`+`out/` recursive, excl. own `tmp/phase-isohunt/` | 25098 at search instant | 0 | 0 |

Project `tmp/` is shared scratch other lanes churn (a recount minutes
later in the same search log reads tmp 23870 + out 19); the stable
conclusion is `tmp/`+`out/` `.iso`/`.zip`/`.7z` count = 0 any size
(`out/` alone: 19 files, listed in search log).

Name filters (case-insensitive, task brief + WINIMG-AUDIT §3 pattern):
`win11`, `windows`, `arm64`, `2441`, `26100`. WINIMG-AUDIT itself
records only the placeholder pattern `Win11_ARM64.iso`; canonical
Microsoft filename UNKNOWN in audits. `26100`/`2441` screened as
task-specified build tokens, not as WINIMG-recorded filenames.
plausible-by-name (`>500MiB` + any filter token): **0**.
Hash rule: sha256 only for plausible Windows candidates, ≤3 —
none plausible, so **sha256 not taken** for any file this lane.

## Candidate table — deduped big files `>500MiB`, `.iso`/`.zip`/`.7z` (5)

| Size (B) | Path | Filter tokens in name | Plausible Win11 ARM64 ISO? | sha256 |
|---|---|---|---|---|
| 28837725506 | `/home/signalss/Downloads/SAMFW.COM_SM-S931B_EUX_S931BXXUCDZIF_fac.zip` | none | no — Samsung S931B firmware zip | not taken (not plausible) |
| 1317568512 | `/home/signalss/Downloads/archlinux-x86_64.iso` | none (`x86_64`) | no — Linux x86_64 ISO; ISO9660 PVD volid `ARCH_202611` (sector 32768, see Limits) | not taken (not plausible) |
| 663957918 | `/home/signalss/Archive/Archives/android-ndk-r27-linux.zip` | none | no — Android NDK zip | not taken (not plausible) |
| 611718614 | `/home/signalss/Downloads/winpe_desktop_NODRIVERS.zip` | none of `win11`/`windows`/`arm64`/`2441`/`26100` | no — WinPE zip, separate WINIMG §3 item, not a Win11 ISO | not taken (not plausible; WINIMG-recorded sha `d60f2f012fea787224e347b4c8c2e9f4ba32aca7e23e68e2ef4cc0fbc468c7c7` not re-verified this lane) |
| 590087457 | `/home/signalss/work/src17/SM-S931B_17_Opensource.zip` | none | no — S931B open-source zip | not taken (not plausible) |

Any-size token hits outside the `>500MiB` table (excluded, accounted):

- `/home/signalss/Downloads/NikGapps-crdroid-official-arm64-16-20260223-signed.zip`
  471229202 B: `arm64` token only, below threshold, Android GApps zip — not Windows.
- `/home/signalss/Downloads/Misc/tools.iso` 389120 B: no filter token,
  below threshold; ISO9660 PVD volid `CDROM`.
- Project `tmp/`+`out/`: plausible any-size count 0, ext any-size count 0.

## Method limits (honest)

No plausible ISO found, so no volume-id verdict, no `efisys` /
`bsdtar -tf` / `7z l` / `isoinfo` tree listing was needed or run on a
candidate. PVD reads above are sanity checks on the only two `.iso`
files in Downloads any-size scope that matter (archlinux, tools.iso):
python read at offset 32768, CD001, volume id at bytes 40:72 — no
mounting. Host tools present if a candidate arrives: `bsdtar`, `7z`,
`isoinfo`, `xorriso`, `strings` (all `/usr/bin/`). `strings` bounded
fallback not needed. Contents of big `.zip` files not listed (names
already disqualify; zip members could in theory nest an ISO, but no
name-plausible container exists to justify it under the ≤3 rule).

## User download spec (consolidated from WINIMG-AUDIT §3 — nothing downloaded)

Get official Microsoft Windows 11 ARM64 media yourself. Audit pattern
only: audits use placeholder `Win11_ARM64.iso`; canonical Microsoft
filename UNKNOWN in audits (a real MS name containing
Win11/Windows + ARM64, e.g. a `26100` build name, also matches the
filters above). ISO must contain `EFI/Microsoft/Boot/bootmgfw.efi`
and `sources/install.wim` (`.esd`/`.swm` layouts fail clean — convert
first via `wimlib-imagex export`). Size approx from WINIMG:
multi-GiB class; exact ISO size UNKNOWN/unrecorded (builder default
`IMAGE_SIZE_MIB=32768` is the only size evidence). Hash UNKNOWN —
record `sha256sum` on arrival, trust no listed hash.

Place at: `/home/signalss/Downloads/Win11_ARM64.iso`

```
export WIN11ARM_ISO=/home/signalss/Downloads/Win11_ARM64.iso
```

`validate.py` reads `WIN11ARM_ISO` from `config/a71.env` (not process
env), so also add `WIN11ARM_ISO=/home/signalss/Downloads/Win11_ARM64.iso`
to `config/a71.env`; the production builder accepts the env var or `--iso`.
Then rerun:

```
python3 scripts/validate.py
```

## Deliverables and cleanup

- `ISOHUNT-AUDIT.md` — this file (NEGATIVE).
- `scripts/test-isohunt.py` — stdlib NEGATIVE harness: audit tokens +
  spec tokens, live re-stat of the 5 big files, `ARCH_202611` PVD
  re-read, `validate.py` `iso-present` FAIL re-run, `config/a71.env`
  has no `WIN11ARM_ISO`. Optional argv audit path (seed copies land
  here, flipped copy must FAIL). Internal seed: flipped PVD volid rejected.
- `logs/phase-isohunt-search.log`, `logs/phase-isohunt-validate.log`,
  `logs/phase-isohunt-harness.log`, `logs/phase-isohunt-seed.log`.
- Scratch `tmp/phase-isohunt/` cleaned after seed log; harness then
  re-run post-cleanup must PASS (see harness log).
