#!/usr/bin/env python3
"""GPU9DCVS1 harness: live re-extract DCVS census + property block in qcdxkm7150.sys, assert GPU9DCVS1-AUDIT (actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-gpu9dcvs1/ self-cleaned (all paths).
Seed: --seed flips sys sha prefix in a tmp copy of GPU9DCVS1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "GPU9DCVS1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-gpu9dcvs1"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
SYS_SIZE = 2875504
C4S, C4E = 0x2A3B0F, 0x2A3E28
FAILURES = []

DCVS_A = [0x12D8DB, 0x130BDC, 0x131C5D, 0x131C9D, 0x132154, 0x132773,
          0x1327FC, 0x13C9A0, 0x13C9B0, 0x2A3A78, 0x2A3B98, 0x2AF214,
          0x2AF22C, 0x2AF523, 0x2AF53B, 0x2AF57B, 0x2AF593, 0x2AF5D3,
          0x2AF5EB, 0x2AF62B, 0x2AF643, 0x2B1112, 0x2B115A, 0x2B11A8, 0x2B11BF]
NEAREST10 = [(0x2A3B98, "A", 0x0), (0x2A3A78, "A", 0x97), (0x2AF214, "A", 0xB3EC),
             (0x2AF22C, "A", 0xB404), (0x2AF523, "A", 0xB6FB), (0x2AF53B, "A", 0xB713),
             (0x2AF57B, "A", 0xB753), (0x2AF593, "A", 0xB76B), (0x2AF5D3, "A", 0xB7AB),
             (0x2AF5EB, "A", 0xB7C3)]
TAIL19 = [
    (0x2A39C8, "A", "InitSMMUDisplay"), (0x2A39D8, "A", "InitSMMUEngine%d"),
    (0x2A39F0, "A", "GFX_REGS"), (0x2A3A00, "A", "GFX_REG_CONT"),
    (0x2A3A10, "A", "GPU_PDC_SEQ_MEM"), (0x2A3A20, "A", "GPU_PDC_REGS"),
    (0x2A3A30, "A", "GPU_CC"), (0x2A3A38, "A", "GPU_RPMH_CPRF"),
    (0x2A3A48, "A", "GPU_RSCC"), (0x2A3A58, "A", "EnableSysCacheForGpuhtw"),
    (0x2A3A70, "A", "Enable"), (0x2A3A78, "A", "DCVS"),
    (0x2A3A80, "A", "GmemSize"), (0x2A3A90, "A", "GmemBaseAddr"),
    (0x2A3AA0, "A", "SMMUCount"), (0x2A3AB0, "A", "LoadMicrocode"),
    (0x2A3AC0, "A", "OverrideMicrocode"), (0x2A3AD8, "A", "ForceFullMicrocodeReload"),
    (0x2A3AF8, "A", "DisableUCodeBootstrap"),
]
W1 = [(0x12D85B, "A", "nknown engine handle in VedProcessCommands"),
      (0x12D888, "A", "NON_FATAL:Unknown engine handle in VedProcessCommands 0x%.8x 0x%.8x "),
      (0x12D8D0, "A", "VED_POWER: DCVS ADJUST: "),
      (0x12D8F0, "A", "VED_POWER: Voting for clock MHZ:"),
      (0x12D918, "A", "submit: fenceId UniqueSyncId"),
      (0x12D938, "A", "NON_FATAL:Failed to obtain pCmdEntr")]
W2 = [(0x130B5C, "A", "ion cmd in VedProcessCommands 0x%.8x 0x%.8x "),
      (0x130B90, "A", "Resetting adjust due to non UHD/4K frame"),
      (0x130BC0, "A", "Resetting adjust in VedPowerDCVSCheckPause or for the first command"),
      (0x130C08, "A", "VedProcessCommands VideoDomain, VideoHwCore"),
      (0x130C38, "A", "VedProcessCommands filling with pree")]

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILURES.append(label)
    return cond

def cleanup():
    shutil.rmtree(SCRATCH, ignore_errors=True)

def audit_tokens_ok(text):
    toks = ["GPU9DCVS-TABLE-NAMED", SYS_SHA, "2875504",
            "DCVS\\%s", "PILRegistration", "PILActivation", "DisableDCVS",
            "InitSMMUDisplay", "DisableUCodeBootstrap", "VertexFetchInterruptsActive",
            "ICBID_SLAVE_EBI1", "GraphicsClientRegisterConfig", "CryptoClient",
            "EnableSysCacheForGpuhtw", "ForceFullMicrocodeReload", "GmemBaseAddr",
            "VED_POWER: DCVS ADJUST:", "VedPowerDCVSCheckPause", "DisablePowerDCVS",
            "A6x", "align8(len+1)",
            "0x2a3b0f", "0x2a3e28", "0x2a3b98", "0x2a3a78", "0x2a39c8", "0x2a3de8",
            "0x2a3cc0", "0x2a3cd0", "0x13d666", "0x12d8db", "0x130bdc", "0x2af214",
            "0x97", "0xb3ec", "0x420", "x52", "x63", "tail19", "%s", "%.8x"]
    return [t for t in toks if t not in text]

def window_runs(data, ws, we):
    chunk = data[ws:we]
    out = [(ws + m.start(), "A", m.group().decode())
           for m in re.finditer(rb"[\x20-\x7e]{4,}", chunk)]
    start = ws if ws % 2 == 0 else ws + 1
    cur, s = [], 0
    for off in range(start, we - 1, 2):
        b0, b1 = data[off], data[off + 1]
        if 32 <= b0 < 127 and b1 == 0:
            if not cur: s = off
            cur.append(chr(b0))
        else:
            if len(cur) >= 4: out.append((s, "U", "".join(cur)))
            cur = []
    if len(cur) >= 4: out.append((s, "U", "".join(cur)))
    return sorted(out), chunk

def offs_of(data, tok, enc="A"):
    b = tok.encode() if enc == "A" else tok.encode("utf-16le")
    return [m.start() for m in re.finditer(re.escape(b), data)]

def align8(n):
    return ((n + 7) // 8) * 8

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "GPU9DCVS1-AUDIT-seedbad.md"
            text = AUDIT.read_text(errors="ignore").replace(SYS_SHA[:8], "00000000")
            flipped.write_text(text)
            miss = audit_tokens_ok(flipped.read_text(errors="ignore"))
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if miss else 0

        check(SYS.is_file() and SYS.stat().st_size == SYS_SIZE
              and hashlib.sha256(SYS.read_bytes()).hexdigest() == SYS_SHA,
              f"qcdxkm7150.sys size={SYS_SIZE} sha256={SYS_SHA[:12]} MATCH (no mismatch headline)")
        data = SYS.read_bytes() if SYS.is_file() else b""

        # 1. census
        check(offs_of(data, "DCVS") == DCVS_A and len(DCVS_A) == 25
              and offs_of(data, "DCVS", "U") == [0x13D666]
              and offs_of(data, "dcvs") == [] and offs_of(data, "dcvs", "U") == [],
              "DCVS A x25 offsets exact, U x1 @0x13d666 (DisableDCVS); dcvs A/U x0")
        check(offs_of(data, "PILRegistration") == [0x2A3CC0] and offs_of(data, "PILRegistration", "U") == []
              and offs_of(data, "PILActivation") == [0x2A3CD0] and offs_of(data, "PILActivation", "U") == []
              and offs_of(data, "DCVS\\%s") == [0x2A3B98]
              and offs_of(data, "DisableDCVS", "U") == [0x13D658],
              "PILRegistration A x1 @0x2a3cc0, PILActivation A x1 @0x2a3cd0 (U x0); DCVS\\%s A x1 @0x2a3b98")

        hits = []
        for enc in ("A", "U"):
            hits += [(o, enc) for o in offs_of(data, "DCVS", enc)]
        def dist(h):
            return 0 if C4S <= h < C4E else (C4S - h if h < C4S else h - C4E)
        nearest = sorted(((h, e, dist(h)) for h, e in hits), key=lambda x: (x[2], x[0]))[:10]
        check(nearest == NEAREST10, f"10 nearest DCVS hits to C4 exact ({nearest})")

        # 2. pre window + tail19 + stride + block extent
        pre, _ = window_runs(data, C4S - 2048, C4S)
        check(len(pre) == 63 and sum(e == "A" for _, e, _ in pre) == 28
              and sum(e == "U" for _, e, _ in pre) == 35
              and C4S - 2048 == 0x2A330F,
              f"pre window [0x2a330f,0x2a3b0f) x63 (A x28/U x35, got {len(pre)})")
        check(pre[0] == (0x2A3310, "U", "terString")
              and pre[10] == (0x2A34E8, "A", "SecureCarveoutSize")
              and pre[11][0] == 0x2A3500
              and pre[26] == (0x2A37B0, "U", "Miniport\\QDSS")
              and pre[27] == (0x2A37D0, "A", "EtrBufferSize")
              and pre[31] == (0x2A3830, "A", "RestartTraceAfterPostmortem")
              and pre[32] == (0x2A3868, "U", "STMHW")
              and pre[43] == (0x2A39A8, "U", "CryptoClient")
              and pre[44:] == TAIL19 and len(TAIL19) == 19 <= 40,
              "pre group boundaries exact (x11/x16/x5/x12) + tail19 exact x19 <=40")

        deltas = [TAIL19[i + 1][0] - TAIL19[i][0] for i in range(len(TAIL19) - 1)]
        check(deltas == [0x10, 0x18, 0x10, 0x10, 0x10, 0x10, 0x8, 0x10, 0x10, 0x18,
                         0x8, 0x8, 0x10, 0x10, 0x10, 0x10, 0x18, 0x20]
              and all(d == align8(len(s) + 1) for d, (_, _, s) in zip(deltas, TAIL19))
              and 0x2A3B10 - TAIL19[-1][0] == 0x18 == align8(len(TAIL19[-1][2]) + 1),
              "tail19 deltas exact, all align8(len+1); C4-boundary delta 0x18 (no break at C4start)")

        pil = [0x2A3CC0, 0x2A3CD0, 0x2A3CE0, 0x2A3CF8, 0x2A3D08, 0x2A3D18]
        check([pil[i + 1] - pil[i] for i in range(5)] == [0x10, 0x10, 0x18, 0x10, 0x10]
              and data[0x2A3CF0:0x2A3CF4] == b"A6x\x00",
              "PIL sequence stride 0x10/0x10/0x18/0x10/0x10; A6x <4 run @0x2a3cf0 explains 0x18")

        blk, _ = window_runs(data, 0x2A39C8, 0x2A3DE8)
        check(len(blk) == 52 and sum(e == "A" for _, e, _ in blk) == 50
              and [r for r in blk if r[1] == "U"] == [(0x2A3B68, "U", "Offset"), (0x2A3B78, "U", "Address")]
              and blk[0] == TAIL19[0] and blk[-1] == (0x2A3DD0, "A", "ICBID_SLAVE_EBI1")
              and 0x2A3DE8 - 0x2A39C8 == 0x420,
              "block [0x2a39c8,0x2a3de8) 0x420B x52 (A x50/U x2 Offset,Address), ends ICBID_SLAVE_EBI1")
        mism = [(blk[i][0], blk[i][2], blk[i + 1][0] - blk[i][0])
                for i in range(len(blk) - 1)
                if blk[i][1] == "A" and blk[i + 1][0] - blk[i][0] != align8(len(blk[i][2]) + 1)]
        check(mism == [(0x2A3B40, "FlushTLBOnEverySubmit", 0x28), (0x2A3CE0, "SleepMode", 0x18)]
              and all(o % 8 == 0 for o, _, _ in blk),
              f"align8(len+1) exceptions exactly FlushTLB(0x28,U-intrusion)/SleepMode(0x18,A6x); all offsets 8-aligned ({mism})")
        nxt, _ = window_runs(data, 0x2A3DE8, 0x2A3E28)
        check(nxt[0] == (0x2A3DE8, "U", "GraphicsClientRegisterConfig")
              and data[0x2A3B0D:0x2A3B10] == b"\x00\x00\x00",
              "next slot after block = GraphicsClientRegisterConfig U @0x2a3de8; C4start pad zeros")

        # 3. first-2 outside windows + nearest amendment
        w1, c1 = window_runs(data, 0x12D8DB - 128, 0x12D8DB + 128)
        w2, c2 = window_runs(data, 0x130BDC - 128, 0x130BDC + 128)
        check(w1 == W1 and w2 == W2, "W1/W2 +-128B runs exact (verbatim, edge fragments incl.)")
        check(c1.count(b"%s") == 0 and c1.count("%s".encode("utf-16le")) == 0 and c1.count(b"%.8x") == 2
              and c2.count(b"%s") == 0 and c2.count("%s".encode("utf-16le")) == 0 and c2.count(b"%.8x") == 2
              and 0x12D8DB - 0x12D8D0 == 0xB and 0x130BDC - 0x130BC0 == 0x1C,
              "W1/W2 %s x0 both enc, %.8x x2 each; hits inside VED_POWER/DCVSCheckPause runs")
        nb, cnb = window_runs(data, 0x2A3A78 - 128, 0x2A3A78 + 128)
        na, cna = window_runs(data, 0x2AF214 - 128, 0x2AF214 + 128)
        check((0x2A3A78, "A", "DCVS") in nb and cnb.count(b"%s") == 0 and cnb.count(b"%.8x") == 0
              and (0x2AF208, "A", "DisablePowerDCVS") in na and cna.count(b"%s") == 0
              and 0x2AF214 - 0x2AF208 == 0xC,
              "nearest outside: 0x2a3a78 standalone DCVS / 0x2af214 DisablePowerDCVS, %s x0 both")

        audit = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
        miss = audit_tokens_ok(audit)
        check(not miss, f"GPU9DCVS1-AUDIT.md tokens present (missing={miss})")

        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)")
            return 1
        print("HARNESS_PASS")
        return 0
    finally:
        cleanup()

if __name__ == "__main__":
    sys.exit(main())
