# DTSMAP1-AUDIT — checker expected DTS paths vs DTSHUNT1 found files map (spec only)

Lane DTSMAP1. LIGHT: no builds, no device, no network, no QEMU, no file moves/copies/renames executed. Python stdlib read/name-match only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-dtsmap1/`, removed and verified absent (§5). Sources: `DTSHUNT1-AUDIT.md` found-paths/sizes table + checker-pattern quotes (§1), `scripts/check-acpi.py:716-720` live re-read (§1).

Verdict: DTSMAP-MAP-NAMED. Every checker-expected file mapped below by basename against the DTSHUNT1 found list: 3/4 mapped, 1 MISSING (`sm7150-samsung-a715f.dts`, no found file at any prefix).

## 1. Expected list — `default_dts` block, verbatim (live re-read)

Checker `scripts/check-acpi.py`, sha256 `0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000` (spot `0212bd01…60000`), size 63925.

```python
def default_dts(root):                                                              # line 716
    qcom = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom")  # line 717
    cands = [qcom / "sm7150.dtsi", qcom / "sm7150-samsung-a71.dts", qcom / "sm7150-samsung-a715f.dts",  # line 718
             Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")]  # line 719
    return [str(p) for p in cands if p.exists()]                                  # line 720
```

Fixed path strings in block: 1 base-dir string (line 717) + 4 expected files (3 via `qcom / <basename>` on line 718, 1 full path on line 719) = **expected count 4 files**.

| # | line(s) | expected path (verbatim, resolved) |
|---|---|---|
| E1 | 717+718 | `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi` |
| E2 | 717+718 | `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts` |
| E3 | 717+718 | `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a715f.dts` |
| E4 | 719 | `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts` |

No glob: fixed candidate list, `exists()`-filtered (line 720). Today at expected paths: 1/4 present (E4 only), 3/4 absent (spot §5).

## 2. Map per expected file — basename exact-match vs DTSHUNT1 found list

Genuine flags quoted verbatim from DTSHUNT1 §2 class column (rows counted in its 18 genuine sm7150 of 22 total hits; the 4 a71-substring-only rows are not mapped here — no basename matches).

| # | expected (verbatim) | basename | DTSHUNT1 row + class (verbatim) | genuine-sm7150? | found path (verbatim) / MISSING | size | directory-prefix delta (expected infix vs found infix) |
|---|---|---|---|---|---|---|---|
| E1 | `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi` | `sm7150.dtsi` | row 8: `sm7150 mainline-root, checker-name` | yes (in 18) | `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi` | 96217 | expected `linux-mainline/` present; found: no `linux-mainline/` infix — `a71-mainline/arch/arm64/boot/dts/qcom/` direct |
| E2 | `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts` | `sm7150-samsung-a71.dts` | row 7: `sm7150 mainline-root, checker-name` | yes (in 18) | `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts` | 59218 | expected `linux-mainline/` present; found: no `linux-mainline/` infix — `a71-mainline/arch/arm64/boot/dts/qcom/` direct |
| E3 | `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a715f.dts` | `sm7150-samsung-a715f.dts` | no row — DTSHUNT1 §2: `` `sm7150-samsung-a715f.dts` absent `` in both scopes (no hit) | no found file | MISSING | — | n/a — expected infix `linux-mainline/`; no found infix to compare |
| E4 | `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts` | `sm7150-sec-a71-eur-overlay-r07.dts` | row 17: `overlay a71 family, checker-selected` | yes (in 18) | `/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts` | 454763 | none — expected `linux-android/` = found `linux-android/`; found path identical to expected path |

Prefix delta summary (verbatim infix strings): E1/E2 expected `linux-mainline/` vs found (absent infix) `a71-mainline/arch/...`; E4 expected `linux-android/` vs found `linux-android/` (identical). A rename/copy spec that supplies E1/E2 under `a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/` would close the E1/E2 delta only — spec only, nothing executed this lane.

## 3. Coverage arithmetic

- Expected: 4 (E1–E4). Mapped by basename: 3 (E1, E2, E4). Missing: 1 (E3 `sm7150-samsung-a715f.dts`). Mapped fraction **3/4**.
- Present at expected path today: 1/4 (E4 only). Basename-found elsewhere: 2 (E1, E2). Found nowhere: 1 (E3, MISSING).
- Genuine-sm7150 subset: DTSHUNT1 basis 22 total hits / 18 genuine sm7150 / 4 a71-substring-only / 0 in project. Of the 3 mapped, 3/3 genuine (E1/E2 class `sm7150 mainline-root, checker-name`; E4 class `overlay a71 family, checker-selected`). The other 15 genuine rows (tmp builds, uk01, r00–r06/m51 overlays) match no expected basename and are not checker inputs.
- checker-input-complete-after-rename-spec: **N**. From table only: a spec supplying E1/E2 at the `linux-mainline/` prefix plus E4 (already exact) yields 3/4 checker inputs; E3 has no found file to rename/copy, so completeness is unreachable by rename alone (would need a new `sm7150-samsung-a715f.dts` source, out of scope).

## 4. Harness

`scripts/test-dtsmap1.py` (stdlib only, ≤30s): live re-read of checker — sha256/size pin, lines 716–720 verbatim tokens, resolved expected list (4) — plus on-disk spot of found basenames/sizes (E1 96217, E2 59218, E4 454763 present; E1–E3 absent at expected paths; E3 absent at found-prefix path too; `linux-mainline` dir absent) and this audit's tokens. `--seed` flips `DTSMAP-MAP-NAMED` → `DTSMAP-MAP-NAMEX` in a scratch copy under `tmp/phase-dtsmap1/seed/`, token check FAILs rc1, scratch copy removed by the seed run itself. Results: normal PASS rc0 (`logs/phase-dtsmap1-harness.log`), seed FAIL rc1 (`logs/phase-dtsmap1-seed.log`), post-cleanup PASS rc0 (`logs/phase-dtsmap1-harness-postclean.log`).

## 5. Cleanup / hash spot

Scratch `tmp/phase-dtsmap1/` created only by seed run, removed by it, verified absent after seed and after post-cleanup PASS (§4 logs). Hash spot: checker sha256 `0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000` unchanged (read-only this lane). No files moved/copied/renamed; no modifications outside deliverables (`DTSMAP1-AUDIT.md`, `scripts/test-dtsmap1.py`, `logs/phase-dtsmap1-*.log`).

## Verdict

DTSMAP-MAP-NAMED — table complete, all 4 expected rows named: expected 4, mapped 3 (E1 `sm7150.dtsi` 96217, E2 `sm7150-samsung-a71.dts` 59218, E4 overlay-r07 454763 exact-path), missing 1 (E3 `sm7150-samsung-a715f.dts` MISSING). Prefix delta: E1/E2 `linux-mainline/` expected vs no infix found; E4 `linux-android/` = `linux-android/`. checker-input-complete-after-rename-spec: N (3/4; E3 has no source file).
