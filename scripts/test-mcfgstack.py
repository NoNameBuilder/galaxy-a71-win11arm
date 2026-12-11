#!/usr/bin/env python3
"""MCFGSTACK harness: stage-drivers step-6 mcfg patch integration (stdlib only).

Live mode (default, fast): asserts patches/stage-drivers-mcfgstack.patch shape
and tokens vs post-audstack base sha 269a2ea5..., applies it to a tmp copy of
the live scripts/stage-drivers.py (rc0 + py_compile + result sha), token-counts
the 6-patch stack's added &SUBSYS_SEC07150 lines (5+2+3+7+2+1=20), and checks
embedded dry-run counts (109 INF / 13 patched / 20 SEC07150 / checklist 59=55/1/3)
against tmp/phase-mcfgstack/driver-manifest.json when present. Full dry-run NOT
rerun here (fast/post-cleanup mode): counts embedded from lane dry-run
(logs/phase-mcfgstack-dryrun.log); manifest sub-check SKIPped post-cleanup.
Vendor tree not asserted (sibling AUDINT lane actively restaging it): counts
printed informationally only.
Seed mode (--seed): flips step-6 name patches/mcfg-subsys-fix.patch ->
patches/mcfg-subsys-fixX.patch in a tmp patched copy -> step6 check must FAIL
(exit 1). Scratch (tmp/phase-mcfgstack/harness-apply, seed/) removed on exit.
"""
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LIVE_SCRIPT = ROOT / "scripts" / "stage-drivers.py"
STACK_PATCH = ROOT / "patches" / "stage-drivers-mcfgstack.patch"
MCFG_PATCH = ROOT / "patches" / "mcfg-subsys-fix.patch"
SCRATCH = ROOT / "tmp" / "phase-mcfgstack"
VENDOR = ROOT / "vendor" / "drivers"

BASE_SHA = "269a2ea556143ff50493ba3e0ae6bbf390a45f3eb24b89d1bf7046b4a8ed157a"
PATCHED_SHA = "db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831"
STACK_ORDER = ["patches/moorea-a71-subsys.patch", "patches/moorea-amss-subsys.patch",
               "patches/moorea-pil-pgm.patch", "patches/moorea-pil-ext-subsys.patch",
               "patches/audio-subsys-fix.patch", "patches/mcfg-subsys-fix.patch"]
SEC_ADDS = {"moorea-a71-subsys.patch": 5, "moorea-amss-subsys.patch": 2,
            "moorea-pil-pgm.patch": 3, "moorea-pil-ext-subsys.patch": 7,
            "audio-subsys-fix.patch": 2, "mcfg-subsys-fix.patch": 1}


