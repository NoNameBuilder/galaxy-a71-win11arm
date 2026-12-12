#!/usr/bin/env python3
"""FUZZFIX35 harness. Stdlib only, text tokens + live spots.

default                 validate FUZZ35-AUDIT.md + FUZZFIX35-AUDIT.md
                        + phase-fuzzfix35 logs, live spot-checks
                        (valid-PIT rehearsal rc0 REHEARSAL-PASS
                        stub_flash=0 with wall; junk389-PIT rehearsal
                        clean FAIL rc1 leg2; parser-agreement:
                        pit-parse valid rc0/junk rc2, flash-plan
                        boot16 table_match=true), scratch absent.
<path>                  validate that single audit file instead.
--seed                  flip tokens in tmp copies (audit counts token
                        + live stub BOOT token 16384->16385), both
                        must FAIL rc1; exits 1 by design, recreates
                        scratch (re-clean after).
Exit 0=PASS 1=FAIL.
"""
import json
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzzfix35"
NICE = shutil.which("nice") or "/usr/bin/nice"
PY = sys.executable
IMG15 = ROOT / "out/Mu-a71-boot15-fd15.img"
IMG16 = ROOT / "out/Mu-a71-boot16-fd16.img"
REHEARSE = ROOT / "scripts/rehearse-flash.py"
PITPARSE = ROOT / "scripts/pit-parse.py"
FLASHPLAN = ROOT / "scripts/flash-plan.py"
NEW_SHA = "0b030ad4126a40421351c545388e6deb3919692051780372c7ff726958de6999"
VALID_PIT = """Heimdall v2.2.2
PIT information:
----------------------------------------
Entry count: 1
----------------------------------------
Entry #0
Binary Type: 0 (AP)
Device Type: 2 (STORAGE)
Identifier: 0
Attributes: 5 (RWX)
Update Attributes: 1 (FOTAUpdate)
Name: BOOT
Block Size: 512
Block Count: 16384
"""
JUNK_STUB_TMPL = r"""#!/usr/bin/env bash
LOG="__LOG__"
kind=other
case "${1:-}" in
  print-pit) kind=print-pit ;;
  detect) kind=detect ;;
  flash) kind=flash ;;
esac
printf 'CALL kind=%s args=%s\n' "$kind" "$*" >>"$LOG"
case "${1:-}" in
  print-pit)
    cat <<'PIT'
__PIT__
PIT
    exit 0 ;;
  detect) echo "Heimdall v2.2.2"; echo "Device detected (stub)"; exit 0 ;;
  flash) echo "STUB-FLASH-CALLED" >&2; exit 99 ;;
  *) echo "stub unsupported" >&2; exit 99 ;;
esac
"""
FUZZ_NEEDLES = [
    "seed 20261247",
    "cases=141 groupA=87 groupB=45 groupC=9",
    "violations_total=18 violating_cases=18 stub_flash_total=0 wall_s=30.3",
    "violations_by_kind ESCAPE=13 GATE-DIVERGE=4 TRACEBACK=1",
    "VERDICT VIOLATIONS-FOUND",
    "52a994d9343713030477e2a221f1fcaa620c4e7ec549419df392f3bef0d48e3d",
    "b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930",
    "0009fe0fd5af7351ead7ff1e3615581c4628a96b1ca0defc4234d7aa0bd4a034",
    "12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5",
    "table_entries=15",
    "REHEARSAL-FAIL / REFUSE (clean, no traceback)",
    "pit-v163840-prefix parser_rc=0 parsed_int=163840 rehearsal_rc=0 pass=True token='163840'",
    "pit-inject1000 parser_rc=0 parsed_int=1000 rehearsal_rc=0 pass=True token='1000 PIT-GO BOOT_bytes=67108864'",
    "max_case_s=0.67 gate_agree=41 gate_disagree=4 (of 45)",
    "img_hash_spots_unchanged=1 scripts_unchanged=1",
]
FIX_NEEDLES = [
    NEW_SHA,
    "52a994d9343713030477e2a221f1fcaa620c4e7ec549419df392f3bef0d48e3d",
    "b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930",
    "0009fe0fd5af7351ead7ff1e3615581c4628a96b1ca0defc4234d7aa0bd4a034",
    "12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5",
    "d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed",
    "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a",
    "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82",
    "violations_total=0 violating_cases=0 stub_flash_total=0 wall_s=32.5",
    "violations_by_kind none",
    "VERDICT NONE-FOUND",
    "max_case_s=0.58 gate_agree=45 gate_disagree=0 (of 45)",
    "cases=141 violations_total=0 stub_flash_total=0 wall_s=32.5",
    "^BOOT_bytes=parsed_int\\*4096=67108864$",
    "^PIT-GO BOOT_bytes=67108864 img=\\d+$",
    "_bad_link(p)",
    "st_nlink > 1",
    "shlex.quote(str(stublog))",
    "except (OSError, UnicodeError, ValueError, RuntimeError)",
    "RESULT PASS: 0 failure(s), 16 checks",
    "REHEARSAL-FAIL leg2",
    "BOOT_bytes=67112960",
]
LOG_NEEDLES = {
    "logs/phase-fuzzfix35-run.log": [
        "cases=141 groupA=87 groupB=45 groupC=9 violations_total=18",
        "violations_by_kind ESCAPE=13 GATE-DIVERGE=4 TRACEBACK=1",
        "VERDICT VIOLATIONS-FOUND", "wall_s=30.3",
        "52a994d9343713030477e2a221f1fcaa620c4e7ec549419df392f3bef0d48e3d"],
    "logs/phase-fuzzfix35-rerun.log": [
        "violations_total=0 violating_cases=0 stub_flash_total=0 wall_s=32.5",
        "violations_by_kind none", "VERDICT NONE-FOUND",
        NEW_SHA],
    "logs/phase-fuzzfix35-baseline-flashrehearse1.log": [
        "RESULT PASS: 0 failure(s), 16 checks",
        "REHEARSAL-PASS legs=5 stub_printpit=1 stub_detect=1 stub_flash=0 stub_other=0"],
    "logs/phase-fuzzfix35-baseline-flashrehearse1-seed.log": [
        "REHEARSAL-FAIL leg2", "BOOT_bytes=67112960", "RESULT FAIL (seed)"],
    "logs/phase-fuzzfix35-baseline-fuzzfix15.log": [
        "junk-pit rc=2", "boot16 dry rc=0", "table_match=True"],
}


