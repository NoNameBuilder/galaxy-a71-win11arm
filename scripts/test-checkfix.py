#!/usr/bin/env python3
"""Stdlib harness for the CHECKFIX CAMP checker patch.

Runs live vs patched check-acpi.py on acpi/merged7/a71-merged7.dsl and
asserts: patched exit 0 with PASS irq-complete _SB.CAMP exact gic-n=3;
verdict-tuple delta vs live limited to CAMP (FAIL->PASS) plus the
camera-file side effect on JPGE (WARN SKIP->PASS exact, same file,
no new FAIL; MPCS stays PASS, only its source-set text changes);
seed (CAMP IRQ 0x1EB/491 corrupted to 492 in a scratch DSL copy)
FAILs CAMP missing 491 under the patched checker.

Scratch-free post-cleanup mode: the patched checker is obtained by
applying patches/check-acpi-campfix.patch to a copy of the live
checker (read-only) inside a TemporaryDirectory, which cleans itself
up. No project scratch is created or required. Pre-cleanup (when
tmp/phase-checkfix/check-acpi.py still exists) the applied copy is
also byte-compared against that tested copy.
"""
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIVE = ROOT / "scripts" / "check-acpi.py"
PATCH = ROOT / "patches" / "check-acpi-campfix.patch"
DSL7 = ROOT / "acpi" / "merged7" / "a71-merged7.dsl"
TESTED_COPY = ROOT / "tmp" / "phase-checkfix" / "check-acpi.py"


def req(cond, msg):
    if not cond:
        print(f"FAIL test-checkfix {msg}")
        raise SystemExit(1)
    print(f"PASS test-checkfix {msg}")


def run_checker(checker, dsl):
    r = subprocess.run([sys.executable, str(checker), str(dsl)],
                       cwd=str(ROOT), capture_output=True, text=True,
                       timeout=900)
    return r.returncode, r.stdout + r.stderr


def verdict_tuples(text):
    """(status, check, device) multiset; ignores INFO/SUMMARY text and
    node-descriptor details (source tags, file:line), which legitimately
    change when the stock camera file joins the default inputs."""
    out = Counter()
    for line in text.splitlines():
        if not line.startswith(("PASS ", "FAIL ", "WARN ")):
            continue
        toks = line.split()
        status, check = toks[0], toks[1] if len(toks) > 1 else ""
        m = re.search(r"_SB\.[A-Z0-9_.]+", line)
        dev = m.group(0) if m else (toks[2] if len(toks) > 2 else "?")
        out[(status, check, dev)] += 1
    return out


def main():
    req(PATCH.exists(), f"patch exists: {PATCH}")
    req(LIVE.exists(), f"live checker exists (read-only): {LIVE}")
    req(DSL7.exists(), f"merged7 DSL exists: {DSL7}")
    ptxt = PATCH.read_text(errors="ignore")
    req("sdmmagpie-camera.dtsi" in ptxt and "primary_filter" in ptxt,
        "patch carries stock-camera + primary-window hunks")

    with tempfile.TemporaryDirectory(prefix="checkfix-") as td:
        td = Path(td)
        (td / "scripts").mkdir()
        shutil.copyfile(LIVE, td / "scripts" / "check-acpi.py")
        patched = td / "scripts" / "check-acpi.py"
        patchbin = shutil.which("patch")
        if patchbin:
            r = subprocess.run([patchbin, "-p1", "-d", str(td), "-i", str(PATCH)],
                               capture_output=True, text=True)
            if r.returncode != 0 and "sdmmagpie-camera.dtsi" not in LIVE.read_text(errors="ignore"):
                print(r.stdout + r.stderr)
                req(False, "patch apply-check rc=0 on fresh live copy")
            if r.returncode == 0:
                req(True, "patch apply-check rc=0 on fresh live copy")
            else:
                req("sdmmagpie-camera.dtsi" in LIVE.read_text(errors="ignore"),
                    "live checker already integrated; using it as patched")
        elif TESTED_COPY.exists():
            shutil.copyfile(TESTED_COPY, patched)
            req(True, "patch binary absent; used tested tmp copy")
        else:
            req(False, "patch binary absent and no tested copy available")
        if TESTED_COPY.exists():
            req(patched.read_bytes() == TESTED_COPY.read_bytes(),
                "applied copy byte-identical to tested tmp copy")

        live_rc, live_out = run_checker(LIVE, DSL7)
        pat_rc, pat_out = run_checker(patched, DSL7)
        req(pat_rc == 0, f"patched checker merged7 exit 0 (rc={pat_rc})")
        req("PASS irq-complete _SB.CAMP exact gic-n=3" in pat_out,
            "patched CAMP PASS exact gic-n=3")
        req(not re.search(r"(?m)^FAIL ", pat_out), "patched merged7 has zero FAIL lines")

        if live_rc == 1:
            req("FAIL irq-complete extra-_SB.CAMP" in live_out,
                "live baseline still shows CAMP FAIL (pre-integration)")
            live_t, pat_t = verdict_tuples(live_out), verdict_tuples(pat_out)
            removed = sorted((live_t - pat_t).elements())
            added = sorted((pat_t - live_t).elements())
            print(f"INFO verdict delta removed={removed} added={added}")
            allowed_removed = {("FAIL", "irq-complete", "_SB.CAMP"),
                               ("WARN", "irq-complete", "_SB.JPGE")}
            allowed_added = {("PASS", "irq-complete", "_SB.CAMP"),
                             ("PASS", "irq-complete", "_SB.JPGE")}
            req(all(t in allowed_removed for t in removed),
                "verdict delta removed limited to CAMP FAIL (+JPGE camera-file SKIP)")
            req(all(t in allowed_added for t in added),
                "verdict delta added limited to CAMP PASS (+JPGE exact PASS, no new FAIL)")
        else:
            req(live_rc == 0 and "PASS irq-complete _SB.CAMP exact gic-n=3" in live_out,
                "live checker already integrated (rc=0, CAMP PASS); delta skipped")

        src = DSL7.read_text(errors="ignore")
        req(src.count("0x000001EB") == 1, "seed anchor 0x000001EB (491) unique in merged7")
        seed = td / "seed7.dsl"
        seed.write_text(src.replace("0x000001EB", "0x000001EC"))
        seed_rc, seed_out = run_checker(patched, seed)
        req(seed_rc != 0, f"seed corrupted CAMP IRQ FAILs under patched checker (rc={seed_rc})")
        req("FAIL irq-complete missing-_SB.CAMP" in seed_out
            and "ACPI=[491]" in seed_out,
            "seed FAIL is CAMP missing 491 (not blanket-suppressed)")
        req("PASS irq-complete _SB.CAMP" not in seed_out, "seed has no CAMP PASS")

    print("PASS test-checkfix all asserts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
