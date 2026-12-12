# DTSHUNT1-AUDIT — sm7150 DTS checker inputs hunt

Lane DTSHUNT1. LIGHT: no builds, no device, no network, no QEMU. Python stdlib `os.walk`/name-match only, no content parse beyond 1-line header spot (§2). `nice -n 10`, ≤45s hard cap. Scratch only `tmp/phase-dtshunt1/`, removed and verified absent (§6). Checker itself not run this lane (census only).

Verdict: DTSHUNT-INPUTS-FOUND. `sm7150.dtsi` + `sm7150-samsung-a71.dts` wanted by the checker exist on disk, but at `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/` — without the `linux-mainline/` infix the checker looks under. The checker default path `/home/signalss/a71-mainline/linux-mainline/` is absent, so `default_dts` still collapses to overlay-r07 only and the 16/0/247 baseline stands.

## 1. Checker input patterns (live, verbatim)

- Checker: `scripts/check-acpi.py`, sha256 `0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000`, size 63925 (matches CHECKDRIFT1 pin `0212bd01…60000`).
- `default_dts` lines 716-720:

```python
def default_dts(root):
    qcom = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom")
    cands = [qcom / "sm7150.dtsi", qcom / "sm7150-samsung-a71.dts", qcom / "sm7150-samsung-a715f.dts",
             Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")]
    return [str(p) for p in cands if p.exists()]
```

Expected paths list (4):

1. `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi`
2. `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts`
3. `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a715f.dts`
4. `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts` (overlay)

- `default_stock_dts` lines 723-734 (auxiliary, feeds pass=16 too): `sdmmagpie.dtsi`, `sdmmagpie-usb.dtsi`, `sdmmagpie-camera.dtsi` under `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom/` — all 3 present (82174 / 13866 / 33029 bytes).
- `--dts` help line 741: "auto-located mainline + overlay r07". No glob: fixed candidate list, `exists()`-filtered.

## 2. Disk census

Scopes (disjoint, `.git` pruned):

- `/home/signalss/galaxy-a71-win11arm` (project root) — exists
- `/home/signalss/a71-mainline` (sibling tree named in CHECKDRIFT1; covers `linux-android/` subdir — exists — and absent `linux-mainline/` subdir — absent)

Patterns applied (filename, case-insensitive, union): `*sm7150*.dts*`, `*sm7150*.dtsi`, `*a71*.dts*`, `*7150*.dts*`. Census: 215229 files scanned in 1.93s, 22 hits (≤30 rows, remainder 0). Of these, 18 are genuine sm7150 files; 4 match only via `a71` substring (`tbs-a711`, `dra71*`) and are unrelated SoCs.

| # | size | path | class |
|---|---|---|---|
| 1 | 11223 | `/home/signalss/a71-mainline/arch/arm/boot/dts/allwinner/sun8i-a83t-tbs-a711.dts` | a71-substring only |
| 2 | 7231 | `/home/signalss/a71-mainline/arch/arm/boot/dts/ti/omap/dra71-evm.dts` | a71-substring only |
| 3 | 345 | `/home/signalss/a71-mainline/arch/arm/boot/dts/ti/omap/dra71x.dtsi` | a71-substring only |
| 4 | 133892 | `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/.sm7150-samsung-a71-uk01.dtb.dts.tmp` | sm7150 build tmp |
| 5 | 133460 | `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/.sm7150-samsung-a71.dtb.dts.tmp` | sm7150 build tmp |
| 6 | 911 | `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71-uk01.dts` | sm7150 mainline-root |
| 7 | 59218 | `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts` | sm7150 mainline-root, checker-name |
| 8 | 96217 | `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi` | sm7150 mainline-root, checker-name |
| 9 | 6340 | `/home/signalss/a71-mainline/linux-android/arch/arm/boot/dts/dra71-evm.dts` | a71-substring only |
| 10 | 422743 | `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r00.dts` | overlay a71 family |
| 11 | 425114 | `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r01.dts` | overlay a71 family |
| 12 | 433240 | `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r02.dts` | overlay a71 family |
| 13 | 434062 | `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r03.dts` | overlay a71 family |
| 14 | 449892 | `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r04.dts` | overlay a71 family |
| 15 | 450080 | `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r05.dts` | overlay a71 family |
| 16 | 454575 | `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r06.dts` | overlay a71 family |
| 17 | 454763 | `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts` | overlay a71 family, checker-selected |
| 18 | 458653 | `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-m51-eur-overlay-r00.dts` | overlay m51 family |
| 19 | 458935 | `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-m51-eur-overlay-r01.dts` | overlay m51 family |
| 20 | 497734 | `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-m51-eur-overlay-r02.dts` | overlay m51 family |
| 21 | 497976 | `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-m51-eur-overlay-r04.dts` | overlay m51 family |
| 22 | 498026 | `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-m51-eur-overlay-r05.dts` | overlay m51 family |

