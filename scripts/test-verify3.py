#!/usr/bin/env python3
"""VERIFY3 harness (stdlib only): stage-drivers/vendor final loop close.

Asserts live sha db6c118e... (audio+mcfg integrated), all-three allowlist
tokens, vendor counts (110 INFs on disk = 109 staged + trio INF,
&SUBSYS_SEC07150 == 20), trio+uke hashes == TOUCHVENDOR/MCFGINT, real
--verify vs out/driver-manifest.json rc1 with exactly the 3 delta-INF
HASH-MISMATCHes (out manifest is pre-AUDINT/MCFGINT: patched 10, SEC 17;
MCFGINT tmp manifest was deleted in its cleanup), real --verify vs a
fresh tmp manifest built harness-side from current vendor staged INFs
rc0 PASS 109 (MCFGINT CLI form), validate.py drivers PASS / iso FAIL
sole, fixture tas+fingertips+uke stubs PASS all EXTRA-IGNORED,
unknown-extra FAIL, seed (uke entry reverted to 2-entry line) -> uke
fixture FAILs. Normal mode: seed is sub-check, overall PASS rc0.
--seed-only: seeded script expected to PASS uke fixture -> FAILs rc1.
Scratch tmp/phase-verify3/test recreated per run, removed on exit.
Fixtures/verify never modify vendor/drivers (read-only).
"""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "tmp" / "phase-verify3" / "test"
LIVE = ROOT / "scripts" / "stage-drivers.py"
VENDOR = ROOT / "vendor" / "drivers"
POST_SHA = "db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831"
FAILS = []

QCOM_INF = ("; fixture QCOM\n[Version]\nSignature=\"$Windows NT$\"\n"
            "[Standard.NT$ARCH$]\n%Dev% = Dev, ACPI\\QCOM00AB\n")
UKE_INF = ("; uke_ufs stub\n[Version]\nSignature=\"$Windows NT$\"\n"
           "CatalogFile = uke_ufs.cat\nPnpLockdown = 1\n"
           "Class = SCSIAdapter\n"
           "[Standard.NT$ARCH$.10.0...22000]\n"
           "%DeviceDesc% = uke_ufs, ACPI\\QCOM24A5\n")
TOUCH_INF = ("; fingertips556a stub\n[Version]\nSignature=\"$Windows NT$\"\n"
             "CatalogFile = FingerTipS556A.cat\n"
             "[Standard.NT$ARCH$.10.0...22000]\n"
             "%DeviceDesc% = FingerTipS556A, ACPI\\STFT556A\n")
TAS_INF = ("; tas256X_win stub\n[Version]\nSignature=\"$Windows NT$\"\n"
           "CatalogFile = tas256X_win.cat\n"
           "[Standard.NT$ARCH$.10.0...16299]\n"
           "%tas256X_win.DeviceDesc% = tas256X_win_Device, ACPI\\TAS256X\n")
UNKNOWN_INF = ("; unknown fixture\n[Version]\nSignature=\"$Windows NT$\"\n"
               "[Standard.NT$ARCH$]\n%Dev% = Dev, ACPI\\QCOM9999\n")

ALLOW_LINE = ('            if rel in ("tas256X_win/tas256X_win.inf", '
              '"fingertips556a/FingerTipS556A.inf", '
              '"uke_ufs/uke_ufs.inf"):\n')
OLD_LINE = ('            if rel in ("tas256X_win/tas256X_win.inf", '
            '"fingertips556a/FingerTipS556A.inf"):\n')
PRINT_LINE = 'allowlisted tas256X_win/fingertips556a/uke_ufs'
REL_TAS = "tas256X_win/tas256X_win.inf"
REL_TOUCH = "fingertips556a/FingerTipS556A.inf"
REL_UKE = "uke_ufs/uke_ufs.inf"

