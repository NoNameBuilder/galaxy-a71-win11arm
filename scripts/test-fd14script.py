#!/usr/bin/env python3
"""FD14SCRIPT harness (stdlib only, nice -n 10, <=60s/run).
Checks: bash -n build-fd14.sh; --dry-run (rc0, or rc2 listing MISSING);
--check-only live on copies rc0 CHECK_ONLY_PASS; static tokens (set -eu,
disk gate 7441920000 rc3, MAKEFLAGS=-j2/-n 2, MODE-A env -u feed,
pack+windows14/boot14 names, trace/cnt/merged9, FD12BUILD parse tokens);
audit tokens; live script + Mu Sec.c + out/ FD14 artifacts unchanged.
--seed: flip Mu-a71-boot14-fd14.img anchor in a tmp copy of the builder;
verify must FAIL rc1, production builder unchanged. Scratch
tmp/phase-fd14script + tmp/phase-fd14spec removed.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED."""
import hashlib
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-fd14script"
SCRATCH_SPEC = ROOT / "tmp" / "phase-fd14spec"
BUILDER = ROOT / "scripts" / "build-fd14.sh"
AUDIT = ROOT / "FD14SCRIPT-AUDIT.md"
LIVE_SCRIPT = ROOT / "scripts" / "fd-build-windows11.sh"
LIVE_SHA = "f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e"
SEC_C = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/Sec.c")
SCRIPT_TOKENS = [
    "set -eu", "7441920000", "STOP disk gate", "MAKEFLAGS=-j2",
    "CLANGPDB -n 2", "-u MU_EDK2_DIR", "MODE-A",
    "pack-bootimg.py", "Mu-a71-boot14-fd14.img",
    "SILICIUM_UEFI-windows14.fd", "--dry-run", "--check-only",
    "apply_patch sec-dxe-trace", "apply_patch el3-cnt-enable",
    "merged9", "acpi/merged9/a71-merged9.dsl",
    "SEC DEBUG/LOG", "0x48", "embedded_byte_equal", "CHECK_ONLY_PASS",
    "STACK_MECH", "embedded-fallback",
]
AUDIT_TOKENS = [
    LIVE_SHA, "7441920000", "CHECK_ONLY_PASS", "DRY_RUN_OK",
    "Mu-a71-boot14-fd14.img", "SILICIUM_UEFI-windows14.fd",
    "801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc",
    "c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b",
    "408a7a2bb00c932bbe7d78d9b2b6eb863d6317cd1fe1836122dea804e07200a2",
    "a995134cb7104d9d39de6f3b13e4e54fe098f96b63ea1fcdfa006d84fc188fd7",
    "1a789edc66446d1deee91579c170b56a7a2a0721e15bdc9ab65abf4eab20fe8c",
    "--check-only", "--dry-run", "MAKEFLAGS=-j2", "MODE-A",
    "SEC DEBUG/LOG", "0x48", "bash scripts/build-fd14.sh",
    "rc3", "rc2", "merged9", "embedded-fallback",
]


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None


def snap():
    return {
        "live": sha(LIVE_SCRIPT), "sec": sha(SEC_C),
        "fd14": sha(ROOT / "out/SILICIUM_UEFI-windows14.fd"),
        "img14": sha(ROOT / "out/Mu-a71-boot14-fd14.img"),
    }


def verify_text(stext, atext):
    fails = []
    for tok in SCRIPT_TOKENS:
        if tok not in stext:
            fails.append(f"builder missing token {tok!r}")
    for tok in AUDIT_TOKENS:
        if tok not in atext:
            fails.append(f"audit missing token {tok!r}")
    if sha(LIVE_SCRIPT) != LIVE_SHA:
        fails.append("live script sha != f047066b pin")
    return fails


def run(args):
    return subprocess.run(["nice", "-n", "10"] + args, cwd=ROOT,
                          capture_output=True, text=True, timeout=60)


def main():
    if not (BUILDER.exists() and AUDIT.exists() and LIVE_SCRIPT.exists()):
        print("RESULT BLOCKED (builder/audit/live script missing)")
        return 2
    stext = BUILDER.read_text(errors="ignore")
    atext = AUDIT.read_text(errors="ignore")
    seed = "--seed" in sys.argv
    before = snap()
    builder_before = sha(BUILDER)
    fails = []
    try:
        if seed:
            flipped = stext.replace("Mu-a71-boot14-fd14.img",
                                    "Mu-a71-boot14-fd14-seedflip.img")
            SCRATCH.mkdir(parents=True, exist_ok=True)
            seed_copy = SCRATCH / "build-fd14-seed.sh"
            seed_copy.write_text(flipped)
            if flipped == stext:
                fails.append("seed flip did not apply")
            else:
                fails += verify_text(seed_copy.read_text(errors="ignore"), atext)
            if sha(BUILDER) != builder_before:
                fails.append("production builder changed during seed")
        else:
            fails += verify_text(stext, atext)
            b = run(["bash", "-n", str(BUILDER)])
            print(f"bash_n_rc={b.returncode}")
            if b.returncode != 0:
                fails.append(f"bash -n rc={b.returncode}: {b.stderr.strip()}")
            d = run(["bash", str(BUILDER), "--dry-run"])
            print(f"dry_run_rc={d.returncode}")
            print(d.stdout.strip().splitlines()[-1] if d.stdout.strip() else "(no stdout)")
            if "STEP 6" not in d.stdout or "pack-bootimg.py" not in d.stdout:
                fails.append("dry-run output missing step/invocation tokens")
            if d.returncode == 2:
                if "MISSING" not in (d.stdout + d.stderr):
                    fails.append("dry-run rc2 without MISSING listing")
            elif d.returncode != 0:
                fails.append(f"dry-run rc={d.returncode}: {d.stderr.strip()[:200]}")
            c = run(["bash", str(BUILDER), "--check-only"])
            print(f"check_only_rc={c.returncode}")
            if c.returncode != 0 or "CHECK_ONLY_PASS" not in c.stdout:
                fails.append(f"check-only rc={c.returncode} out={c.stdout[-300:]!r} err={c.stderr[-300:]!r}")
            else:
                print("CHECK_ONLY_PASS seen in harness run")
        if snap() != before:
            fails.append(f"live/out state changed during test: {before} -> {snap()}")
        if sha(LIVE_SCRIPT) != LIVE_SHA:
            fails.append("live script sha drift at end")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        shutil.rmtree(SCRATCH_SPEC, ignore_errors=True)
    if seed:
        if fails:
            print(f"SEED FAIL as required ({len(fails)} failures):")
            for f in fails:
                print(f"  FAIL {f}")
            return 1
        print("SEED UNEXPECTEDLY PASSED")
        return 2
    if fails:
        print(f"FAIL ({len(fails)} failures):")
        for f in fails:
            print(f"  FAIL {f}")
        return 1
    print("PASS: bash -n ok, --dry-run rc0/rc2-with-listing, --check-only rc0 "
          "on copies, tokens, live+Mu+out unchanged")
    return 0


if __name__ == "__main__":
    sys.exit(main())
