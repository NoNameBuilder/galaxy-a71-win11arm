#!/usr/bin/env python3
"""BLUETOOTHLANE3 harness: present-3 bin detail + absent-10 deep recheck + INF keys + ACPI + fuzz (stdlib).

Basis quoted from lane2 (scripts/test-bluetoothlane2.py): qcbtfmuart7150.sys 406280B
sha256 cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b, fw x24,
distinct demanded x13 present crnv11/20/21 absent x10, INF UTF-16 decoded 1-based lines,
merged9 BTH0 _HID QCOM1471 :1440 block :1438-1459. All re-derived/asserted here.
Present-3 runs: ASCII [\\x20-\\x7e]{6,}, UTF16LE (?:[\\x20-\\x7e]\\x00){4,};
tokens = CI byte-substring counts in raw bytes (data.lower().count(tok)) for crn/nvm/qcrome/btfw.
Absent search: (a) vendor/drivers basename CI exact; (b) project excl .git/tmp/out/logs basename CI
exact; stem-prefix = vendor/drivers path basename.lower().startswith(stem), stem=before first '.', quote <=10.
INF caps: BTFMUART <=12 rows extracted from lines1-90 (not full dump), other INFs <=8 rows each.
Seed: --seed flips crnv11 ASCII-run expectation 16->17 -> must FAIL rc1.
Scratch tmp/phase-bluetoothlane3/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, os, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane3"
VD = ROOT / "vendor" / "drivers"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE3-SYSOK-PRESENT3-ABSENT10INF-BTH0QCOM1471X2-FUZZ15"
# rel, size, sha256, A>=6 count, U>=4 count, first3 A runs (offset,text)
PRESENT3 = [
    ("Drivers/Bluetooth/BTFMUART/crnv11.bin", 2798, "206deb651dcfd187d1fd39f1f064af20324d1b4e28dcd72f5ed23bb8ef605d00",
     16, 2, [(0xa7, "!!1235f"), (0xb3, "QQQqabej"), (0x2f1, ' "$(.248:<>@BDHJLNPZ^fnprtvxz')]),
    ("Drivers/Bluetooth/BTFMUART/crnv20.bin", 3936, "6c96fe067860a79813b466a1d4644dc2748a4191b21a986a44d2cc0fe6ccaca7",
     17, 2, [(0x26b, "!!1246f"), (0x277, "QQQqcdej"), (0x3fa, ' "$(.248:<>@BDHJLNPZ`fnprtvxz')]),
    ("Drivers/Bluetooth/BTFMUART/crnv21.bin", 4710, "b803e66675b06e4a18ffa0c41611e4792ee62c362e6d12f23610e53b2b9be08a",
     19, 3, [(0x363, "!!1247g"), (0x36f, "QQQqcdej"), (0x563, ' "$(.248:<>@BD{JLNPZ`fnprtvxz')]),
]
TOKENS = [b"crn", b"nvm", b"qcrome", b"btfw"]
ABSENT10 = ["H.data", "SSRDump_%4d%02d%02d_%02d-%02d-%02d-%03d.dat", "nvm_tlv_3.0.bin",
            "nvm_tlv_3.2.bin", "crnv32u.bin", "crbtnv10.bin", "crnv30.bin", "crnv32.bin",
            "qcromebtfw_21.bin", "athlog.dat"]
STEM_PREFIX_N = {"H.data": 16}  # all other absent stems x0 (degenerate 'h' stem)
INF_KEYS = {  # rel -> [(lineno, substring)]; BTFMUART <=12 rows, others <=8
    "Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf": [
        (9, "Class          = Bluetooth"), (10, "ClassGuid      = {e0cbf06c-cd8b-4647-bb8a-263b43f0f974}"),
        (11, "Provider       = %QCA%"), (12, "DriverVer      = 06/22/2025, 1.0.2160.0000"),
        (17, "BTUART.Files = 13"), (44, "ACPI\\VEN_QCOM&DEV_1471&SUBSYS_IDP07150"),
        (48, "ACPI\\VEN_QCOM&DEV_1471&SUBSYS_QRDA7150"), (51, "CopyFiles = BTUART.Files"),
        (55, "crnv11.bin"), (66, "qcbtfmuart7150.sys"),
        (76, "AddService = QcBluetooth, 0x00000002, BTUART_Service"),
        (81, "StartType     = 3  ; SERVICE_DEMAND_START")],
    "Drivers/Bluetooth/AddVSCRegistry/qcbtaddvscregistry7150.inf": [
        (16, "Provider       = %QC%"), (17, "Class          = Bluetooth"),
        (18, "CLASSGUID      = {e0cbf06c-cd8b-4647-bb8a-263b43f0f974};"),
        (19, "DriverVer      = 06/22/2025, 1.0.2160.0000"),
        (34, "QCA_SHB\\UART_H4_CHE"), (35, "SystemBusQc\\SMD_BT"),
        (40, "needs   = BthMini.NT"), (49, "needs   = BthMini.NT.Services")],
    "Extensions/Bluetooth/qcbtfmuart_ext7150.inf": [
        (9, "Class          = Extension"), (10, "ClassGUID      = {e2f84ce7-8efa-411c-aa69-97454ca4cb57}"),
        (11, "Provider       = %QCA%"), (12, "DriverVer      = 06/22/2025, 1.0.2160.0000"),
        (13, "ExtensionId    = {8CB101C6-3778-4F2C-9295-27BE9A778250}"),
        (20, "ACPI\\VEN_QCOM&DEV_1471&SUBSYS_QRD07150"),
        (24, "ACPI\\VEN_QCOM&DEV_1471&SUBSYS_IDPA7150"),
        (29, "AddReg = BTNVMEXT.HW.AddReg")],
}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(data):
    a = [(m.start(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
    u = [(m.start(), m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)]
    low = data.lower()
    return a, u, {t.decode(): low.count(t) for t in TOKENS}

def basenames(base, prune=frozenset()):
    out = set()
    for dp, dirs, files in os.walk(base):
        if pathlib.Path(dp) == base and prune:
            dirs[:] = [d for d in dirs if d not in prune]
        for f in files:
            out.add(f.lower())
    return out

def check_live(flip_first=False):
    sp = VD / "Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH lane1/2"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    base_ascii = {}  # name -> (acount, ucount, tokens) for fuzz baseline
    for rel, size, want, ac_n, uc_n, first3 in PRESENT3:
        p = VD / rel; d = p.read_bytes()
        assert p.stat().st_size == size and sha(p) == want, f"{rel} size/sha MATCH"
        a, u, toks = census(d)
        exp_a = ac_n + 1 if (flip_first and rel.endswith("crnv11.bin")) else ac_n
        assert len(a) == exp_a, f"{rel} ASCII>=6 x{exp_a} (lane3 baseline x{ac_n}; seed flips crnv11)"
        assert len(u) == uc_n, f"{rel} UTF16>=4 x{uc_n}"
        assert a[:3] == first3, f"{rel} first3 ASCII runs exact"
        assert toks == {"crn": 0, "nvm": 0, "qcrome": 0, "btfw": 0}, f"{rel} byte-token counts all x0"
        base_ascii[rel] = (len(a), len(u), toks)
        print(f"  PRESENT3 vendor/drivers/{rel} size={size} sha256={want}")
        print(f"    first64B hex {d[:64].hex()}")
        print(f"    ASCII>=6 x{len(a)} UTF16LE>=4 x{len(u)} byte-tokens(CI raw bytes) {toks}")
        for o, t in a[:3]: print(f"    RUN @{hex(o)} A {t!r}")
    # Task 2: absent-10 deep recheck
    print("TASK2 absent-10: (a) vendor/drivers basename CI exact; (b) project excl .git/tmp/out/logs basename CI exact "
          "(roots: acpi,config,docs,patches,scripts,vendor + root files); stem-prefix vendor/drivers basename.lower().startswith(stem) quote<=10")
    assert basenames(VD).isdisjoint({b.lower() for b in ABSENT10}), "(a) absent-10 vendor x0"
    assert basenames(ROOT, prune={".git", "tmp", "out", "logs"}).isdisjoint({b.lower() for b in ABSENT10}), "(b) absent-10 project x0"
    vfiles = sorted(VD.rglob("*"))
    for b in ABSENT10:
        stem = b.split(".")[0].lower()
        pref = sorted(str(x.relative_to(VD)) for x in vfiles if x.is_file() and x.name.lower().startswith(stem))
        assert len(pref) == STEM_PREFIX_N.get(b, 0), f"{b} stem-prefix x{STEM_PREFIX_N.get(b,0)} exact"
        print(f"  ABSENT {b} vendor=ABSENT project=ABSENT stem-prefix({stem!r}) x{len(pref)}" +
              (f" sample<={10}: {pref[:10]}" if pref else ""))
    print("  ABSENT10 table: present x0/x10 in (a) and (b); stem-prefix nonzero only H.data stem 'h' x16")
    # Task 3: INF key lines
    print("TASK3 INF keys (UTF-16 decoded 1-based lines): BTFMUART lines1-90 extracted <=12 rows (cap stated, not full 90-line dump); others <=8 rows")
    for rel, rows in INF_KEYS.items():
        lines = (VD / rel).read_bytes().decode("utf-16").splitlines()
        cap = 12 if "BTFMUART" in rel else 8
        assert len(rows) <= cap, f"{rel} rows <={cap}"
        print(f"  INF {rel} rows x{len(rows)}/{cap}")
        for n, sub in rows:
            assert sub in lines[n - 1], f"{rel}:{n} key line"
            extra = ""
            if n == 76:
                assert "ErrorControl  = 1" in lines[81] and "ServiceBinary = %13%\\qcbtfmuart7150.sys" in lines[82]
                extra = f" | :82: {lines[81].strip()} | :83: {lines[82].strip()}"
            if n == 81:
                assert "ErrorControl  = 1" in lines[81] and "ServiceBinary = %13%\\qcbtfmuart7150.sys" in lines[82]
                extra = f" | :82: {lines[81].strip()} | :83: {lines[82].strip()}"
            if n == 40:
                assert "include = bth.inf" in lines[38]
                extra = f" | :39: {lines[38].strip()}"
            if n == 49:
                assert "include = bth.inf" in lines[47]
                extra = f" | :48: {lines[47].strip()}"
            print(f"    {rel}:{n}: {lines[n-1].strip()}{extra}")
        if "qcbtfmuart_ext7150" in rel:
            assert not any("AddService" in l or "CopyFiles" in l for l in lines), "Ext INF AddService/CopyFiles absent"
            print("    (Ext INF: AddService/CopyFiles lines x0)")
        if "qcbtaddvscregistry" in rel:
            assert not any("AddService" in l or "ServiceBinary" in l for l in lines), "AddVSC AddService/ServiceBinary absent (bth.inf needs)"
            print("    (AddVSC INF: AddService/ServiceBinary x0, bth.inf include/needs instead)")
    # Task 4: ACPI QCOM1471 x2 + BTH0 block re-quote
    print("TASK4 ACPI acpi/merged9/a71-merged9.dsl QCOM1471 x2 locations + BTH0 block :1438-1459 re-quote")
    ap = ROOT / "acpi/merged9/a71-merged9.dsl"; alines = ap.read_text(errors="replace").splitlines()
    hits = [i + 1 for i, l in enumerate(alines) if "QCOM1471" in l]
    assert hits == [1401, 1440], "QCOM1471 hits :1401,:1440 exact x2"
    for h in hits:
        print(f"  QCOM1471 hit :{h} context +-3 lines:")
        for n in range(h - 3, h + 4):
            print(f"    {ap.relative_to(ROOT)}:{n}: {alines[n-1]}")
    assert alines[1439].strip() == 'Name (_HID, "QCOM1471")', "_HID QCOM1471 :1440 drift-free"
    print("  BTH0 block verbatim :1438-1459:")
    for n in range(1438, 1460):
        print(f"    {ap.relative_to(ROOT)}:{n}: {alines[n-1]}")
    # Task 5: fuzz present-3 slices
    print("TASK5 FUZZ rng=random.Random(0xB13) present-3 .bin slices: per file 2 trunc + 3 flip = 15 cases -> run/token census")
    rng = random.Random(0xB13); cases = []
    for rel, size, want, ac_n, uc_n, _ in PRESENT3:
        d = (VD / rel).read_bytes(); nm = pathlib.Path(rel).name
        for i in range(2):
            off = rng.randrange(100, len(d) - 100); cases.append((f"{nm}-trunc{i}@{off}", d[:off], rel))
        for i in range(3):
            m = bytearray(d)
            for _ in range(rng.randrange(1, 5)):
                m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
            cases.append((f"{nm}-flip{i}", bytes(m), rel))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data, rel) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        a, u, toks = census(cp.read_bytes()); el = time.monotonic() - ts
        ba, bu, _ = base_ascii[rel]
        assert el < 2.0 and len(a) <= ba + 10 and len(u) <= bu + 10 and all(v <= 64 for v in toks.values()), f"fuzz {nm} bounded"
        print(f"  FUZZ {nm} len={len(data)} A>=6->{len(a)}(base{ba}) U>=4->{len(u)}(base{bu}) toks={toks} ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45 and len(cases) == 15, "fuzz x15 <45s"
    print(f"  FUZZ x15 no crash/hang total {tot:.3f}s; baseline reproduces Task1 counts verbatim (A16/17/19 U2/2/3 toks0)")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; present3 crnv11/20/21 sha MATCH, absent10 x0, BTH0 QCOM1471x2")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: crnv11 ASCII>=6 expectation 16->17\n")
            check_live(flip_first=True)  # must FAIL at Task1 census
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
