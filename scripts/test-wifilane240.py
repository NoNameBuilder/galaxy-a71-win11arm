#!/usr/bin/env python3
"""WIFILANE240 harness: Mu-Silicium tree inventory a71 vs surya vs a52sxq (read-only).

Basis: scripts/test-wifilane239.py imported (lane239) for DEM189 chain. UEFI tree
/home/signalss/a71/uefi (outside repo, read-only here). Measured: pkg file counts
a71Pkg x25, suryaPkg x11, a52sxqPkg x11; a71.dsc:149-150 ACPI tables commented
('#a71/AcpiTables.inf') vs surya.dsc:85 + a52sxq.dsc:90 active; Silicium-ACPI/Platforms/Samsung/a71 holds FP-PROPOSAL.txt only, no AcpiTables.inf/DSDT.aml
(surya/a52sxq have both);
'wlan' text in pkgs x0/x0/x1 (a52sxq MemoryMapLib.c:21 'WLAN FW' 0x80C00000+
0xC00000). Proposal-only to ACPI/boot owner; no uefi edit, no compiling.
Scratch ONLY tmp/phase-wifilane240/. Fuzz Random(0xC240); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane240"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane239 = _load("test_wifilane239", "test-wifilane239.py")
lane10 = lane239.lane10
uruns, mut_region, classifier_sanity, aruns = lane239.uruns, lane239.mut_region, lane239.classifier_sanity, lane239.aruns
DEM189, DEM_OFF = lane239.DEM189, lane239.DEM_OFF
VERDICT = "WIFILANE240-MUINV240-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC240, 12, 2.0, 45.0
UEFI = pathlib.Path("/home/signalss/a71/uefi")
PKGS = {
 "a71Pkg": UEFI / "Platforms/Samsung/a71Pkg",
 "suryaPkg": UEFI / "Platforms/Xiaomi/suryaPkg",
 "a52sxqPkg": UEFI / "Platforms/Samsung/a52sxqPkg",
}
COUNTS = {"a71Pkg": 25, "suryaPkg": 11, "a52sxqPkg": 11}
WLAN_X = {"a71Pkg": 0, "suryaPkg": 0, "a52sxqPkg": 1}
SUFFIXES = {".dsc", ".fdf", ".inc", ".inf", ".dec", ".asl", ".dsl", ".py", ".c", ".h", ".md", ".txt"}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane239.lane238.lane237.lane236.lane235.lane234.lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane239.lane238.lane237.lane236.lane235.lane234.lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane239.lane238.lane237.lane236.lane235.lane234.lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def wlan_count(root):
    n = 0
    for p in root.rglob("*"):
        if p.is_file() and p.suffix.lower() in SUFFIXES and p.stat().st_size < 3000000:
            n += p.read_text(errors="ignore").lower().count("wlan")
    return n

def muinv_pass():
    for name, root in PKGS.items():
        files = [p for p in root.rglob("*") if p.is_file()]
        assert len(files) == COUNTS[name], f"{name} files x{COUNTS[name]} exact (got x{len(files)})"
        assert wlan_count(root) == WLAN_X[name], f"{name} 'wlan' text x{WLAN_X[name]} exact"
        print(f"MUINV240 {name} files x{COUNTS[name]} wlan-text x{WLAN_X[name]} MATCH")
    a71dsc = (PKGS["a71Pkg"] / "a71.dsc").read_text(errors="ignore").splitlines()
    assert a71dsc[148].strip() == "# a71 ACPI tables are not extracted yet.", "a71.dsc:149 comment exact"
    assert a71dsc[149].strip() == "#a71/AcpiTables.inf", "a71.dsc:150 commented AcpiTables exact"
    suryadsc = (PKGS["suryaPkg"] / "surya.dsc").read_text(errors="ignore").splitlines()
    assert suryadsc[84].strip() == "surya/AcpiTables.inf", "surya.dsc:85 active AcpiTables exact"
    a52dsc = (PKGS["a52sxqPkg"] / "a52sxq.dsc").read_text(errors="ignore").splitlines()
    assert a52dsc[89].strip() == "a52sxq/AcpiTables.inf", "a52sxq.dsc:90 active AcpiTables exact"
    sacpi = UEFI / "Silicium-ACPI/Platforms"
    a71dir = sacpi / "Samsung/a71"
    assert a71dir.exists() and sorted(p.name for p in a71dir.iterdir()) == ["FP-PROPOSAL.txt"], "Silicium-ACPI Samsung/a71 holds FP-PROPOSAL.txt only"
    assert not (a71dir / "AcpiTables.inf").exists() and not (a71dir / "DSDT.aml").exists(), "a71 AcpiTables.inf/DSDT.aml ABSENT"
    for dev in ["Xiaomi/surya", "Samsung/a52sxq"]:
        assert (sacpi / dev / "AcpiTables.inf").exists() and (sacpi / dev / "DSDT.aml").exists(), f"{dev} AcpiTables.inf+DSDT.aml present"
    sinf = (sacpi / "Xiaomi/surya/AcpiTables.inf").read_text(errors="ignore")
    assert sinf.count("ASL|") == 11 and "ASL|DSDT.aml" in sinf and "ASL|Moorea/APIC.aml" in sinf, "surya AcpiTables.inf ASL x11 pinned"
    mm = (PKGS["a52sxqPkg"] / "Library/MemoryMapLib/MemoryMapLib.c").read_text(errors="ignore").splitlines()
    assert '"WLAN FW"' in mm[20] and "0x80C00000" in mm[20] and "0x00C00000" in mm[20], "a52sxq MemoryMapLib.c:21 WLAN FW entry exact"
    print("MUINV240 a71.dsc AcpiTables commented x1 vs surya/a52sxq active x2; Silicium-ACPI a71 absent MATCH")
    print("MUINV240-PROPOSAL-FOR-ACPI/BOOT-OWNER: add Silicium-ACPI/Platforms/Samsung/a71/{AcpiTables.inf,DSDT.aml,...} + uncomment a71.dsc:150 (mirrors surya/a52sxq); uefi tree read-only here, NOT applied")
    print("MUINV240-VERDICT plainly: a71 has no in-tree WiFi ACPI tables yet; gap is extraction/landing, not WiFi-node content; no edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(["#a71/AcpiTables.inf", "surya/AcpiTables.inf", "a52sxq/AcpiTables.inf", '"WLAN FW"'] + dem) + "\n").encode()
    assert orig0.decode().count("AcpiTables.inf") == 3, "fixture baseline AcpiTables x3"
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
    print(f"FUZZ-DONE seed=0xC240 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        muinv_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane240)"
        print(f"live OK: {VERDICT}; Mu inventory pinned (a71 AcpiTables gap proposal-only, no uefi edit); "
              f"fuzz12 seed0xC240 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