def sha256_file(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def decode(p):
    b = p.read_bytes()
    return b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("utf-8", "surrogateescape")


def step6_fails(text):
    fails = []
    if 'MCFG_PATCH = "patches/mcfg-subsys-fix.patch"' not in text:
        fails.append("step6 MCFG_PATCH definition missing/wrong")
    for tok in ("mcfg_path = ROOT / MCFG_PATCH", "record(apply_patch(out, mcfg_path))",
                'mcfg_patch = "PENDING"', 'mcfg_patch = "APPLIED"',
                '"mcfg_patch": mcfg_patch'):
        if tok not in text:
            fails.append(f"step6 token missing: {tok}")
    if text.count('"mcfg_patch": mcfg_patch') != 2:
        fails.append("mcfg_patch must appear in summary + manifest (2x)")
    pil = text.find("record(apply_patch(out, cand_path))")
    aud = text.find("record(apply_patch(out, aud_path))")
    mcfg = text.find("record(apply_patch(out, mcfg_path))")
    if pil < 0 or aud < 0 or mcfg < 0 or not (pil < aud < mcfg):
        fails.append("step6 mcfg apply not ordered after pil-ext+audio applies")
    return fails


def tmp_apply(fails):
    """Apply STACK_PATCH to tmp copy of live (base) script; return patched text or ''."""
    live_sha = sha256_file(LIVE_SCRIPT)
    print(f"live stage-drivers sha256={live_sha}")
    if live_sha == PATCHED_SHA:
        print("live script already step6-patched; checking tokens directly")
        return LIVE_SCRIPT.read_text(encoding="utf-8")
    if live_sha != BASE_SHA:
        fails.append(f"live stage-drivers sha {live_sha} != base {BASE_SHA} nor patched {PATCHED_SHA}")
    work = SCRATCH / "harness-apply"
    if work.exists():
        shutil.rmtree(work)
    dest = work / "scripts" / "stage-drivers.py"
    dest.parent.mkdir(parents=True)
    shutil.copyfile(LIVE_SCRIPT, dest)
    proc = subprocess.run(["git", "apply", "--whitespace=nowarn", str(STACK_PATCH.resolve())],
                          cwd=work, capture_output=True, text=True)
    if proc.returncode != 0:
        fails.append(f"tmp git apply rc={proc.returncode}: {proc.stdout}{proc.stderr}")
        shutil.rmtree(work, ignore_errors=True)
        return ""
    print("tmp git apply rc=0")
    comp = subprocess.run([sys.executable, "-m", "py_compile", str(dest)],
                          capture_output=True, text=True)
    if comp.returncode != 0:
        fails.append(f"tmp py_compile rc={comp.returncode}: {comp.stderr}")
    else:
        print("tmp py_compile rc=0")
    got = sha256_file(dest)
    print(f"patched tmp sha256={got}")
    if got != PATCHED_SHA:
        fails.append(f"patched tmp sha {got} != expected {PATCHED_SHA}")
    text = dest.read_text(encoding="utf-8")
    shutil.rmtree(work, ignore_errors=True)
    return text


def live():
    fails = []
    if not STACK_PATCH.exists():
        print("FAIL patches/stage-drivers-mcfgstack.patch missing")
        return 1
    pt = STACK_PATCH.read_text(encoding="utf-8", errors="replace")
    targets = [ln[6:].strip() for ln in pt.splitlines() if ln.startswith("+++ b/")]
    print(f"mcfgstack patch targets={targets}")
    if targets != ["scripts/stage-drivers.py"]:
        fails.append(f"mcfgstack patch targets {targets} != [scripts/stage-drivers.py]")
    for want in ('+MCFG_PATCH = "patches/mcfg-subsys-fix.patch"',
                 "+        record(apply_patch(out, mcfg_path))",
                 '+        "mcfg_patch": mcfg_patch'):
        if want not in pt:
            fails.append(f"mcfgstack patch missing line: {want}")
    text = tmp_apply(fails)
    if text:
        fails += [f"patched script: {f}" for f in step6_fails(text)]
    total = 0
    for name, want in SEC_ADDS.items():
        p = ROOT / "patches" / name
        if not p.exists():
            fails.append(f"stack patch missing: {name}")
            continue
        lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
        adds = [ln for ln in lines if ln.startswith("+") and not ln.startswith("+++")
                and "&SUBSYS_SEC07150" in ln]
        total += len(adds)
        print(f"{name}: +SEC07150 lines={len(adds)} want={want}")
        if len(adds) != want:
            fails.append(f"{name} +SEC lines {len(adds)} != {want}")
    if total != 20:
        fails.append(f"stack +SEC total {total} != 20 (19+1)")
    mt = MCFG_PATCH.read_text(encoding="utf-8", errors="replace") if MCFG_PATCH.exists() else ""
    mtargets = [ln[6:].strip() for ln in mt.splitlines() if ln.startswith("+++ b/")]
    print(f"mcfg patch targets={mtargets}")
    if mtargets != ["Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf"]:
        fails.append(f"mcfg patch targets {mtargets} wrong")
    man = SCRATCH / "driver-manifest.json"
    if man.exists():
        data = json.loads(man.read_text())
        s = data.get("summary", {})
        print(f"dry-run manifest summary={s}")
        want = {"inf_total": 109, "patched_inf_count": 13, "sec07150_subsys_lines": 20,
                "pil_ext_patch": "APPLIED", "aud_patch": "APPLIED", "mcfg_patch": "APPLIED",
                "checklist_total": 59, "ready_count": 55, "gap_count": 1, "no_inf_count": 3}
        for k, v in want.items():
            if s.get(k) != v:
                fails.append(f"manifest summary {k}={s.get(k)} != {v}")
        order = [p["file"] for p in data.get("patches", [])]
        if order != STACK_ORDER:
            fails.append(f"manifest patch order {order} != {STACK_ORDER}")
    else:
        print("SKIP dry-run manifest check (absent post-cleanup); embedded counts: "
              "109 INF / 13 patched / 20 SEC07150 / mcfg APPLIED (logs/phase-mcfgstack-dryrun.log)")
    # Informational only: sibling AUDINT lane owns/restages vendor tree.
    if VENDOR.exists():
        infs = sorted(VENDOR.rglob("*.inf"))
        sec = sum(decode(p).count("&SUBSYS_SEC07150") for p in infs)
        print(f"vendor (informational, AUDINT-active) INFs={len(infs)} SEC07150={sec}")
    else:
        print("vendor (informational) absent at check time (AUDINT restage in progress?)")
    for f in fails:
        print("FAIL", f)
    print("RESULT", "PASS" if not fails else f"FAIL ({len(fails)})")
    return 1 if fails else 0


def seed():
    fails = []
    text = tmp_apply(fails)
    if not text:
        print("SEED setup failed (tmp apply)")
        return 1
    seeddir = SCRATCH / "seed"
    if seeddir.exists():
        shutil.rmtree(seeddir)
    dst = seeddir / "scripts" / "stage-drivers.py"
    dst.parent.mkdir(parents=True)
    flipped = text.replace("patches/mcfg-subsys-fix.patch", "patches/mcfg-subsys-fixX.patch")
    dst.write_text(flipped, encoding="utf-8")
    found = step6_fails(dst.read_text(encoding="utf-8"))
    shutil.rmtree(seeddir, ignore_errors=True)
    if found:
        print(f"SEED step6-name flip detected FAIL as expected: {found[0]}")
        print("SEED-ONLY RESULT: FAIL (expected: flipped step6 name must fail check)")
        return 1
    print("SEED unexpectedly passed")
    return 0


if __name__ == "__main__":
    sys.exit(seed() if "--seed" in sys.argv else live())
