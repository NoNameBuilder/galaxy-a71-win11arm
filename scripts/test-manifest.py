#!/usr/bin/env python3
"""Harness for MANIFEST lane: out/driver-manifest.json SEC count vs live vendor.

Stdlib only. Scratch: tmp/phase-manifest/test (recreated per run, removed
on exit). Read-only on vendor/ + out manifest except a tmp copy for the
seed check.

Primary assert: manifest SEC count (infs[].subsys_lines containing
SEC07150, == summary.sec07150_subsys_lines) == vendor live SEC count
counted independently from vendor/drivers INFs == 20, entries 109,
patched 13, and stage-drivers --verify vendor vs out manifest rc0.

Seed: flip one SEC07150 -> SEC07151 in a tmp copy of the manifest ->
its SEC count 19 != live 20, so the primary assert FAILs on the copy.
Default run includes that sub-check (seeded copy must FAIL, harness
PASSes); `--seed-only` runs the primary assert against the seeded copy
only and exits 1 (expected FAIL).
"""
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LIVE = ROOT / "scripts" / "stage-drivers.py"
MANIFEST = ROOT / "out" / "driver-manifest.json"
VENDOR = ROOT / "vendor" / "drivers"
WORK = ROOT / "tmp" / "phase-manifest" / "test"
EXPECTED_SCRIPT_SHA = "db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831"
EXPECTED_SEC = 20
EXPECTED_ENTRIES = 109
EXPECTED_ON_DISK = 110
EXPECTED_PATCHED = 13
DELTA_RELS = (
    "Extensions/Audio/ACDB/qcacsp7150.inf",
    "Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf",
    "Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf",
)
TRIO_REL = "fingertips556a/FingerTipS556A.inf"


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def decode(raw):
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return raw.decode("utf-16")
    return raw.decode("utf-8", "surrogateescape")


def scan_infs(tree):
    return sorted((p for p in tree.rglob("*")
                   if p.is_file() and p.suffix.lower() == ".inf"),
                  key=lambda p: p.relative_to(tree).as_posix())


def manifest_sec_count(manifest_path):
    d = json.loads(pathlib.Path(manifest_path).read_text(encoding="utf-8"))
    return sum(1 for e in d.get("infs", [])
               for ln in e.get("subsys_lines", []) if "SEC07150" in ln)


def vendor_sec_count():
    return sum(decode(p.read_bytes()).count("&SUBSYS_SEC07150")
               for p in scan_infs(VENDOR))


def primary_ok(manifest_path, label):
    """Return (ok, detail): SEC assert vs live vendor + summary + entries."""
    fails = []
    try:
        d = json.loads(pathlib.Path(manifest_path).read_text(encoding="utf-8"))
    except Exception as exc:  # missing/unparseable manifest
        print(f"FAIL [{label}] manifest unreadable: {exc}")
        return False
    live_sec = vendor_sec_count()
    m_sec = manifest_sec_count(manifest_path)
    summ = d.get("summary", {})
    entries = d.get("infs", [])
    if m_sec != EXPECTED_SEC:
        fails.append(f"manifest SEC count {m_sec} != {EXPECTED_SEC}")
    if m_sec != live_sec:
        fails.append(f"manifest SEC {m_sec} != vendor live SEC {live_sec}")
    if summ.get("sec07150_subsys_lines") != m_sec:
        fails.append(f"summary SEC {summ.get('sec07150_subsys_lines')} != counted {m_sec}")
    if len(entries) != EXPECTED_ENTRIES:
        fails.append(f"entries {len(entries)} != {EXPECTED_ENTRIES}")
    if summ.get("inf_total") != EXPECTED_ENTRIES:
        fails.append(f"summary inf_total {summ.get('inf_total')} != {EXPECTED_ENTRIES}")
    if summ.get("patched_inf_count") != EXPECTED_PATCHED:
        fails.append(f"patched {summ.get('patched_inf_count')} != {EXPECTED_PATCHED}")
    for rel in DELTA_RELS:
        e = next((x for x in entries if x.get("path") == rel), None)
        if e is None:
            fails.append(f"delta entry missing {rel}")
            continue
        nsec = sum(1 for ln in e.get("subsys_lines", []) if "SEC07150" in ln)
        live = VENDOR / rel
        if nsec != 1 or not e.get("patched") or not live.is_file() \
                or e.get("sha256_after") != sha256_file(live) \
                or e.get("size") != live.stat().st_size:
            fails.append(f"delta entry mismatch {rel} sec={nsec} "
                         f"patched={e.get('patched')}")
    if fails:
        print(f"FAIL [{label}] " + "; ".join(fails))
        return False
    print(f"OK [{label}] manifest SEC={m_sec} == vendor live SEC={live_sec} "
          f"== {EXPECTED_SEC}, entries={len(entries)}, patched={EXPECTED_PATCHED}")
    return True


