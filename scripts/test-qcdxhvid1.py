#!/usr/bin/env python3
"""QCDXHVID1 harness: live re-read qcdx7150.inf asserts QCDXHVID1-AUDIT (actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-qcdxhvid1/ self-cleaned (all paths).
Seed: --seed flips INF sha prefix in a tmp copy of QCDXHVID1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "QCDXHVID1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-qcdxhvid1"
INF = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf"
INF_SHA = "f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b"
INF_SIZE = 77110
FAILURES = []

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILURES.append(label)
    return cond

def cleanup():
    shutil.rmtree(SCRATCH, ignore_errors=True)

def audit_tokens_ok(text):
    toks = ["QCDXHVID-BINDS-NAMED", INF_SHA,
            "ACPI\\QCOM143A",
            "ACPI\\VEN_QCOM&DEV_143A&SUBSYS_SEC07150",
            "ACPI\\VEN_QCOM&DEV_143A&SUBSYS_IDP07150",
            "[QC.NTARM64]",
            "%QC% = QC, NTARM64",
            'QC_Device     = "Qualcomm(R) Adreno(TM) 618 GPU"',
            'QC_Device_PAD = "Qualcomm(R) Adreno(TM) 675 GPU"',
            "ComponentIDs = VEN_QCOM&DEV_143A&SWC_QDCM7150",
            "Models"]
    return [t for t in toks if t not in text]

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "QCDXHVID1-AUDIT-seedbad.md"
            text = AUDIT.read_text(errors="ignore").replace(INF_SHA[:8], "00000000")
            flipped.write_text(text)
            miss = audit_tokens_ok(flipped.read_text(errors="ignore"))
            detected = bool(miss)
            print(f"SEED FLIP {INF_SHA[:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if detected else "PASS (UNEXPECTED, flip missed)"))
            return 1 if detected else 0

        raw = INF.read_bytes() if INF.is_file() else b""
        check(INF.is_file() and len(raw) == INF_SIZE
              and hashlib.sha256(raw).hexdigest() == INF_SHA,
              f"INF size={INF_SIZE} sha256={INF_SHA[:12]} (MATCH)")
        check(raw[:2] == b"\xff\xfe", "INF UTF-16LE BOM")
        lines = raw.decode("utf-16").splitlines() if raw else []
        check(len(lines) == 369, f"INF decoded lines=369 (got {len(lines)})")
        low = [l.lower() for l in lines]
        stripped = [l.strip() for l in lines]

        for tok, exp_count, exp_lines in [
            ("qcom143a", 1, [102]),
            ("acpi", 7, [102, 103, 104, 105, 106, 107, 108]),
            ("qc_", 23, [102, 103, 104, 105, 106, 107, 108, 143, 150, 158, 165, 174, 181, 189, 196, 205, 212, 220, 227, 337, 338, 341, 342]),
            ("ven_", 7, [103, 104, 105, 106, 107, 108, 271]),
            ("dev_", 7, [103, 104, 105, 106, 107, 108, 271]),
            ("subsys", 3, [106, 107, 108]),
            ("models", 0, []),
        ]:
            cnt = sum(l.count(tok) for l in low)
            hits = [i + 1 for i, l in enumerate(low) if tok in l]
            check(cnt == exp_count and hits == exp_lines,
                  f"token CI {tok} count={exp_count} lines={exp_lines} (got {cnt}/{hits})")

        cnt7150 = sum(l.count("7150") for l in low)
        hits7150 = [i + 1 for i, l in enumerate(low) if "7150" in l]
        check(cnt7150 == 111 and len(hits7150) == 93,
              f"token CI 7150 whole-INF occ=111 lines=93 (got {cnt7150}/{len(hits7150)})")
        check([n for n in hits7150 if 101 <= n <= 109] == [106, 107, 108],
              "7150 in Models scope :101-109 == [106,107,108]")

        exp_hdrs = [(101, "[QC.NTARM64]"), (110, "[QCDX_Inst.NT]"), (116, "[QCDX_Inst_CLS_8180.NT]"),
                    (122, "[QCDX_Inst_MTP_8180.NT]"), (128, "[QCDX_Inst_CLS_7150.NT]"),
                    (134, "[QCDX_Inst_IDP_7150.NT]"), (242, "[QCDX_Inst.NT.Services]"),
                    (245, "[QCDX_Inst_CLS_8180.NT.Services]"), (248, "[QCDX_Inst_MTP_8180.NT.Services]"),
                    (251, "[QCDX_Inst_CLS_7150.NT.Services]"), (254, "[QCDX_Inst_IDP_7150.NT.Services]"),
                    (267, "[QCDX_Inst.NT.Components]"), (292, "[QCDX.Files.NTarm_13]"),
                    (307, "[QCDX.Files.NTarm_11]"), (313, "[QCDX.Files.NTarm_10]"),
                    (323, "[QCDX.Files.NTarm_10_2]"), (326, "[QCDX.Files.NTarm_10_3]")]
        got_hdrs = [(i + 1, stripped[i]) for i, l in enumerate(low)
                    if stripped[i].startswith("[") and ("models" in l or ".nt" in l)]
        check(got_hdrs == exp_hdrs, f"Models/NT headers x17 verbatim (got {got_hdrs})")

        exp_lines = {
            99: "%QC% = QC, NTARM64",
            101: "[QC.NTARM64]",
            102: "%QC_Device%     = QCDX_Inst,          ACPI\\QCOM143A",
            103: "%QC_Device%     = QCDX_Inst,          ACPI\\VEN_QCOM&DEV_143A",
            104: "%QC_Device_PAD% = QCDX_Inst,          ACPI\\VEN_QCOM&DEV_143A&REV_0D13",
            105: "%QC_Device_PAD% = QCDX_Inst,          ACPI\\VEN_QCOM&DEV_143A&REV_0912",
            106: "%QC_Device%     = QCDX_Inst_IDP_7150, ACPI\\VEN_QCOM&DEV_143A&SUBSYS_IDP07150",
            107: "%QC_Device%     = QCDX_Inst_IDP_7150, ACPI\\VEN_QCOM&DEV_143A&SUBSYS_SEC07150",
            108: "%QC_Device%     = QCDX_Inst_IDP_7150, ACPI\\VEN_QCOM&DEV_143A&SUBSYS_IDPA7150",
            271: "ComponentIDs = VEN_QCOM&DEV_143A&SWC_QDCM7150",
            337: 'QC_Device     = "Qualcomm(R) Adreno(TM) 618 GPU"',
            338: 'QC_Device_PAD = "Qualcomm(R) Adreno(TM) 675 GPU"',
        }
        got_lines = {n: stripped[n - 1] for n in exp_lines if n <= len(stripped)}
        check(got_lines == exp_lines, f"HWID/desc lines verbatim x12 (got {sorted(got_lines)})")

        audit = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
        miss = audit_tokens_ok(audit)
        check(not miss, f"QCDXHVID1-AUDIT.md tokens present (missing={miss})")

        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)")
            return 1
        print("HARNESS_PASS")
        return 0
    finally:
        cleanup()

if __name__ == "__main__":
    sys.exit(main())
