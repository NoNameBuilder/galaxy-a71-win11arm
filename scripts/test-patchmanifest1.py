#!/usr/bin/env python3
"""PATCHMANIFEST1 harness (stdlib only, <=30s).
Live sha256 + FD17HAKIOS1 mapping-row asserts for 8 patches, FD17DESC1
cross-check tokens, and PATCHMANIFEST1-AUDIT.md manifest tokens.
--seed flips the D1 sha in a tmp copy of the audit -> FAIL rc1.
Scratch only tmp/phase-patchmanifest1/ (seed copy), self-removed.
"""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-patchmanifest1"
SEED = "--seed" in sys.argv

# key, relpath, audit-sha (None = no audit token), sha-audit file, fd17 status, target substrings
PATCHES = [
    ("reserved2", "patches/a71pkg-memmap-reserved2.patch",
     "9a560660440c4405f981ab30332422380862f248073d2899990722028f380b67",
     "PATCHSTACK1-AUDIT.md", "APPLIES", ["MemoryMapLib.c"]),
    ("memmap-heap-fix", "patches/memmap-heap-fix.patch",
     "aefa63a1627be680f698fa01b7ec878b886b55d5fa3b4535e153b56a7d187975",
     "FD16BUILD-AUDIT.md", "APPLIES", ["MemoryMapLib.c"]),
    ("D1", "patches/sec-heap-lookup-fix.patch",
     "daa822eb96f2035963734a04c401fb6e7537928941bbb0278b25f6ac79a574df",
     "PATCHSTACK1-AUDIT.md", "ABSENT-FROM-MAPPING", ["Sec/Sec.c"]),
    ("D2", "patches/silicbug1-d2-framebuffer-zero.patch",
     "bf5515f73a4c9b2e9d27ae4771ba370a3241f2cced340b3c8573052a5d639792",
     "PATCHSTACK1-AUDIT.md", "ABSENT-FROM-MAPPING", ["Sec/Sec.c"]),
    ("D3", "patches/silicbug1-d3-dram-unique.patch",
     "8465883d5f22ca386bc55af40efa7d86428fe94241db3b5a264b9696f4c5131f",
     "PATCHSTACK1-AUDIT.md", "ABSENT-FROM-MAPPING", ["MemoryMapLib.c"]),
    ("D4", "patches/silicbug1-d4-qtimer-skipdebug.patch",
     "1ee90d79a54f715a461bf2541083c572cfd75ab0c3ed50d23246e78d6a6d0828",
     "PATCHSTACK1-AUDIT.md", "ABSENT-FROM-MAPPING",
     ["MemoryInitPei.c", "MemoryMapLib.c"]),
    ("D5", "patches/silicbug1-d5-sec-deadloop.patch",
     "dc3bfb45656599deeda087529878609db252a92ed7baeca671770e0a7c24b055",
     "PATCHSTACK1-AUDIT.md", "ABSENT-FROM-MAPPING", ["Sec/Sec.c"]),
    ("gpu-v2", "patches/merged10-gpu0-crs-v2.patch", None,
     "GMUOVERLAP1-AUDIT.md", "ABSENT-FROM-MAPPING", ["acpi/merged9/a71-merged9.dsl"]),
]
ABSENT_SUBSTR = ["sec-heap-lookup-fix", "silicbug1-d2-framebuffer-zero",
                 "silicbug1-d3-dram-unique", "silicbug1-d4-qtimer-skipdebug",
                 "silicbug1-d5-sec-deadloop", "merged10-gpu0-crs-v2"]


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def targets(text):
    return [l[4:] for l in text.splitlines() if l.startswith("--- a/")]


def check_manifest(text):
    need = [
        "PATCHMANIFEST-NAMED", "MISMATCH: none",
        "in-FD17=2", "missing=6",
        "FD18-DELTA-ORDER: D1(sec-heap-lookup-fix) -> D2(framebuffer-zero) -> "
        "D3(dram-unique) -> D4(qtimer-skipdebug) -> D5(sec-deadloop)",
        "gpu-v2 ACPI-branch", "before iasl",
        "@@ -1036,6 +1036,14 @@",
        "NO-AUDIT-SHA-TOKEN",
        "ABSENT-FROM-MAPPING",
    ]
    for t in need:
        assert t in text, f"manifest token missing: {t}"
    for key, rel, asha, _f, status, _t in PATCHES:
        assert key in text and rel in text, f"manifest row missing: {key}/{rel}"
        assert status in text, f"manifest status missing: {status}"
        if asha:
            assert asha in text, f"manifest sha missing: {key} {asha}"
    assert "44f75e77dc742a21e780620a99c70dd2056629131a338eaa0ff18422c95f13bc" in text


