#!/usr/bin/env python3
"""BLUETOOTHLANE2 harness: BT fw literals full table + presence, INF chains, ACPI BTH0, fuzz (stdlib).

Basis quoted from lane1 (scripts/test-bluetoothlane1.py): runs = ASCII [\\x20-\\x7e]{6,} +
UTF16LE (?:[\\x20-\\x7e]\\x00){6,}; fw regex (CI) \\.bin|\\.mbn|\\.dat|\\.elf|\\.fwf;
qcbtfmuart7150.sys 406280B sha256 cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b;
lane1 token-runs btfw17/hci137/wcn1, fw x24. This lane re-derives all, asserts vs lane1 constants.
Context (Task1): runs A>=6/U>=4, start-in [lit-64,lit+64], first 6 sorted logged/classified;
class precedence format (any logged run %-placeholder) > path ('/' or '\\') > plain.
Presence demanded set: space-free fw runs, basename after last path separator, distinct order-preserving.
INF line numbers = 1-based lines of strict UTF-16 decoded text.
Seed: --seed flips baseline fw expectation 24->25 -> must FAIL rc1.
Scratch tmp/phase-bluetoothlane2/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, os, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane2"
VD = ROOT / "vendor" / "drivers"
SYS_REL = "Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.sys"
SYS_SIZE, SYS_SHA = 406280, "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b"
VERDICT = "BLUETOOTHLANE2-SYSOK-FW24FMT11PLAIN12PATH1-PRESENT3-BTH0QCOM1471-FUZZ20"
FW_RE = re.compile(r"(\.bin|\.mbn|\.dat|\.elf|\.fwf)", re.I)
FMT_RE = re.compile(r"%[-+0-9.]*[A-Za-z%]")
FW24 = [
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
    (0x4b110, "A", "crnv32u.bin"), (0x4b120, "A", "crbtnv10.bin"),
    (0x4b130, "A", "crnv11.bin"), (0x4b140, "A", "crnv20.bin"),
    (0x4b150, "A", "crnv21.bin"), (0x4b160, "A", "crnv30.bin"),
    (0x4b170, "A", "crnv32.bin"), (0x51300, "U", "qcromebtfw_21.bin"),
    (0x589f8, "A", "\\DosDevices\\C:\\athlog.dat"),
]
FW_CLASSES = ["plain", "format", "format", "format", "format", "format", "format", "format",
              "plain", "plain", "plain", "plain", "format", "format", "format",
              "plain", "plain", "plain", "plain", "plain", "plain", "plain", "format", "path"]
PRESENT_VENDOR = {
    "crnv11.bin": ("vendor/drivers/Drivers/Bluetooth/BTFMUART/crnv11.bin", 2798),
    "crnv20.bin": ("vendor/drivers/Drivers/Bluetooth/BTFMUART/crnv20.bin", 3936),
    "crnv21.bin": ("vendor/drivers/Drivers/Bluetooth/BTFMUART/crnv21.bin", 4710),
}
INF_CHAINS = {  # rel -> [(lineno, expected substring)]; <=4 rows/INF (ServiceBinary joined to AddService row)
    "Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf": [
        (9, "Class          = Bluetooth"),
        (44, "ACPI\\VEN_QCOM&DEV_1471&SUBSYS_IDP07150"),
        (51, "CopyFiles = BTUART.Files"),
        (76, "AddService = QcBluetooth, 0x00000002, BTUART_Service")],
    "Drivers/Bluetooth/AddVSCRegistry/qcbtaddvscregistry7150.inf": [
        (17, "Class          = Bluetooth"),
        (34, "QCA_SHB\\UART_H4_CHE"),
        (35, "SystemBusQc\\SMD_BT"),
        (49, "needs   = BthMini.NT.Services")],
    "Extensions/Bluetooth/qcbtfmuart_ext7150.inf": [
        (9, "Class          = Extension"),
        (13, "ExtensionId    = {8CB101C6-3778-4F2C-9295-27BE9A778250}"),
        (20, "ACPI\\VEN_QCOM&DEV_1471&SUBSYS_QRD07150"),
        (24, "ACPI\\VEN_QCOM&DEV_1471&SUBSYS_IDPA7150")],
}
SL_LO, SL_HI, SL_LIT = 0x43000, 0x59000, 23

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def runs(data, amin=6, umin=6):
    out = [(m.start(), m.end(), "A", m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{%d,}" % amin, data)]
    out += [(m.start(), m.end(), "U", m.group().decode("utf-16le"))
            for m in re.finditer(rb"(?:[\x20-\x7e]\x00){%d,}" % umin, data)]
    return sorted(out)
def literals(data):
    return [(s, e, t) for s, _, e, t in runs(data) if FW_RE.search(t)]

def walk_basename(base, prune_top=frozenset()):
    m = {}
    for dp, dirs, files in os.walk(base):
        if pathlib.Path(dp) == base and prune_top:
            dirs[:] = [d for d in dirs if d not in prune_top]
        for f in files:
            m.setdefault(f, []).append(pathlib.Path(dp) / f)
    return m

def check_live(flip_first=False):
    # Task 1: sys drift + full literal table + context classes + ext census
    p = VD / SYS_REL
    assert p.stat().st_size == SYS_SIZE and sha(p) == SYS_SHA, "sys size/sha MATCH lane1 (drift if FAIL)"
    print(f"TASK1 sys {SYS_REL} size={SYS_SIZE} sha256={SYS_SHA} MATCH lane1")
    d = p.read_bytes()
    fw = literals(d)
    expect_n = 25 if flip_first else 24  # seed flips this one expectation
    assert len(fw) == expect_n, f"fw literals x{expect_n} (lane1 x24; seed flips to 25)"
    assert fw == FW24, "fw literals full table exact (offset/form/text)"
    ctx = runs(d, 6, 4)
    classes = []
    for (s, e, t) in fw:
        win = [r for r in ctx if s - 64 <= r[0] <= s + 64][:6]
        if any(FMT_RE.search(x[3]) for x in win): cls = "format"
        elif any("/" in x[3] or "\\" in x[3] for x in win): cls = "path"
        else: cls = "plain"
        classes.append(cls)
        print(f"  LIT @{hex(s)} {e} class={cls} {t!r}")
        for ws, we, wenc, wt in win:
            print(f"    CTX @{hex(ws)} {wenc} {wt[:90]!r}")
    assert classes == FW_CLASSES, "context classes exact (fmt11/plain12/path1)"
    cc = Counter(classes)
    assert dict(cc) == {"format": 11, "plain": 12, "path": 1}, "class census exact"
    extc = Counter(FW_RE.search(t).group(1).lower() for _, _, t in fw)
    assert dict(extc) == {".bin": 20, ".dat": 4}, "ext census .bin20/.dat4 exact (H.data hits .dat substring)"
    print(f"  CLASSES {dict(cc)} EXT-CENSUS(hit-ext) {dict(extc)} (.mbn/.elf/.fwf x0; H.data trailing ext is .data, hit-ext .dat)")
    # Task 2: presence per distinct demanded basename
    print("TASK2 presence: vendor=vendor/drivers basename walk; elsewhere=project roots acpi,config,docs,logs,patches,scripts,root-files excl .git/tmp/out/vendor")
    demanded = []
    for _, _, t in fw:
        if " " in t: continue
        b = re.split(r"[\\/]", t)[-1]
        if b not in demanded: demanded.append(b)
    assert len(demanded) == 13, "distinct demanded basenames x13 exact"
    vw = walk_basename(VD)
    ew = walk_basename(ROOT, prune_top={".git", "tmp", "out", "vendor"})
    present_n = 0
    for b in demanded:
        v = sorted(vw.get(b, [])); e = sorted(ew.get(b, []))
        if b in PRESENT_VENDOR:
            assert len(v) == 1 and str(v[0].relative_to(ROOT)) == PRESENT_VENDOR[b][0] and v[0].stat().st_size == PRESENT_VENDOR[b][1], f"{b} vendor present exact"
            present_n += 1
            print(f"  PRES {b} vendor=PRESENT {PRESENT_VENDOR[b][0]} size={PRESENT_VENDOR[b][1]} elsewhere={'ABSENT' if not e else [str(x.relative_to(ROOT)) for x in e]}")
        else:
            assert not v and not e, f"{b} absent vendor+elsewhere exact"
            print(f"  PRES {b} vendor=ABSENT elsewhere=ABSENT")
    assert present_n == 3, "vendor-present x3 (crnv11/20/21) exact"
    print("  PRESENCE vendor-present x3 absent x10; elsewhere-nonvendor present x0")
    # Task 3: INF chains (decoded line numbers)
    print("TASK3 INF chains: line numbers = 1-based decoded UTF-16 lines; <=4 rows/INF")
    for rel, rows in INF_CHAINS.items():
        lines = (VD / rel).read_bytes().decode("utf-16").splitlines()
        print(f"  INF {rel}")
        for n, sub in rows:
            assert sub in lines[n - 1], f"{rel}:{n} expected line"
            extra = ""
            if n == 76:  # AddService -> binary joined row (still one row)
                assert "ServiceBinary = %13%\\qcbtfmuart7150.sys" in lines[82], "ServiceBinary line83"
                extra = f" | :83: {lines[82].strip()}"
            print(f"    {rel}:{n}: {lines[n - 1].strip()}{extra}")
    # Task 4: ACPI BTH0 in merged9
    print("TASK4 ACPI merged9 file: acpi/merged9/a71-merged9.dsl (find by rglob a71-merged9.dsl)")
    hits = [str(x.relative_to(ROOT)) for x in ROOT.rglob("a71-merged9.dsl") if ".git" not in x.parts and "tmp" not in x.relative_to(ROOT).parts]
    assert hits == ["acpi/merged9/a71-merged9.dsl"], "merged9 located exact x1"
    ap = ROOT / hits[0]; alines = ap.read_text(errors="replace").splitlines()
    assert sum("QCOM1471" in l for l in alines) == 2, "QCOM1471 line-occurrences x2 exact"
    block = "\n".join(alines[1437:1459])  # Device(BTH0) lines 1438..1459
    assert "_ADR" not in block and "_DDN" not in block, "BTH0 _ADR/_DDN absent in block"
    assert alines[1439].strip() == 'Name (_HID, "QCOM1471")', "_HID exact QCOM1471 line1440"
    print(f"  ACPI {hits[0]} QCOM1471 occurrences x2; _HID exact \"QCOM1471\" @1440; _ADR/_DDN absent in BTH0 block")
    print("  BTH0 block lines (<=15 verbatim):")
    sel = [1436, 1437, 1438, 1439, 1440, 1441, 1442, 1443, 1444, 1445, 1446]
    for n in sel:
        print(f"    {hits[0]}:{n}: {alines[n-1]}")
    # Task 5: fuzz sys string-region slice
    print(f"TASK5 FUZZ rng=random.Random(0xB12) slice sys[{hex(SL_LO)}:{hex(SL_HI)}] baseline literals x{SL_LIT}; 10 trunc + 10 flip cases")
    sl = d[SL_LO:SL_HI]
    assert len(literals(sl)) == SL_LIT, "slice baseline literals x23 exact"
    rng = random.Random(0xB12); cases = []
    for i in range(10):
        off = rng.randrange(100, len(sl) - 100); cases.append((f"trunc{i}@{hex(SL_LO + off)}", sl[:off]))
    for i in range(10):
        m = bytearray(sl); poss = []
        for _ in range(rng.randrange(1, 5)):
            pos = rng.randrange(len(m)); poss.append(pos); m[pos] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}@{len(poss)}flips", bytes(m)))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = len(literals(cp.read_bytes())); el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 64, f"fuzz {nm} bounded/no-hang c={c} t={el:.3f}s"
        print(f"  FUZZ {nm} len={len(data)} literals->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x20 all bounded (0..64), no crash/hang, total {tot:.3f}s; full-sys baseline reproduces x24")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; sys cf02bd6e MATCH; fw24 fmt11/plain12/path1 ext .bin20/.dat4; present3 crnv11/20/21; BTH0 _HID QCOM1471")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text(f"mutated: fw expectation {SYS_SHA[:8]} 24->25\n")
            check_live(flip_first=True)  # must FAIL at literals count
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
