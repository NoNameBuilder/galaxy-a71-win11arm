#!/usr/bin/env python3
"""GPU12INFFW1 harness: live re-read DXKM INF asserts GPU12INFFW1-AUDIT (actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-gpu12inffw1/ self-cleaned (all paths).
Seed: --seed flips INF sha prefix in a tmp copy of GPU12INFFW1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "GPU12INFFW1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-gpu12inffw1"
DXKM = ROOT / "vendor/drivers/Drivers/Graphics/DXKM"
INF = DXKM / "qcdx7150.inf"
INF_SHA = "f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b"
INF_SIZE = 77110
PRISTINE_INF = ROOT / "tmp/phase-drivers2/moorea-pristine/Drivers/Graphics/DXKM/qcdx7150.inf"
PRISTINE_SHA = "94734ad4cef055d9e2445eca0509a102611821dea78d6437609b9cfac560e3c1"
PRISTINE_SIZE = 77692
MBNS = {
    "qcvss7150.mbn": (1159200, "da69392bbbb13acb6bb1cf339a449a04f23341cbdf841b3c681ee00adebcaf1d"),
    "qcdxkmsuc7150.mbn": (14272, "7f0744e28c89aaaa27d02c5314ceb7555d080cdc5a3a1e9183f62285a4734771"),
}
EXPECTED_MBN_LINES = {
    60: "qcvss7150.mbn              = 0,,",
    61: "qcdxkmsuc7150.mbn          = 0,,",
    310: "qcvss7150.mbn,,,            0x00004000",
    311: "qcdxkmsuc7150.mbn,,,        0x00004000",
}
FAILURES = []

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILURES.append(label)
    return cond

def cleanup():
    shutil.rmtree(SCRATCH, ignore_errors=True)

def audit_tokens_ok(text):
    toks = ["GPU12INFFW-DESTS-NAMED", INF_SHA, PRISTINE_SHA,
            MBNS["qcvss7150.mbn"][1], MBNS["qcdxkmsuc7150.mbn"][1],
            "qcvss7150.mbn", "qcdxkmsuc7150.mbn",
            "QCDX.Files.NTarm_11", "0x00004000",
            "ServiceBinary = %13%\\qcdxkm7150.sys"]
    return [t for t in toks if t not in text]

def decode(p):
    return p.read_bytes().decode("utf-16").splitlines() if p.is_file() else []

def section_of(lines, lineno):
    sec = None
    for i in range(lineno):
        if lines[i].strip().startswith("["):
            sec = lines[i].strip()
    return sec

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "GPU12INFFW1-AUDIT-seedbad.md"
            text = AUDIT.read_text(errors="ignore").replace(INF_SHA[:8], "00000000")
            flipped.write_text(text)
            miss = audit_tokens_ok(flipped.read_text(errors="ignore"))
            detected = bool(miss)
            print(f"SEED FLIP {INF_SHA[:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if detected else "PASS (UNEXPECTED, flip missed)"))
            return 1 if detected else 0

        check(INF.is_file() and INF.stat().st_size == INF_SIZE
              and hashlib.sha256(INF.read_bytes()).hexdigest() == INF_SHA,
              f"INF size={INF_SIZE} sha256={INF_SHA[:12]}")
        raw = INF.read_bytes() if INF.is_file() else b""
        check(raw[:2] == b"\xff\xfe", "INF UTF-16LE BOM")
        lines = decode(INF)
        check(len(lines) == 369, f"INF decoded lines=369 (got {len(lines)})")
        low = [l.lower() for l in lines]

        for tok, exp_count, exp_lines in [
            (".mbn", 4, [60, 61, 310, 311]),
            ("qcvss", 2, [60, 310]),
            ("suc", 2, [61, 311]),
            ("firmware", 0, []),
            ("copyfiles", 5, [112, 118, 124, 130, 136]),
        ]:
            cnt = sum(l.count(tok) for l in low)
            hits = [i + 1 for i, l in enumerate(low) if tok in l]
            check(cnt == exp_count and hits == exp_lines,
                  f"token {tok} count={exp_count} lines={exp_lines} (got {cnt}/{hits})")

        got_mbn = {n: lines[n - 1].strip() for n in EXPECTED_MBN_LINES if n <= len(lines)}
        # stripped compare against whitespace-collapsed expected
        def norm(s):
            return " ".join(s.split())
        check(all(norm(got_mbn.get(n, "")) == norm(v) for n, v in EXPECTED_MBN_LINES.items()),
              f".mbn hit lines verbatim x4 (got {got_mbn})")

        check(section_of(lines, 60) == "[SourceDisksFiles]"
              and section_of(lines, 61) == "[SourceDisksFiles]",
              "lines 60/61 section=[SourceDisksFiles]")
        check(section_of(lines, 310) == "[QCDX.Files.NTarm_11]"
              and section_of(lines, 311) == "[QCDX.Files.NTarm_11]"
              and section_of(lines, 293) == "[QCDX.Files.NTarm_13]",
              "lines 310/311 section=[QCDX.Files.NTarm_11] (dest DIRID 11)")

        dest = {l.split("=")[0].strip(): l.split("=", 1)[1].strip()
                for l in lines[28:33] if "=" in l}
        check(dest.get("QCDX.Files.NTarm_11") == "11"
              and dest.get("QCDX.Files.NTarm_13") == "13"
              and dest.get("QCDX.Files.NTarm_10") == "10, SysWow64"
              and "; 11 = system32" in lines[24],
              f"DestinationDirs :29-33 NTarm_11=11 (got {dest})")

        mbn_text = "\n".join(lines[n - 1] for n in EXPECTED_MBN_LINES)
        check("qcvss7150.mbn" in mbn_text and "qcdxkmsuc7150.mbn" in mbn_text
              and sum(l.lower().count(".mbn") for l in low) == 4,
              "7150 entries Y/Y exact, no other .mbn in INF")

        addsvc = [i + 1 for i, l in enumerate(low) if "addservice" in l]
        svcbin = [lines[i].strip() for i, l in enumerate(low) if "servicebinary" in l]
        check(addsvc == [243, 246, 249, 252, 255]
              and svcbin == ["ServiceBinary = %13%\\qcdxkm7150.sys"],
              f"AddService x5 {addsvc}, ServiceBinary x1 {svcbin}")

        for name, (size, sha) in MBNS.items():
            p = DXKM / name
            check(p.is_file() and p.stat().st_size == size
                  and hashlib.sha256(p.read_bytes()).hexdigest() == sha,
                  f"staged {name} size={size} sha256={sha[:12]}")

        check(PRISTINE_INF.is_file() and PRISTINE_INF.stat().st_size == PRISTINE_SIZE
              and hashlib.sha256(PRISTINE_INF.read_bytes()).hexdigest() == PRISTINE_SHA,
              f"pristine INF size={PRISTINE_SIZE} sha256={PRISTINE_SHA[:12]} (differs staged)")
        plines = decode(PRISTINE_INF)
        phits = [i + 1 for i, l in enumerate(plines) if ".mbn" in l.lower()]
        check(phits == [60, 61, 309, 310]
              and section_of(plines, 309) == "[QCDX.Files.NTarm_11]",
              f"pristine .mbn lines=[60,61,309,310] NTarm_11 (got {phits})")

        audit = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
        miss = audit_tokens_ok(audit)
        check(not miss, f"GPU12INFFW1-AUDIT.md tokens present (missing={miss})")

        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)")
            return 1
        print("HARNESS_PASS")
        return 0
    finally:
        cleanup()

if __name__ == "__main__":
    sys.exit(main())