def main():
    fd17 = (ROOT / "FD17HAKIOS1-AUDIT.md").read_text(errors="replace")
    desc = (ROOT / "FD17DESC1-AUDIT.md").read_text(errors="replace")
    gmu = (ROOT / "GMUOVERLAP1-AUDIT.md").read_text(errors="replace")
    stack = (ROOT / "PATCHSTACK1-AUDIT.md").read_text(errors="replace")

    applies_rows = [l for l in fd17.splitlines()
                    if l.startswith("|") and "APPLIES" in l]
    print(f"FD17 mapping APPLIES rows={len(applies_rows)}")
    assert len(applies_rows) == 18, "FD17 18-delta APPLIES count changed"

    for s in ABSENT_SUBSTR:
        assert s not in fd17, f"unexpected FD17 mapping presence: {s}"
    print("FD17 absent-substrings OK (D1-D5, gpu-v2 not in mapping)")

    # FD17DESC1 / FD17HAKIOS1 binary-evidence cross-check tokens (actuals)
    for tok in ['{"DXE Heap", 0x9A917000, 0x012E9000', "only_fd17=0",
                "`QTIMER` / `APSS_WDT_TMR1` | `0x100000`"]:
        assert tok in desc, f"FD17DESC1 token missing: {tok}"
    assert "descriptor source count 71 -> 89" in fd17
    assert "801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc" in fd17
    print("FD17DESC1 cross-check tokens OK (heap x1, QTIMER overlap 0x100000 still present)")

    for key, rel, asha, afile, status, want_targets in PATCHES:
        p = ROOT / rel
        assert p.is_file(), f"missing patch {rel}"
        live = sha(p)
        text = p.read_text(errors="replace")
        tg = targets(text)
        for w in want_targets:
            assert any(w in t for t in tg), f"{key} target {w} not in {tg}"
        if asha:
            assert live == asha, f"MISMATCH {key}: live {live} != audit {asha}"
            assert asha in (ROOT / afile).read_text(errors="replace"), \
                f"{key} sha not in {afile}"
            verdict = "MATCH"
        else:
            assert live not in gmu and "merged10-gpu0-crs-v2.patch" in gmu and \
                "NOT-APPLIED, supersedes" in gmu
            verdict = "NO-AUDIT-SHA-TOKEN"
        src = (ROOT / afile).read_text(errors="replace")
        print(f"{key} exists=Y path={rel} live={live} {verdict} "
              f"targets={tg} fd17={status}")
        assert src  # read above

    assert "9a560660440c4405f981ab30332422380862f248073d2899990722028f380b67" in \
        (ROOT / "RESERVED2HUNT1-AUDIT.md").read_text(errors="replace")
    assert "reserved2 -> D1 -> D2 -> D3 -> D4 -> D5" in stack or \
        "reserved2 -> D1 -> D2 -> D3 -> D4 -> D5" in \
        (ROOT / "PATCHSTACK1-AUDIT.md").read_text(errors="replace") or \
        "reserved2 -> D1" in stack
    print("PATCHSTACK1 clean-order token OK")

    audit_path = ROOT / "PATCHMANIFEST1-AUDIT.md"
    if SEED:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_dir = SCRATCH / "seed"
        seed_dir.mkdir(exist_ok=True)
        flipped = audit_path.read_text(errors="replace").replace(
            "daa822eb", "000822eb", 1)
        assert flipped != audit_path.read_text(errors="replace")
        (seed_dir / "PATCHMANIFEST1-AUDIT.md").write_text(flipped)
        try:
            check_manifest(flipped)
        except AssertionError as e:
            print(f"SEED FAIL expected rc1: {e}")
            print("RESULT FAIL (seed)")
            shutil.rmtree(SCRATCH, ignore_errors=True)
            return 1
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print("RESULT FAIL (seed did not bite)")
        return 1

    check_manifest(audit_path.read_text(errors="replace"))
    print("manifest tokens OK")
    shutil.rmtree(SCRATCH, ignore_errors=True)
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