def validate_fuzz(text):
    return [f"missing token: {n[:80]}" for n in FUZZ_NEEDLES if n not in text]


def validate_fix(text):
    return [f"missing token: {n[:80]}" for n in FIX_NEEDLES if n not in text]


def validate_any(text):
    return validate_fuzz(text) + validate_fix(text)


def read_or_fail(path):
    try:
        return path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return None


def run_rehearse(img, workdir):
    t0 = time.monotonic()
    p = subprocess.run([NICE, "-n", "10", PY, str(REHEARSE), "--img", str(img),
                        "--workdir", str(workdir)],
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                       text=True, timeout=15, cwd=str(ROOT))
    return p.returncode, p.stdout or "", time.monotonic() - t0


def run_direct(args):
    p = subprocess.run([NICE, "-n", "10", PY] + [str(a) for a in args],
                       capture_output=True, text=True, timeout=10, cwd=str(ROOT))
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def stub_flash(workdir):
    log = Path(workdir) / "stub.log"
    if not log.is_file():
        return 0
    return sum(1 for ln in log.read_text(errors="replace").splitlines()
               if "kind=flash " in ln or ln.rstrip().endswith("kind=flash"))


def junk_text():
    real = ROOT / "tmp/phase-flash-pit.txt"
    if real.is_file():
        t = real.read_bytes().decode(errors="replace")
        if "\nPIT\n" not in t:
            return t
    base = "Heimdall v2.2.2\nERROR: Protocol initialisation failed!\n"
    return base + "." * (389 - len(base))


