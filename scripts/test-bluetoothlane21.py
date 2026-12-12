#!/usr/bin/env python3
"""BLUETOOTHLANE21 harness: OID_ATH_COEX runs + dump! oid family + IsSaveRestoreCoexData + fuzz (stdlib).

Basis quoted from lane20 (scripts/test-bluetoothlane20.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; window [0x58b00,0x59000) START-IN; crosser @0x58ae0 len49 end0x58b11,
next @0x58b18; dump! runs @0x58c18..0x58cf0 (oid/bang x5 each in dump7 set).
Methods: exact-case substring containment on decoded A-run texts; OID suffix = text after
'OID_ATH_COEX_' (split once, remainder); placeholders regex %[0-9a-z%]* (occ order, per text);
IsSave prefix = text before first 'OID_' (INFO class iff prefix contains 'info!' CI).
Seed: --seed flips OID-run expectation 5->6 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane21/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane21"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE21-SYSOK-OID5-DUMP5-ISSAVE5-GEO4IN-FUZZ12"
LO, HI = 0x58B00, 0x59000
OID5 = [
    (0x58AE0, 49, "IsSaveRestoreCoexData: info! OID_ATH_COEX_INQUIRY"),
    (0x58B18, 59, "IsSaveRestoreCoexData: info! OID_ATH_COEX_CONNECT_PROCEDURE"),
    (0x58B58, 49, "IsSaveRestoreCoexData: info! OID_ATH_COEX_PROFILE"),
    (0x58B90, 54, "IsSaveRestoreCoexData: info! OID_ATH_COEX_SCO_PKT_INFO"),
    (0x58BC8, 54, "IsSaveRestoreCoexData: info! OID_ATH_COEX_PROFILE_INFO")]
SUFFIX5 = ["CONNECT_PROCEDURE", "INQUIRY", "PROFILE", "PROFILE_INFO", "SCO_PKT_INFO"]
DUMP5 = [
    (0x58C18, 31, "dump! oid =(0x%x) action = (%d)", ["%x", "%d"]),
    (0x58C40, 38, "dump! oid =(0x%x) connectAction = (%d)", ["%x", "%d"]),
    (0x58C70, 71, "dump! oid =(0x%x) link handle = (%d) _profileType = (%d) _action = (%d)", ["%x", "%d", "%d", "%d"]),
    (0x58CC0, 40, "dump! oid =(0x%x) SCO/ESCO handle = (%d)", ["%x", "%d"]),
    (0x58CF0, 44, "dump! oid =(0x%x) A2DP/PAN/HID handle = (%d)", ["%x", "%d"])]
SL_LO, SL_HI = 0x58A00, 0x59000
PH_RE = re.compile(r"%[0-9a-z%]*")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def counts(data):
    rs = [t for _, _, t in aruns(data)]
    return (sum(1 for t in rs if "OID_ATH_COEX" in t),
            sum(1 for t in rs if "dump! oid" in t),
            sum(1 for t in rs if "IsSaveRestoreCoexData" in t))

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); ar = aruns(sd)
    # Task 1: OID_ATH_COEX runs
    print("TASK1 OID_ATH_COEX runs: maximal A-runs>=6 containing exact-case 'OID_ATH_COEX'; suffix=text after 'OID_ATH_COEX_':")
    oid = [(s, e - s, t) for s, e, t in ar if "OID_ATH_COEX" in t]
    exp_n = 6 if flip_first else 5
    assert len(oid) == exp_n, f"OID runs x{exp_n} (baseline x5; seed flips to 6)"
    assert oid == OID5, "OID5 table exact (crosser@0x58ae0 + next@0x58b18 rechecked)"
    suffixes = sorted(t.partition("OID_ATH_COEX_")[2] for _, _, t in oid)
    assert suffixes == SUFFIX5, "OID suffix distinct x5 exact"
    for s, ln, t in oid:
        print(f"  OID @{hex(s)} len={ln} suffix={t.partition('OID_ATH_COEX_')[2]!r} {t!r}")
    print(f"  OID count={len(oid)} suffix-distinct={suffixes}")
    # Task 2: dump! oid family
    print("TASK2 dump! oid family: A-runs>=6 containing exact 'dump! oid'; placeholders regex %[0-9a-z%]* occ-order per text:")
    dump = [(s, e - s, t) for s, e, t in ar if "dump! oid" in t]
    assert dump == [(o, ln, t) for o, ln, t, _ in DUMP5], "dump5 table exact"
    for (s, ln, t), (_, _, _, ph) in zip(dump, DUMP5):
        got = PH_RE.findall(t)
        assert got == ph, f"placeholders exact @{hex(s)}"
        print(f"  DUMP @{hex(s)} len={ln} placeholders={got} {t!r}")
    psets = [tuple(ph) for _, _, _, ph in DUMP5]
    assert psets.count(("%x", "%d")) == 4 and psets.count(("%x", "%d", "%d", "%d")) == 1, "placeholder sets x4 (%x,%d) + x1 (%x,%d,%d,%d) exact"
    print(f"  DUMP count={len(dump)} placeholder pattern (%x,%d) x4, (%x,%d,%d,%d) x1 (link-handle run)")
    # Task 3: IsSaveRestoreCoexData runs
    print("TASK3 IsSaveRestoreCoexData runs: containing exact substring; prefix=text before first 'OID_'; INFO iff prefix has 'info!':")
    isr = [(s, e - s, t) for s, e, t in ar if "IsSaveRestoreCoexData" in t]
    assert isr == OID5, "IsSave5 == OID5 set exact (same 5 runs)"
    prefixes = sorted({t.split("OID_")[0] for _, _, t in isr})
    assert prefixes == ["IsSaveRestoreCoexData: info! "], "prefix distinct x1 exact"
    n_info = sum(1 for _, _, t in isr if "info!" in t.split("OID_")[0].lower())
    assert n_info == 5, "INFO class x5 exact (other x0)"
    for s, ln, t in isr:
        print(f"  ISSAVE @{hex(s)} len={ln} prefix={t.split('OID_')[0]!r} {t!r}")
    print(f"  ISSAVE count={len(isr)} prefix-distinct={prefixes} INFO x{n_info} other x{len(isr)-n_info}")
    # Task 4: geography
    print(f"TASK4 geography: OID offsets sorted min/max; in-window [{hex(LO)},{hex(HI)}) start-in vs outside:")
    offs = [s for s, _, _ in oid]
    assert (min(offs), max(offs)) == (0x58AE0, 0x58BC8), "OID min/max exact"
    n_in = sum(1 for s in offs if LO <= s < HI)
    assert (n_in, len(offs) - n_in) == (4, 1), "geography in4/out1 (crosser @0x58ae0 outside start-in) exact"
    print(f"  GEO min={hex(min(offs))} max={hex(max(offs))} in-window x{n_in} outside x{len(offs)-n_in} (outside=crosser)")
    # Task 5: fuzz
    print("TASK5 FUZZ rng=random.Random(0xB31) mutated COEX-slice copies x12 (6 trunc + 6 flip in COEX/dump bytes) -> extractor, bounded <=10:")
    buf = sd[SL_LO:SL_HI]
    base = counts(buf)
    assert base == (5, 5, 5), f"slice baseline (OID,dump,IsSave) verbatim {base}"
    rng = random.Random(0xB31); cases = []
    hot = [o - SL_LO for o, _, _ in OID5 + [(o, ln, t) for o, ln, t, _ in DUMP5]]
    for i in range(6):
        cut = rng.randrange(200, len(buf))
        cases.append((f"slice-trunc{i}@{cut}", buf[:cut]))
    for i in range(6):
        m = bytearray(buf)
        for _ in range(rng.randrange(1, 5)):
            pos = max(0, min(len(m) - 1, rng.choice(hot) + rng.randrange(0, 40)))
            m[pos] ^= rng.randrange(1, 256)
        cases.append((f"slice-flip{i}incoex", bytes(m)))
    assert len(cases) == 12
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = counts(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and all(v <= 10 for v in c), f"fuzz {nm} bounded {c}<=10"
        print(f"  FUZZ {nm} len={len(data)} (OID,dump,IsSave)->{c} (base(5,5,5)) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces OID-run count x5 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; IsSave5==OID5, INFO x5, geo in4/out1")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: OID-count expectation 5->6\n")
            check_live(flip_first=True)  # must FAIL at Task1 OID assert
            print("FAIL unexpected: seed passed"); return 1
        check_live()
        assert not TMP.exists(), "scratch absent pre-PASS"
        print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
