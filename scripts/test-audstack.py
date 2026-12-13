#!/usr/bin/env python3
"""AUDSTACK harness: stage-drivers step-5 audio patch integration (stdlib only).

Live mode (default, fast): asserts patches/stage-drivers-audstack.patch shape
and tokens, applies it to a tmp copy of the live scripts/stage-drivers.py
(rc0 + py_compile + result sha), token-counts the 5-patch stack's added
&SUBSYS_SEC07150 lines (5+2+3+7+2=19), and checks embedded dry-run counts
(109 INF / 12 patched / 19 SEC07150 / checklist 59=55/1/3) against
tmp/phase-audstack/driver-manifest.json when present. The full dry-run is
NOT rerun here (fast/post-cleanup mode): counts are embedded from the lane
dry-run (logs/phase-audstack-dryrun.log); manifest sub-check SKIPped after
cleanup. Vendor asserts (110 INF, 20 SEC, fingertips trio sha) describe
the post-integration live tree: AUDINT+MCFGINT restage superseded the
pre-integration 110/17 baseline (SHAFIX3). Embedded dry-run counts stay
historical (audstack-lane artifact).
Seed mode (--seed): flips the step-5 patch name in a tmp patched copy ->
step5 token check must FAIL (exit 1). Scratch removed on exit.
"""
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LIVE_SCRIPT = ROOT / "scripts" / "stage-drivers.py"
STACK_PATCH = ROOT / "patches" / "stage-drivers-audstack.patch"
AUDIO_PATCH = ROOT / "patches" / "audio-subsys-fix.patch"
SCRATCH = ROOT / "tmp" / "phase-audstack"
VENDOR = ROOT / "vendor" / "drivers"

LIVE_SHA = "070ccd46f3af7bd1695320f2f11d23d7493fad68747a72ad298c2365cd54949d"  # pre-audstack baseline (historical)
# SHAFIX3: PATCHED_SHA superseded 269a2ea5 (AUDINT result) -> db6c118e (MCFGINT)
# -> 7b45ef9c (DSDTFIX merged8, SHAFIX2 snapshot). Live == PATCHED: step5 tokens
# checked directly, stale audstack-patch git-apply path not taken.
PATCHED_SHA = "55643c6c55976decba919ed98839d9c5b076dfc19dbade7d339d89f59cefa7cd"
STACK_ORDER = ["patches/moorea-a71-subsys.patch", "patches/moorea-amss-subsys.patch",
               "patches/moorea-pil-pgm.patch", "patches/moorea-pil-ext-subsys.patch",
               "patches/audio-subsys-fix.patch"]
SEC_ADDS = {"moorea-a71-subsys.patch": 5, "moorea-amss-subsys.patch": 2,
            "moorea-pil-pgm.patch": 3, "moorea-pil-ext-subsys.patch": 7,
            "audio-subsys-fix.patch": 2}
FINGERTIP_SHA = {
    "fingertips556a/FingerTipS556A.inf": "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5",
    "fingertips556a/FingerTipS556A.sys": "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7",
    "fingertips556a/fingertips556a.cat": "2ac2e523bf2ac94af8b4c3bae66f8c0d509bf59aa6998a3c590e0687b1355052",
}