def spot_check(fails):
    spot = SCRATCH / "spotcheck"
    try:
        # Valid PIT: full rehearsal PASS.
        valid_wd = spot / "valid-work"
        rc, out, wall = run_rehearse(IMG15, valid_wd)
        print(f"spot: valid rehearse rc={rc} wall_s={wall:.2f} pass_token={int('REHEARSAL-PASS' in out)} stub_flash={stub_flash(valid_wd)}")
        if not (rc == 0 and "REHEARSAL-PASS" in out and "stub_flash=0" in out
                and "Traceback" not in out and stub_flash(valid_wd) == 0 and wall <= 5.0):
            print(f"FAIL spot: valid rehearse broken (rc={rc} wall={wall:.2f}, out_head={out[:300]!r})")
            fails.append("spot-valid")
        else:
            print("ok   spot: valid rc0 REHEARSAL-PASS stub_flash=0")

        # Junk PIT: preseeded stub printing junk389 -> clean FAIL leg2.
        junk_wd = spot / "junk-work"
        bindir = junk_wd / "bin"
        bindir.mkdir(parents=True, exist_ok=True)
        stub = bindir / "heimdall"
        stub.write_text(JUNK_STUB_TMPL.replace("__LOG__", str(junk_wd / "stub.log"))
                         .replace("__PIT__", junk_text().rstrip("\n")))
        stub.chmod(0o755)
        (junk_wd / "stub.log").write_text("")
        rc, out, wall = run_rehearse(IMG15, junk_wd)
        print(f"spot: junk rehearse rc={rc} wall_s={wall:.2f} fail_leg2={int('REHEARSAL-FAIL leg2' in out)} stub_flash={stub_flash(junk_wd)}")
        if not (rc == 1 and "REHEARSAL-FAIL leg2" in out and "REHEARSAL-PASS" not in out
                and "Traceback" not in out and stub_flash(junk_wd) == 0):
            print(f"FAIL spot: junk rehearsal not clean FAIL (rc={rc}, out_head={out[:300]!r})")
            fails.append("spot-junk")
        else:
            print("ok   spot: junk-PIT clean FAIL rc1 leg2, stub flash 0")

        # Parser-agreement spot.
        valid_pit = spot / "valid.pit"
        valid_pit.write_text(VALID_PIT)
        junk_pit = spot / "junk.pit"
        junk_pit.write_text(junk_text())
        vrc, vout = run_direct([PITPARSE, valid_pit])
        jrc, jout = run_direct([PITPARSE, junk_pit])
        prc, pout = run_direct([FLASHPLAN, IMG16, "--json"])
        match = False
        try:
            match = prc == 0 and json.loads(pout).get("table_match") is True
        except Exception:
            match = False
        agree = (vrc == 0 and "parsed_int=16384" in vout and jrc == 2
                 and "Traceback" not in vout + jout and match)
        print(f"spot: parser-agreement valid_rc={vrc} parsed_int=16384 junk_rc={jrc} plan_rc={prc} table_match={match} agree={int(agree)}")
        if not agree:
            print(f"FAIL spot: parser-agreement broken (vrc={vrc} jrc={jrc} prc={prc})")
            fails.append("spot-parser-agree")
        else:
            print("ok   spot: parser-agreement valid16384 + junk rc2 + boot16 table_match")
    except Exception as e:
        print(f"FAIL spot-check error: {e}")
        fails.append("spot-error")
    finally:
        shutil.rmtree(spot, ignore_errors=True)
        try:
            SCRATCH.rmdir()
        except OSError:
            pass


