#!/usr/bin/env python3
"""SRMDAT1 harness: stdlib live re-walk, same scopes/cap as census. <=45s."""
import hashlib, os, shutil, sys, time

ROOT = "/home/signalss/galaxy-a71-win11arm"
SCRATCH = os.path.join(ROOT, "tmp/phase-srmdat1")
AUDIT = os.path.join(ROOT, "SRMDAT1-AUDIT.md")
CAP = 45.0
COMP = {"paneldriver.sys", "bridgedriver.sys", "qcdispproxy.sys"}
SCOPES = [
    ("GPU13-Graphics", f"{ROOT}/vendor/drivers/Drivers/Graphics", [], 31, True),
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
    "SRMDAT-NOT-ON-DISK",
    "\\SystemRoot\\system32\\qcdxsrmstore.dat",
    "0x142fd0", "0x143030", "0x18b270", "0x18a7c0", "0x18b330",
    "paneldriver.sys", "bridgedriver.sys", "qcdispproxy.sys",
    "qcdxsrmstore.dat", "srmstore",
]

def walk(root, prune_top):
    count = 0; dat = []; stem = []; comp = []; names = set()
    stack = [root]
    while stack:
        d = stack.pop()
        try:
            it = os.scandir(d)
        except OSError:
            continue
        with it:
            for e in it:
                try:
                    if e.is_dir(follow_symlinks=False):
                        if e.name == ".git":
                            continue
                        if d == root and e.name in prune_top:
                            continue
                        if e.path == SCRATCH:
                            continue
                        stack.append(e.path)
                    elif e.is_file(follow_symlinks=True):
                        count += 1
                        low = e.name.lower()
                        names.add(low)
                        if low == "qcdxsrmstore.dat":
                            dat.append(e.path)
                        if "srmstore" in os.path.splitext(low)[0]:
                            stem.append(e.path)
                        if low in COMP:
                            comp.append(e.path)
                except OSError:
                    continue
    return count, dat, stem, comp, names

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
    # Positive control: DXKM sys from GPU19 (size+full sha).
    dxkm = f"{ROOT}/vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
    try:
        data = open(dxkm, "rb").read()
        sha = hashlib.sha256(data).hexdigest()
        if len(data) != 2875504:
            errs.append(f"DXKM size {len(data)} != 2875504")
        if sha != "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c":
            errs.append(f"DXKM sha drift {sha}")
        if sha not in text:
            errs.append("DXKM sha token missing in audit")
    except OSError as ex:
        errs.append(f"DXKM unreadable: {ex}")
    for label, root, prune, floor, exact in SCOPES:
        if time.time() - t0 > CAP:
            errs.append(f"CAP_EXCEEDED_45S before {label}")
            break
        if not os.path.isdir(root):
            errs.append(f"scope missing: {label} {root}")
            continue
        count, dat, stem, comp, names = walk(root, prune)
        print(f"{label} files={count} dat={len(dat)} stem_srmstore={len(stem)} comp={len(comp)}")
        if dat:
            errs.append(f"{label} dat hits: {dat}")
        if stem:
            errs.append(f"{label} stem hits: {stem}")
        if comp:
            errs.append(f"{label} comp hits: {comp}")
        if exact and count != floor:
            errs.append(f"{label} files {count} != exact {floor}")
        if not exact and count < floor:
            errs.append(f"{label} files {count} < census floor {floor}")
        if label == "GPU13-Graphics" and "qcdxkm7150.sys" not in names:
            errs.append("positive control qcdxkm7150.sys not walked in Graphics")
        if label == "WIFI3-galaxy" and "wlanmdsp.mbn" not in names:
            errs.append("positive control wlanmdsp.mbn not walked in galaxy")
        if label == "WIFI3-galaxy" and "test-srmdat1.py" not in names:
            errs.append("positive control test-srmdat1.py not walked in galaxy")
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
            flipped = txt.replace("SRMDAT-NOT-ON-DISK", "SRMDAT-XOT-ON-DISK")
            assert flipped != txt
            open(audit, "w", encoding="utf-8").write(flipped)
            print(f"SEED flipped verdict token in {audit}")
        errs = check(audit)
        if errs:
            for e in errs:
                print(f"FAIL {e}")
            print("SRMDAT1-HARNESS FAIL")
            return 1
        print("SRMDAT1-HARNESS PASS")
        return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
