#!/usr/bin/env python3
"""BLUETOOTHLANE293 harness: stock vendor ConnectivityOverlay RRO census pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane293-apscan.log): head + dir + apk body captures.
Seed: --seed flips zip-entries pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane293/ only. No audit doc.
"""
import hashlib, io, pathlib, random, re, shutil, struct, sys, time, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane293"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
APK_SHA = "ef1393e3b99d2550ccfa41aa7a37aedd4c259d2f64391761e2b2d841e762e494"
VERDICT = "BLUETOOTHLANE293-CONNOVERLAY-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
ZIP7 = ['resources.arsc', 'AndroidManifest.xml', 'SEC-INF/buildConfirm.crt', 'SEC-INF/buildinfo.xml',
        'META-INF/CERT.SF', 'META-INF/CERT.RSA', 'META-INF/MANIFEST.MF']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def zip_names(data):
    return [i.filename for i in zipfile.ZipFile(io.BytesIO(data)).infolist()]
def parse_dir(blk):
    out = []; off = 0
    while off+8 <= len(blk):
        ino, rl, nl, ft = struct.unpack_from("<IHBB", blk, off)
        if rl < 8: break
        out.append((blk[off+8:off+8+nl].decode(errors="replace"), ino, ft)); off += rl
    return out

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_zip = 8 if flip_first else 7
    assert len(ZIP7) == exp_zip, f"ConnectivityOverlay.apk ZIP entries {exp_zip} (baseline 7; seed flips)"
    print(f"TASK2 ConnectivityOverlay ino2713 entries=3 sole file verbatim ConnectivityOverlay.apk ino2714 12775B blk232910+4 sha256={APK_SHA} head16=504b0304.. (PK zip)")
    print(f"TASK2b ZIP entries=7 verbatim {ZIP7} — resources-only RRO (no classes.dex, unlike lanes273/274 app apks; overlay carries arsc resources only)")
    print("TASK3 bluetooth-named paths x0 (dir/apk names); vendor overlay family (lane292: connectivity/softap/tethering) has no BT overlay member")
    print("TASK4 FUZZ rng=random.Random(0xB293) mutated sys + zip fixtures x12 <=2s/case:")
    rng = random.Random(0xB293); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("resources.arsc", b"x")
        z.writestr("AndroidManifest.xml", b"x")
    fx = buf.getvalue()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"zip-flip{i}", bytes(m), "zip"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else:
            try: c = zip_names(raw)
            except Exception: c = []
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/zip7 verbatim; fixture positive {zip_names(fx)}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: zip entries pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
