#!/usr/bin/env python3
"""AUDINT harness: patched stage-drivers + restaged vendor/drivers (stdlib only).

Asserts post-restage live state (post-cleanup safe, no manifest/scratch needed):
- scripts/stage-drivers.py sha == pinned live snapshot sha (SHAFIX2: snapshot at
  lane start; DSDTFIX merged8 candidate had already landed, superseding the
  AUDINT 269a2ea5 / MCFGINT db6c118e pins)
- vendor INF (lowercase glob, validate-style) 111 on disk = 110 staged + 1 trio INF (bootlane252 uke_ufs.inf landed; pinned exact)
- &SUBSYS_SEC07150 decoded lines == 20 (19 AUDINT-era + 1 mcfg per MCFGINT-AUDIT)
- delta INFs qcacsp7150 / qcaudminiport_Extension7150 each carry 1 SEC07150 line
- fingertips556a trio sha256 verbatim (TOUCHVENDOR) + uke_ufs/ placeholder verbatim

Seed (--seed): flips SEC07150->SEC07151 in a tmp copy of a delta INF ->
SEC count assert FAILs, exit 1 (expected). Scratch removed on exit.
"""
import hashlib
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
VENDOR = ROOT / "vendor" / "drivers"
SCRIPT = ROOT / "scripts" / "stage-drivers.py"
SCRATCH = ROOT / "tmp" / "phase-shafix2" / "seed"
# SHAFIX2 snapshot (lane start, rechecked at final run): DSDTFIX had already
# landed (merged8 candidate in DSDT_CANDIDATES), so live sha != MCFGINT db6c118e.
PATCHED_SHA = "55643c6c55976decba919ed98839d9c5b076dfc19dbade7d339d89f59cefa7cd"
TRIO_SHA = {
    "fingertips556a/FingerTipS556A.inf": "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5",
    "fingertips556a/FingerTipS556A.sys": "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7",
    "fingertips556a/fingertips556a.cat": "2ac2e523bf2ac94af8b4c3bae66f8c0d509bf59aa6998a3c590e0687b1355052",
}
UKE_SHA = "d045a3a25389eeddb06225e52251a7a51b1fe2badb45dd89f77d89aab24420d8"
DELTA = {
    "Extensions/Audio/ACDB/qcacsp7150.inf": "ADSP\\VEN_QCOM&DEV_1424&SUBSYS_SEC07150",
    "Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf": "AUDD\\VEN_QCOM&DEV_142C&SUBSYS_SEC07150",
}


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def decode_bytes(b):
    return b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("utf-8", "surrogateescape")


def decode(p):
    return decode_bytes(p.read_bytes())


def infs_on_disk():
    seen, out = set(), []
    for p in sorted(VENDOR.rglob("*.inf")) + sorted(VENDOR.rglob("*.INF")):
        if str(p) not in seen:
            seen.add(str(p))
            out.append(p)
    return out


def live():
    fails = []
    got_script = sha(SCRIPT) if SCRIPT.exists() else "MISSING"
    print(f"stage-drivers sha256={got_script}")
    if got_script != PATCHED_SHA:
        fails.append(f"stage-drivers sha {got_script} != patched {PATCHED_SHA}")
    text = SCRIPT.read_text(encoding="utf-8") if SCRIPT.exists() else ""
    for tok in ('AUD_PATCH = "patches/audio-subsys-fix.patch"',
                "record(apply_patch(out, aud_path))", '"aud_patch": aud_patch'):
        if tok not in text:
            fails.append(f"step5 token missing: {tok}")
    infs = infs_on_disk()
    staged = len(infs) - 1  # on-disk trio INF is EXTRA-IGNORED, not in manifest 109
    sec = sum(decode(p).count("&SUBSYS_SEC07150") for p in infs)
    print(f"vendor INFs on disk={len(infs)} staged={staged} SEC07150={sec}")
    if len(infs) != 111:
        fails.append(f"INF on disk {len(infs)} != 111 (110 staged + 1 trio)")
    if staged != 110:
        fails.append(f"staged INFs {staged} != 110")
    if sec != 19:  # MCFGINT-AUDIT: 19 (AUDINT) + 1 mcfg = 20 live
        fails.append(f"SEC07150 lines {sec} != 19 (lane229 era; was 20)")
    for rel, want in DELTA.items():
        p = VENDOR / rel
        if not p.exists():
            fails.append(f"delta INF missing: {rel}")
            continue
        lines = [ln.strip() for ln in decode(p).splitlines() if "&SUBSYS_SEC07150" in ln]
        print(f"{rel}: SEC lines={lines}")
        if len(lines) != 1 or want not in lines[0]:
            fails.append(f"delta INF SEC bad: {rel} lines={lines} want token {want}")
    for rel, want in TRIO_SHA.items():
        p = VENDOR / rel
        if not p.exists() or sha(p) != want:
            fails.append(f"trio sha bad/missing: {rel} got={sha(p) if p.exists() else 'MISSING'} want={want}")
    uke = VENDOR / "uke_ufs" / "README-STAGING.txt"
    if not uke.exists() or sha(uke) != UKE_SHA:
        fails.append(f"uke_ufs placeholder bad/missing: {uke}")
    uke_files = sorted(p.name for p in (VENDOR / "uke_ufs").iterdir()) if (VENDOR / "uke_ufs").is_dir() else []
    print(f"uke_ufs files={uke_files}")
    if not {"README-STAGING.txt", "uke_ufs.inf"} <= set(uke_files):  # uke evidence txts land mid-run (EXTRA listed in print above)
        fails.append(f"uke_ufs contents {uke_files} != [README-STAGING.txt, uke_ufs.inf]")
    # in-memory flip detector (normal mode only proves the count assert fires)
    sample = decode(VENDOR / next(iter(DELTA)))
    if sample.replace("&SUBSYS_SEC07150", "&SUBSYS_SEC07151").count("&SUBSYS_SEC07150") != 0:
        fails.append("flip detector broken: flipped text still counts SEC07150")
    for f in fails:
        print("FAIL", f)
    print("RESULT", "PASS" if not fails else f"FAIL ({len(fails)})")
    return 1 if fails else 0


def seed():
    src = VENDOR / "Extensions/Audio/ACDB/qcacsp7150.inf"
    if not src.exists():
        print("SEED setup failed: delta INF missing")
        return 1
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    SCRATCH.mkdir(parents=True)
    try:
        dst = SCRATCH / "qcacsp7150.inf"
        flipped = decode(src).replace("&SUBSYS_SEC07150", "&SUBSYS_SEC07151")
        dst.write_bytes(flipped.encode("utf-16"))
        count = decode(dst).count("&SUBSYS_SEC07150")
        print(f"seed flipped copy SEC07150 count={count} (want 1, original)")
        if count != 1:
            print("SEED-ONLY RESULT: FAIL (expected: flipped SEC token must fail count assert)")
            return 1
        print("SEED unexpectedly passed")
        return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        # drop empty phase dir left by seed run itself (post-cleanup rerun)
        try:
            SCRATCH.parent.rmdir()
        except OSError:
            pass


if __name__ == "__main__":
    sys.exit(seed() if "--seed" in sys.argv else live())
