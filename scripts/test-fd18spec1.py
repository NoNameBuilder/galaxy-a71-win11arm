#!/usr/bin/env python3
"""FD18SPEC1 harness (stdlib only, <=30s).
Live sha256 + target asserts for 6 FD18 delta patches vs pinned tokens,
source-audit quote tokens, live flash-table count == 17, and
FD18SPEC1-AUDIT.md spec tokens. --seed flips D1 sha in a tmp copy -> FAIL rc1.
Scratch only tmp/phase-fd18spec1/ (seed copy), self-removed.
"""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-fd18spec1"
SEED = "--seed" in sys.argv

# key, relpath, pinned live sha256 (= PATCHMANIFEST1 token), target substrings, order
PATCHES = [
    ("D1", "patches/sec-heap-lookup-fix.patch",
     "daa822eb96f2035963734a04c401fb6e7537928941bbb0278b25f6ac79a574df",
     ["SiliciumPkg/Sec/Sec.c"], "1"),
    ("D2", "patches/silicbug1-d2-framebuffer-zero.patch",
     "bf5515f73a4c9b2e9d27ae4771ba370a3241f2cced340b3c8573052a5d639792",
     ["SiliciumPkg/Sec/Sec.c"], "2"),
    ("D3", "patches/silicbug1-d3-dram-unique.patch",
     "8465883d5f22ca386bc55af40efa7d86428fe94241db3b5a264b9696f4c5131f",
     ["MemoryMapLib/MemoryMapLib.c"], "3"),
    ("D4", "patches/silicbug1-d4-qtimer-skipdebug.patch",
     "1ee90d79a54f715a461bf2541083c572cfd75ab0c3ed50d23246e78d6a6d0828",
     ["MemoryInitPeiLib/MemoryInitPei.c", "MemoryMapLib/MemoryMapLib.c"], "4"),
    ("D5", "patches/silicbug1-d5-sec-deadloop.patch",
     "dc3bfb45656599deeda087529878609db252a92ed7baeca671770e0a7c24b055",
     ["SiliciumPkg/Sec/Sec.c"], "5"),
    ("gpu-v2", "patches/merged10-gpu0-crs-v2.patch",
     "44f75e77dc742a21e780620a99c70dd2056629131a338eaa0ff18422c95f13bc",
     ["acpi/merged9/a71-merged9.dsl"], "A1"),
]
BUILD_CMD = ("MAKEFLAGS=-j2 nice -n 10 ./unixnu build -j2 firmware "
             "--uefi ../uefi -D ../hakios-devices/a71")
HAKIOS_REV = "85f10e23b8185adf854df78f63a721a0012b6240"


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def targets(text):
    return [l[4:] for l in text.splitlines() if l.startswith("--- a/")]


def check_spec(text):
    need = [
        "FD18SPEC-READY",
        "FD18-DELTA-ORDER: D1(sec-heap-lookup-fix)",
        "patch --batch --fuzz=0 -p1",
        "reserved2 -> D1 -> D2 -> D3 -> D4 -> D5",
        "out/Mu-hakios-fd18.img",
        "Mu-hakios-fd18.img)",
        "entry 18",
        "74/0/38", "77/0/42",
        "T01-T07", "embedded_byte_equal_fd",
        "stride 72", "count 89",
        "G12", "Gate count: 12",
        BUILD_CMD,
        HAKIOS_REV,
        "iasl -vw 6035",
        "44f75e77dc742a21e780620a99c70dd2056629131a338eaa0ff18422c95f13bc",
    ]
    for t in need:
        assert t in text, f"spec token missing: {t}"
    for key, rel, psha, _t, order in PATCHES:
        assert rel in text and psha in text, f"spec row missing: {key} {rel} {psha}"
        assert f"| {order} " in text or f"| A1" in text, f"order token missing: {key}"


def main():
    stack = (ROOT / "PATCHSTACK1-AUDIT.md").read_text(errors="replace")
    gmu = (ROOT / "GMUOVERLAP1-AUDIT.md").read_text(errors="replace")
    fd17 = (ROOT / "FD17HAKIOS1-AUDIT.md").read_text(errors="replace")
    prep = (ROOT / "FD17PREP1-AUDIT.md").read_text(errors="replace")
    manifest = (ROOT / "PATCHMANIFEST1-AUDIT.md").read_text(errors="replace")

    # Source-audit quote tokens (actuals the spec rests on)
    assert "PATCHSTACK-APPLIES-CLEAN (reserved2 -> D1 -> D2 -> D3 -> D4 -> D5)" in stack
    assert "patch --batch --fuzz=0 -p1" in stack
    assert "checker 74/0/38" in gmu and "77/0/42 PASS" in gmu
    assert BUILD_CMD in fd17, "FD17HAKIOS1 build command token missing"
    assert "out/Mu-hakios-fd17.img" in fd17 and HAKIOS_REV in fd17
    assert "entries=17" in prep or "after 17" in prep
    assert "FD18-DELTA-ORDER: D1(sec-heap-lookup-fix)" in manifest
    print("source-audit tokens OK (PATCHSTACK1 clean order, GMU 74/0/38->77/0/42, FD17 build/pack/rev, FD17PREP1 entries=17)")

    # Live flash-table count: 17 now, FD18 spec entry is next number 18
    flash = (ROOT / "scripts/flash-a71-boot.sh").read_text(errors="replace")
    entries = re.findall(r'^\s*[A-Za-z0-9._-]+\.img\)\s+EXPECTED="[0-9a-f]{64}"', flash, re.M)
    print(f"flash-table live entries={len(entries)}")
    assert len(entries) == 17, f"flash entries changed: {len(entries)} != 17"
    assert "Mu-hakios-fd17.img" in flash and "Mu-hakios-fd18.img" not in flash

    # Live patch asserts vs pinned actuals (each sha also in PATCHMANIFEST1)
    for key, rel, psha, want_targets, order in PATCHES:
        p = ROOT / rel
        assert p.is_file(), f"missing patch {rel}"
        live = sha(p)
        assert live == psha, f"MISMATCH {key}: live {live} != pinned {psha}"
        assert psha in manifest, f"{key} sha not in PATCHMANIFEST1-AUDIT.md"
        tg = targets(p.read_text(errors="replace"))
        for w in want_targets:
            assert any(w in t for t in tg), f"{key} target {w} not in {tg}"
        print(f"{key} order={order} path={rel} live={live} MATCH targets={tg}")

    audit_path = ROOT / "FD18SPEC1-AUDIT.md"
    if SEED:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_dir = SCRATCH / "seed"
        seed_dir.mkdir(exist_ok=True)
        orig = audit_path.read_text(errors="replace")
        flipped = orig.replace("daa822eb", "000822eb", 1)
        assert flipped != orig
        (seed_dir / "FD18SPEC1-AUDIT.md").write_text(flipped)
        try:
            check_spec(flipped)
        except AssertionError as e:
            print(f"SEED FAIL expected rc1: {e}")
            print("RESULT FAIL (seed)")
            shutil.rmtree(SCRATCH, ignore_errors=True)
            return 1
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print("RESULT FAIL (seed did not bite)")
        return 1

    check_spec(audit_path.read_text(errors="replace"))
    print("spec tokens OK")
    shutil.rmtree(SCRATCH, ignore_errors=True)
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