Counts basis: total hits 22, sm7150 hits 18, a71-substring-only 4, project-root hits 0. `sm7150-samsung-a715f.dts` absent in both scopes (no hit). 1-line header spot: rows 6-8 first line `// SPDX-License-Identifier: GPL-2.0-only`; row 17 first line `/dts-v1/;`.

Key point: rows 7-8 (`sm7150.dtsi` 96217, `sm7150-samsung-a71.dts` 59218) are exactly checker candidates 1-2, but one directory level up: checker wants `a71-mainline/linux-mainline/arch/...`, disk has `a71-mainline/arch/...`. `a71-mainline` root is itself a kernel tree (`arch/`, `Makefile`, …) holding `linux-android/` as a subdir — the `linux-mainline/` subdir the checker expects does not exist.

## 3. Overlay-only control (passes=16 basis)

Checker-selected overlay inputs (from §1 pattern 4): exactly 1 file present:

| size | path |
|---|---|
| 454763 | `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts` |

That single file is the entire `default_dts` result today (candidates 1-3 absent) — the passes=16 basis named in CHECKDRIFT1 §2/§4. Wider overlay family on disk (rows 10-22, r00-r07 a71 + r00/r01/r02/r04/r05 m51) is not selected by the checker default; r07 only. Stock-dts auxiliary (separate default, §1): 3 files present.

## 4. Harness

`scripts/test-dtshunt1.py` (stdlib only, ≤45s): live re-census (same scopes/patterns, `.git` pruned) asserting checker sha/size, lines 716-720 tokens, `linux-mainline` absent / `linux-android` present, hit counts 22 total / 18 sm7150 / 4 substring-only / 0 project, exact sizes of rows 6-8+17 and the 3 stock files, `a715f` absent, checker candidates 1-3 absent + candidate 4 present, and this audit's tokens. Scanned-file total not asserted (build artifacts churn). `--seed` flips `DTSHUNT-INPUTS-FOUND` → `DTSHUNT-INPUTS-FOUNX` in a scratch copy under `tmp/phase-dtshunt1/seed/`, token check FAILs rc1, scratch copy removed by the seed run itself. Results: normal PASS rc0 (`logs/phase-dtshunt1-harness.log`), seed FAIL rc1 (`logs/phase-dtshunt1-seed.log`), post-cleanup PASS rc0 (`logs/phase-dtshunt1-harness-postclean.log`).

## 5. Cleanup / hash spot

Scratch `tmp/phase-dtshunt1/` (census script only) removed; verified absent. Hash spot: checker sha256 `0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000` unchanged (read-only this lane). No files modified outside deliverables (`DTSHUNT1-AUDIT.md`, `scripts/test-dtshunt1.py`, `logs/phase-dtshunt1-*.log`).

## Verdict

DTSHUNT-INPUTS-FOUND. Checker patterns short? Yes — fixed paths, no glob, `exists()` filter (lines 716-720). sm7150 DTS hits: 22 total pattern hits, 18 genuine sm7150, including checker-named `sm7150.dtsi` (96217) and `sm7150-samsung-a71.dts` (59218) at `a71-mainline/arch/arm64/boot/dts/qcom/` (no `linux-mainline/` infix); `sm7150-samsung-a715f.dts` absent. Overlay inputs: 1 checker-selected (`sm7150-sec-a71-eur-overlay-r07.dts`, 454763) — the passes=16 basis. Feeding the checker the mainline-root files via `--dts` would restore the GMU-era input set; doing so is out of scope this lane.
