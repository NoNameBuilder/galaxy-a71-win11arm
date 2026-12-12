#!/usr/bin/env python3
"""BLUETOOTHLANE1 harness: WCN3990 BT INF/binary/firmware census + INF fuzz (stdlib only).

Task1 INF regex (CI, decoded UTF-16 text): bluetooth|btfw|hci|wcn
Task1 basename regex (CI): bt|bluetooth|hci|wcn on filename.
Task2 staged/other: basename regex (CI) bluetooth|wcn|btfw|qcbt, project tree
  excluding vendor/drivers, .git, tmp, out. ACPI: acpi/**/*.dsl only, regex
  (CI) bluetooth|QCOM.*BT|BT.*QCOM.
Task3 strings: ASCII runs [\\x20-\\x7e]{6,} + UTF16LE runs (?:[\\x20-\\x7e]\\x00){6,};
  firmware literals regex (CI) \\.bin|\\.mbn|\\.dat|\\.elf|\\.fwf in runs;
  token counts = runs containing btfw/hci/wcn (CI substring per run).
  BT-scope binary = .sys/.dll under vendor/drivers/{Drivers,Extensions}/Bluetooth
  (incidental INF hits outside Bluetooth dirs are listed, not censused as BT stack;
  qcpil/qcwlan WiFi scope excluded).
Task4 fuzz: random.Random(0xB17E) on qcbtfmuart7150.inf copy in tmp/phase-bluetoothlane1/,
  3 truncations + 3 BOM/header flips + 2 appends + BOM truncations (10 cases);
  strict UTF-16 decode per case timed in-process (<2s/case, <45s total).
Seed: --seed flips case0 decode expectation -> must FAIL rc1.
Scratch removed on exit all modes; normal mode asserts scratch absent. No audit doc, read-only trees.
"""
import hashlib, os, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane1"
VD = ROOT / "vendor" / "drivers"
VERDICT = "BLUETOOTHLANE1-INFX7-PRIMARY3-STAGED0-ACPI12-BTSYS1-FW24-FUZZ10OK6ERR4"
INF_RE = re.compile(r"bluetooth|btfw|hci|wcn", re.I)
BT_INFS = [
    "Drivers/Audio/AudMiniport/qcaudminiport_Base7150.inf",
    "Drivers/Bluetooth/AddVSCRegistry/qcbtaddvscregistry7150.inf",
    "Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf",
    "Drivers/USBHost/QcXhciFilter7150.inf",
    "Extensions/Audio/ACDB/qcacsp7150.inf",
    "Extensions/Bluetooth/qcbtfmuart_ext7150.inf",
    "Extensions/HexagonLoader/qcpilEXT7150.inf",
]
PRIMARY_BT_INFS = BT_INFS[1:3] + ["Extensions/Bluetooth/qcbtfmuart_ext7150.inf"]
BASENAME_EXPECTED = [
    "Drivers/Bluetooth/AddVSCRegistry/qcbtaddvscregistry7150.cat",
    "Drivers/Bluetooth/AddVSCRegistry/qcbtaddvscregistry7150.inf",
    "Drivers/Bluetooth/BTFMUART/apbtfw10.tlv",
    "Drivers/Bluetooth/BTFMUART/apbtfw11.tlv",
    "Drivers/Bluetooth/BTFMUART/crbtfw11.tlv",
    "Drivers/Bluetooth/BTFMUART/crbtfw20.tlv",
    "Drivers/Bluetooth/BTFMUART/crbtfw21.tlv",
    "Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.cat",
    "Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf",
    "Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.sys",
    "Drivers/USBHost/QcXhciFilter7150.inf",
    "Drivers/USBHost/QcXhciFilter7150.sys",
    "Drivers/USBHost/QcXhciFilterti7150.sys",
    "Drivers/USBHost/qcxhcifilter7150.cat",
    "Extensions/Audio/ACDB/Bluetooth_cal.acdb",
    "Extensions/Audio/ACDB/Bluetooth_cal_qsp.acdb",
    "Extensions/Bluetooth/qcbtfmuart_ext7150.cat",
    "Extensions/Bluetooth/qcbtfmuart_ext7150.inf",
]
BT_SYS = ("Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.sys", 406280,
          "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b")
