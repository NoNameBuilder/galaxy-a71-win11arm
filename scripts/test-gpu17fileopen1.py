#!/usr/bin/env python3
"""GPU17FILEOPEN1 harness: live re-scan file-open/path tokens + +-96B first-3 windows asserts GPU17FILEOPEN1-AUDIT (actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-gpu17fileopen1/ self-cleaned (all paths).
Seed: --seed flips DXKM sha prefix 02b3e5ab in a tmp copy of GPU17FILEOPEN1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "GPU17FILEOPEN1-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-gpu17fileopen1"
DXKM = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
SC = 0x2A3EC8
BS = chr(92)
FAILURES = []

SYSROOT = BS + "SystemRoot"
SYSROOT2 = BS * 2 + "SystemRoot"
DRIVERS = "Drivers" + BS
DRIVERS2 = "Drivers" + BS * 2
FMT_SYSROOT = SYSROOT + BS + "%s"
P_W2 = (BS + "Registry" + BS + "Machine" + BS + "Software" + BS + "QCOM" + BS
        + "Drivers" + BS + "DxKMD" + BS + "Miniport" + BS + "Calibration" + BS + "Default")
P_W3_FULL = (BS + "Registry" + BS + "Machine" + BS + "System" + BS + "CurrentControlSet"
             + BS + "Control" + BS + "GraphicsDrivers" + BS + "MemoryManager")
P_W3_CLIP = P_W3_FULL[11:]

# token -> (ASCII offsets, UTF-16LE offsets), exact case, live actuals
COUNTS = {
    "CreateFile": ([0x2B7080], []),
    "ZwCreateFile": ([0x2B707E], []),
    "NtCreateFile": ([], []),
    "ZwOpenFile": ([], []),
    "OpenFile": ([], []),
    SYSROOT: ([0x13DA30], [0x142FD0, 0x143030, 0x18A7C0, 0x18B270, 0x18B330]),
    SYSROOT2: ([], []),
    "System32": ([], [0x18A7D8, 0x18B288, 0x18B348]),
    DRIVERS: ([0x2A2A28, 0x2A38B0], [0x13E320, 0x142CD6, 0x2A2CE0, 0x2A2D40]),
    DRIVERS2: ([], []),
}
FIRST3 = [(0x13DA30, SYSROOT, "A"), (0x13E320, DRIVERS, "U"), (0x142CD6, DRIVERS, "U")]

# hit -> ALL live runs in its +-96B window [hit-96, hit+96)
EXPECTED = {
    0x13DA30: [(0x13D9E0, "A", "0x%X"), (0x13D9F0, "A", "%s%s%s"),
               (0x13D9F8, "U", "ADThread"), (0x13DA10, "U", "ADVsyncDisabled"),
               (0x13DA30, "A", FMT_SYSROOT),
               (0x13DA40, "A", "[Qualcomm Display Diagnostic Log Buffer]"),
               (0x13DA70, "A", "Version: v1.0"), (0x13DA80, "A", "01:36:07")],
    0x13E320: [(0x13E2C0, "U", "DisplayInfo"), (0x13E2D8, "A", "ROM_"),
               (0x13E2E0, "U", P_W2), (0x13E378, "U", "Data")],
    0x142CD6: [(0x142C76, "U", P_W3_CLIP), (0x142D10, "U", "3D Core")],
}
PATHLIKE_OFFS = [0x13DA30, 0x13E2E0, 0x142C76]

# (token, enc) -> signed delta of first hit vs SecureUcodeLoad @0x2a3ec8
DIST = {("CreateFile", "A"): 78264, ("ZwCreateFile", "A"): 78262,
        (SYSROOT, "A"): -1467544, (SYSROOT, "U"): -1445624,
        ("System32", "U"): -1152752, (DRIVERS, "A"): -5280, (DRIVERS, "U"): -1465256}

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
    toks = ["GPU17FILEOPEN-TOKENS-NAMED", SHA, "2875504", "SecureUcodeLoad", "0x2a3ec8",
            "CreateFile", "ZwCreateFile", "NtCreateFile", "ZwOpenFile", "OpenFile",
            SYSROOT, SYSROOT2, "System32", DRIVERS, DRIVERS2,
            "0x2b7080", "0x2b707e", "0x13da30", "0x142fd0", "0x143030", "0x18a7c0",
            "0x18b270", "0x18b330", "0x18a7d8", "0x18b288", "0x18b348",
            "0x2a2a28", "0x2a38b0", "0x13e320", "0x142cd6", "0x2a2ce0", "0x2a2d40",
            "0x13d9d0", "0x13da90", "0x13e2c0", "0x13e380", "0x142c76", "0x142d36",
            "0x13d9e0", "0x13d9f0", "0x13d9f8", "0x13da10", "0x13da40", "0x13da70",
            "0x13da80", "0x13e2d8", "0x13e2e0", "0x13e378", "0x142d10",
            "0x%X", "%s%s%s", "ADThread", "ADVsyncDisabled", FMT_SYSROOT,
            "[Qualcomm Display Diagnostic Log Buffer]", "Version: v1.0", "01:36:07",
            "DisplayInfo", "ROM_", P_W2, "Data", P_W3_CLIP, "3D Core",
            "UEFIDisplayInfo", P_W3_FULL, "0x13e2b8", "0x142c60",
            "+78264", "+78262", "-1467544", "-1445624", "-1152752", "-5280", "-1465256",
            "+0x131b8", "+0x131b6", "-0x166498", "-0x160ef8", "-0x1196f0", "-0x14a0", "-0x165ba8",
            ".mbn"]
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
            flipped = SCRATCH / "GPU17FILEOPEN1-AUDIT-seedbad.md"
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
        check(COUNTS["CreateFile"][0][0] - COUNTS["ZwCreateFile"][0][0] == 2,
              "overlap: CreateFile hit = ZwCreateFile hit +2 (one string, both tokens)")
        check(offs(data, "system32".encode("utf-16le")) == [0x142FE8, 0x143048]
              and offs(data, ("drivers" + BS).encode("utf-16le")) == [0x18A7EA, 0x18B29A, 0x18B35A],
              "supplemental lowercase UTF-16LE: system32 x2, drivers\\ x3 offsets exact")
        check(offs(data, b"SecureUcodeLoad") == [SC] and offs(data, "SecureUcodeLoad".encode("utf-16le")) == [],
              "control SecureUcodeLoad A x1 @0x2a3ec8, U x0")

        merged = sorted((o, t, e) for t, (aa, uu) in COUNTS.items()
                        for o, e in [(x, "A") for x in aa] + [(x, "U") for x in uu])
        check(merged[:3] == FIRST3,
              "first 3 hits by offset exact: \\SystemRoot A @0x13da30, Drivers\\ U @0x13e320, @0x142cd6")

        total = 0
        pathlike = []
        for hit, _, _ in FIRST3:
            ws = hit - 96
            runs, chunk = window_runs(data, ws, ws + 192)
            exp = EXPECTED[hit]
            total += len(runs)
            check(runs == exp, f"hit {hit:#x} window {ws:#x}..{ws+192:#x} runs exact x{len(exp)}")
            check(chunk.count(b".mbn") == 0 and chunk.count(".mbn".encode("utf-16le")) == 0,
                  f" hit {hit:#x} .mbn x0 ASCII+UTF-16LE in window")
            pathlike += [(o, s) for o, _, s in runs if BS in s and len(s) >= 8]
        check(total == 14 and [len(EXPECTED[h]) for h, _, _ in FIRST3] == [8, 4, 2],
              f"window runs total x{total} (14 = 8/4/2, <=20 quoted; +2 full edge runs = 16 distinct)")
        check([o for o, _ in pathlike] == PATHLIKE_OFFS
              and [s for _, s in pathlike] == [FMT_SYSROOT, P_W2, P_W3_CLIP],
              "path-like runs in first-3 windows exact x3 @0x13da30/0x13e2e0/0x142c76 verbatim")

        uefi = "UEFIDisplayInfo"
        check(data[0x13E2B8:0x13E2B8 + len(uefi.encode("utf-16le"))] == uefi.encode("utf-16le")
              and uefi[4:] == "DisplayInfo",
              "W2 left-edge full run UEFIDisplayInfo U @0x13e2b8 (DisplayInfo = tail)")
        check(data[0x142C60:0x142C60 + len(P_W3_FULL.encode("utf-16le"))] == P_W3_FULL.encode("utf-16le")
              and P_W3_FULL[11:] == P_W3_CLIP,
              "W3 left-edge full path run @0x142c60 (in-window clipped form = tail)")

        dist_ok = True
        for (tok, enc), exp in DIST.items():
            lst = COUNTS[tok][0] if enc == "A" else COUNTS[tok][1]
            if not lst or lst[0] - SC != exp:
                dist_ok = False
        check(dist_ok, "distances vs SecureUcodeLoad @0x2a3ec8 exact for all 7 present classes")
        check(min(DIST.values(), key=abs) == -5280 and DIST[(DRIVERS, "A")] == -5280,
              "nearest present class to SC: Drivers\\ A @0x2a2a28 -5280 (0x14a0), none within +-512B")

        miss = audit_missing(AUDIT.read_text(errors="ignore") if AUDIT.is_file() else "")
        check(not miss, f"GPU17FILEOPEN1-AUDIT.md tokens present (missing={miss})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
