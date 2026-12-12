#!/usr/bin/env python3
"""GPU10DCVSTABLE1 harness: live re-extract 52-entry DCVS table in qcdxkm7150.sys, assert GPU10DCVSTABLE1-AUDIT (actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-gpu10dcvstable1/ self-cleaned (all paths).
Seed: --seed flips sys sha prefix in a tmp copy of GPU10DCVSTABLE1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "GPU10DCVSTABLE1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-gpu10dcvstable1"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
SYS_SIZE = 2875504
S, E = 0x2A39C8, 0x2A3DE8
FAILURES = []

ENTRIES = [
 (0x2A39C8,"A","InitSMMUDisplay"),(0x2A39D8,"A","InitSMMUEngine%d"),(0x2A39F0,"A","GFX_REGS"),
 (0x2A3A00,"A","GFX_REG_CONT"),(0x2A3A10,"A","GPU_PDC_SEQ_MEM"),(0x2A3A20,"A","GPU_PDC_REGS"),
 (0x2A3A30,"A","GPU_CC"),(0x2A3A38,"A","GPU_RPMH_CPRF"),(0x2A3A48,"A","GPU_RSCC"),
 (0x2A3A58,"A","EnableSysCacheForGpuhtw"),(0x2A3A70,"A","Enable"),(0x2A3A78,"A","DCVS"),
 (0x2A3A80,"A","GmemSize"),(0x2A3A90,"A","GmemBaseAddr"),(0x2A3AA0,"A","SMMUCount"),
 (0x2A3AB0,"A","LoadMicrocode"),(0x2A3AC0,"A","OverrideMicrocode"),(0x2A3AD8,"A","ForceFullMicrocodeReload"),
 (0x2A3AF8,"A","DisableUCodeBootstrap"),(0x2A3B10,"A","VertexFetchInterruptsActive"),
 (0x2A3B30,"A","EnableTrash"),(0x2A3B40,"A","FlushTLBOnEverySubmit"),(0x2A3B68,"U","Offset"),
 (0x2A3B78,"U","Address"),(0x2A3B98,"A","DCVS\\%s"),(0x2A3BA0,"A","AlgMaxClampPstate"),
 (0x2A3BB8,"A","AlgMinClampPstate"),(0x2A3BD0,"A","UseDefaultModel"),(0x2A3BE0,"A","IncreaseFilterBw"),
 (0x2A3BF8,"A","IncreaseFilterBwOffscreen"),(0x2A3C18,"A","DecreaseFilterBw"),
 (0x2A3C30,"A","DecreaseFilterBwOffscreen"),(0x2A3C50,"A","TargetBusyPct"),
 (0x2A3C60,"A","TargetBusyPctOffscreen"),(0x2A3C78,"A","SampleRate"),(0x2A3C88,"A","SampleRateOffscreen"),
 (0x2A3CA0,"A","GpuResetValue"),(0x2A3CB0,"A","BusResetValue"),(0x2A3CC0,"A","PILRegistration"),
 (0x2A3CD0,"A","PILActivation"),(0x2A3CE0,"A","SleepMode"),(0x2A3CF8,"A","DisableICG"),
 (0x2A3D08,"A","DisableGmuCG"),(0x2A3D18,"A","DisableGmuACD"),(0x2A3D28,"A","EnableFallbackToDisableSecureMode"),
 (0x2A3D50,"A","DisableCPCrashDump"),(0x2A3D68,"A","Preemption"),(0x2A3D78,"A","PreemptionCounter"),
 (0x2A3D90,"A","UcheClientId"),(0x2A3DA0,"A","ClearPageFaultOnReset"),(0x2A3DB8,"A","ICBID_MASTER_GFX3D"),
 (0x2A3DD0,"A","ICBID_SLAVE_EBI1"),
]
BEFORE = [(0x2A3990,"U","JpegClient"),(0x2A39A8,"U","CryptoClient")]
AFTER = [(0x2A3DE8,"U","GraphicsClientRegisterConfig"),(0x2A3E28,"U","qcdxkmsuc850.mbn")]

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond

def cleanup(): shutil.rmtree(SCRATCH, ignore_errors=True)

def audit_tokens_ok(text):
    toks = ["GPU10DCVSTABLE-ENTRIES-NAMED", SYS_SHA, "2875504",
            "PILRegistration", "PILActivation", "#39", "#40", "0x2a3cc0", "0x2a3cd0",
            "InitSMMUDisplay", "EnableSysCacheForGpuhtw", "DCVS\\%s", "ICBID_SLAVE_EBI1",
            "VertexFetchInterruptsActive", "DisableGmuCG", "CryptoClient", "JpegClient",
            "GraphicsClientRegisterConfig", "qcdxkmsuc850.mbn", "A6x", "align8(len+1)",
            "0x2a39c8", "0x2a3de8", "0x2a39c0", "0x2a3de0", "0x2a3e28", "0x40", "0x420", "x52", "0x13d666"]
    return [t for t in toks if t not in text]

def window_runs(data, ws, we):
    chunk = data[ws:we]
    out = [(ws + m.start(), "A", m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{4,}", chunk)]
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
    return sorted(out)

def offs(data, tok, enc="A"):
    b = tok.encode() if enc == "A" else tok.encode("utf-16le")
    return [m.start() for m in re.finditer(re.escape(b), data)]

def align8(n): return ((n + 7) // 8) * 8
def slot(enc, s): return align8(len(s) + 1) if enc == "A" else align8(2 * len(s) + 2)

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "GPU10DCVSTABLE1-AUDIT-seedbad.md"
            flipped.write_text(AUDIT.read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = audit_tokens_ok(flipped.read_text(errors="ignore"))
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        check(SYS.is_file() and SYS.stat().st_size == SYS_SIZE and hashlib.sha256(data).hexdigest() == SYS_SHA,
              f"qcdxkm7150.sys size={SYS_SIZE} sha256={SYS_SHA[:12]} MATCH (no mismatch headline)")
        check(len(offs(data, "DCVS")) == 25 and offs(data, "DCVS", "U") == [0x13D666]
              and offs(data, "PILRegistration") == [0x2A3CC0] and offs(data, "PILRegistration", "U") == []
              and offs(data, "PILActivation") == [0x2A3CD0] and offs(data, "PILActivation", "U") == [],
              "DCVS A x25/U x1 @0x13d666; PILRegistration/PILActivation A x1 each, U x0")
        blk = window_runs(data, S, E)
        check(blk == ENTRIES and len(blk) == 52 and E - S == 0x420
              and sum(e == "A" for _, e, _ in blk) == 50 and sum(e == "U" for _, e, _ in blk) == 2,
              f"extent [0x2a39c8,0x2a3de8) x52 exact (A x50/U x2, got {len(blk)})")
        pil = [(i + 1, o, s) for i, (o, _, s) in enumerate(blk) if s in ("PILRegistration", "PILActivation")]
        check(pil == [(39, 0x2A3CC0, "PILRegistration"), (40, 0x2A3CD0, "PILActivation")],
              f"PIL indices exact #39 @0x2a3cc0 / #40 @0x2a3cd0 (got {pil})")
        mism = [(i + 1, o, s, blk[i + 1][0] - o, slot(e, s)) for i, (o, e, s) in enumerate(blk[:-1])
                if blk[i + 1][0] - o != slot(e, s)]
        check(all(o % 8 == 0 for o, _, _ in blk)
              and [(i, o) for i, o, _, _, _ in mism] == [(22, 0x2A3B40), (24, 0x2A3B78), (41, 0x2A3CE0)]
              and E - blk[-1][0] == slot("A", blk[-1][2]) == 0x18
              and data[0x2A3CF0:0x2A3CF3] == b"A6x",
              f"8-aligned; align8(len+1) mismatches exactly #22 FlushTLB/#24 Address/#41 SleepMode (A6x); #52 slot->end 0x18 ({mism})")
        check(blk[19] == (0x2A3B10, "A", "VertexFetchInterruptsActive") and blk[38][2] == "PILRegistration"
              and blk[24] == (0x2A3B98, "A", "DCVS\\%s") and blk[51] == (0x2A3DD0, "A", "ICBID_SLAVE_EBI1"),
              "GPU8 overlap anchor exact: #20 VertexFetch..#52 ICBID_SLAVE (= GPU8 rows 1-33)")
        before, after = window_runs(data, 0x2A3990, S), window_runs(data, E, 0x2A3E50)
        check(before == BEFORE and after == AFTER and 0x2A3E28 - E == 0x40
              and S - BEFORE[-1][0] == slot("U", BEFORE[-1][2]) == 0x20
              and 0x2A3E28 - AFTER[0][0] == slot("U", AFTER[0][2]) == 0x40,
              "boundary 2 before (JpegClient/CryptoClient U) + 2 after (GraphicsClientRegisterConfig/suc850 U); suc gap 0x40")
        check(data[0x2A39C0:S] == b"\x00" * 8 and data[S:S + 1] == b"I"
              and data[0x2A3DE0:E] == b"\x00" * 8 and data[E:E + 2] == b"G\x00",
              "break bytes: 00x8 @0x2a39c0->I @0x2a39c8 (U->A); 00x8 @0x2a3de0->G\\x00 @0x2a3de8 (A->U)")
        miss = audit_tokens_ok(AUDIT.read_text(errors="ignore") if AUDIT.is_file() else "")
        check(not miss, f"GPU10DCVSTABLE1-AUDIT.md tokens present (missing={miss})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        cleanup()

if __name__ == "__main__":
    sys.exit(main())
