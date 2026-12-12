#!/usr/bin/env python3
"""GPU18SYSROOT1 harness: live re-scan \\SystemRoot hits + deep +-256B window @0x13da30 asserts GPU18SYSROOT1-AUDIT (actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-gpu18sysroot1/ self-cleaned (all paths).
Seed: --seed flips DXKM sha prefix 02b3e5ab in a tmp copy of GPU18SYSROOT1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "GPU18SYSROOT1-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-gpu18sysroot1"
DXKM = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
BS = chr(92)
FAILURES = []

SYSROOT = BS + "SystemRoot"
SYSROOT2 = BS * 2 + "SystemRoot"
FMT = SYSROOT + BS + "%s"
ANCHOR = 0x13DA30
WS, WE = ANCHOR - 256, ANCHOR + 256

COUNTS = {
    SYSROOT: ([0x13DA30], [0x142FD0, 0x143030, 0x18A7C0, 0x18B270, 0x18B330]),
    SYSROOT2: ([], []),
    FMT: ([0x13DA30], []),
    "SystemRoot": ([0x13DA31], [0x142FD2, 0x143032, 0x18A7C2, 0x18B272, 0x18B332]),
}
U_FULL = {
    0x142FD0: SYSROOT + BS + "system32" + BS + "qcdxsrmstore.dat",
    0x143030: SYSROOT + BS + "system32" + BS + "qcdxsrmstore.dat",
    0x18A7C0: SYSROOT + BS + "System32" + BS + "drivers" + BS + "qcdispproxy.sys",
    0x18B270: SYSROOT + BS + "System32" + BS + "drivers" + BS + "paneldriver.sys",
    0x18B330: SYSROOT + BS + "System32" + BS + "drivers" + BS + "bridgedriver.sys",
}
EXPECTED = [
    (0x13D938, "U", "HistogramEvent"), (0x13D958, "U", "BacklightABAThread"),
    (0x13D980, "U", "SBCTimer"), (0x13D998, "U", "SBCThread"),
    (0x13D9B0, "U", "ds_sharedDataType"), (0x13D9E0, "A", "0x%X"),
    (0x13D9F0, "A", "%s%s%s"), (0x13D9F8, "U", "ADThread"),
    (0x13DA10, "U", "ADVsyncDisabled"), (0x13DA30, "A", FMT),
    (0x13DA40, "A", "[Qualcomm Display Diagnostic Log Buffer]"),
    (0x13DA70, "A", "Version: v1.0"), (0x13DA80, "A", "01:36:07"),
    (0x13DA90, "A", "Nov 17 2023"),
    (0x13DAA0, "A", "Kernel Mode Driver Created On: %s %s"),
    (0x13DACA, "A", "[Display #%i (inactive)]"),
    (0x13DAEA, "A", "[Display #%i - Primary]"),
    (0x13DB0A, "A", "[Display #%i - Secondary]"), (0x13DB2A, "A", "[Displ"),
]
CLASSES = {
    "name/config": [0x13D938, 0x13D958, 0x13D980, 0x13D998, 0x13D9B0, 0x13D9F8, 0x13DA10],
    "fmt-frag": [0x13D9E0, 0x13D9F0],
    "firmware-path-fmt": [0x13DA30],
    "diag/log": [0x13DA40, 0x13DA70, 0x13DA80, 0x13DA90, 0x13DAA0, 0x13DACA, 0x13DAEA, 0x13DB0A, 0x13DB2A],
}
FMT_RUNS = [(0x13D9F0, "A", "%s%s%s"), (0x13DA30, "A", FMT),
            (0x13DAA0, "A", "Kernel Mode Driver Created On: %s %s")]
EXTS = [".bin", ".mbn", ".dat", ".ini"]

def offs(data, tok):
    out, i = [], data.find(tok)
    while i != -1:
        out.append(i); i = data.find(tok, i + 1)
    return out

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond

def audit_missing(text):
    toks = ["GPU18SYSROOT-WINDOW-NAMED", SHA, "2875504", SYSROOT, SYSROOT2, FMT,
            "0x13da30", "0x142fd0", "0x143030", "0x18a7c0", "0x18b270", "0x18b330",
            "0x13da31", "0x13d930", "0x13db30",
            "HistogramEvent", "BacklightABAThread", "SBCTimer", "SBCThread",
            "ds_sharedDataType", "0x%X", "%s%s%s", "ADThread", "ADVsyncDisabled",
            "[Qualcomm Display Diagnostic Log Buffer]", "Version: v1.0",
            "01:36:07", "Nov 17 2023", "Kernel Mode Driver Created On: %s %s",
            "[Display #%i (inactive)]", "[Display #%i - Primary]",
            "[Display #%i - Secondary]", "[Displ", "[Display #%i - Tertiary]",
            "BacklightLockEvent", "0x13d910",
            "name/config x7", "fmt-frag x2", "firmware-path-fmt",
            "diag/log x9", ".bin", ".mbn", ".dat", ".ini",
            SYSROOT + BS + "system32" + BS + "qcdxsrmstore.dat",
            SYSROOT + BS + "System32" + BS + "drivers" + BS + "qcdispproxy.sys",
            SYSROOT + BS + "System32" + BS + "drivers" + BS + "paneldriver.sys",
            SYSROOT + BS + "System32" + BS + "drivers" + BS + "bridgedriver.sys"]
    toks += [f"{o:#x}" for o, _, _ in EXPECTED]
    return [t for t in toks if t not in text]

def window_runs(data, ws, we):
    chunk = data[ws:we]
    out = [(ws + m.start(), "A", m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{4,}", chunk)]
    cur, start = [], 0
    for off in range(ws, we - 1, 2):
        b0, b1 = data[off], data[off + 1]
        if 32 <= b0 < 127 and b1 == 0:
            if not cur: start = off
            cur.append(chr(b0))
        else:
            if len(cur) >= 4: out.append((start, "U", "".join(cur)))
            cur = []
    if len(cur) >= 4: out.append((start, "U", "".join(cur)))
    return sorted(out), chunk

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "GPU18SYSROOT1-AUDIT-seedbad.md"
            flipped.write_text(AUDIT.read_text(errors="ignore").replace(SHA[:8], "00000000"))
            miss = audit_missing(flipped.read_text(errors="ignore"))
            print(f"SEED FLIP {SHA[:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if miss else 0

        data = DXKM.read_bytes() if DXKM.is_file() else b""
        check(len(data) == 2875504 and hashlib.sha256(data).hexdigest() == SHA,
              "DXKM size=2875504 sha256 MATCH 02b3e5ab...")
        for tok, (a_exp, u_exp) in COUNTS.items():
            check(offs(data, tok.encode()) == a_exp and offs(data, tok.encode("utf-16le")) == u_exp,
                  f"census {tok!r} A x{len(a_exp)} U x{len(u_exp)} offsets exact")
        check(COUNTS["SystemRoot"][0][0] - COUNTS[SYSROOT][0][0] == 1,
              "overlap: bare SystemRoot A hit = \\SystemRoot A hit +1 (one string)")
        u_ok = all(data[o:o + len(s.encode("utf-16le"))] == s.encode("utf-16le") for o, s in U_FULL.items())
        check(u_ok, "supplemental U \\SystemRoot full runs exact x5 (@0x142fd0/0x143030/0x18a7c0/0x18b270/0x18b330, concrete .dat/.sys paths)")

        runs, chunk = window_runs(data, WS, WE)
        check(runs == EXPECTED, f"deep window {WS:#x}..{WE:#x} runs exact x{len(EXPECTED)} (<=30)")
        by_off = {o: e for o, e, _ in runs}
        for cls, exp_offs in CLASSES.items():
            check([o for o in exp_offs if o in by_off] == exp_offs and len(exp_offs) == len(set(exp_offs)),
                  f"class {cls} offsets exact x{len(exp_offs)}")
        check([o for o, _, s in runs if BS in s] == [ANCHOR],
              "sole path-like (backslash-containing) in-window run: \\SystemRoot\\%s @0x13da30")
        tert = "[Display #%i - Tertiary]"
        check(data[0x13DB2A:0x13DB2A + len(tert)] == tert.encode() and EXPECTED[-1][2] == tert[:6],
              "right-edge full run [Display #%i - Tertiary] @0x13db2a (in-window [Displ = head)")
        ble = "BacklightLockEvent"
        check(data[0x13D910:0x13D910 + len(ble.encode("utf-16le"))] == ble.encode("utf-16le")
              and 0x13D910 + len(ble.encode("utf-16le")) == 0x13D934 and WS < 0x13D934,
              "left-edge full run BacklightLockEvent U @0x13d910 extends to 0x13d934 (2-char in-window tail, unquoted)")

        fmt_runs = [(o, e, s) for o, e, s in runs if "%s" in s or "%S" in s]
        check(fmt_runs == FMT_RUNS, "in-window %s/%S format runs exact x3 verbatim (%s%s%s, \\SystemRoot\\%s, Kernel Mode Driver Created On: %s %s)")
        check(chunk.count(b"%S") == 0 and chunk.count("%S".encode("utf-16le")) == 0
              and chunk.count(b"%s") == 6 and chunk.count("%s".encode("utf-16le")) == 0,
              "in-window %S x0 both encodings; raw %s ASCII x6, UTF-16LE x0")
        ext_ok = all(chunk.count(e.encode()) == 0 and chunk.count(e.encode("utf-16le")) == 0 for e in EXTS)
        check(ext_ok, "in-window extensions .bin/.mbn/.dat/.ini x0 ASCII+UTF-16LE each")

        miss = audit_missing(AUDIT.read_text(errors="ignore") if AUDIT.is_file() else "")
        check(not miss, f"GPU18SYSROOT1-AUDIT.md tokens present (missing={miss})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