TRIO_SHA = {
    "fingertips556a/FingerTipS556A.inf":
        "9a13578d526205a1ea85c194dbd7b8af11926780264ffdf2a0e4e68626d536d9",
    "fingertips556a/FingerTipS556A.sys":
        "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7",
    "fingertips556a/fingertips556a.cat":
        "2ac2e523bf2ac94af8b4c3bae66f8c0d509bf59aa6998a3c590e0687b1355052",
}
UKE_SHA = "d045a3a25389eeddb06225e52251a7a51b1fe2badb45dd89f77d89aab24420d8"
DELTA_SHA_MISMATCH = (
    "Extensions/Audio/ACDB/qcacsp7150.inf",
    "Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf",
    "Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf",
)
DELTA_SEC = {
    DELTA_SHA_MISMATCH[0]: "ADSP\\VEN_QCOM&DEV_1424&SUBSYS_SEC07150",
    DELTA_SHA_MISMATCH[1]: "AUDD\\VEN_QCOM&DEV_142C&SUBSYS_SEC07150",
    DELTA_SHA_MISMATCH[2]: "ACPI\\VEN_QCOM&DEV_141E&SUBSYS_SEC07150",
}


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}", flush=True)
    if not ok:
        FAILS.append(name)
    return ok


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def decode(p):
    b = Path(p).read_bytes()
    return b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") \
        else b.decode("utf-8", "surrogateescape")


def vendor_infs():
    return sorted((p for p in VENDOR.rglob("*")
                   if p.is_file() and p.suffix.lower() == ".inf"),
                  key=lambda p: p.relative_to(VENDOR).as_posix())


