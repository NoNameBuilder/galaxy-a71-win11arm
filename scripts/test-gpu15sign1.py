#!/usr/bin/env python3
"""GPU15SIGN1 harness: live re-extract +-128B CI Sign/Certificate windows asserts GPU15SIGN1-AUDIT (actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-gpu15sign1/ self-cleaned (all paths).
Seed: --seed flips DXKM sha prefix 02b3e5ab in a tmp copy of GPU15SIGN1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "GPU15SIGN1-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-gpu15sign1"
DXKM = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
SC = 0x2A3EC8
TE = 0x2A3DE8
W = 256
FAILURES = []

CERT = [0x2BC144, 0x2BD2B1]
SIGN = [0x1B53C4, 0x2A9FD4, 0x2B9FD6, 0x2BACCC, 0x2BB0DC, 0x2BB131, 0x2BB207, 0x2BB4A1]

# hit -> (window_start, ALL live runs incl. edge-truncated, QUOTED runs in audit)
EXPECTED = {
    CERT[0]: ( CERT[0]-128, [
        (0x2BC0EE, "A", "Washington1"), (0x2BC103, "A", "Redmond1"),
        (0x2BC115, "A", "Microsoft Corporation1200"),
        (0x2BC134, "A", ")Microsoft Root Certificate Authority 20100"),
        (0x2BC162, "A", "120418234838Z"), (0x2BC171, "A", "270418235838Z0"),
        (0x2BC199, "A", "Washington1"), (0x2BC1AE, "A", "Redmond1"),
        (0x2BC1C0, "A", "Micr"),
    ], [
        (0x2BC0EE, "A", "Washington1"), (0x2BC103, "A", "Redmond1"),
        (0x2BC115, "A", "Microsoft Corporation1200"),
        (0x2BC134, "A", ")Microsoft Root Certificate Authority 20100"),
        (0x2BC162, "A", "120418234838Z"), (0x2BC171, "A", "270418235838Z0"),
        (0x2BC199, "A", "Washington1"), (0x2BC1AE, "A", "Redmond1"),
    ]),
    CERT[1]: (CERT[1]-128, [
        (0x2BD25B, "A", "Washington1"), (0x2BD270, "A", "Redmond1"),
        (0x2BD282, "A", "Microsoft Corporation1200"),
        (0x2BD2A1, "A", ")Microsoft Root Certificate Authority 20100"),
        (0x2BD2CF, "A", "210930182225Z"), (0x2BD2DE, "A", "300930183225Z0|1"),
        (0x2BD305, "A", "Washington1"), (0x2BD31A, "A", "Redmond1"),
        (0x2BD32C, "A", "Micro"),
    ], [
        (0x2BD25B, "A", "Washington1"), (0x2BD270, "A", "Redmond1"),
        (0x2BD282, "A", "Microsoft Corporation1200"),
        (0x2BD2A1, "A", ")Microsoft Root Certificate Authority 20100"),
        (0x2BD2CF, "A", "210930182225Z"), (0x2BD2DE, "A", "300930183225Z0|1"),
        (0x2BD305, "A", "Washington1"), (0x2BD31A, "A", "Redmond1"),
    ]),
    SIGN[0]: (SIGN[0]-128, [
        (0x1B5344, "A", "dardTimings7"),
        (0x1B5382, "A", "StandardTimings8"),
        (0x1B53C4, "A", "SignalTimingInterface"),
        (0x1B5406, "A", "HorizontalScreenSizeMM"),
    ], [
        (0x1B5382, "A", "StandardTimings8"),
        (0x1B53C4, "A", "SignalTimingInterface"),
        (0x1B5406, "A", "HorizontalScreenSizeMM"),
    ]),
    SIGN[1]: (SIGN[1]-128, [
        (0x2A9F54, "A", "CONFIG: IRMode IRMbs"),
        (0x2A9F70, "A", "Enc CONFIG: PrefixSeqHdr FrameRateBasedRC"),
        (0x2A9FA0, "A", "Enc CONFIG: RotationType FlipType"),
        (0x2A9FC8, "A", "Enc CONFIG: SignalTypePresent NominalRange"),
        (0x2A9FF8, "A", "Enc CONFIG: ColourDescriptionPresent ColourPrimaries"),
        (0x2AA030, "A", "Enc CONFIG: TransferFunction Transfe"),
    ], [
        (0x2A9F70, "A", "Enc CONFIG: PrefixSeqHdr FrameRateBasedRC"),
        (0x2A9FA0, "A", "Enc CONFIG: RotationType FlipType"),
        (0x2A9FC8, "A", "Enc CONFIG: SignalTypePresent NominalRange"),
        (0x2A9FF8, "A", "Enc CONFIG: ColourDescriptionPresent ColourPrimaries"),
    ]),
}
EDGE_OMITTED = [(0x2BC1C0, "right", CERT[0]), (0x2BD32C, "right", CERT[1]),
                (0x1B5344, "left", SIGN[0]), (0x2A9F54, "left", SIGN[1]), (0x2AA030, "right", SIGN[1])]

# hit: (delta_vs_SC_signed, delta_vs_TE_signed)  TE = SC-224
DIST = {}
for h in CERT + SIGN:
    DIST[h] = (h - SC, h - TE)

def offs(data, tok):
    out, i = [], data.find(tok)
    while i != -1:
        out.append(i); i = data.find(tok, i + 1)
    return out

def cioffs(data, s):
    return [m.start() for m in re.finditer(re.escape(s.encode()), data, flags=re.I)]

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond

def audit_missing(text):
    toks = ["GPU15SIGN-WINDOWS-NAMED", SHA, "2875504",
            "0x2bc144", "0x2bd2b1",
            "0x1b53c4", "0x2a9fd4", "0x2b9fd6", "0x2baccc", "0x2bb0dc", "0x2bb131", "0x2bb207", "0x2bb4a1",
            "0x2a3ec8", "0x2a3de8", "SecureUcodeLoad",
            ")Microsoft Root Certificate Authority 20100", "Washington1", "Redmond1",
            "Microsoft Corporation1200", "SignalTimingInterface", "StandardTimings8",
            "HorizontalScreenSizeMM", "SignalTypePresent NominalRange",
            "98940", "103401", "-977668", "24844", "0x1827c", "0x610c", "-0xeeb04"]
    return [t for t in toks if t not in text]

def window_runs(data, ws):
    chunk = data[ws:ws+W]
    out = [(ws + m.start(), "A", m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{4,}", chunk)]
    cur, start = [], 0
    for off in range(ws, ws + W - 1, 2):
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
            flipped = SCRATCH / "GPU15SIGN1-AUDIT-seedbad.md"
            flipped.write_text(AUDIT.read_text(errors="ignore").replace(SHA[:8], "00000000"))
            miss = audit_missing(flipped.read_text(errors="ignore"))
            print(f"SEED FLIP {SHA[:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if miss else 0

        data = DXKM.read_bytes() if DXKM.is_file() else b""
        check(len(data) == 2875504 and hashlib.sha256(data).hexdigest() == SHA,
              "DXKM size=2875504 sha256 MATCH 02b3e5ab...")

        check(offs(data, b"Certificate") == CERT and offs(data, b"certificate") == []
              and cioffs(data, "certificate") == CERT,
              "Certificate exact x2 @0x2bc144,0x2bd2b1; certificate exact x0; ci x2 == exact")
        check(offs(data, b"Sign") == SIGN and offs(data, b"sign") == []
              and cioffs(data, "sign") == SIGN,
              "Sign exact x8 (listed); sign exact x0; ci x8 == exact")
        check(all(data.count(s.encode("utf-16le")) == 0 and data.count(s.capitalize().encode("utf-16le")) == 0
                  for s in ("certificate", "sign")),
              "Certificate/Sign UTF-16LE x0 (lower+capitalized)")
        check(offs(data, b"SecureUcodeLoad") == [SC],
              "control SecureUcodeLoad x1 @0x2a3ec8")
        check(data.count(b"certificate") == 0 and data.count(b"sign") == 0,
              "exact-case lowercase certificate/sign x0 (GPU14 MATCH: counts x2/x8 ci)")

        total_all = total_quoted = 0
        intervals = []
        for hit, (ws, exp_all, exp_quoted) in EXPECTED.items():
            runs, chunk = window_runs(data, ws)
            intervals.append((ws, ws + W))
            total_all += len(runs); total_quoted += len(exp_quoted)
            is_cert = hit in CERT
            other = SIGN if is_cert else CERT
            in_win_cert = [x for x in CERT if ws <= x < ws + W]
            in_win_sign = [x for x in SIGN if ws <= x < ws + W]
            check(runs == exp_all, f"{'Certificate' if is_cert else 'Sign'} hit {hit:#x} window {ws:#x}..{ws+W:#x} runs exact x{len(exp_all)}")
            check((in_win_cert == [hit] and in_win_sign == []) if is_cert else (in_win_sign == [hit] and in_win_cert == []),
                  f" hit {hit:#x} sole CI hit in its +-128B window")
            quoted = [(o, e, s) for o, e, s in runs if not (o == ws or o + len(s) * (2 if e == 'U' else 1) == ws + W)]
            check(quoted == exp_quoted, f" hit {hit:#x} quoted(non-edge) runs x{len(exp_quoted)}")
        check(total_all == 28 and total_quoted == 23 <= 25,
              f"runs total actual x{total_all} (28), quoted x{total_quoted} (23 <=25); 5 edge omitted")
        check(all(next(r for r in EXPECTED[h][1] if r[0] == o) not in EXPECTED[h][2] for o, _, h in EDGE_OMITTED)
              and all((o == EXPECTED[h][0]) if side == "left" else (o + len(next(r for r in EXPECTED[h][1] if r[0] == o)[2]) == EXPECTED[h][0] + W)
                      for o, side, h in EDGE_OMITTED),
              "edge omitted offsets 0x2bc1c0/0x2bd32c/0x1b5344/0x2a9f54/0x2aa030 touch window edge, not quoted")
        iv = sorted(intervals)
        check(all(iv[i][1] <= iv[i+1][0] for i in range(len(iv)-1)),
              "4 windows pairwise non-overlapping (no overlapping duplicates)")

        exp_dist = {
            0x2BC144: (98940, 99164), 0x2BD2B1: (103401, 103625),
            0x1B53C4: (-977668, -977444), 0x2A9FD4: (24844, 25068),
            0x2B9FD6: (90382, 90606), 0x2BACCC: (93700, 93924),
            0x2BB0DC: (94740, 94964), 0x2BB131: (94825, 95049),
            0x2BB207: (95039, 95263), 0x2BB4A1: (95705, 95929),
        }
        check(DIST == exp_dist and SC - TE == 224 and all(v[1] == v[0] + 224 for v in DIST.values()),
              "distances vs SC@0x2a3ec8 and TE@0x2a3de8 exact (SC-TE=224); tables in audit")
        check(min(abs(v[0]) for v in DIST.values()) == 24844 and DIST[0x2A9FD4][0] == 24844,
              "nearest hit to SC: Sign @0x2a9fd4 +24844 (0x610c), none within +-128B")
        check(DIST[0x1B53C4] == (-977668, -977444),
              "Sign1 @0x1b53c4 negative deltas -977668/-977444")

        miss = audit_missing(AUDIT.read_text(errors="ignore") if AUDIT.is_file() else "")
        check(not miss, f"GPU15SIGN1-AUDIT.md tokens present (missing={miss})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
