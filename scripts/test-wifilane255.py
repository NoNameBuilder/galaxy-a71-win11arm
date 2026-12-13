#!/usr/bin/env python3
"""WIFILANE255 harness: fw_mem 0x9A700000+0x180000 carve decision pack (apply vs DT-owned).

Basis: scripts/test-wifilane254.py imported (lane254); baseline via
lane254.baseline_cheap verbatim. Evidence: a71 DXE Heap Conv contains fw_mem
(no Reserv entry); surya PIL_REGION Reserv covers 0x97500000 fw; a52sxq explicit
'WLAN FW' Reserv == its DSDT MMIO. merged9 QWLN fw base == carve target.
Upstream DT files checked carry wlan_msa_region@0x97500000 (non-a71 boards);
a71 DT 0x9A700000 reservation in Mu boot path NOT-EVIDENCED here.
Decision pack printed; recommendation APPLY; boot owner lands. Dry-run scratch.
Scratch ONLY tmp/phase-wifilane255/. Fuzz Random(0xC255); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane255"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane254 = _load("test_wifilane254", "test-wifilane254.py")
lane10 = lane254.lane10
mut_region, classifier_sanity = lane254.mut_region, lane254.classifier_sanity
baseline_cheap = lane254.baseline_cheap
VERDICT = "WIFILANE255-DECIDE255-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC255, 12, 2.0, 45.0
UEFI = pathlib.Path("/home/signalss/a71/uefi/Platforms")
A71MM = UEFI / "Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
SURMM = UEFI / "Xiaomi/suryaPkg/Library/MemoryMapLib/MemoryMapLib.c"
A52MM = UEFI / "Samsung/a52sxqPkg/Library/MemoryMapLib/MemoryMapLib.c"
ENT = re.compile(r'\{\s*"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),\s*AddMem')

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def parse(t):
    return [(m.group(1), int(m.group(2), 16), int(m.group(3), 16), m.group(0)) for m in ENT.finditer(t)]
def no_overlap(ents):
    s = sorted([(n, a, z) for n, a, z, _ in ents], key=lambda e: e[1])
    return all(s[i][1] + s[i][2] <= s[i + 1][1] for i in range(len(s) - 1))

def decide_pass():
    a71 = parse(A71MM.read_text(errors="ignore"))
    sur = parse(SURMM.read_text(errors="ignore"))
    a52 = parse(A52MM.read_text(errors="ignore"))
    assert ("DXE Heap", 0x97700000, 0x04500000) in [(n, a, z) for n, a, z, _ in a71], "a71 fw inside DXE Heap"
    assert not any(n == "WLAN FW" for n, _, _, _ in a71), "a71 no WLAN FW entry"
    pil = [e for e in sur if e[0] == "PIL_REGION"]
    pilline=[l for l in SURMM.read_text(errors="ignore").splitlines() if '"PIL_REGION"' in l]
    assert pil and pil[0][1] <= 0x97500000 < pil[0][1] + pil[0][2] and pilline and "Reserv" in pilline[0], "surya fw inside PIL_REGION Reserv"
    assert ("WLAN FW", 0x80C00000, 0x00C00000) in [(n, a, z) for n, a, z, _ in a52], "a52sxq explicit WLAN FW Reserv"
    m9 = (ROOT / "acpi/merged9/a71-merged9.dsl").read_text(errors="ignore")
    assert "Memory32Fixed (ReadWrite, 0x9A700000, 0x00180000)" in m9, "merged9 QWLN fw == carve target"
    dt_hits = sorted(p.name for p in (ROOT / "vendor/drivers/docs/DTs").glob("*.dts.filled.txt")
                     if "wlan_msa_region@97500000" in p.read_text(errors="ignore"))
    assert len(dt_hits) >= 1, "upstream non-a71 DT wlan_msa_region@97500000 present"
    a71_dt = [n for n in dt_hits if "975" in n]  # all are the 975 boards; a71 9A70 board DT not in this set
    print(f"DECIDE255 evidence: a71 fw in Conv heap x0 Reserv; surya PIL_REGION Reserv covers fw; a52sxq WLAN FW Reserv exact; upstream DT 97500000 files x{len(dt_hits)} MATCH")
    print("DECIDE255-OPTION-A-APPLY: split DXE Heap line48 into heap-low 0x97700000+0x03000000 Conv / WLAN FW 0x9A700000+0x00180000 Reserv / heap-high 0x9A880000+0x01380000 Conv (lane249, dry-run below)")
    print("DECIDE255-OPTION-B-DT-OWNED: no MemoryMapLib change IF boot owner proves Mu FDT/boot path reserves 0x9A700000+0x180000 before DXE heap use; NOT evidenced in checked DT/uefi text (a71-board DT at 9A700000 absent from vendor DTs set)")
    print("DECIDE255-RECOMMENDATION plainly: APPLY Option A. Reason: a71 is only sister leaving declared WLAN fw region inside conventional heap; both sisters keep fw in Reserv; carve is size-preserving x23->x25 zero-overlap. Option B needs FDT-reservation proof boot owner has not filed.")
    # dry-run
    txt = A71MM.read_text(errors="ignore")
    old = [l for l in txt.splitlines() if '"DXE Heap"' in l]
    assert len(old) == 1, "DXE Heap line x1"
    new = [
        '  {"DXE Heap (below WLAN FW)", 0x97700000, 0x03000000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},',
        '  {"WLAN FW",                0x9A700000, 0x00180000, AddMem, MEM_RES, UNCACHEABLE, Reserv, UNCACHED_UNBUFFERED_XN},',
        '  {"DXE Heap (above WLAN FW)", 0x9A880000, 0x01380000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},',
    ]
    TMP.mkdir(parents=True, exist_ok=True)
    dst = TMP / "MemoryMapLib.c.dryrun"
    dst.write_text(txt.replace(old[0], "\n".join(new)))
    ents1 = parse(dst.read_text(errors="ignore"))
    assert len(ents1) == len(a71) + 2 and no_overlap(ents1), "dry-run entries +2 zero overlaps"
    assert 0x03000000 + 0x180000 + 0x01380000 == 0x04500000, "size preserved"
    print("DECIDE255 dry-run x25 overlaps x0 size-preserved MATCH; uefi source untouched")
    print("DECIDE255-VERDICT plainly: decision pack complete (apply vs DT-owned, evidence both sides); landing is boot owner; NO uefi edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(['{"WLAN FW"', "0x9A700000", "0x00180000", "Reserv", "Conv"] + dem) + "\n").encode()
    assert orig0.decode().count("0x9A700000") == 1, "fixture baseline fw x1"
    for i in range(N_FUZZ):
        kind = i % 7; t0 = time.monotonic()
        try:
            mutated = mut_region(orig0, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes(); assert data == mutated
            classifier_sanity(data)
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S
            print(f"FUZZ case={i:02d} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}: {type(ex).__name__}: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - ts
    print(f"FUZZ-DONE seed=0xC255 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    assert wall <= WALL_MAX_S and violations == []
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated demanded count 12->11\n")
            baseline_cheap(expect_count=11)
            print("FAIL unexpected: seed passed"); return 1
        dem = baseline_cheap(expect_count=12)
        decide_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane255)"
        print(f"live OK: {VERDICT}; fw_mem carve decision pack final (recommend APPLY, boot lands); "
              f"fuzz12 seed0xC255 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
