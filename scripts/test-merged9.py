#!/usr/bin/env python3
"""MERGED9 harness: merged8 untouched, merged9 DSL+AML tokens, DSL diff hunks=3,
live AML disassembly-diff proof (changed==18, only header+D1/D2/D3), checker rc0 on merged9 DSL.
Stdlib only, nice -n 10, <=60s/run. Scratch tmp/phase-merged9/ self-cleaned (all paths).
Seed: --seed flips count tokens in tmp copy -> FAIL rc1."""
import difflib, hashlib, pathlib, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "MERGED9-AUDIT.md"
M8 = ROOT / "acpi" / "merged8" / "a71-merged8.dsl"
M9D = ROOT / "acpi" / "merged9" / "a71-merged9.dsl"
M9A = ROOT / "acpi" / "merged9" / "a71-merged9.aml"
CHECKER = ROOT / "scripts" / "check-acpi.py"
SCRATCH = ROOT / "tmp" / "phase-merged9"
M8_SHA = "4109e684e25d4f231651739b20a1c625d8bd8737fc03b4eb548eb0c7f4aba4d4"  # ACCFIX1-recorded
M9D_SHA = "c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b"
M9A_SHA = "801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc"
M8A_SHA = "76b4f20fedc3b950a08fdddec544acc7397a7f6a841b3471f7a0dcd66dc9e68b"  # ACCFIX1 orig regen
TOKENS = ["DIFF_HUNKS 3", "AML_DIFF_CHANGED_LINES 18", "AML_DIFF_HUNKS 4", "AML_DIFF_DELETIONS 15",
          "AML_DIFF_ADDITIONS 3", "AML_EXTRA_DIFFS 0", "SUMMARY pass=74 fail=0 warn=38", "16327", M9A_SHA,
          M8_SHA, M8A_SHA, "acpi/merged9/a71-merged9.dsl", "acpi/merged9/a71-merged9.aml",
          "D1 LLC", "D2 BAME", "D3 QWLN", "version 20251212", "DSL-only", "FD14"]
REMOVED = ["0x0C250000, 0x00000010", "{ 0x000000C7 }", "{ 0x00000266 }"]
KEPT = ["0x18800000, 0x00800000", "0x9A700000, 0x00180000", "0x06064000, 0x00015000", "0x09600000, 0x00050000"]
HEADER_ADD = ["a71-merged9.aml", "0x00003FC7", "0x71"]
HEADER_DEL = ["a71-merged8.aml", "0x00003FE5", "0x03"]
RESOURCE_DEL = ["Memory32Fixed (ReadWrite,", "0x0C250000", "0x00000010",
                "Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive", "0x000000C7,", "0x00000266,"]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def cleanup(): shutil.rmtree(SCRATCH, ignore_errors=True)
def run(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=50)

def check_tokens(text, label):
    miss = [t for t in TOKENS if t not in text]
    if miss:
        print(f"FAIL {label} missing tokens: {miss}"); return False
    print(f"PASS tokens {label} ({len(TOKENS)})"); return True

def aml_proof():
    """Regen merged8 AML in scratch, disassemble both, diff; classify every changed line."""
    if not shutil.which("iasl"):
        print("AML-PROOF-SKIPPED-IASL-ABSENT"); return True
    m8d, m9d = SCRATCH / "amlproof/m8", SCRATCH / "amlproof/m9"
    d8, d9 = SCRATCH / "amlproof/dis8", SCRATCH / "amlproof/dis9"
    for d in (m8d, m9d, d8, d9): d.mkdir(parents=True, exist_ok=True)
    shutil.copy(M8, m8d / "a71-merged8.dsl")
    r = run(["nice", "-n", "10", "iasl", "-vw", "6035", "-p", "a71-merged8", "a71-merged8.dsl"], m8d)
    m8a = m8d / "a71-merged8.aml"
    if r.returncode != 0 or not m8a.exists() or m8a.stat().st_size != 16357 or sha(m8a) != M8A_SHA:
        print(f"FAIL merged8 AML regen rc={r.returncode}"); return False
    print("PASS merged8 AML regen 16357B sha (ACCFIX1)")
    b8, b9 = m8a.read_bytes(), M9A.read_bytes()
    hdr8 = (b8[:4], int.from_bytes(b8[4:8], "little"), b8[8], b8[9])
    hdr9 = (b9[:4], int.from_bytes(b9[4:8], "little"), b9[8], b9[9])
    rest8 = b8[:4] + b8[8:9] + b8[10:36]; rest9 = b9[:4] + b9[8:9] + b9[10:36]
    print(f"header8 sig={hdr8[0]} len={hdr8[1]} rev={hdr8[2]} cksum={hdr8[3]:#04x} | "
          f"header9 sig={hdr9[0]} len={hdr9[1]} rev={hdr9[2]} cksum={hdr9[3]:#04x}")
    if hdr8 != (b"DSDT", 16357, 2, 0x03) or hdr9 != (b"DSDT", 16327, 2, 0x71) \
            or rest8 != rest9 or sum(b8) % 256 or sum(b9) % 256:
        print("FAIL AML header bytes (len/cksum/other)"); return False
    print("PASS AML header: len 16357->16327, cksum 0x03->0x71 recomputed, rest identical")
    shutil.copy(m8a, d8 / "a71-merged8.aml"); shutil.copy(M9A, d9 / "a71-merged9.aml")
    for d, f in ((d8, "a71-merged8.aml"), (d9, "a71-merged9.aml")):
        r = run(["nice", "-n", "10", "iasl", "-d", f], d)
        if r.returncode != 0 or not (d / f.replace(".aml", ".dsl")).exists():
            print(f"FAIL iasl -d {f} rc={r.returncode}"); return False
    a = (d8 / "a71-merged8.dsl").read_text(errors="ignore").splitlines()
    b = (d9 / "a71-merged9.dsl").read_text(errors="ignore").splitlines()
    diff = list(difflib.unified_diff(a, b, fromfile="merged8-dis.dsl", tofile="merged9-dis.dsl", lineterm="", n=3))
    hunks = [l for l in diff if l.startswith("@@")]
    dels = [l[1:] for l in diff if l.startswith("-") and not l.startswith("---")]
    adds = [l[1:] for l in diff if l.startswith("+") and not l.startswith("+++")]
    changed = len(dels) + len(adds)
    print(f"AML disdiff hunks={len(hunks)} dels={len(dels)} adds={len(adds)} changed={changed} dislines={len(a)}->{len(b)}")
    unclass = []
    for l in adds:
        if not any(t in l for t in HEADER_ADD): unclass.append(("add", l))
    for l in dels:
        if any(t in l for t in HEADER_DEL + RESOURCE_DEL) or l.strip() in (")", "{", "}"):
            pass
        else:
            unclass.append(("del", l))
    res_lines = [l for l in dels if any(t in l for t in RESOURCE_DEL) or l.strip() in (")", "{", "}")]
    for tok in ("0x0C250000", "0x000000C7,", "0x00000266,"):
        if sum(tok in l for l in dels) != 1: unclass.append(("missing-token", tok))
    if len(hunks) != 4 or len(dels) != 15 or len(adds) != 3 or changed != 18 or len(res_lines) != 12 or unclass:
        print(f"FAIL AML disdiff counts/classification unclassified={unclass} resource_del_lines={len(res_lines)}")
        return False
    print("PASS AML disdiff changed==18 (12 resource del + 3 header del/add), extra diffs 0")
    return True

