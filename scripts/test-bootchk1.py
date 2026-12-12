#!/usr/bin/env python3
"""BOOTCHK1 harness (stdlib only, host-only: NO adb/heimdall real calls).
Asserts: orig sha token + flash-plan rc0 table_match; PIT file live
sha/size + pit-parse rc/token match audit-quoted tokens dynamically
(changed PIT file vs audit -> FAIL); parser/capture-pit sha tokens;
FD17 READY-PENDING matches live absence (landed -> FAIL stale);
stub-heimdall dry-run rc0 KNOWN stub_flash=0 on synthetic PIT.
Scratch tmp/phase-bootchk1/ self-cleaned. --seed flips orig sha in
tmp audit copy -> FAIL rc1, scratch removed."""
import hashlib, os, pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "BOOTCHK1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-bootchk1"
ORIG_SHA = "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188"
PIT_TEXT = ("Heimdall v2.2.2\nPIT information:\n----------------------------------------\n"
            "Entry count: 1\n----------------------------------------\nEntry #0\n"
            "Binary Type: 0 (AP)\nDevice Type: 2 (STORAGE)\nIdentifier: 0\n"
            "Attributes: 5 (RWX)\nUpdate Attributes: 1 (FOTAUpdate)\n"
            "Name: BOOT\nBlock Size: 512\nBlock Count: 16384\n")

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

def run(cmd, env=None):
    c = (["nice", "-n", "10"] + cmd) if shutil.which("nice") else cmd
    p = subprocess.run(c, cwd=str(ROOT), env=env, capture_output=True, text=True, timeout=55)
    return p.returncode, (p.stdout or "") + (p.stderr or "")

def tok(text, key):
    m = re.search(rf"(?m)^{re.escape(key)}=(\S+)\s*$", text)
    return m.group(1) if m else None

def validate(text):
    f = []
    if tok(text, "BOOTCHK1-ORIG-SHA") != ORIG_SHA:
        f.append("audit BOOTCHK1-ORIG-SHA != pinned orig sha")
    img = ROOT / "out/Mu-hakios-orig.img"
    if not img.is_file() or sha(img) != ORIG_SHA:
        f.append("live orig img sha != pinned")
    rc, out = run([sys.executable, "scripts/flash-plan.py", "out/Mu-hakios-orig.img"])
    if rc != 0 or "table_match=true" not in out or ORIG_SHA not in out:
        f.append(f"flash-plan rc={rc} no table_match/orig sha")
    pit = ROOT / "tmp/phase-flash-pit.txt"
    if not pit.is_file():
        f.append("PIT file missing")
    else:
        live_sha, live_sz = sha(pit), str(pit.stat().st_size)
        if tok(text, "PIT-FILE-SHA") != live_sha:
            f.append(f"PIT sha {live_sha[:16]} != audit-quoted (changed since audit)")
        if tok(text, "PIT-FILE-SIZE") != live_sz:
            f.append(f"PIT size {live_sz} != audit-quoted")
        rc2, out2 = run([sys.executable, "scripts/pit-parse.py", "tmp/phase-flash-pit.txt"])
        if tok(text, "PIT-PARSE-RC") != str(rc2):
            f.append(f"pit-parse rc={rc2} != audit PIT-PARSE-RC")
        if tok(text, "PIT-PARSE-TOKEN") not in out2:
            f.append("pit-parse token != audit PIT-PARSE-TOKEN")
    if tok(text, "PARSER-SHA") != sha(ROOT / "scripts/pit-parse.py"):
        f.append("parser sha != audit PARSER-SHA")
    if tok(text, "CAPTURE-PIT-SHA") != sha(ROOT / "scripts/capture-pit.sh"):
        f.append("capture-pit sha != audit CAPTURE-PIT-SHA")
    landed = (ROOT / "FD17HAKIOS1-AUDIT.md").exists() or \
        list((ROOT / "out").glob("*fd17*")) or list((ROOT / "out").glob("*boot17*"))
    st = tok(text, "FD17HAKIOS1-STATUS")
    if landed and st == "READY-PENDING":
        f.append("FD17 landed but audit still READY-PENDING (stale)")
    if not landed and st != "READY-PENDING":
        f.append("FD17 absent but audit status != READY-PENDING")
    return f

def dryrun():
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        b = SCRATCH / "bin"; b.mkdir(exist_ok=True)
        log = SCRATCH / "stub.log"; log.write_text("")
        stub = b / "heimdall"
        stub.write_text("#!/usr/bin/env bash\n"
                        f"printf 'CALL kind=%s args=%s\\n' \"${{1:-other}}\" \"$*\" >> {log}\n"
                        "case \"${1:-}\" in flash) echo STUB-FLASH-CALLED >&2; exit 99;; *) exit 0;; esac\n")
        stub.chmod(0o755)
        pit = SCRATCH / "synthetic-pit.txt"; pit.write_text(PIT_TEXT)
        env = dict(os.environ); env["PATH"] = str(b) + os.pathsep + env.get("PATH", "")
        rc, out = run(["bash", "scripts/flash-a71-boot.sh", "out/Mu-hakios-orig.img",
                       "--pit", str(pit)], env=env)
        calls = log.read_text(errors="replace") if log.exists() else ""
        flash_n = sum(1 for ln in calls.splitlines() if "kind=flash" in ln)
        print(f"dryrun rc={rc} known={'KNOWN MATCH' in out} stub_flash={flash_n}")
        assert rc == 0 and "KNOWN MATCH" in out and "dry-run: nothing executed" in out and flash_n == 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    assert not SCRATCH.exists(), "scratch not cleaned"

def main():
    text = AUDIT.read_text(encoding="utf-8")
    if "--seed" in sys.argv:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        flip = SCRATCH / "BOOTCHK1-flip.md"
        try:
            flip.write_text(text.replace(ORIG_SHA, "0" * 64), encoding="utf-8")
            fails = validate(flip.read_text(encoding="utf-8"))
        finally:
            shutil.rmtree(SCRATCH, ignore_errors=True)
        if fails:
            print(f"SEED_EXPECTED_FAIL rc=1 fails={fails[:2]} scratch_absent={not SCRATCH.exists()}")
            return 1
        print("SEED UNEXPECTED PASS"); return 1
    fails = validate(text)
    for x in fails: print(f"FAIL {x}")
    if fails:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"RESULT FAIL fails={len(fails)}"); return 1
    dryrun()
    print(f"PASS bootchk1 orig_sha={ORIG_SHA[:16]} pit_sha_match=1 flashplan_rc0=1 dryrun_rc0=1 stub_flash=0 scratch_absent=1")
    return 0

if __name__ == "__main__":
    sys.exit(main())
