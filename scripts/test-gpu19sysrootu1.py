#!/usr/bin/env python3
"""GPU19SYSROOTU1 harness: live re-decode UTF-16LE \\SystemRoot path strings + merged +-128B windows, asserts GPU19SYSROOTU1-AUDIT (actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-gpu19sysrootu1/ self-cleaned (all paths).
Seed: --seed flips DXKM sha prefix 02b3e5ab in a tmp copy of GPU19SYSROOTU1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "GPU19SYSROOTU1-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-gpu19sysrootu1"
DXKM = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
BS = chr(92)
FAILURES = []

SYSROOT = BS + "SystemRoot"
SYSROOT2 = BS * 2 + "SystemRoot"
U_HITS = [0x142FD0, 0x143030, 0x18A7C0, 0x18B270, 0x18B330]
FULL = {
    0x142FD0: (SYSROOT + BS + "system32" + BS + "qcdxsrmstore.dat", 0x14301A),
    0x143030: (SYSROOT + BS + "system32" + BS + "qcdxsrmstore.dat", 0x14307A),
    0x18A7C0: (SYSROOT + BS + "System32" + BS + "drivers" + BS + "qcdispproxy.sys", 0x18A818),
    0x18B270: (SYSROOT + BS + "System32" + BS + "drivers" + BS + "paneldriver.sys", 0x18B2C8),
    0x18B330: (SYSROOT + BS + "System32" + BS + "drivers" + BS + "bridgedriver.sys", 0x18B38A),
}
EXTS = [".bin", ".mbn", ".dat", ".ini", ".sys"]
EXT_EXPECT = {
    0x142FD0: {".bin": 0, ".mbn": 0, ".dat": 1, ".ini": 0, ".sys": 0},
    0x143030: {".bin": 0, ".mbn": 0, ".dat": 1, ".ini": 0, ".sys": 0},
    0x18A7C0: {".bin": 0, ".mbn": 0, ".dat": 0, ".ini": 0, ".sys": 1},
    0x18B270: {".bin": 0, ".mbn": 0, ".dat": 0, ".ini": 0, ".sys": 1},
    0x18B330: {".bin": 0, ".mbn": 0, ".dat": 0, ".ini": 0, ".sys": 1},
}
WINDOWS = [(0x142F50, 0x1430B0), (0x18A740, 0x18A840), (0x18B1F0, 0x18B3B0)]
EXPECTED = [
    (0x142F50, "U", "itLimit"),
    (0x142F60, "U", "MinimumSystemMemoryCommitLimit"),
    (0x142FA0, "U", "SmallSystemMemorySize"),
    (0x142FD0, "U", FULL[0x142FD0][0]),
    (0x143030, "U", FULL[0x143030][0]),
    (0x18A740, "U", "isplay Proxy"),
    (0x18A760, "U", "Type"),
    (0x18A770, "U", "Start"),
    (0x18A780, "U", "ErrorControl"),
    (0x18A7A0, "U", "ImagePath"),
    (0x18A7C0, "U", FULL[0x18A7C0][0]),
    (0x18B210, "U", "%ServiceName%;Qualcomm Display Panel Driver"),
    (0x18B270, "U", FULL[0x18B270][0]),
    (0x18B2D0, "U", "%ServiceName%;Qualcomm Display Bridge Driver"),
    (0x18B330, "U", FULL[0x18B330][0]),
    (0x18B390, "U", "PanelDriver"),
    (0x18B3A8, "U", "pane"),
]
EDGE_FULL = [
    (0x142F50, 0x142F30, "SystemMemoryCommitLimit", 0x142F5E),
    (0x18A740, 0x18A710, "%ServiceName%;Qualcomm Display Proxy", 0x18A758),
    (0x18B3A8, 0x18B3A8, "paneldriver", 0x18B3BE),
]

def offs(data, tok):
    out, i = [], data.find(tok)
    while i != -1:
        out.append(i); i = data.find(tok, i + 1)
    return out

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond

def full_u(data, off):
    s = off
    while s >= 2 and data[s-1] == 0 and 32 <= data[s-2] < 127: s -= 2
    e = off
    while e+1 < len(data) and data[e+1] == 0 and 32 <= data[e] < 127: e += 2
    return s, data[s:e].decode("utf-16le"), e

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
    return sorted(out)

def audit_missing(text):
    toks = ["GPU19SYSROOTU-PATHS-NAMED", SHA, "2875504", SYSROOT, SYSROOT2,
            "0x142fd0", "0x143030", "0x18a7c0", "0x18b270", "0x18b330",
            "0x13da30", "0x142f50", "0x1430b0", "0x18a740", "0x18a840",
            "0x18b1f0", "0x18b3b0", "x5+x6+x6=17",
            ".dat x1", ".sys x1", ".bin x0", ".mbn x0", ".ini x0",
            "SystemMemoryCommitLimit", "0x142f30", "0x142f5e",
            "%ServiceName%;Qualcomm Display Proxy", "0x18a710", "0x18a758",
            "paneldriver", "0x18b3be"]
    toks += [s for s, _ in FULL.values()]
    toks += [s for _, _, s in EXPECTED]
    toks += [f"{o:#x}" for o in U_HITS]
    toks += [f"{o:#x}" for o, _, _ in EXPECTED]
    toks += [f"{lo:#x}" for lo, _ in WINDOWS] + [f"{hi:#x}" for _, hi in WINDOWS]
    return sorted(set(t for t in toks if t not in text))

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "GPU19SYSROOTU1-AUDIT-seedbad.md"
            flipped.write_text(AUDIT.read_text(errors="ignore").replace(SHA[:8], "00000000"))
            miss = audit_missing(flipped.read_text(errors="ignore"))
            print(f"SEED FLIP {SHA[:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if miss else 0

        data = DXKM.read_bytes() if DXKM.is_file() else b""
        check(len(data) == 2875504 and hashlib.sha256(data).hexdigest() == SHA,
              "DXKM size=2875504 sha256 MATCH 02b3e5ab...")
        check(offs(data, SYSROOT.encode()) == [0x13DA30] and offs(data, SYSROOT.encode("utf-16le")) == U_HITS,
              "census \\SystemRoot A x1 @0x13da30 U x5 offsets exact")
        check(offs(data, SYSROOT2.encode()) == [] and offs(data, SYSROOT2.encode("utf-16le")) == [],
              "census \\\\SystemRoot A x0 U x0 (decoded paths are single-backslash)")

        for h in U_HITS:
            s, txt, e = full_u(data, h)
            exp_txt, exp_end = FULL[h]
            check(s == h and txt == exp_txt and e == exp_end and len(txt) <= 120,
                  f"hit {h:#x} live UTF-16LE run start=hit end={exp_end:#x} len={len(exp_txt)} (<=120) string exact")
            got = {x: txt.count(x) for x in EXTS}
            suffix = [x for x in EXTS if txt.endswith(x)]
            check(got == EXT_EXPECT[h] and suffix == [x for x in EXTS if EXT_EXPECT[h][x] == 1],
                  f"hit {h:#x} extension census in decoded string exact {got} suffix={suffix}")
            check("%s" not in txt and "%S" not in txt,
                  f"hit {h:#x} decoded string has no %s/%S format specifier")

        # merged (deduped) +-128B windows, extracted after merging overlaps
        per_hit = sorted((h - 128, h + 128) for h in U_HITS)
        merged = []
        for s0, e0 in per_hit:
            if merged and s0 <= merged[-1][1]: merged[-1] = (merged[-1][0], max(merged[-1][1], e0))
            else: merged.append((s0, e0))
        check(merged == WINDOWS, f"merged windows dedupe exact x{len(WINDOWS)} {[(hex(a), hex(b)) for a, b in WINDOWS]}")
        runs = []
        for ws, we in merged: runs += window_runs(data, ws, we)
        runs = sorted(runs)
        check(runs == EXPECTED, f"merged windows runs exact x{len(EXPECTED)} (<=30, all U, ASCII x0)")
        check(all(e == "U" for _, e, _ in runs), "merged-window runs all UTF-16LE (ASCII x0)")
        counts = [sum(1 for o, _, _ in runs if ws <= o < we) for ws, we in merged]
        check(counts == [5, 6, 6], f"per merged-window run counts exact {counts} (x5+x6+x6=17)")
        for in_off, full_off, full_txt, full_end in EDGE_FULL:
            s, txt, e = full_u(data, in_off)
            check((s, txt, e) == (full_off, full_txt, full_end),
                  f"edge full run {full_txt!r} U @{full_off:#x}..{full_end:#x} (in-window @{in_off:#x})")

        miss = audit_missing(AUDIT.read_text(errors="ignore") if AUDIT.is_file() else "")
        check(not miss, f"GPU19SYSROOTU1-AUDIT.md tokens present (missing={miss})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