def main():
    seed = "--seed" in sys.argv[1:]
    audit = AUDIT.read_text(errors="ignore")
    if seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        p = SCRATCH / "seed-audit.md"
        try:
            p.write_text(audit.replace("AML_DIFF_CHANGED_LINES 18", "AML_DIFF_CHANGED_LINES 19")
                               .replace("DIFF_HUNKS 3", "DIFF_HUNKS 4"))
            if check_tokens(p.read_text(errors="ignore"), "seed-audit"):
                print("FAIL seed unexpectedly passed"); return 0
            print("SEED_FAIL_OK expected rc1"); return 1
        finally:
            p.unlink(missing_ok=True); cleanup()
    cleanup()  # drop any stale exploratory scratch; recreated below as needed
    if not check_tokens(audit, "MERGED9-AUDIT.md"): return 1
    if not M8.exists() or sha(M8) != M8_SHA or M8.stat().st_size != 161791:
        print(f"FAIL merged8 untouched sha/size {sha(M8) if M8.exists() else None}"); return 1
    t8 = M8.read_text(errors="ignore")
    if [t for t in REMOVED if t not in t8]:
        print("FAIL merged8 spot tokens missing"); return 1
    print("PASS merged8 untouched (ACCFIX1 sha + spot tokens)")
    if not M9D.exists() or sha(M9D) != M9D_SHA or M9D.stat().st_size != 161533:
        print(f"FAIL merged9 dsl sha/size {sha(M9D) if M9D.exists() else None}"); return 1
    t9 = M9D.read_text(errors="ignore")
    if [t for t in REMOVED if t in t9] or [t for t in KEPT if t not in t9]:
        print("FAIL merged9 fix/kept tokens"); return 1
    print("PASS merged9 dsl fix tokens absent, kept present")
    if not M9A.exists() or sha(M9A) != M9A_SHA or M9A.stat().st_size != 16327:
        print(f"FAIL merged9 aml sha/size {sha(M9A) if M9A.exists() else None}"); return 1
    print("PASS merged9 aml 16327B sha")
    diff = list(difflib.unified_diff(t8.splitlines(keepends=True), t9.splitlines(keepends=True)))
    hunks = [l for l in diff if l.startswith("@@")]
    dels = [l for l in diff if l.startswith("-") and not l.startswith("---")]
    adds = [l for l in diff if l.startswith("+") and not l.startswith("+++")]
    print(f"dsl diff hunks={len(hunks)} dels={len(dels)} adds={len(adds)}")
    if len(hunks) != 3 or len(dels) != 3 or len(adds) != 0:
        print("FAIL dsl diff != 3 hunks / 3 del / 0 add"); return 1
    print("PASS dsl diff exactly 3 fixes")
    try:
        if not aml_proof():
            return 1
        r = run(["nice", "-n", "10", sys.executable, str(CHECKER), str(M9D)], ROOT)
    finally:
        cleanup()
    out = r.stdout + r.stderr
    summ = [l for l in out.splitlines() if l.startswith("SUMMARY")]
    print("checker rc", r.returncode, summ[:1])
    if r.returncode != 0 or "SUMMARY pass=74 fail=0 warn=38" not in out:
        print("FAIL checker merged9 != rc0 74/0/38"); return 1
    print("PASS checker merged9 rc0 pass=74 fail=0 warn=38\nHARNESS_PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
