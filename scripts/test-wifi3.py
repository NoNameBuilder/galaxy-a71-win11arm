#!/usr/bin/env python3
"""WIFI3 harness: live re-hash cited census hits asserts audit tokens (sizes/shas actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-wifi3/ self-cleaned (all paths).
Seed: --seed flips staged WLANMDSP sha prefix in a tmp copy of WIFI3-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WIFI3-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-wifi3"
WLAN_DIR = ROOT / "vendor" / "drivers" / "Drivers" / "WLAN"
PRISTINE_WLAN = ROOT / "tmp" / "phase-drivers2" / "moorea-pristine" / "Drivers" / "WLAN"
HAKIOS_FW = pathlib.Path("/home/signalss/a71/hakios/userland/fw-wifi")
HITS = {  # path: (size, sha256) live actuals, WIFI3-AUDIT.md section 1 rows 1-6
    WLAN_DIR / "WLANMDSP.MBN": (3983056, "74a3040c1399b99abeed4b60e87af72682c3395f29fb1c2155e930d655bfcd8e"),
    PRISTINE_WLAN / "WLANMDSP.MBN": (3983056, "74a3040c1399b99abeed4b60e87af72682c3395f29fb1c2155e930d655bfcd8e"),
    HAKIOS_FW / "wlanmdsp.mbn": (3813376, "b31f58cadb9eed493a5f5450c5d7b0969656e8f7375d019ffe3a79b8ed41fdb2"),
    WLAN_DIR / "bdwlan.bin": (26328, "902d380c3a59f5af480d5e4f748a5b577dadcb99b602d27a54ddc88724fe8fd9"),
    PRISTINE_WLAN / "bdwlan.bin": (26328, "902d380c3a59f5af480d5e4f748a5b577dadcb99b602d27a54ddc88724fe8fd9"),
    HAKIOS_FW / "bdwlan.bin": (26328, "a82ac8190f8e7f7ca814b50a900005546a602d36978ec3bc1b4e2e1dc8d079ca"),
}
STAGED_SHA = HITS[WLAN_DIR / "WLANMDSP.MBN"][1]
TOKENS = ["WIFI3-GAP-NAMED", "WIFI3-SOURCE-NAMED", "NOT-ON-DISK", "UNPROVEN-VARIANT",
          "UNLOCATED", "POCO X5 Pro", "bdwlan30.bin", "regdb.bin"]
TOKENS += sorted({v[1] for v in HITS.values()})
FAILURES = []

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILURES.append(label)
    return cond

def cleanup():
    shutil.rmtree(SCRATCH, ignore_errors=True)

def audit_tokens_ok(text):
    return [t for t in TOKENS if t not in text]

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "WIFI3-AUDIT-seedbad.md"
            text = AUDIT.read_text(errors="ignore").replace(STAGED_SHA[:8], "00000000")
            flipped.write_text(text)
            miss = audit_tokens_ok(flipped.read_text(errors="ignore"))
            detected = bool(miss)
            print(f"SEED FLIP {STAGED_SHA[:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if detected else "PASS (UNEXPECTED, flip missed)"))
            return 1 if detected else 0

        for p, (sz, want) in HITS.items():
            ok = p.is_file() and p.stat().st_size == sz and sha(p) == want
            check(ok, f"hit {p} size={sz} sha256={want[:12]}")
        check(HITS[WLAN_DIR / "WLANMDSP.MBN"][1] == HITS[PRISTINE_WLAN / "WLANMDSP.MBN"][1]
              and HITS[WLAN_DIR / "bdwlan.bin"][1] == HITS[PRISTINE_WLAN / "bdwlan.bin"][1],
              "staged == moorea-pristine (both files)")
        check(HITS[WLAN_DIR / "WLANMDSP.MBN"][1] != HITS[HAKIOS_FW / "wlanmdsp.mbn"][1]
              and HITS[WLAN_DIR / "bdwlan.bin"][1] != HITS[HAKIOS_FW / "bdwlan.bin"][1],
              "staged != hakios stock (both files)")
        for nm in ("bdwlan30.bin", "regdb.bin"):
            check(not (WLAN_DIR / nm).is_file() and not (PRISTINE_WLAN / nm).is_file()
                  and not (HAKIOS_FW / nm).is_file(), f"{nm} absent staged+pristine+stock-fw-wifi (spot; full scope in census log)")

        audit = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
        miss = audit_tokens_ok(audit)
        check(not miss, f"WIFI3-AUDIT.md tokens present (missing={miss})")

        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)")
            return 1
        print("HARNESS_PASS")
        return 0
    finally:
        cleanup()

if __name__ == "__main__":
    sys.exit(main())