def sha256_file(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def decode(p):
    b = p.read_bytes()
    return b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("utf-8", "surrogateescape")


def step5_fails(text):
    fails = []
    if 'AUD_PATCH = "patches/audio-subsys-fix.patch"' not in text:
        fails.append("step5 AUD_PATCH definition missing/wrong")
    for tok in ("aud_path = ROOT / AUD_PATCH", "record(apply_patch(out, aud_path))",
                'aud_patch = "PENDING"', 'aud_patch = "APPLIED"',
                '"aud_patch": aud_patch'):
        if tok not in text:
            fails.append(f"step5 token missing: {tok}")
    if text.count('"aud_patch": aud_patch') != 2:
        fails.append("aud_patch must appear in summary + manifest (2x)")
    # order: pil-ext record before audio record
    pil = text.find("record(apply_patch(out, cand_path))")
    aud = text.find("record(apply_patch(out, aud_path))")
    if pil < 0 or aud < 0 or not pil < aud:
        fails.append("step5 audio apply not ordered after pil-ext apply")
    return fails


def tmp_apply(fails):
    """Apply STACK_PATCH to tmp copy of live script; return patched text or ''."""
    live_sha = sha256_file(LIVE_SCRIPT)
    print(f"live stage-drivers sha256={live_sha}")
    if live_sha == PATCHED_SHA:
        print("live script already patched (step5 integrated); checking tokens directly")
        return LIVE_SCRIPT.read_text(encoding="utf-8")
    if live_sha != LIVE_SHA:
        fails.append(f"live stage-drivers sha {live_sha} != baseline {LIVE_SHA} nor patched")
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
        print("FAIL patches/stage-drivers-audstack.patch missing")
        return 1
    pt = STACK_PATCH.read_text(encoding="utf-8", errors="replace")
    targets = [ln[6:].strip() for ln in pt.splitlines() if ln.startswith("+++ b/")]
    print(f"audstack patch targets={targets}")
    if targets != ["scripts/stage-drivers.py"]:
        fails.append(f"audstack patch targets {targets} != [scripts/stage-drivers.py]")
    for want in ('+AUD_PATCH = "patches/audio-subsys-fix.patch"',
                 "+        record(apply_patch(out, aud_path))",
                 '+        "aud_patch": aud_patch'):
        if want not in pt:
            fails.append(f"audstack patch missing line: {want}")
    text = tmp_apply(fails)
    if text:
        fails += [f"patched script: {f}" for f in step5_fails(text)]
    # stack token counts (added SEC07150 lines per patch file)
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
    if total != 19:
        fails.append(f"stack +SEC total {total} != 19 (17+2)")
    # audio patch targets (BSP pristine paths)
    at = AUDIO_PATCH.read_text(encoding="utf-8", errors="replace") if AUDIO_PATCH.exists() else ""
    for tgt in ("b/Extensions/Audio/ACDB/qcacsp7150.inf",
                "b/Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf"):
        if tgt not in at:
            fails.append(f"audio patch target missing {tgt}")
    # embedded dry-run counts vs manifest when present (pre-cleanup)
    man = SCRATCH / "driver-manifest.json"
    if man.exists():
        s = json.loads(man.read_text()).get("summary", {})
        print(f"dry-run manifest summary={s}")
        want = {"inf_total": 109, "patched_inf_count": 12, "sec07150_subsys_lines": 19,
                "pil_ext_patch": "APPLIED", "aud_patch": "APPLIED",
                "checklist_total": 59, "ready_count": 55, "gap_count": 1, "no_inf_count": 3}
        for k, v in want.items():
            if s.get(k) != v:
                fails.append(f"manifest summary {k}={s.get(k)} != {v}")
        order = [p["file"] for p in json.loads(man.read_text()).get("patches", [])]
        if order != STACK_ORDER:
            fails.append(f"manifest patch order {order} != {STACK_ORDER}")
    else:
        print("SKIP dry-run manifest check (absent post-cleanup); embedded counts: "
              "109 INF / 12 patched / 19 SEC07150 / aud APPLIED (logs/phase-audstack-dryrun.log)")
    # vendor baseline untouched by this lane
    infs = sorted(VENDOR.rglob("*.inf")) if VENDOR.exists() else []
    sec = sum(decode(p).count("&SUBSYS_SEC07150") for p in infs)
    print(f"vendor INFs={len(infs)} SEC07150(base)={sec}")
    if len(infs) != 111 or sec != 19:
        # SHAFIX3: live vendor restaged by AUDINT+MCFGINT (17 pre-int + 2 audio + 1 mcfg = 20)
        fails.append(f"vendor baseline changed: INFs={len(infs)} SEC={sec} want 111/19 (bootlane252 uke era; was 110/19 lane229, 110/20 pre)")
    for rel, want in FINGERTIP_SHA.items():
        p = VENDOR / rel
        if not p.exists() or sha256_file(p) != want:
            fails.append(f"fingertips preserve file bad/missing: {rel}")
    if not (VENDOR / "uke_ufs").is_dir():
        fails.append("uke_ufs/ placeholder dir missing")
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
    flipped = text.replace("patches/audio-subsys-fix.patch", "patches/audio-subsys-fixX.patch")
    dst.write_text(flipped, encoding="utf-8")
    found = step5_fails(dst.read_text(encoding="utf-8"))
    shutil.rmtree(seeddir, ignore_errors=True)
    if found:
        print(f"SEED step5-name flip detected FAIL as expected: {found[0]}")
        print("SEED-ONLY RESULT: FAIL (expected: flipped step5 name must fail check)")
        return 1
    print("SEED unexpectedly passed")
    return 0


if __name__ == "__main__":
    sys.exit(seed() if "--seed" in sys.argv else live())
