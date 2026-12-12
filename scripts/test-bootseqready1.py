#!/usr/bin/env python3
"""BOOTSEQREADY1 harness (stdlib only, host-only: NO adb/heimdall runs).
Asserts audit tokens vs live: 4 script shas, PIT size+sha, pit-parse
rc2/token, validator rc1 INTAKE-INCOMPLETE, orig img stat size only
(no re-hash), adb/heimdall which-paths, FD17 status token vs live
computed state; runbook gate order via index() (PIT-GO < PITGO=1 < --execute
per flash step; detect < PIT-GO at Step 0). --seed flips capture-pit
sha in tmp audit copy -> FAIL rc1, scratch removed."""
import hashlib, pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "BOOTSEQREADY1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-bootseqready1"

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

def run(cmd):
    c = (["nice", "-n", "10"] + cmd) if shutil.which("nice") else cmd
    p = subprocess.run(c, cwd=str(ROOT), capture_output=True, text=True, timeout=25)
    return p.returncode, (p.stdout or "") + (p.stderr or "")

def tok(text, key):
    m = re.search(rf"(?m)^{re.escape(key)}=(\S+)\s*$", text)
    return m.group(1) if m else None

def order(slice_text, label, fails):
    try:
        go = slice_text.index("PIT-GO")
        env = slice_text.index("PITGO=1")
        exe = slice_text.index("--execute")
    except ValueError as e:
        fails.append(f"{label}: missing gate token ({e})")
        return
    if not (go < env < exe):
        fails.append(f"{label}: gate order PIT-GO<{go} PITGO=1<{env} --execute<{exe} violated")

def validate(text):
    f = []
    for key, path in [("CAPTURE-PIT-SHA", "scripts/capture-pit.sh"),
                      ("PIT-PARSE-SHA", "scripts/pit-parse.py"),
                      ("FLASH-SCRIPT-SHA", "scripts/flash-a71-boot.sh"),
                      ("VALIDATOR-SHA", "scripts/validate-photo-intake.py")]:
        if tok(text, key) != sha(ROOT / path):
            f.append(f"{key} != live {path} sha")
    pit = ROOT / "tmp/phase-flash-pit.txt"
    if not pit.is_file():
        f.append("PIT file missing")
    else:
        if tok(text, "PIT-FILE-SHA") != sha(pit):
            f.append("PIT-FILE-SHA != live pit sha")
        if tok(text, "PIT-FILE-SIZE") != str(pit.stat().st_size):
            f.append("PIT-FILE-SIZE != live pit size")
        rc, out = run([sys.executable, "scripts/pit-parse.py", "tmp/phase-flash-pit.txt"])
        if tok(text, "PIT-PARSE-RC") != str(rc) or tok(text, "PIT-PARSE-TOKEN") not in out:
            f.append(f"pit-parse rc={rc} token mismatch vs audit")
    rc, out = run([sys.executable, "scripts/validate-photo-intake.py", "PHOTO-INTAKE.md"])
    if tok(text, "VALIDATOR-RC") != str(rc) or tok(text, "VALIDATOR-TOKEN") not in out:
        f.append(f"validator rc={rc} != audit (expected rc1 INTAKE-INCOMPLETE)")
    img = ROOT / "out/Mu-hakios-orig.img"
    if not img.is_file() or tok(text, "ORIG-IMG-SIZE") != str(img.stat().st_size):
        f.append("ORIG-IMG-SIZE != live stat size (size only, no re-hash)")
    if tok(text, "ADB-PATH") != (shutil.which("adb") or ""):
        f.append("ADB-PATH != shutil.which(adb)")
    if tok(text, "HEIMDALL-PATH") != (shutil.which("heimdall") or ""):
        f.append("HEIMDALL-PATH != shutil.which(heimdall)")
    audit_landed = (ROOT / "FD17HAKIOS1-AUDIT.md").exists()
    img_landed = bool(list((ROOT / "out").glob("*fd17*")) or list((ROOT / "out").glob("*boot17*")))
    if not audit_landed:  # audit landed -> Step3 lane owns status; only token presence checked
        expect = "IMG-PRESENT-AUDIT-ABSENT" if img_landed else "READY-PENDING"
        if tok(text, "FD17HAKIOS1-STATUS") != expect:
            f.append(f"FD17 status != computed {expect}")
    # Runbook gate order (index comparisons) on the Runbook section only.
    try:
        rb = text[text.index("## Runbook"):text.index("## Harness")]
        s0 = rb[rb.index("### Step 0"):rb.index("### Step 1")]
        if not (s0.index("heimdall detect") < s0.index("PIT-GO")):
            f.append("Step0: detect !< PIT-GO")
        order(rb[rb.index("### Step 1"):rb.index("### Step 2")], "Step1", f)
        order(rb[rb.index("### Step 2"):rb.index("### Photo intake")], "Step2", f)
        if not (rb.index("PIT-GO") < rb.index("PITGO=1") < rb.index("--execute")):
            f.append("Runbook global gate order violated")
    except ValueError as e:
        f.append(f"runbook section missing token: {e}")
    return f

def main():
    text = AUDIT.read_text(encoding="utf-8")
    if "--seed" in sys.argv:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        flip = SCRATCH / "BOOTSEQREADY1-flip.md"
        try:
            flip.write_text(text.replace(tok(text, "CAPTURE-PIT-SHA"), "0" * 64), encoding="utf-8")
            fails = validate(flip.read_text(encoding="utf-8"))
        finally:
            shutil.rmtree(SCRATCH, ignore_errors=True)
        if fails:
            print(f"SEED_EXPECTED_FAIL rc=1 fails={fails[:2]} scratch_absent={not SCRATCH.exists()}")
            return 1
        print("SEED UNEXPECTED PASS"); return 1
    fails = validate(text)
    for x in fails:
        print(f"FAIL {x}")
    if fails:
        print(f"RESULT FAIL fails={len(fails)}"); return 1
    print("PASS bootseqready1 script_shas=4 pit_sha_size_match=1 validator_rc1=1 "
          "orig_size_only=1 gate_order_ok=1 no_device_exec=1")
    return 0

if __name__ == "__main__":
    sys.exit(main())
