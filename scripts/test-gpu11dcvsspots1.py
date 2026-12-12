#!/usr/bin/env python3
"""GPU11DCVSSPOTS1 harness: live re-extract DCVS anomaly neighbourhoods #22/#24/#41 in qcdxkm7150.sys, assert GPU11DCVSSPOTS1-AUDIT (actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-gpu11dcvsspots1/ self-cleaned (all paths).
Seed: --seed flips sys sha prefix in a tmp copy of GPU11DCVSSPOTS1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "GPU11DCVSSPOTS1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-gpu11dcvsspots1"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
SYS_SIZE = 2875504
FAILURES = []

# idx: (offset, enc, string, prev_idx, next_idx)  prev/next per GPU10 table
SPOTS = {
 22: (0x2A3B40, "A", "FlushTLBOnEverySubmit", 21, 23),
 24: (0x2A3B78, "U", "Address", 23, 25),
 41: (0x2A3CE0, "A", "SleepMode", 40, 42),
}
NEIGH = {
 21: (0x2A3B30, "A", "EnableTrash"), 23: (0x2A3B68, "U", "Offset"),
 25: (0x2A3B98, "A", "DCVS\\%s"), 40: (0x2A3CD0, "A", "PILActivation"),
 42: (0x2A3CF8, "A", "DisableICG"),
}
# exact gaps: (prevEnd->anomStart bytes/hex, anomEnd->nextStart bytes/hex,
#              anomEnd->slotEnd bytes, intervening slot (start,end,hex))
GAPS = {
 22: (5, "0000000000", 19, "0000000a0000000000000020002c000a000000", 3,
      (0x2A3B58, 0x2A3B68, "0a0000000000000020002c000a000000")),
 24: (4, "00000000", 18, "00002c000000000000002500690000000000", 2,
      (0x2A3B88, 0x2A3B98, "2c000000000000002500690000000000")),
 41: (3, "000000", 15, "000000000000004136780000000000", 7,
      (0x2A3CF0, 0x2A3CF8, "4136780000000000")),
}
# key window segments (offset, class, byteLen, value) value: str for A/U, hex for Z
KEYSEGS = {
 22: [(0x2A3B20,"A",11,"ruptsActive"),(0x2A3B30,"A",11,"EnableTrash"),
      (0x2A3B40,"A",21,"FlushTLBOnEverySubmit"),(0x2A3B55,"Z",3,"000000"),
      (0x2A3B58,"U",2,"\\x0a"),(0x2A3B5A,"Z",6,"000000000000"),
      (0x2A3B60,"U",6," ,\\x0a"),(0x2A3B68,"U",12,"Offset"),
      (0x2A3B78,"U",14,"Address"),(0x2A3B88,"U",2,","),
      (0x2A3B90,"U",4,"%i"),(0x2A3B94,"Z",1,"00")],
 24: [(0x2A3B58,"U",2,"\\x0a"),(0x2A3B60,"U",6," ,\\x0a"),
      (0x2A3B68,"U",12,"Offset"),(0x2A3B78,"U",14,"Address"),
      (0x2A3B88,"U",2,","),(0x2A3B90,"U",4,"%i"),(0x2A3B94,"Z",4,"00000000"),
      (0x2A3B98,"A",7,"DCVS\\%s"),(0x2A3BA0,"A",17,"AlgMaxClampPstate"),
      (0x2A3BB8,"A",14,"AlgMinClampPst")],
 41: [(0x2A3CC0,"A",15,"PILRegistration"),(0x2A3CD0,"A",13,"PILActivation"),
      (0x2A3CE0,"A",9,"SleepMode"),(0x2A3CE9,"Z",7,"00000000000000"),
      (0x2A3CF0,"A",3,"A6x"),(0x2A3CF3,"Z",5,"0000000000"),
      (0x2A3CF8,"A",10,"DisableICG"),(0x2A3D08,"A",12,"DisableGmuCG"),
      (0x2A3D18,"A",13,"DisableGmuACD"),(0x2A3D28,"A",1,"E")],
}

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond

def cleanup(): shutil.rmtree(SCRATCH, ignore_errors=True)

def audit_tokens_ok(text):
    toks = ["GPU11DCVSSPOTS-ANOMALIES-NAMED", SYS_SHA, "2875504",
            "FlushTLBOnEverySubmit", "Address", "SleepMode", "EnableTrash",
            "Offset", "DCVS\\%s", "PILActivation", "PILRegistration", "DisableICG",
            "A6x", "4136780000000000", "0x2a3b40", "0x2a3b78", "0x2a3ce0",
            "0x2a3b58", "0x2a3b88", "0x2a3cf0", "0x2a3cf8",
            "align8(len+1)", "0x2a39c8", "0x2a3de8", "0x2a3b20", "0x2a3b95",
            "0x2a3bc6", "0x2a3cc0", "0x2a3d29"]
    return [t for t in toks if t not in text]

def stored(enc, s): return len(s) if enc == "A" else 2 * len(s)
def align8(n): return ((n + 7) // 8) * 8
def slot(enc, s): return align8(len(s) + 1) if enc == "A" else align8(2 * len(s) + 2)
def raw(enc, s): return s.encode() if enc == "A" else s.encode("utf-16le")

def segs(data, ws, we):
    out, p = [], ws
    while p < we:
        c = data[p]
        if c == 0:
            q = p
            while q < we and data[q] == 0: q += 1
            out.append((p, "Z", q - p, data[p:q].hex())); p = q; continue
        if p + 1 < we and data[p + 1] == 0 and (32 <= c < 127 or c in (10, 13, 9)):
            q, chars = p, []
            while q + 1 < we and data[q + 1] == 0 and (32 <= data[q] < 127 or data[q] in (10, 13, 9)):
                chars.append(data[q]); q += 2
            out.append((p, "U", q - p,
                        "".join(chr(x) if 32 <= x < 127 else f"\\x{x:02x}" for x in chars))); p = q; continue
        if 32 <= c < 127:
            q = p
            while q < we and 32 <= data[q] < 127: q += 1
            out.append((p, "A", q - p, data[p:q].decode())); p = q; continue
        q = p
        while q < we and data[q] != 0 and not (32 <= data[q] < 127) \
              and not (q + 1 < we and data[q + 1] == 0 and (32 <= data[q] < 127 or data[q] in (10, 13, 9))):
            q += 1
        out.append((p, "B", q - p, data[p:q].hex())); p = q
    return out

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "GPU11DCVSSPOTS1-AUDIT-seedbad.md"
            flipped.write_text(AUDIT.read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = audit_tokens_ok(flipped.read_text(errors="ignore"))
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        check(SYS.is_file() and SYS.stat().st_size == SYS_SIZE and hashlib.sha256(data).hexdigest() == SYS_SHA,
              f"qcdxkm7150.sys size={SYS_SIZE} sha256={SYS_SHA[:12]} MATCH (no mismatch headline)")
        entries = {i: (o, e, s) for i, (o, e, s) in NEIGH.items()}
        for idx, (o, e, s, pi, ni) in SPOTS.items(): entries[idx] = (o, e, s)
        ok_live = all(data[o:o + len(raw(e, s))] == raw(e, s) for o, e, s in entries.values())
        check(ok_live, "live byte-equal: anomalies #22/#24/#41 + prev/next #21/#23/#25/#40/#42 at GPU10 offsets")
        for idx, (o, e, s, pi, ni) in SPOTS.items():
            po, pe, ps = entries[pi]; no, ne, ns = entries[ni]
            pend, en = po + stored(pe, ps), o + stored(e, s)
            slot_end = o + slot(e, s)
            glen, ghex, nlen, nhex, own, (is0, is1, ihex) = GAPS[idx]
            got = segs(data, o - 32, en + 64)
            keys_ok = all(k in got for k in KEYSEGS[idx])
            cover_ok = sum(x[2] for x in got) == (en + 64) - (o - 32) and got[0][0] == o - 32 and got[-1][0] + got[-1][2] == en + 64
            check(o - pend == glen and data[pend:o].hex() == ghex and set(data[pend:o]) <= {0}
                  and no - en == nlen and data[en:no].hex() == nhex
                  and slot_end - en == own and set(data[en:slot_end]) <= {0},
                  f"#{idx} gaps exact: prevEnd->start {glen}B zeros {ghex}; anomEnd->next {nlen}B hex {nhex[:16]}... (own-slot {own}B zeros + intervening)")
            check(slot_end == is0 and no == is1 and data[is0:is1].hex() == ihex and is1 - is0 in (8, 16),
                  f"#{idx} intervening slot [{is0:#x},{is1:#x}) {is1-is0}B hex exact {ihex}")
            check(keys_ok and cover_ok and all(k[1] != "B" for k in got),
                  f"#{idx} window [{o-32:#x},{en+64:#x}) segments cover all bytes, key segs present, no B runs ({len(got)} segs)")
        check(data[0x2A3CF0:0x2A3CF8] == b"A6x\x00\x00\x00\x00\x00"
              and data[0x2A3CF0:0x2A3CF8].hex() == "4136780000000000"
              and (0x2A3CF0,"A",3,"A6x") in segs(data, 0x2A3CF0, 0x2A3CF8),
              "A6x slot literal b'A6x\\x00x5' @0x2a3cf0 len3 A + 00x5, one 8B slot before DisableICG")
        miss = audit_tokens_ok(AUDIT.read_text(errors="ignore") if AUDIT.is_file() else "")
        check(not miss, f"GPU11DCVSSPOTS1-AUDIT.md tokens present (missing={miss})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        cleanup()

if __name__ == "__main__":
    sys.exit(main())
