#!/usr/bin/env python3
"""IDPSEC1 harness: live re-read qcdx7150.inf asserts IDPSEC1-AUDIT (actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-idpsec1/ self-cleaned (all paths).
Seed: --seed flips INF sha prefix in a tmp copy of IDPSEC1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "IDPSEC1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-idpsec1"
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

IDP_COPY = "CopyFiles    = QCDX.Files.NTarm_13,         QCDX.Files.NTarm_11,  QCDX.Files.NTarm_10,    QCDX.Files.NTarm_10_2, QCDX.Files.NTarm_10_3"
BASE_COPY = "CopyFiles    = QCDX.Files.NTarm_13,         QCDX.Files.NTarm_11,  QCDX.Files.NTarm_10, QCDX.Files.NTarm_10_2, QCDX.Files.NTarm_10_3"
IDP_ADDREG = "AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration, QCDX_PanelcfgOverrides"
BASE_ADDREG = "AddReg       = QCDX_SoftwareDeviceSettings, QCDX_MftRegistration"
ADDSVC = "AddService = QCDX, 0x00000002, QCDX_Service,"
SVCBIN = "ServiceBinary = %13%\\qcdxkm7150.sys"

def audit_tokens_ok(text):
    toks = ["IDPSEC-SECTIONS-NAMED", INF_SHA,
            "[QCDX_Inst_IDP_7150.NT]", "[QCDX_Inst_IDP_7150.NT.Services]",
            "[QCDX_Inst.NT]", "[QCDX_Inst.NT.Services]",
            "[QCDX_MftRegistration]", "[QCDX_Service]",
            "[QCDX_Inst.NT.Components]",
            IDP_COPY, BASE_COPY, IDP_ADDREG, BASE_ADDREG, ADDSVC, SVCBIN,
            "QCDX_PanelcfgOverrides", "ACPI\\VEN_QCOM&DEV_143A&SUBSYS_SEC07150"]
    return [t for t in toks if t not in text]

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "IDPSEC1-AUDIT-seedbad.md"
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

        # Token grep QCDX_Inst_IDP_7150 (live decoded, all hits)
        hits = [i + 1 for i, s in enumerate(stripped) if "QCDX_Inst_IDP_7150" in s]
        check(hits == [106, 107, 108, 134, 254], f"token hits == [106,107,108,134,254] (got {hits})")
        check(stripped[261] == SVCBIN, f"ServiceBinary :262 verbatim (got {stripped[261]!r})")

        # Headers + spans to next header
        headers = [(i + 1, stripped[i]) for i in range(len(stripped)) if stripped[i].startswith("[")]
        check(len(headers) == 31, f"header census ==31 (got {len(headers)})")
        idp_headers = [(n, s) for n, s in headers if "QCDX_Inst_IDP_7150" in s]
        exp_idp = [(134, "[QCDX_Inst_IDP_7150.NT]"), (254, "[QCDX_Inst_IDP_7150.NT.Services]")]
        check(idp_headers == exp_idp, f"IDP headers x2 == {exp_idp} (got {idp_headers})")
        spans = []
        for idx, (n, s) in enumerate(headers):
            if "QCDX_Inst_IDP_7150" in s:
                nxt = headers[idx + 1]
                spans.append((n, nxt[0] - 1, nxt))
        exp_spans = [(134, 139, (140, "[QCDX_MftRegistration]")), (254, 256, (257, "[QCDX_Service]"))]
        check(spans == exp_spans, f"IDP spans to next header == {exp_spans} (got {spans})")
        check(140 - 134 == 6 and 257 - 254 == 3, "span arithmetic: 140-134=6, 257-254=3")
        check([n for n, s in headers if n == 267] == [267] and headers[[h[0] for h in headers].index(267)][1] == "[QCDX_Inst.NT.Components]",
              "base-only [QCDX_Inst.NT.Components]:267 present")

        # Primary IDP segment: first 30 nonblank = all 5 nonblank in span; blanks x1
        exp_idp_primary = {
            134: "[QCDX_Inst_IDP_7150.NT]",
            135: "FeatureScore = D1",
            136: IDP_COPY,
            137: IDP_ADDREG,
            138: "AddProperty  = WDTFSOCDeviceCategory",
        }
        got_primary = {n: stripped[n - 1] for n in exp_idp_primary}
        check(got_primary == exp_idp_primary, f"primary IDP :134-138 nonblank x5 verbatim (got {sorted(got_primary)})")
        first30 = [stripped[n - 1] for n in range(134, 140) if stripped[n - 1]][:30]
        check(first30 == list(exp_idp_primary.values()) and len(first30) == 5,
              f"first-30-nonblank primary == all x5 (got {len(first30)})")
        blanks_idp = [n for n in range(134, 140) if stripped[n - 1] == ""]
        check(blanks_idp == [139], f"primary blanks == [139] (got {blanks_idp})")
        exp_idp_svc = {254: "[QCDX_Inst_IDP_7150.NT.Services]", 255: ADDSVC}
        check({n: stripped[n - 1] for n in exp_idp_svc} == exp_idp_svc, "IDP services span :254-255 verbatim")
        blanks_svc = [n for n in range(254, 257) if stripped[n - 1] == ""]
        check(blanks_svc == [256], f"IDP services blanks == [256] (got {blanks_svc})")

        # Base spans verbatim (diff basis)
        exp_base = {
            110: "[QCDX_Inst.NT]",
            111: "FeatureScore = D1",
            112: BASE_COPY,
            113: BASE_ADDREG,
            114: "AddProperty  = WDTFSOCDeviceCategory",
        }
        check({n: stripped[n - 1] for n in exp_base} == exp_base, "base [QCDX_Inst.NT] :110-114 verbatim x5")
        check([n for n in range(110, 116) if stripped[n - 1] == ""] == [115], "base primary blanks == [115]")
        check(stripped[241] == "[QCDX_Inst.NT.Services]" and stripped[242] == ADDSVC,
              "base services :242-243 verbatim")
        check([n for n in range(242, 245) if stripped[n - 1] == ""] == [244], "base services blanks == [244]")

        # Diff: exact stripped set (IDP primary - base primary) x3; normalised header-excluded AddReg-only
        idp_set = {stripped[n - 1] for n in range(134, 140) if stripped[n - 1]}
        base_set = {stripped[n - 1] for n in range(110, 116) if stripped[n - 1]}
        exact_diff = idp_set - base_set
        exp_diff = {"[QCDX_Inst_IDP_7150.NT]", IDP_COPY, IDP_ADDREG}
        check(exact_diff == exp_diff and len(exact_diff) <= 15,
              f"exact IDP-only x3 == header/CopyFiles/AddReg (got {sorted(exact_diff)})")
        check(" ".join(IDP_COPY.split()) == " ".join(BASE_COPY.split()),
              "CopyFiles :136 vs :112 whitespace-only (normalised equal, refs identical)")
        norm = lambda s: " ".join(s.split())
        ndiff = {norm(s) for s in idp_set if not s.startswith("[")} - {norm(s) for s in base_set if not s.startswith("[")}
        check(ndiff == {norm(IDP_ADDREG)}, f"normalised non-header IDP-only == AddReg only (got {sorted(ndiff)})")
        check("QCDX_PanelcfgOverrides" in IDP_ADDREG and "QCDX_PanelcfgOverrides" not in BASE_ADDREG,
              "ref-token IDP-only = QCDX_PanelcfgOverrides (AddReg :137 vs :113)")
        check(stripped[254] == stripped[242] == ADDSVC, "AddService IDP :255 identical to base :243")

        audit = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
        miss = audit_tokens_ok(audit)
        check(not miss, f"IDPSEC1-AUDIT.md tokens present (missing={miss})")

        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)")
            return 1
        print("HARNESS_PASS")
        return 0
    finally:
        cleanup()

if __name__ == "__main__":
    sys.exit(main())
