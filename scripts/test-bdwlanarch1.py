#!/usr/bin/env python3
"""BDWLANARCH1 harness: live re-list archives in WIFI3 scope, assert census pins (stdlib only)."""
import collections, hashlib, os, pathlib, shutil, signal, sys, tarfile, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "BDWLANARCH1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-bdwlanarch1"
SCOPES = [
 ("/home/signalss/galaxy-a71-win11arm", ()),
 ("/home/signalss/a71-mainline", ()),
 ("/home/signalss/a71/uefi", ("Build", ".git")),
 ("/home/signalss/a71/hakios", ()),
 ("/home/signalss/a71/hakios-devices", ()),
 ("/home/signalss/a71/artifacts", ()),
 ("/home/signalss/a71/UniXNU", ()),
 ("/home/signalss/a71/UniXNU-sweet", ()),
 ("/home/signalss/a71/xnu-12377-hakios", ()),
 ("/home/signalss/a71/xnu-12377-hakios-deps", ()),
]
# per-scope (zip,tar,tar.gz,tgz,7z,lz4) live actuals, BDWLANARCH1-AUDIT.md section 2
PINS = {
 "/home/signalss/galaxy-a71-win11arm": (0, 0, 0, 0, 0, 0),
 "/home/signalss/a71-mainline": (0, 0, 0, 0, 0, 25),
 "/home/signalss/a71/uefi": (0, 0, 0, 0, 0, 0),
 "/home/signalss/a71/hakios": (0, 0, 0, 0, 0, 0),
 "/home/signalss/a71/hakios-devices": (0, 0, 0, 0, 0, 0),
 "/home/signalss/a71/artifacts": (0, 1, 0, 0, 0, 0),
 "/home/signalss/a71/UniXNU": (6, 2, 0, 0, 0, 0),
 "/home/signalss/a71/UniXNU-sweet": (0, 0, 0, 0, 0, 0),
 "/home/signalss/a71/xnu-12377-hakios": (0, 0, 0, 0, 0, 0),
 "/home/signalss/a71/xnu-12377-hakios-deps": (0, 0, 0, 0, 0, 0),
}
CLASSES = ("zip", "tar", "tar.gz", "tgz", "7z", "lz4")
TOT = dict(zip(CLASSES, (6, 3, 0, 0, 0, 25)))
LISTED = {"zip": 6, "tar": 3, "tar.gz": 0, "tgz": 0}
ENTRIES = {"zip": 192, "tar": 22738, "tar.gz": 0, "tgz": 0}
NEED = ("bdwlan", "regdb", "wlanmdsp")
STAGED = {  # read-only spot pins (WIFI2/WIFI3), trees unmodified by this lane
 "vendor/drivers/Drivers/WLAN/WLANMDSP.MBN": (3983056, "74a3040c1399b99abeed4b60e87af72682c3395f29fb1c2155e930d655bfcd8e"),
 "vendor/drivers/Drivers/WLAN/bdwlan.bin": (26328, "902d380c3a59f5af480d5e4f748a5b577dadcb99b602d27a54ddc88724fe8fd9"),
}
TOKENS = ["BDWLANARCH-NOT-IN-ARCHIVES", "BDWLANARCH1", "264393", "295177",
 "zip=6", "tar=3", "tar.gz=0", "tgz=0", "7z=0", "lz4=25",
 "zip=192", "tar=22738", "UNSEARCHED-CLASS", "NO-STD-LIST", "SKIP-GT500MB",
 "NOT-ON-DISK", "bdwlan30.bin", "regdb.bin", "wlanmdsp",
 "/home/signalss/galaxy-a71-win11arm", "/home/signalss/a71-mainline",
 "74a3040c1399b99abeed4b60e87af72682c3395f29fb1c2155e930d655bfcd8e"]

class TO(Exception): pass
signal.signal(signal.SIGALRM, lambda s, f: (_ for _ in ()).throw(TO()))

def cls_of(name):
    lf = name.lower()
    for suf, cl in ((".tar.gz", "tar.gz"), (".tgz", "tgz"), (".zip", "zip"), (".tar", "tar"), (".7z", "7z"), (".lz4", "lz4")):
        if lf.endswith(suf): return cl
    return None

def hit(name):
    b = name.replace("\\", "/").rsplit("/", 1)[-1].lower()
    return any(k in b for k in NEED)

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""): h.update(c)
    return h.hexdigest()

def live():
    per, arch = {}, []
    for root, excl in SCOPES:
        c = collections.Counter()
        for dp, dns, fns in os.walk(root):
            if excl and dp == root: dns[:] = [d for d in dns if d not in excl]
            for f in fns:
                cl = cls_of(f)
                if cl:
                    c[cl] += 1
                    if cl != "lz4": arch.append((cl, os.path.join(dp, f)))
        per[root] = tuple(c[k] for k in CLASSES)
    assert per == PINS, f"per-scope census drift: {per}"
    tot = dict(zip(CLASSES, (sum(PINS[r][i] for r in PINS) for i in range(6))))
    assert tot == TOT, f"totals {tot}"
    listed, entries, hits, skipped, errors = collections.Counter(), collections.Counter(), [], collections.Counter(), collections.Counter()
    for cl, p in arch:
        if cl == "7z": skipped[cl] += 1; continue  # NO-STD-LIST
        if os.path.getsize(p) > 500 * 1024 * 1024: skipped[cl] += 1; continue  # SKIP-GT500MB
        signal.setitimer(signal.ITIMER_REAL, 5.0)
        try:
            cnt = 0
            if cl == "zip":
                with zipfile.ZipFile(p) as z:
                    for zi in z.infolist():
                        cnt += 1
                        if hit(zi.filename): hits.append((p, zi.filename, zi.file_size))
            else:
                with tarfile.open(p, "r:*") as tf:
                    for m in tf:
                        cnt += 1
                        if hit(m.name): hits.append((p, m.name, m.size))
            signal.setitimer(signal.ITIMER_REAL, 0); listed[cl] += 1; entries[cl] += cnt
        except TO:
            signal.setitimer(signal.ITIMER_REAL, 0); skipped[cl] += 1
        except Exception:
            signal.setitimer(signal.ITIMER_REAL, 0); errors[cl] += 1
    assert dict(listed) or True
    assert all(listed[k] == v for k, v in LISTED.items()), f"listed {dict(listed)}"
    assert all(entries[k] == v for k, v in ENTRIES.items()), f"entries {dict(entries)}"
    assert not hits, f"unexpected hits {hits}"
    assert sum(skipped.values()) == 0 and sum(errors.values()) == 0, f"skipped={dict(skipped)} errors={dict(errors)}"
    for rel, (sz, want) in STAGED.items():
        p = ROOT / rel
        assert p.is_file() and p.stat().st_size == sz and sha(p) == want, f"staged spot {rel}"
    print(f"live OK: census zip=6 tar=3 tar.gz=0 tgz=0 7z=0 lz4=25; listed zip=6 tar=3 entries zip=192 tar=22738 hits=0 skipped=0 errors=0; staged spot MATCH x2")

def check_audit(path):
    t = path.read_text(errors="replace")
    for tok in TOKENS: assert tok in t, f"audit token missing: {tok!r}"

def main():
    seed = "--seed" in sys.argv
    try:
        live()
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            copy = TMP / "BDWLANARCH1-AUDIT-seed.md"
            copy.write_text(AUDIT.read_text(errors="replace").replace("zip=6", "zip=999"))
            check_audit(copy)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        assert not TMP.exists(), "scratch absent pre-PASS"
        check_audit(AUDIT)
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