FW_RE = re.compile(r"\.bin|\.mbn|\.dat|\.elf|\.fwf", re.I)
FW_FIRST15 = [
    (0x24f, "A", "H.data"),
    (0x436c0, "A", "\\DosDevices\\C:\\Data\\ProgramData\\SSRDump_%4d%02d%02d_%02d-%02d-%02d-%03d.dat"),
    (0x43710, "A", "SSRDump_%4d%02d%02d_%02d-%02d-%02d-%03d.dat"),
    (0x4a9e0, "U", "nvm_tlv_3.0.bin"), (0x4acf0, "U", "nvm_tlv_3.2.bin"),
    (0x4ad10, "A", "nvm_tlv_3.2.bin"), (0x4ad58, "A", "nvm_tlv_3.0.bin"),
    (0x4af50, "U", "crnv32u.bin"), (0x4af68, "U", "crbtnv10.bin"),
    (0x4af88, "U", "crnv11.bin"), (0x4afa0, "U", "crnv20.bin"),
    (0x4b048, "U", "crnv21.bin"), (0x4b078, "U", "crnv30.bin"),
    (0x4b090, "U", "crnv32.bin"),
    (0x4b0c0, "A", "SoC_INIT. Can't find the board id's nvm file, Open the dafault .bin file"),
]
TOKEN_RUNS = {"btfw": 17, "hci": 137, "wcn": 1}
ACPI_EXPECTED_N = 12
FUZZ_EXPECTED = ["decoded-ok", "decoded-ok", "decode-error-handled",
                 "decoded-ok", "decoded-ok", "decoded-ok",
                 "decode-error-handled", "decode-error-handled",
                 "decode-error-handled", "decoded-ok"]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def runs6(data):
    out = [(m.start(), "A", m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
    out += [(m.start(), "U", m.group().decode("utf-16le"))
            for m in re.finditer(rb"(?:[\x20-\x7e]\x00){6,}", data)]
    return sorted(out)

def check_live(flip_first=False):
    # Task 1: INF content census
    print("TASK1 INF regex (CI): bluetooth|btfw|hci|wcn on decoded UTF-16 text; vendor/drivers/**/*.inf")
    found = []
    for p in sorted(VD.rglob("*.inf")):
        raw = p.read_bytes()
        txt = raw.decode("utf-16", errors="replace")
        if INF_RE.search(txt):
            rel = str(p.relative_to(VD)); found.append(rel)
            assert raw[:2] == b"\xff\xfe", f"{rel} UTF16LE-BOM"
            hits = [(i + 1, l.strip()) for i, l in enumerate(txt.splitlines()) if INF_RE.search(l)]
            cls = "primary-BT" if rel in PRIMARY_BT_INFS else "incidental"
            print(f"  INF {rel} [{cls}] matched-lines x{len(hits)} (first 3):")
            for n, l in hits[:3]:
                print(f"    {rel}:{n}: {l[:160]}")
    assert found == BT_INFS, f"BT INF x7 exact (got {found})"
    print(f"  INF total x7 = primary-BT x3 + incidental x4 (Audio AudMiniport/ACDB, USBHost xhci-substring, HexagonLoader qcpil/WCNSS WiFi-scope)")
    bp = re.compile(r"bt|bluetooth|hci|wcn", re.I)
    names = sorted(str(p.relative_to(VD)) for p in VD.rglob("*")
                   if p.is_file() and bp.search(p.name))
    assert names == BASENAME_EXPECTED, "basename census x18 exact"
    print(f"  BASENAME regex (CI) bt|bluetooth|hci|wcn under vendor/drivers x{len(names)} (<=30):")
    for n in names[:30]: print(f"    {n}")
    # Task 2: staged/other trees + ACPI
    print("TASK2 staged/other roots: project tree excluding vendor/drivers/, .git/, tmp/, out/, "
          "and own bluetoothlane1 harness/log artifacts; basename regex (CI) bluetooth|wcn|btfw|qcbt")
    sp = re.compile(r"bluetooth|wcn|btfw|qcbt", re.I)
    staged = []
    for dp, dirs, files in os.walk(ROOT):
        rel = pathlib.Path(dp).relative_to(ROOT)
        if str(rel) == ".":
            dirs[:] = [d for d in dirs if d not in {".git", "tmp", "out"}]
        elif str(rel) == "vendor" and "drivers" in dirs:
            dirs.remove("drivers")
        elif str(rel).startswith("vendor/drivers"):
            dirs[:] = []; continue
        for nm in dirs + files:
            if "bluetoothlane1" in nm.lower():
                continue
            if sp.search(nm):
                staged.append(str((pathlib.Path(dp) / nm).relative_to(ROOT)))
    assert staged == [], f"staged/other BT-named x0 (got {staged[:5]})"
    print("  STAGED x0-not-found under roots above (strict BT names; xhci/pwrbtn substrings not BT-named)")

    print("TASK2 ACPI: acpi/**/*.dsl only, regex (CI) bluetooth|QCOM.*BT|BT.*QCOM")
    ap = re.compile(r"bluetooth|QCOM.*BT|BT.*QCOM", re.I)
    ahits = []
    for p in sorted((ROOT / "acpi").rglob("*.dsl")):
        for i, l in enumerate(p.read_text(errors="replace").splitlines(), 1):
            if ap.search(l):
                ahits.append((str(p.relative_to(ROOT)), i, l.strip()))
    assert len(ahits) == ACPI_EXPECTED_N, f"ACPI hits x{ACPI_EXPECTED_N} exact"
    assert sorted({h[0] for h in ahits}) == [f"acpi/merged{m}/a71-merged{m}.dsl" for m in (6, 7, 8, 9)], "ACPI files merged6-9"
    print(f"  ACPI hits x{len(ahits)} (first 10 quoted):")
    for f, n, l in ahits[:10]: print(f"    {f}:{n}: {l[:160]}")

    # Task 3: BT binary firmware demands
    print("TASK3 BT-scope binaries: .sys/.dll under vendor/drivers/{Drivers,Extensions}/Bluetooth")
    bins = sorted(str(p.relative_to(VD)) for base in ("Drivers/Bluetooth", "Extensions/Bluetooth")
                  for p in (VD / base).rglob("*") if p.is_file() and p.suffix.lower() in {".sys", ".dll"})
    assert bins == [BT_SYS[0]], f"BT .sys/.dll x1 exact (got {bins})"
    rel, size, want = BT_SYS
    p = VD / rel
    assert p.stat().st_size == size and sha(p) == want, "qcbtfmuart7150.sys size/sha MATCH"
    print(f"  BIN {rel} size={size} sha256={want}")
    d = p.read_bytes(); r = runs6(d)
    fw = [(o, e, t) for o, e, t in r if FW_RE.search(t)]
    assert len(fw) == 24, f"firmware-literal runs x24 exact (got {len(fw)})"
    assert fw[:15] == FW_FIRST15, "firmware literals first15 exact"
    print(f"  STRINGS method ASCII>=6 + UTF16LE>=6 runs x{len(r)}; firmware literals (\\.bin|\\.mbn|\\.dat|\\.elf|\\.fwf) x{len(fw)} (first 15):")
    for o, e, t in fw[:15]: print(f"    @{hex(o)} {e} {t!r}")
    for tok, exp in TOKEN_RUNS.items():
        c = sum(1 for _, _, t in r if tok in t.lower())
        assert c == exp, f"token-run {tok} x{exp} exact (got {c})"
        print(f"  TOKEN-RUNS {tok} x{c}")

    # Task 4: fuzz mutated INF copies (scratch only)
    print("TASK4 FUZZ rng=random.Random(0xB17E) base=qcbtfmuart7150.inf; 3 trunc + 3 BOM/header flip + 2 append + 2 BOM-trunc = 10 cases")
    base = (VD / "Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf").read_bytes()
    rng = random.Random(0xB17E); cases = []
    for i in range(3):
        off = rng.randrange(50, len(base) - 50); cases.append((f"trunc{i}@{off}", base[:off]))
    for i in range(3):
        m = bytearray(base); poss = []
        for _ in range(rng.randrange(1, 4)):
            pos = rng.randrange(0, 16); poss.append(pos); m[pos] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}@{poss}", bytes(m)))
    for i in range(2):
        glen = rng.randrange(1, 64)
        cases.append((f"append{i}len{glen}", base + bytes(rng.randrange(256) for _ in range(glen))))
    cases.append(("trunc_bom1", base[:1])); cases.append(("trunc_bom2", base[:2]))
    TMP.mkdir(parents=True, exist_ok=True)
    t0 = time.monotonic(); outcomes = []
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx}.inf"; cp.write_bytes(data)
        ts = time.monotonic()
        try:
            data2 = cp.read_bytes(); data2.decode("utf-16"); out = "decoded-ok"
        except UnicodeDecodeError:
            out = "decode-error-handled"
        el = time.monotonic() - ts
        assert el < 2.0, f"fuzz {nm} <2s (got {el:.3f}s)"
        outcomes.append(out)
        print(f"  FUZZ {nm} len={len(data)} -> {out} ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45 and len(outcomes) == 10, "fuzz total <45s, x10"
    expected = list(FUZZ_EXPECTED)
    if flip_first:
        expected[0] = "decode-error-handled"  # seed: flipped expectation, must FAIL
    assert outcomes == expected, f"fuzz outcomes exact decoded-okx6/errorx4 (got {outcomes})"
    print(f"  FUZZ outcomes decoded-ok x{outcomes.count('decoded-ok')} decode-error-handled x{outcomes.count('decode-error-handled')} total {tot:.3f}s")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; BT INF x7/primary x3, staged x0, ACPI x12, sys cf02bd6e 406280B fw x24, fuzz ok6/err4")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: fuzz case0 expectation flipped\n")
            check_live(flip_first=True)  # must FAIL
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
