#!/usr/bin/env python3
"""APFWTAR1 harness: live AP tar header census vs APFWTAR1-AUDIT.md pins.
Stdlib only. Stream capped at 44s (signal); stops after 12th header."""
import hashlib, os, shutil, signal, sys, tarfile, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.environ.get("APFWTAR1_AUDIT", os.path.join(ROOT, "APFWTAR1-AUDIT.md"))
SCRATCH = os.path.join(ROOT, "tmp", "phase-apfwtar1")
ZIP = "/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
INNER = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5"
TOKENS = ("wlanmdsp", "bdwlan", "regdb", "modem", "wifi", "wlan")
EXPECTED = [
    ("boot.img.lz4", 17972985), ("recovery.img.lz4", 31707720),
    ("dtbo.img.lz4", 870998), ("userdata.img.lz4", 1568179110),
    ("persist.img.lz4", 1651), ("misc.bin.lz4", 2530),
    ("vbmeta.img.lz4", 3339), ("vbmeta_samsung.img.lz4", 2588),
    ("metadata.img.lz4", 1287), ("super.img.lz4", 4963065115),
    ("meta-data", 0), ("meta-data/fota.zip", 785908564),
]
def audit_tokens():
    t = ["APFWTAR-ZERO-TOKENS", "AP_ZIP_SIZE=5853721210", "INNER_TAR_SIZE=7367731322",
         "MEMBERS_SCANNED=12", "FIRMWARE_HITS=0", "LZ4_MEMBERS=10",
         "397f6d44995db9d364ca82c729c0961e3c29ff81bccbb76ff25f2d3b00ee12b0",
         "e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00"]
    t += [f"{n}:{s}" for n, s in EXPECTED]
    return t

def check_audit(path):
    txt = open(path).read()
    bad = [t for t in audit_tokens() if t not in txt]
    return bad

class Cap(Exception): pass
def on_alarm(s, f): raise Cap()

def stream_census():
    signal.signal(signal.SIGALRM, on_alarm)
    signal.setitimer(signal.ITIMER_REAL, 44)
    got = []
    try:
        z = zipfile.ZipFile(ZIP)
        info = z.getinfo(INNER)
        assert info.file_size == 7367731322, info.file_size
        raw = z.open(INNER, "r")
        tf = tarfile.open(fileobj=raw, mode="r|")
        for m in tf:
            got.append((m.name, m.size))
            if len(got) == 12:
                break
        raw.close()
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    return got

def cleanup():
    if os.path.isdir(SCRATCH):
        shutil.rmtree(SCRATCH, ignore_errors=True)

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            os.makedirs(SCRATCH, exist_ok=True)
            copy = os.path.join(SCRATCH, "APFWTAR1-AUDIT.md")
            txt = open(AUDIT).read().replace("super.img.lz4:4963065115", "super.img.lz4:4963065116")
            open(copy, "w").write(txt)
            bad = check_audit(copy)
            assert bad, "seeded copy unexpectedly valid"
            print(f"FAIL (expected, seed) missing tokens: {bad[:3]}")
            return 1
        st = os.stat(ZIP)
        assert st.st_size == 5853721210, st.st_size
        with open(ZIP, "rb") as f:
            fb = hashlib.sha256(f.read(1048576)).hexdigest()
        assert fb == "397f6d44995db9d364ca82c729c0961e3c29ff81bccbb76ff25f2d3b00ee12b0", fb
        got = stream_census()
        assert got == EXPECTED, f"members mismatch: {got}"
        hits = [n for n, _ in got if any(t in n.lower() for t in TOKENS)]
        assert hits == [], hits
        lz4 = [n for n, _ in got if n.lower().endswith(".lz4")]
        assert len(lz4) == 10, lz4
        bad = check_audit(AUDIT)
        assert not bad, f"audit tokens missing: {bad}"
        print(f"PASS members={len(got)} firmware_hits=0 lz4={len(lz4)} zip_size={st.st_size}")
        return 0
    except Exception as e:
        print(f"FAIL {type(e).__name__}: {e}")
        return 1
    finally:
        cleanup()
        if not seed:
            # normal mode: scratch must be absent after cleanup
            if os.path.exists(SCRATCH):
                print("FAIL scratch still present")

if __name__ == "__main__":
    sys.exit(main())
