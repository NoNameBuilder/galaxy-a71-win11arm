#!/usr/bin/env python3
"""DISPPROXYINF1 harness: stdlib os.walk re-census, same scopes/cap. <=45s."""
import os, shutil, sys, time

ROOT = "/home/signalss/galaxy-a71-win11arm"
SCRATCH = os.path.join(ROOT, "tmp/phase-dispproxyinf1")
AUDIT = os.path.join(ROOT, "DISPPROXYINF1-AUDIT.md")
CAP = 45.0
GRAPHICS = f"{ROOT}/vendor/drivers/Drivers/Graphics"
TRIO = ("paneldriver.sys", "bridgedriver.sys", "qcdispproxy.sys")
TOKENS_FLAG = ("panel", "proxy", "bridge", "display")
# (label, dir, prune_top, floor_files, exact)
SCOPES = [
    ("GPU13-Graphics", GRAPHICS, [], 31, True),
    ("WIFI3-galaxy", ROOT, [], 32392, False),
    ("WIFI3-a71-mainline", "/home/signalss/a71-mainline", [], 183026, False),
    ("WIFI3-a71-uefi", "/home/signalss/a71/uefi", ["Build"], 19064, False),
    ("WIFI3-hakios", "/home/signalss/a71/hakios", [], 1816, False),
    ("WIFI3-hakios-devices", "/home/signalss/a71/hakios-devices", [], 1742, False),
    ("WIFI3-artifacts", "/home/signalss/a71/artifacts", [], 5, False),
    ("WIFI3-UniXNU", "/home/signalss/a71/UniXNU", [], 14212, False),
    ("WIFI3-UniXNU-sweet", "/home/signalss/a71/UniXNU-sweet", [], 62, False),
    ("WIFI3-xnu", "/home/signalss/a71/xnu-12377-hakios", [], 11477, False),
    ("WIFI3-xnu-deps", "/home/signalss/a71/xnu-12377-hakios-deps", [], 17611, False),
]
TOKENS = [
    "DISPPROXYINF-BASENAMES-NAMED",
    GRAPHICS,
    "qcdx7150.inf", "qcdxkm7150.sys",
    "paneldriver.sys", "bridgedriver.sys", "qcdispproxy.sys",
    "\\SystemRoot\\System32\\drivers\\qcdispproxy.sys",
    "\\SystemRoot\\System32\\drivers\\paneldriver.sys",
    "\\SystemRoot\\System32\\drivers\\bridgedriver.sys",
    "\\SystemRoot\\system32\\qcdxsrmstore.dat",
    "0x142fd0", "0x143030", "0x18a7c0", "0x18b270", "0x18b330",
]

def walk(root, prune_top):
    count = 0; inf = []; sysl = []; trio = {n: 0 for n in TRIO}; names = set(); ext = {}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d != ".git"]
        if dirpath == root:
            dirnames[:] = [d for d in dirnames if d not in prune_top]
        if os.path.join(dirpath, "") == SCRATCH + os.sep:
            dirnames[:] = []
        # prune this lane's scratch dir itself
        dirnames[:] = [d for d in dirnames if os.path.join(dirpath, d) != SCRATCH]
        for f in filenames:
            count += 1
            low = f.lower()
            names.add(low)
            e = os.path.splitext(low)[1]
            ext[e] = ext.get(e, 0) + 1
            if e == ".inf":
                inf.append(f)
            elif e == ".sys":
                sysl.append(f)
            if low in trio:
                trio[low] += 1
    return count, inf, sysl, trio, names, ext

def flagged(names):
    return sorted(n for n in names if any(t in n.lower() for t in TOKENS_FLAG))

def check(audit_path):
    errs = []
    t0 = time.time()
    try:
        text = open(audit_path, encoding="utf-8").read()
    except OSError as ex:
        return [f"audit unreadable: {ex}"]
    for tok in TOKENS:
        if tok not in text:
            errs.append(f"token missing: {tok!r}")
    for label, root, prune, floor, exact in SCOPES:
        if time.time() - t0 > CAP:
            errs.append(f"CAP_EXCEEDED_45S before {label}")
            break
        if not os.path.isdir(root):
            errs.append(f"scope missing: {label} {root}")
            continue
        count, inf, sysl, trio, names, ext = walk(root, prune)
        print(f"{label} files={count} inf={len(inf)} sys={len(sysl)} trio={trio}")
        if any(trio.values()):
            errs.append(f"{label} trio hits: {trio}")
        if exact and count != floor:
            errs.append(f"{label} files {count} != exact {floor}")
        if not exact and count < floor:
            errs.append(f"{label} files {count} < census floor {floor}")
        if label == "GPU13-Graphics":
            if sorted(n.lower() for n in inf) != ["qcdx7150.inf"]:
                errs.append(f"Graphics inf basenames != [qcdx7150.inf]: {sorted(inf)}")
            if sorted(n.lower() for n in sysl) != ["qcdxkm7150.sys"]:
                errs.append(f"Graphics sys basenames != [qcdxkm7150.sys]: {sorted(sysl)}")
            if flagged(inf):
                errs.append(f"Graphics inf flagged non-empty: {flagged(inf)}")
            if flagged(sysl):
                errs.append(f"Graphics sys flagged non-empty: {flagged(sysl)}")
            if ext != {".dll": 26, ".inf": 1, ".sys": 1, ".cat": 1, ".mbn": 2}:
                errs.append(f"Graphics ext census drift: {ext}")
        if label == "GPU13-Graphics" and "qcdxkm7150.sys" not in names:
            errs.append("positive control qcdxkm7150.sys not walked in Graphics")
        if label == "WIFI3-galaxy" and "wlanmdsp.mbn" not in names:
            errs.append("positive control wlanmdsp.mbn not walked in galaxy")
        if label == "WIFI3-galaxy" and "test-dispproxyinf1.py" not in names:
            errs.append("positive control test-dispproxyinf1.py not walked in galaxy")
    el = time.time() - t0
    print(f"elapsed={el:.2f}s cap={CAP}s")
    if el > CAP:
        errs.append("CAP_EXCEEDED_45S")
    return errs

def main():
    seed = "--seed" in sys.argv
    audit = AUDIT
    try:
        if seed:
            os.makedirs(SCRATCH, exist_ok=True)
            audit = os.path.join(SCRATCH, "audit-seed.md")
            txt = open(AUDIT, encoding="utf-8").read()
            flipped = txt.replace("DISPPROXYINF-BASENAMES-NAMED", "DISPPROXYINF-BASENAMES-XAMED")
            assert flipped != txt
            open(audit, "w", encoding="utf-8").write(flipped)
            print(f"SEED flipped verdict token in {audit}")
        errs = check(audit)
        if errs:
            for e in errs:
                print(f"FAIL {e}")
            print("DISPPROXYINF1-HARNESS FAIL")
            return 1
        print("DISPPROXYINF1-HARNESS PASS")
        return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