def run_seed():
    fuzz = read_or_fail(ROOT / "FUZZ35-AUDIT.md")
    fix = read_or_fail(ROOT / "FUZZFIX35-AUDIT.md")
    if fuzz is None or fix is None:
        return 1
    SCRATCH.mkdir(parents=True, exist_ok=True)
    # Audit-token flip in tmp copy.
    seed_path = SCRATCH / "audit-seed.md"
    seed_path.write_text(fuzz.replace("violations_total=18", "violations_total=19", 1))
    audit_rejects = bool(validate_fuzz(seed_path.read_text(errors="replace")))
    print(f"seed: flipped counts token in {seed_path}: rejects={int(audit_rejects)}")
    # Live stub BOOT-token flip in tmp copy.
    live_detected = False
    try:
        wd = SCRATCH / "seedwork" / "w"
        rc, out, _ = run_rehearse(IMG15, wd)
        print(f"seed: prereq live rc={rc} pass={int('REHEARSAL-PASS' in out)}")
        stub = wd / "bin" / "heimdall"
        if rc == 0 and "REHEARSAL-PASS" in out and stub.is_file():
            text = stub.read_text()
            flipped = text.replace("16384", "16385")
            flip_ok = flipped != text and flipped.count("16385") == 1 and "16384" not in flipped
            stub.write_text(flipped)
            print(f"seed: flipped BOOT token 16384->16385 in {stub}: ok={int(flip_ok)}")
            rc, out, _ = run_rehearse(IMG15, wd)
            live_detected = bool(flip_ok and rc == 1 and "REHEARSAL-FAIL leg2" in out
                                 and "BOOT_bytes=67112960" in out and "Traceback" not in out
                                 and stub_flash(wd) == 0)
            print(f"seed: rerun rc={rc} fail_leg2={int('REHEARSAL-FAIL leg2' in out)} detected={int(live_detected)}")
            print(out.rstrip()[-600:])
    except Exception as e:
        print(f"seed: live flip error: {e}")
    detected = audit_rejects and live_detected
    print("RESULT FAIL (seed, expected)" if detected else "RESULT FAIL (seed): flip NOT detected")
    return 1


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        return run_seed()
    if arg:
        text = read_or_fail(Path(arg))
        if text is None:
            return 1
        fails = validate_any(text)
        for f in fails:
            print(f"FAIL {f}")
        print("PASS" if not fails else "FAIL")
        return 0 if not fails else 1

    fails = []
    fuzz = read_or_fail(ROOT / "FUZZ35-AUDIT.md")
    fix = read_or_fail(ROOT / "FUZZFIX35-AUDIT.md")
    if fuzz is None or fix is None:
        return 1
    for f in validate_fuzz(fuzz):
        print(f"FAIL fuzz-audit {f}")
        fails.append("fuzz-audit")
    for f in validate_fix(fix):
        print(f"FAIL fix-audit {f}")
        fails.append("fix-audit")
    for label, text, kind, old, new in [
        ("counts", fuzz, "fuzz", "violations_total=18", "violations_total=19"),
        ("gate-b18", fuzz, "fuzz", "parsed_int=163840 rehearsal_rc=0 pass=True",
         "parsed_int=163840 rehearsal_rc=9 pass=True"),
        ("verdict-fix", fix, "fix", "VERDICT NONE-FOUND", "VERDICT VIOLATIONS-FOUND"),
        ("new-sha", fix, "fix", NEW_SHA, "0" * 64),
    ]:
        flipped = text.replace(old, new)
        rejected = bool(validate_fuzz(flipped) if kind == "fuzz" else validate_fix(flipped))
        if rejected:
            print(f"ok   seed(internal): flipped {label} rejected")
        else:
            print(f"FAIL seed(internal): flipped {label} accepted")
            fails.append(f"seed-internal-{label}")
    for rel, needles in LOG_NEEDLES.items():
        lt = read_or_fail(ROOT / rel)
        if lt is None:
            fails.append(f"log-missing:{rel}")
            continue
        for n in needles:
            if n not in lt:
                print(f"FAIL missing log token in {rel}: {n[:80]}")
                fails.append(f"log:{rel}:{n[:40]}")
    preexisting = SCRATCH.exists() and any(SCRATCH.iterdir())
    if preexisting:
        print(f"FAIL scratch still present: {SCRATCH} (cleanup pending; remove it, then rerun)")
        fails.append("scratch-present")
    else:
        spot_check(fails)
        if SCRATCH.exists() and any(SCRATCH.iterdir()):
            print(f"FAIL scratch still present after spot-check cleanup: {SCRATCH}")
            fails.append("scratch-present-after-spot")
        else:
            print(f"ok   scratch absent: {SCRATCH}")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