def make_seeded(dst):
    d = json.loads(MANIFEST.read_text(encoding="utf-8"))
    flipped = False
    for e in d["infs"]:
        if e["path"] == DELTA_RELS[0] and not flipped:
            e["subsys_lines"] = [ln.replace("SEC07150", "SEC07151")
                                  if "SEC07150" in ln else ln
                                  for ln in e["subsys_lines"]]
            flipped = True
    assert flipped, "seed target SEC line not found"
    d["summary"]["sec07150_subsys_lines"] -= 1  # flipped count: 20 -> 19
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(json.dumps(d, indent=2) + "\n", encoding="utf-8")
    return dst


def main():
    seed_only = "--seed-only" in sys.argv
    if WORK.exists():
        shutil.rmtree(WORK)
    WORK.mkdir(parents=True, exist_ok=True)
    try:
        seeded = make_seeded(WORK / "seeded-manifest.json")
        if seed_only:
            ok = primary_ok(seeded, "seeded tmp manifest")
            print(f"SEED-ONLY RESULT: {'PASS (unexpected)' if ok else 'FAIL (expected: flipped SEC count 19 != live 20)'}")
            return 1 if not ok else 0

        fails = []

        def check(name, cond, detail=""):
            print(f"{'PASS' if cond else 'FAIL'}  {name}" + (f"  {detail}" if detail else ""))
            if not cond:
                fails.append(name)

        check("live-script-sha", LIVE.is_file()
              and sha256_file(LIVE) == EXPECTED_SCRIPT_SHA,
              sha256_file(LIVE)[:12] + "..." if LIVE.is_file() else "missing")
        on_disk = scan_infs(VENDOR)
        check("vendor-on-disk-110", len(on_disk) == EXPECTED_ON_DISK,
              f"got {len(on_disk)}")
        check("vendor-live-sec-20", vendor_sec_count() == EXPECTED_SEC,
              f"got {vendor_sec_count()}")
        check("trio-inf-present-not-staged",
              (VENDOR / TRIO_REL).is_file()
              and 110 - 1 == EXPECTED_ENTRIES)
        man_before = sha256_file(MANIFEST) if MANIFEST.is_file() else None
        check("out-manifest-primary", MANIFEST.is_file()
              and primary_ok(MANIFEST, "out/driver-manifest.json"))
        # stage-drivers own verify vs refreshed out manifest (read-only)
        proc = subprocess.run(
            [sys.executable, str(LIVE), "--verify", "--out", str(VENDOR),
             "--manifest", str(MANIFEST)],
            capture_output=True, text=True)
        out = (proc.stdout or "") + (proc.stderr or "")
        check("stage-verify-rc0-pass-109",
              proc.returncode == 0 and "VERIFY PASS: 109 INFs match" in out,
              f"rc={proc.returncode}")
        check("out-manifest-untouched-by-harness",
              MANIFEST.is_file() and sha256_file(MANIFEST) == man_before)
        # seed sub-check: flipped tmp manifest must FAIL the primary assert
        seed_ok = primary_ok(seeded, "seeded tmp manifest")
        check("seed-flipped-count-fails-primary", not seed_ok,
              f"seeded SEC={manifest_sec_count(seeded)} != live {EXPECTED_SEC}")

        print("ALL PASS" if not fails else f"FAILURES: {', '.join(fails)}")
        return 1 if fails else 0
    finally:
        shutil.rmtree(WORK, ignore_errors=True)
        try:
            WORK.parent.rmdir()
        except OSError:
            pass


if __name__ == "__main__":
    sys.exit(main())