def verify(script, tree, manifest, out_form=False, label=""):
    if out_form:  # exact MCFGINT CLI form: --verify --out DIR --manifest PATH
        cmd = [sys.executable, str(script), "--verify", "--out", str(tree),
               "--manifest", str(manifest)]
    else:
        cmd = [sys.executable, str(script), "--verify", str(tree),
               "--manifest", str(manifest)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = (r.stdout or "") + (r.stderr or "")
    print(f"+ rc={r.returncode} verify {label or tree}")
    for ln in out.splitlines():
        if ln.strip():
            print("  | " + ln)
    return r.returncode, out


def build_tree(tree, manifest, with_uke=False, with_touch=False,
               with_tas=False, with_unknown=False):
    if tree.exists():
        shutil.rmtree(tree)
    q = tree / "QcomPkg" / "qcomtest.inf"
    q.parent.mkdir(parents=True)
    q.write_text(QCOM_INF, encoding="utf-8")
    for flag, rel, text in ((with_uke, REL_UKE, UKE_INF),
                            (with_touch, REL_TOUCH, TOUCH_INF),
                            (with_tas, REL_TAS, TAS_INF)):
        if flag:
            p = tree / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
    if with_unknown:
        u = tree / "UnknownPkg" / "unknown.inf"
        u.parent.mkdir(parents=True)
        u.write_text(UNKNOWN_INF, encoding="utf-8")
    man = {"schema": 1, "infs": [{"path": "QcomPkg/qcomtest.inf",
                                   "size": q.stat().st_size,
                                   "sha256_after": sha(q)}]}
    manifest.parent.mkdir(parents=True, exist_ok=True)
    manifest.write_text(json.dumps(man, indent=2) + "\n", encoding="utf-8")


def build_fresh_manifest(manifest):
    """Manifest from current vendor staged INFs (excl. allowlisted trio)."""
    entries = []
    for p in vendor_infs():
        rel = p.relative_to(VENDOR).as_posix()
        if rel == REL_TOUCH:
            continue
        entries.append({"path": rel, "size": p.stat().st_size,
                        "sha256_after": sha(p)})
    manifest.parent.mkdir(parents=True, exist_ok=True)
    manifest.write_text(json.dumps({"schema": 1, "infs": entries},
                                   indent=2) + "\n", encoding="utf-8")
    return entries


def cleanup():
    shutil.rmtree(WORK, ignore_errors=True)
    try:
        WORK.parent.rmdir()
    except OSError:
        pass


def seed_script(text):
    seeded = WORK / "seeded-stage-drivers.py"
    seeded.parent.mkdir(parents=True, exist_ok=True)
    seeded.write_text(text.replace(ALLOW_LINE, OLD_LINE), encoding="utf-8")
    return seeded


def seed_only():
    try:
        text = LIVE.read_text(encoding="utf-8")
        assert ALLOW_LINE in text, "3-entry allowlist line not in live text"
        seeded = seed_script(text)
        tree, man = WORK / "tree", WORK / "manifest.json"
        build_tree(tree, man, with_uke=True)
        rc, out = verify(seeded, tree, man)
        assert rc == 0 and "VERIFY PASS" in out, \
            f"seeded verify rc={rc}, expected seeded PASS in seed-only mode"
        print("SEED-ONLY RESULT: PASS (unexpected)")
        return 0
    except AssertionError as e:
        print(f"SEED-ONLY RESULT: FAIL (expected: {e})")
        return 1
    finally:
        cleanup()


def main():
    if "--seed-only" in sys.argv[1:]:
        return seed_only()
    try:
        print(f"INFO verify3 work={WORK}")
        live_sha0 = sha(LIVE)
        text = LIVE.read_text(encoding="utf-8")
        check("live-sha-db6c118e", live_sha0 == POST_SHA, f"{live_sha0[:16]}...")
        check("live-tokens", all(t in text for t in (
            "HWID_RE", "--verify", "cmd_verify", "EXTRA", "EXTRA-IGNORED",
            PRINT_LINE, REL_TAS, REL_TOUCH, REL_UKE, "UKESTAGE",
            'AUD_PATCH = "patches/audio-subsys-fix.patch"',
            'MCFG_PATCH = "patches/mcfg-subsys-fix.patch"',
            '"aud_patch": aud_patch', '"mcfg_patch": mcfg_patch')),
            "allowlist + audio/mcfg integrated")
        check("live-step-order-audio-before-mcfg",
              0 <= text.find("aud_path") < text.find("mcfg_path"))
        check("live-allowlist-line", ALLOW_LINE in text, "3-entry line present")
        check("live-old-2entry-line-absent", OLD_LINE not in text)
        try:
            compile(text, str(LIVE), "exec")
            comp = True
        except SyntaxError:
            comp = False
        check("live-compiles", comp)

        # Vendor counts + trio/uke preservation (independent decode+hash).
        infs = vendor_infs()
        staged = [p for p in infs
                  if p.relative_to(VENDOR).as_posix() != REL_TOUCH]
        sec = sum(decode(p).count("&SUBSYS_SEC07150") for p in infs)
        check("vendor-inf-counts", len(infs) == 110 and len(staged) == 109,
              f"on_disk={len(infs)} staged={len(staged)} (110=109+trio)")
        check("vendor-sec07150-20", sec == 20, f"SEC07150={sec}")
        for rel, want in DELTA_SEC.items():
            p = VENDOR / rel
            lines = [ln.strip() for ln in decode(p).splitlines()
                     if "&SUBSYS_SEC07150" in ln] if p.is_file() else []
            check(f"delta-sec-{Path(rel).name}",
                  len(lines) == 1 and want in lines[0],
                  f"lines={len(lines)}")
        for rel, want in TRIO_SHA.items():
            p = VENDOR / rel
            check(f"trio-sha-{Path(rel).name}",
                  p.is_file() and sha(p) == want,
                  f"{sha(p)[:12]}..." if p.is_file() else "MISSING")
        uke_dir = VENDOR / "uke_ufs"
        uke_readme = uke_dir / "README-STAGING.txt"
        uke_files = sorted(p.name for p in uke_dir.iterdir()) \
            if uke_dir.is_dir() else []
        check("uke-placeholder-verbatim",
              uke_readme.is_file() and sha(uke_readme) == UKE_SHA
              and uke_files == ["README-STAGING.txt"],
              f"files={uke_files}")
        check("vendor-tas-absent-uke-no-inf",
              not (VENDOR / "tas256X_win").exists()
              and not any(p.suffix.lower() == ".inf"
                          for p in uke_dir.rglob("*") if p.is_file())
              if uke_dir.is_dir() else False)

        # Real vendor --verify vs out manifest (VERIFY2 CLI form).
        # out/driver-manifest.json predates AUDINT/MCFGINT (patched 10,
        # SEC 17), so rc1 with exactly the 3 delta HASH-MISMATCHes is
        # the expected truthful result; MCFGINT's own tmp manifest was
        # deleted with its scratch.
        rc, out = verify(LIVE, VENDOR, ROOT / "out" / "driver-manifest.json",
                         label="real vendor vs out/driver-manifest.json")
        check("real-verify-out-stale-3delta", rc == 1
              and "VERIFY FAIL: 3 mismatch(es)" in out
              and all(f"HASH-MISMATCH {r}" in out
                      for r in DELTA_SHA_MISMATCH), f"rc={rc}")
        check("real-verify-out-fingertips-ignored",
              f"EXTRA-IGNORED {REL_TOUCH}" in out)
        check("real-verify-out-no-bare-extra", "\n  EXTRA " not in out)

        # Real vendor --verify vs fresh tmp manifest (MCFGINT CLI form).
        WORK.mkdir(parents=True, exist_ok=True)
        fresh = WORK / "fresh-manifest.json"
        entries = build_fresh_manifest(fresh)
        check("fresh-manifest-109", len(entries) == 109,
              f"entries={len(entries)}")
        rc, out = verify(LIVE, VENDOR, fresh, out_form=True,
                         label="real vendor vs fresh tmp manifest")
        check("real-verify-fresh-pass-109", rc == 0
              and "VERIFY PASS: 109 INFs match" in out, f"rc={rc}")
        check("real-verify-fresh-fingertips-ignored",
              f"EXTRA-IGNORED {REL_TOUCH}" in out)
        check("real-verify-fresh-no-bare-extra", "\n  EXTRA " not in out)

        # validate.py tokens.
        proc = subprocess.run([sys.executable,
                               str(ROOT / "scripts" / "validate.py")],
                              cwd=ROOT, capture_output=True, text=True)
        vout = (proc.stdout or "") + (proc.stderr or "")
        print(vout.rstrip())
        check("validate-drivers-present-pass",
              "PASS  drivers-present" in vout and "110 INFs" in vout
              and "FAIL  drivers-present" not in vout,
              f"rc={proc.returncode} on_disk={len(infs)}")
        check("validate-iso-fail-sole",
              "FAIL  iso-present" in vout and proc.returncode == 1
              and "FAILURES: iso-present" in vout,
              f"rc={proc.returncode}")

        tree, man = WORK / "tree", WORK / "manifest.json"

        # Fixture: all three stubs -> PASS, each EXTRA-IGNORED quoted.
        build_tree(tree, man, with_uke=True, with_touch=True, with_tas=True)
        rc, out = verify(LIVE, tree, man, label="fixture all-three")
        check("fixture-all3-pass", rc == 0 and "VERIFY PASS" in out, f"rc={rc}")
        for rel in (REL_TAS, REL_TOUCH, REL_UKE):
            check(f"fixture-ignored-{rel.split('/')[0]}",
                  f"EXTRA-IGNORED {rel}" in out)
        check("fixture-all3-no-bare-extra", "\n  EXTRA " not in out)

        # Negative control: unknown extra -> FAIL EXTRA.
        build_tree(tree, man, with_uke=True, with_touch=True, with_tas=True,
                   with_unknown=True)
        rc, out = verify(LIVE, tree, man, label="control unknown-extra")
        check("control-unknown-extra-fails", rc == 1
              and "VERIFY FAIL" in out
              and "EXTRA UnknownPkg/unknown.inf" in out, f"rc={rc}")

        # Seed sub-check: uke entry reverted -> uke fixture FAILs.
        if ALLOW_LINE not in text:
            check("seed-line-found", False, "3-entry line not in live text")
        else:
            seeded = seed_script(text)
            seeded_text = seeded.read_text(encoding="utf-8")
            check("seed-uke-entry-removed",
                  ALLOW_LINE not in seeded_text and OLD_LINE in seeded_text)
            try:
                compile(seeded_text, str(seeded), "exec")
                scomp = True
            except SyntaxError:
                scomp = False
            check("seed-compiles", scomp)
            build_tree(tree, man, with_uke=True)
            rc, out = verify(seeded, tree, man, label="seeded uke fixture")
            check("seed-fixture-fails", rc == 1
                  and f"EXTRA {REL_UKE}" in out, f"rc={rc}")

        check("live-untouched", sha(LIVE) == live_sha0,
              f"{sha(LIVE)[:16]}...")
        print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
        return 1 if FAILS else 0
    finally:
        cleanup()


if __name__ == "__main__":
    sys.exit(main())
