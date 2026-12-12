#!/usr/bin/env python3
"""QCNTSEC1 harness: live re-read qcdx7150.inf asserts QCNTSEC1-AUDIT (actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-qcntsec1/ self-cleaned (all paths).
Seed: --seed flips INF sha prefix in a tmp copy of QCNTSEC1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "QCNTSEC1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-qcntsec1"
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
    toks = ["QCNTSEC-SEGMENT-NAMED", INF_SHA,
            "[Manufacturer]", "[QC.NTARM64]", "[QCDX_Inst.NT]",
            "[SignatureAttributes.PETrust]",
            "%QC% = QC, NTARM64",
            "QCDX_Inst", "QCDX_Inst_IDP_7150",
            "ACPI\\VEN_QCOM&DEV_143A&SUBSYS_SEC07150",
            "CopyFiles    = QCDX.Files.NTarm_13,         QCDX.Files.NTarm_11,  QCDX.Files.NTarm_10, QCDX.Files.NTarm_10_2, QCDX.Files.NTarm_10_3",
            "PETrust = true"]
    return [t for t in toks if t not in text]

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "QCNTSEC1-AUDIT-seedbad.md"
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
        stripped = [l.strip() for l in lines]

        # Segment 95-125 verbatim (live actuals, stripped; blanks excluded below)
        exp_seg = {
            95: "[SignatureAttributes.PETrust]",
            96: "PETrust = true",
            98: "[Manufacturer]",
            99: "%QC% = QC, NTARM64",
            101: "[QC.NTARM64]",
            102: "%QC_Device%     = QCDX_Inst,          ACPI\\QCOM143A",
            103: "%QC_Device%     = QCDX_Inst,          ACPI\\VEN_QCOM&DEV_143A",
            104: "%QC_Device_PAD% = QCDX_Inst,          ACPI\\VEN_QCOM&DEV_143A&REV_0D13",
            105: "%QC_Device_PAD% = QCDX_Inst,          ACPI\\VEN_QCOM&DEV_143A&REV_0912",
            106: "%QC_Device%     = QCDX_Inst_IDP_7150, ACPI\\VEN_QCOM&DEV_143A&SUBSYS_IDP07150",
            107: "%QC_Device%     = QCDX_Inst_IDP_7150, ACPI\\VEN_QCOM&DEV_143A&SUBSYS_SEC07150",
            108: "%QC_Device%     = QCDX_Inst_IDP_7150, ACPI\\VEN_QCOM&DEV_143A&SUBSYS_IDPA7150",
            110: "[QCDX_Inst.NT]",
            111: "FeatureScore = D1",
            112: "CopyFiles    = QCDX.Files.NTarm_13,         QCDX.Files.NTarm_11,  QCDX.Files.NTarm_10, QCDX.Files.NTarm_10_2, QCDX.Files.NTarm_10_3",
            113: "AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration",
            114: "AddProperty  = WDTFSOCDeviceCategory",
            116: "[QCDX_Inst_CLS_8180.NT]",
            117: "FeatureScore = D1",
            118: "CopyFiles    = QCDX.Files.NTarm_13,         QCDX.Files.NTarm_11,  QCDX.Files.NTarm_10,    QCDX.Files.NTarm_10_2, QCDX.Files.NTarm_10_3",
            119: "AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration, QCDX_PanelcfgOverrides",
            120: "AddProperty  = WDTFSOCDeviceCategory",
            122: "[QCDX_Inst_MTP_8180.NT]",
            123: "FeatureScore = D1",
            124: "CopyFiles    = QCDX.Files.NTarm_13,         QCDX.Files.NTarm_11,  QCDX.Files.NTarm_10,    QCDX.Files.NTarm_10_2, QCDX.Files.NTarm_10_3",
            125: "AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration, QCDX_PanelcfgOverrides",
        }
        got_seg = {n: stripped[n - 1] for n in exp_seg}
        check(got_seg == exp_seg, f"segment 95-125 nonblank x26 verbatim (got {sorted(got_seg)})")
        blanks = [n for n in range(95, 126) if 1 <= n <= len(stripped) and stripped[n - 1] == ""]
        check(blanks == [97, 100, 109, 115, 121], f"blanks in 95-125 == [97,100,109,115,121] (got {blanks})")

        # Entries 102-108 MATCH QCDXHVID1 verbatim (subset of above, explicit)
        exp_entries = {n: exp_seg[n] for n in range(102, 109)}
        check({n: stripped[n - 1] for n in exp_entries} == exp_entries,
              "entries 102-108 MATCH QCDXHVID1 verbatim x7")

        # Install-section refs: RHS first comma-field per entry; 4th whitespace token (HWID)
        inst = []
        hwids = []
        for n in range(102, 109):
            rhs = stripped[n - 1].split("=", 1)[1].strip()
            inst.append(rhs.split(",", 1)[0].strip())
            hwids.append(stripped[n - 1].split()[3])
        exp_inst = ["QCDX_Inst"] * 4 + ["QCDX_Inst_IDP_7150"] * 3
        exp_hwids = ["ACPI\\QCOM143A", "ACPI\\VEN_QCOM&DEV_143A",
                     "ACPI\\VEN_QCOM&DEV_143A&REV_0D13", "ACPI\\VEN_QCOM&DEV_143A&REV_0912",
                     "ACPI\\VEN_QCOM&DEV_143A&SUBSYS_IDP07150",
                     "ACPI\\VEN_QCOM&DEV_143A&SUBSYS_SEC07150",
                     "ACPI\\VEN_QCOM&DEV_143A&SUBSYS_IDPA7150"]
        check(inst == exp_inst, f"install sections per entry 102-108 verbatim (got {inst})")
        check(hwids == exp_hwids, f"4th whitespace token HWID per entry verbatim (got {hwids})")
        distinct = sorted(set(inst), key=exp_inst.index)
        check(distinct == ["QCDX_Inst", "QCDX_Inst_IDP_7150"] and len(distinct) <= 7,
              f"distinct install sections=2 <=7 {distinct}")

        # Boundaries: prev header before 101, first header after 108, span arithmetic (live-derived)
        headers = [(i + 1, stripped[i]) for i in range(len(stripped)) if stripped[i].startswith("[")]
        prev = max(h for h in headers if h[0] < 101)
        nxt = min(h for h in headers if h[0] > 108)
        check(prev == (98, "[Manufacturer]"), f"prev header before :101 == (98,[Manufacturer]) (got {prev})")
        check(nxt == (110, "[QCDX_Inst.NT]"), f"first header after :108 == (110,[QCDX_Inst.NT]) (got {nxt})")
        check(101 - prev[0] == 3 and nxt[0] - 101 == 9 and 108 - 102 + 1 == 7 and nxt[0] - 108 == 2,
              "span arithmetic: 101-98=3, 110-101=9 ([QC.NTARM64] incl header+entries+blank109), 108-102+1=7 entries, 110-108=2")
        check(stripped[100] == "[QC.NTARM64]", "header :101 == [QC.NTARM64]")

        audit = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
        miss = audit_tokens_ok(audit)
        check(not miss, f"QCNTSEC1-AUDIT.md tokens present (missing={miss})")

        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)")
            return 1
        print("HARNESS_PASS")
        return 0
    finally:
        cleanup()

if __name__ == "__main__":
    sys.exit(main())
