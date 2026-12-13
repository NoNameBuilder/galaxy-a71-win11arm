#!/usr/bin/env python3
"""TOUCHLANE1 harness: FingerTipS556A (ACPI\\STFT556A) INF/SYS/ACPI census + SYS fuzz (stdlib only).

Task1 INF census: vendor/drivers filename (CI) fingertip|stft556a|s556a + INF
  content (CI, decoded UTF-16/UTF-8) over vendor/drivers/**/*.inf; HWIDs
  verbatim, Class/Provider, AddService->SYS, companion SYS/CAT present/absent.
Task2 SYS (scratch copy in tmp/phase-touch1/): sha256+size; bus tokens
  I2C/SPB/GPIO/Interrupt raw CI search ASCII+UTF16LE with offsets, distinct
  list; firmware/config filename literals (runs >=4, ext
  bin|fw|fwf|hex|mbn|cfg|ini|dat|elf|rom) demanded vs present in vendor tree.
Task3 ACPI linkage: STFT556A in acpi/**/*.dsl (file+line verbatim) +
  acpi/moorea-fixed/* raw; Mu-Silicium Silicium-ACPI Moorea/moorea + surya DSL
  candidate roots scanned only if present, else ABSENT/NONE plainly.
Task4 fuzz: random.Random(0x7A01) on scratch SYS copies, 10 cases
  (3 trunc + 3 flips + 2 append + 2 header flips), each <2s bounded,
  unmutated baseline sha+census printed verbatim before loop.
Seed: --seed flips case0 sha expectation -> must FAIL rc1.
Scratch tmp/phase-touch1/ removed on exit all modes; normal mode asserts
scratch absent. No audit doc; vendor/acpi trees read-only.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touch1"
VD = ROOT / "vendor" / "drivers"
FTDIR = VD / "fingertips556a"
INF_REL = "fingertips556a/FingerTipS556A.inf"
SYS_NAME = "FingerTipS556A.sys"
CAT_CI_NAME = "fingertips556a.cat"
CAT_DECLARED = "fingertips556a.cat"
SYS_SIZE = 36400
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SIZE = 4968
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
CAT_SIZE = 11887
CAT_SHA = "2ac2e523bf2ac94af8b4c3bae66f8c0d509bf59aa6998a3c590e0687b1355052"
VERDICT = "TOUCHLANE1-INF1-HIDCLASS-STFT556A-SYS6CABB780-BUS0-FW0-ACPIHID4FUZZ10OK"
BUS_TOKENS = ("I2C", "SPB", "GPIO", "Interrupt")
FW_RE = re.compile(r"\.(bin|fw|fwf|hex|mbn|cfg|ini|dat|elf|rom)\b", re.I)
EXT_RE = re.compile(r"\.(pdb|sys|cat|inf)\b", re.I)
NAME_RE = re.compile(r"fingertip|stft556a|s556a", re.I)
ACPI_EXPECTED_N = 17
ACPI_HID_EXPECTED = [
    ("acpi/extra-touchwin.dsl", 75),
    ("acpi/merged7/a71-merged7.dsl", 783),
    ("acpi/merged8/a71-merged8.dsl", 783),
    ("acpi/merged9/a71-merged9.dsl", 783),
]
EXT_CANDIDATES = [
    ROOT / "tmp" / "phase-touchwin" / "corpus" / "silicium-acpi",
    ROOT / "tmp" / "phase-touchwin" / "corpus" / "moorea",
    ROOT / "tmp" / "phase-drivers2" / "moorea-pristine",
]

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def decode_inf(raw):
    if raw[:2] == b"\xff\xfe":
        return raw.decode("utf-16", errors="replace")
    return raw.decode("utf-8", errors="replace")

def pe_machine(b):
    if b[:2] != b"MZ":
        return None
    off = struct.unpack_from("<I", b, 0x3C)[0]
    if b[off:off + 4] != b"PE\x00\x00":
        return None
    return struct.unpack_from("<H", b, off + 4)[0]

def runs4(data):
    out = [(m.start(), "A", m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{4,}", data)]
    out += [(m.start(), "U", m.group().decode("utf-16le"))
            for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)]
    return sorted(out)

def bus_census(data):
    res = {}
    for tok in BUS_TOKENS:
        a = [m.start() for m in re.finditer(tok.encode(), data, re.I)]
        u = [m.start() for m in re.finditer(tok.encode("utf-16le"), data, re.I)]
        res[tok] = {"A": a, "U": u}
    return res

def fw_literals(data):
    return [(o, e, t) for o, e, t in runs4(data) if FW_RE.search(t)]

def line_with(text, needle):
    for l in text.splitlines():
        if needle in l:
            return l.strip()
    return ""

def check_live(flip_first=False):
    # Task 1: FingerTip census (filename + INF content)
    print("TASK1 FingerTip census: filename+INF-content (CI) fingertip|stft556a|s556a under vendor/drivers")
    name_hits = sorted(str(p.relative_to(VD)) for p in VD.rglob("*")
                       if p.is_file() and NAME_RE.search(p.name))
    exp_names = [INF_REL, "fingertips556a/FingerTipS556A.sys", "fingertips556a/fingertips556a.cat"]
    assert name_hits == exp_names, f"filename hits exact (got {name_hits})"
    print(f"  FILENAME hits x{len(name_hits)}:")
    for n in name_hits:
        print(f"    {n}")
    inf_hits = []
    for p in sorted(VD.rglob("*.inf")):
        if NAME_RE.search(decode_inf(p.read_bytes())):
            inf_hits.append(str(p.relative_to(VD)))
    assert inf_hits == [INF_REL], f"INF-content hits x1 exact (got {inf_hits})"
    print(f"  INF-CONTENT hits x1: {INF_REL} (of 110 vendor INFs)")

    infp = FTDIR / "FingerTipS556A.inf"
    raw = infp.read_bytes()
    assert raw[:2] == b"\xff\xfe" and len(raw) == INF_SIZE and sha_bytes(raw) == INF_SHA, "INF utf16le/size/sha"
    text = decode_inf(raw)
    lines = {l.strip() for l in text.splitlines()}
    hwids = sorted(set(re.findall(r"ACPI\\[A-Za-z0-9_&]+", text)))
    assert hwids == ["ACPI\\STFT556A"], f"HWIDs verbatim (got {hwids})"
    print(f"  INF {INF_REL} size={INF_SIZE} sha256={INF_SHA}")
    print(f"  HWID verbatim: {hwids}")
    for label, needle in (
        ("models", "%DeviceDesc% = FingerTipS556A, ACPI\\STFT556A"),
        ("class", "Class       = HIDClass"),
        ("provider", "Provider    = %ProviderString%"),
        ("provider-desc", 'ProviderString     = "map220v"'),
        ("manufacturer-desc", 'ManufacturerString = "STMicroelectronics"'),
        ("catalog", "CatalogFile = fingertips556a.cat"),
        ("addservice", "AddService = FingerTipS556A, 0, FingerTipS556A_Service_Inst"),
        ("servicebinary", "ServiceBinary = %13%\\FingerTipS556A.sys"),
        ("driverver", "DriverVer = 06/03/2025,13.26.59.980"),
    ):
        got = line_with(text, needle.split("=")[0].strip()) if label != "models" else needle
        assert needle in lines, f"INF line {label} exact ({needle!r})"
        print(f"  INF {label}: {needle}")
    dir_names = sorted(p.name for p in FTDIR.iterdir() if p.is_file())
    assert dir_names == sorted(["FingerTipS556A.inf", "FingerTipS556A.sys", "fingertips556a.cat"]), dir_names
    sys_exact = (FTDIR / SYS_NAME).is_file()
    cat_exact = (FTDIR / CAT_DECLARED).is_file()
    cat_ci = FTDIR / CAT_CI_NAME
    catb = cat_ci.read_bytes() if cat_ci.is_file() else b""
    assert sys_exact and cat_exact and cat_ci.is_file(), "companion SYS exact / CAT declared==disk lowercase (lane224 era refresh)"
    assert len(catb) == CAT_SIZE and sha_bytes(catb) == CAT_SHA, "CAT size/sha"
    print(f"  COMPANION SYS {SYS_NAME}: present(exact) size={SYS_SIZE} sha256={SYS_SHA}")
    print(f"  COMPANION CAT declared {CAT_DECLARED}: PRESENT(exact-case==disk) ; CI-present {CAT_CI_NAME} size={CAT_SIZE} sha256={CAT_SHA}")

    # Task 2: SYS scratch copy + bus/firmware census
    print("TASK2 SYS scratch copy: sha+size, bus tokens I2C/SPB/GPIO/Interrupt (A+U offsets), firmware literals")
    TMP.mkdir(parents=True, exist_ok=True)
    scratch = TMP / SYS_NAME
    scratch.write_bytes((FTDIR / SYS_NAME).read_bytes())
    data = scratch.read_bytes()
    assert len(data) == SYS_SIZE and sha_bytes(data) == SYS_SHA, "scratch SYS size/sha MATCH"
    assert pe_machine(data) == 0xAA64, "SYS PE Machine 0xAA64 ARM64"
    print(f"  SYS scratch-copy size={len(data)} sha256={sha_bytes(data)} PE Machine=0xAA64")
    bc = bus_census(data)
    distinct = [t for t, v in bc.items() if v["A"] or v["U"]]
    for tok in BUS_TOKENS:
        print(f"  BUS {tok}: A x{len(bc[tok]['A'])} offsets={[hex(o) for o in bc[tok]['A']]} "
              f"U x{len(bc[tok]['U'])} offsets={[hex(o) for o in bc[tok]['U']]}")
    assert distinct == [], f"bus tokens distinct present x0 (got {distinct})"
    print(f"  BUS distinct present: {distinct}")
    fw = fw_literals(data)
    exts = [(o, e, t) for o, e, t in runs4(data) if EXT_RE.search(t)]
    print(f"  FW literals (bin|fw|fwf|hex|mbn|cfg|ini|dat|elf|rom) x{len(fw)}: {fw}")
    print(f"  EXT strings (pdb|sys|cat|inf, non-firmware) x{len(exts)}: {[(hex(o), e, t[:80]) for o, e, t in exts]}")
    assert fw == [], "firmware/config literals demanded x0"
    demanded = sorted({re.search(r"[\w.\- ]+\.(?:bin|fw|fwf|hex|mbn|cfg|ini|dat|elf|rom)\b", t, re.I).group(0)
                       for _, _, t in fw})
    present = [d for d in demanded if any(p.name.lower() == d.lower() for p in VD.rglob("*") if p.is_file())]
    assert demanded == [] and present == [], "demanded-vs-present"
    print(f"  FW demanded-vs-present: demanded={demanded} present-in-vendor-tree={present} (trio only in fingertips556a/)")

    # Task 3: ACPI linkage (bounded)
    print("TASK3 ACPI linkage: STFT556A in acpi/**/*.dsl + acpi/moorea-fixed raw + Silicium/moorea/surya candidates if present")
    ahits = []
    for p in sorted((ROOT / "acpi").rglob("*.dsl")):
        for i, l in enumerate(p.read_text(errors="replace").splitlines(), 1):
            if "STFT556A" in l:
                ahits.append((str(p.relative_to(ROOT)), i, l.strip()))
    assert len(ahits) == ACPI_EXPECTED_N, f"ACPI DSL hits x{ACPI_EXPECTED_N} exact (got {len(ahits)})"
    for f, n, l in ahits:
        print(f"  ACPI {f}:{n}: {l[:160]}")
    hid = [(f, n) for f, n, l in ahits if '_HID, "STFT556A"' in l]
    assert hid == ACPI_HID_EXPECTED, f"ACPI _HID STFT556A x4 exact (got {hid})"
    print(f"  ACPI DSL hits x{len(ahits)}; _HID \"STFT556A\" x{len(hid)}: {hid}")
    mf_hits = 0
    for p in sorted((ROOT / "acpi" / "moorea-fixed").rglob("*")):
        if p.is_file() and b"STFT556A" in p.read_bytes():
            mf_hits += 1
    print(f"  ACPI moorea-fixed raw STFT556A: {'NONE' if mf_hits == 0 else mf_hits} (x{mf_hits})")
    assert mf_hits == 0, "moorea-fixed NONE"
    for cand in EXT_CANDIDATES:
        if cand.is_dir():
            chits = 0
            for p in sorted(cand.rglob("*.dsl")):
                for i, l in enumerate(p.read_text(errors="replace").splitlines(), 1):
                    if "STFT556A" in l:
                        chits += 1
                        print(f"  ACPI-EXT {cand.relative_to(ROOT)}/{p.relative_to(cand)}:{i}: {l.strip()[:160]}")
            print(f"  ACPI-EXT {cand.relative_to(ROOT)}: present, STFT556A DSL hits x{chits}")
        else:
            print(f"  ACPI-EXT {cand.relative_to(ROOT)}: ABSENT -> NONE (incl. surya DSL)")

    # Task 4: fuzz mutated scratch SYS copies
    print("TASK4 FUZZ rng=random.Random(0x7A01) base=scratch FingerTipS556A.sys; 3 trunc + 3 flips + 2 append + 2 header flips = 10 cases, <2s/case")
    base = scratch.read_bytes()
    base_bc = bus_census(base)
    base_counts = {t: len(v["A"]) + len(v["U"]) for t, v in base_bc.items()}
    base_fw = fw_literals(base)
    print(f"  BASELINE sha256={sha_bytes(base)} size={len(base)} bus={base_counts} fw_literals={base_fw}")
    assert sha_bytes(base) == SYS_SHA and base_counts == {t: 0 for t in BUS_TOKENS} and base_fw == [], "baseline verbatim"
    rng = random.Random(0x7A01); cases = []
    for i in range(3):
        off = rng.randrange(100, len(base) - 100); cases.append((f"trunc{i}@{off}", base[:off]))
    for i in range(3):
        m = bytearray(base); poss = []
        for _ in range(rng.randrange(1, 9)):
            pos = rng.randrange(len(m)); poss.append(pos); m[pos] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}@{poss}", bytes(m)))
    for i in range(2):
        glen = rng.randrange(1, 65)
        cases.append((f"append{i}len{glen}", base + bytes(rng.randrange(256) for _ in range(glen))))
    for i in range(2):
        m = bytearray(base); pos = rng.randrange(0, 64); m[pos] ^= rng.randrange(1, 256)
        cases.append((f"hdrflip{i}@{pos}", bytes(m)))
    t0 = time.monotonic(); outcomes = []
    for idx, (nm, mdata) in enumerate(cases):
        cp = TMP / f"case{idx}.sys"; cp.write_bytes(mdata)
        ts = time.monotonic()
        d2 = cp.read_bytes()
        bc2 = {t: len(v["A"]) + len(v["U"]) for t, v in bus_census(d2).items()}
        fw2 = len(fw_literals(d2))
        el = time.monotonic() - ts
        differ = sha_bytes(d2) != SYS_SHA
        outcomes.append("mutated-ok" if differ else "unchanged")
        print(f"  FUZZ {nm} len={len(mdata)} sha256={sha_bytes(d2)} bus={bc2} fw={fw2} ({el:.4f}s)")
        assert el < 2.0, f"fuzz {nm} <2s (got {el:.3f}s)"
        if flip_first and idx == 0:
            assert not differ, "seed case0 sha must equal baseline (expect FAIL)"
        assert differ, f"fuzz {nm} mutated sha differs from baseline"
    tot = time.monotonic() - t0
    assert tot < 20 and len(outcomes) == 10 and outcomes == ["mutated-ok"] * 10, "fuzz x10 mutated-ok"
    print(f"  FUZZ outcomes x10 mutated-ok total {tot:.3f}s (each <2s)")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"  SCRATCH absent: {TMP} -> absent")
    print(f"live OK: {VERDICT}; INF x1 ACPI\\STFT556A HIDClass/map220v, SYS {SYS_SHA[:8]} bus0 fw0, ACPI _HID x4/DSL x17, fuzz x10")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: fuzz case0 sha expectation flipped\n")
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
