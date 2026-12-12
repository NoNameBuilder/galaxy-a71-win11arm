#!/usr/bin/env python3
"""GPU3MBN1 harness: live re-extract .mbn strings asserts GPU3MBN1-AUDIT (actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-gpu3mbn1/ self-cleaned (all paths).
Seed: --seed flips sys sha prefix in a tmp copy of GPU3MBN1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "GPU3MBN1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-gpu3mbn1"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
SYS_SIZE = 2875504

EXPECTED_A = [(0x2A66B0, "sampleap.mbn")]
EXPECTED_U = [
    (0x2A3E28, "qcdxkmsuc850.mbn"),
    (0x2A3E50, "qcdxkmsuc8180.mbn"),
    (0x2A3E78, "qcdxkmsuc7180.mbn"),
    (0x2A3EA0, "qcdxkmsuc8280.mbn"),
    (0x2A66C0, "C:\\Data\\Test\\bin\\sampleap.mbn"),
    (0x2B6090, "qcvss8974.mbn"),
    (0x2B60B0, "qcvss8626.mbn"),
    (0x2B60D0, "qcvss8916.mbn"),
    (0x2B60F0, "qcvss8994.mbn"),
    (0x2B6110, "qcvss8909.mbn"),
    (0x2B6130, "qcvss8996.mbn"),
    (0x2B6150, "qcvss8952.mbn"),
    (0x2B6170, "qcvss8953.mbn"),
    (0x2B6190, "qcvss8998.mbn"),
    (0x2B61B0, "qcvss850.mbn"),
    (0x2B61D0, "qcvss8180.mbn"),
    (0x2B61F0, "qcvss7180.mbn"),
    (0x2B6210, "qcvss8280.mbn"),
]
FAILURES = []

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILURES.append(label)
    return cond

def cleanup():
    shutil.rmtree(SCRATCH, ignore_errors=True)

def audit_tokens_ok(text):
    toks = ["GPU3MBN-TABLE-NAMED", SYS_SHA, "sampleap.mbn",
            "C:\\Data\\Test\\bin\\sampleap.mbn", "qcdxkmsuc850.mbn",
            "qcdxkmsuc8180.mbn", "qcdxkmsuc7180.mbn", "qcdxkmsuc8280.mbn",
            "qcvss8974.mbn", "qcvss8626.mbn", "qcvss8916.mbn", "qcvss8994.mbn",
            "qcvss8909.mbn", "qcvss8996.mbn", "qcvss8952.mbn", "qcvss8953.mbn",
            "qcvss8998.mbn", "qcvss850.mbn", "qcvss8180.mbn", "qcvss7180.mbn",
            "qcvss8280.mbn", "0x2a3e28", "0x2b6090", "0x2b6210", "GFXSUC"]
    return [t for t in toks if t not in text]

def strings_ascii(data):
    out, cur, start = [], [], 0
    for i, b in enumerate(data):
        if 32 <= b < 127:
            if not cur: start = i
            cur.append(chr(b))
        else:
            if len(cur) >= 4: out.append((start, "".join(cur)))
            cur = []
    if len(cur) >= 4: out.append((start, "".join(cur)))
    return out

def strings_u16(data):
    out, cur, start = [], [], 0
    for i in range(0, len(data) - 1, 2):
        b, b2 = data[i], data[i + 1]
        if 32 <= b < 127 and b2 == 0:
            if not cur: start = i
            cur.append(chr(b))
        else:
            if len(cur) >= 4: out.append((start, "".join(cur)))
            cur = []
    if len(cur) >= 4: out.append((start, "".join(cur)))
    return out

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "GPU3MBN1-AUDIT-seedbad.md"
            text = AUDIT.read_text(errors="ignore").replace(SYS_SHA[:8], "00000000")
            flipped.write_text(text)
            miss = audit_tokens_ok(flipped.read_text(errors="ignore"))
            detected = bool(miss)
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if detected else "PASS (UNEXPECTED, flip missed)"))
            return 1 if detected else 0

        check(SYS.is_file() and SYS.stat().st_size == SYS_SIZE
              and hashlib.sha256(SYS.read_bytes()).hexdigest() == SYS_SHA,
              f"qcdxkm7150.sys size={SYS_SIZE} sha256={SYS_SHA[:12]}")
        data = SYS.read_bytes() if SYS.is_file() else b""

        check(data.count(b".mbn") == 1 and data.count(".mbn".encode("utf-16le")) == 18,
              "raw .mbn counts ASCII=1 UTF16LE=18")

        A, U = strings_ascii(data), strings_u16(data)
        check(len(A) == 9947 and len(U) == 298,
              f"strings >=4 totals ASCII=9947 UTF16LE=298 (got {len(A)}/{len(U)})")
        a_mbn = [(o, s) for o, s in A if ".mbn" in s]
        u_mbn = [(o, s) for o, s in U if ".mbn" in s]
        check(a_mbn == EXPECTED_A, f"ASCII .mbn strings exact x1 (got {a_mbn})")
        check(u_mbn == EXPECTED_U, f"UTF16LE .mbn strings exact x18 (got {len(u_mbn)})")

        all_mbn = a_mbn + u_mbn
        family = [s for _, s in all_mbn if "7150" in s or s in ("qcvss7150.mbn", "qcdxkmsuc7150.mbn")]
        check(family == [] and len(all_mbn) == 19,
              f"7150-FAMILY hits=0, OTHER-SOC/test hits=19 (family={family})")
        check(data.count(b"7150") == 0 and data.count("7150".encode("utf-16le")) == 0
              and not [s for _, s in A + U if "7150" in s],
              "7150 raw+string x0 both encodings")

        # sibling tokens
        check(data.count(b"qcdxkmsuc") == 0 and data.count("qcdxkmsuc".encode("utf-16le")) == 4
              and [s for _, s in U if "qcdxkmsuc" in s] == [s for _, s in EXPECTED_U[:4]],
              "qcdxkmsuc ASCII=0 UTF16LE=4 (850/8180/7180/8280 table only)")
        check(data.count(b"GFXSUC") == 0 and data.count("GFXSUC".encode("utf-16le")) == 0
              and data.lower().count(b"gfxsuc") == 0
              and data.lower().count("gfxsuc".encode("utf-16le")) == 0,
              "GFXSUC raw+ci x0 both encodings")
        check(data.count(b"suc") == 1 and data.count("suc".encode("utf-16le")) == 4
              and data.count(b"SUC") == 3 and data.count("SUC".encode("utf-16le")) == 0
              and data.lower().count(b"suc") == 4
              and data.lower().count("suc".encode("utf-16le")) == 4,
              "suc exact suc=1/4 SUC=3/0 ci=4/4")
        a_suc = [(o, s) for o, s in A if "suc" in s.lower()]
        check(a_suc == [(0x12D9C8, "VedSubmitCommands overriding status with SUCCESS "),
                        (0x12DD28, "VedSubmitCommandsVirtual overriding status with SUCCESS "),
                        (0x130C70, "VedProcessCommands overriding status with STATUS_SUCCESS!! "),
                        (0x2B0CE8, "worker thread terminated successfully")],
              f"ASCII suc(ci) strings x4 SUCCESS words only (got {len(a_suc)})")
        check([(o, s) for o, s in U if "suc" in s.lower()] == EXPECTED_U[:4],
              "UTF16LE suc(ci) strings = qcdxkmsuc table x4 only")

        # clustering / strides
        suc_off = [o for o, _ in EXPECTED_U[:4]]
        qcv_off = [o for o, _ in EXPECTED_U[5:]]
        check(all(suc_off[i+1] - suc_off[i] == 0x28 for i in range(3))
              and suc_off[0] == 0x2A3E28 and suc_off[-1] == 0x2A3EA0,
              "qcdxkmsuc table cluster 0x2a3e28-0x2a3ea0 stride 0x28 x4")
        check(all(qcv_off[i+1] - qcv_off[i] == 0x20 for i in range(12))
              and qcv_off[0] == 0x2B6090 and qcv_off[-1] == 0x2B6210,
              "qcvss table cluster 0x2b6090-0x2b6210 stride 0x20 x13")
        check(0x2A66C0 - 0x2A66B0 == 0x10 and u_mbn[4][0] == 0x2A66C0,
              "sampleap pair isolated ASCII 0x2a66b0 / UTF16 0x2a66c0 delta 0x10")

        audit = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
        miss = audit_tokens_ok(audit)
        check(not miss, f"GPU3MBN1-AUDIT.md tokens present (missing={miss})")

        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)")
            return 1
        print("HARNESS_PASS")
        return 0
    finally:
        cleanup()

if __name__ == "__main__":
    sys.exit(main())
