#!/usr/bin/env python3
"""WIFI2 harness: live re-hash staged wifi FW asserts audit tokens (sizes/shas actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-wifi2/ self-cleaned (all paths).
Seed: --seed flips staged WLANMDSP sha prefix in a tmp copy of WIFI2-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WIFI2-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-wifi2"
WLAN_DIR = ROOT / "vendor" / "drivers" / "Drivers" / "WLAN"
PRISTINE_WLAN = ROOT / "tmp" / "phase-drivers2" / "moorea-pristine" / "Drivers" / "WLAN"
HAKIOS_FW = pathlib.Path("/home/signalss/a71/hakios/userland/fw-wifi")
STAGED = {  # name: (size, sha256) live actuals, WIFI2-AUDIT.md section 1
    "WLANMDSP.MBN": (3983056, "74a3040c1399b99abeed4b60e87af72682c3395f29fb1c2155e930d655bfcd8e"),
    "bdwlan.bin": (26328, "902d380c3a59f5af480d5e4f748a5b577dadcb99b602d27a54ddc88724fe8fd9"),
}
STOCK = {  # hakios fw-wifi, section 2 (lowercase names on disk)
    "wlanmdsp.mbn": (3813376, "b31f58cadb9eed493a5f5450c5d7b0969656e8f7375d019ffe3a79b8ed41fdb2"),
    "bdwlan.bin": (26328, "a82ac8190f8e7f7ca814b50a900005546a602d36978ec3bc1b4e2e1dc8d079ca"),
}
SYS_SHA = "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16"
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
    toks = ["WIFI2-GAP-NAMED", "bdwlan30.bin", "regdb.bin"]
    toks += [v[1] for v in STAGED.values()] + [v[1] for v in STOCK.values()] + [SYS_SHA]
    return [t for t in toks if t not in text]

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "WIFI2-AUDIT-seedbad.md"
            text = AUDIT.read_text(errors="ignore").replace(STAGED["WLANMDSP.MBN"][1][:8], "00000000")
            flipped.write_text(text)
            miss = audit_tokens_ok(flipped.read_text(errors="ignore"))
            detected = bool(miss)
            print(f"SEED FLIP {STAGED['WLANMDSP.MBN'][1][:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if detected else "PASS (UNEXPECTED, flip missed)"))
            return 1 if detected else 0

        for nm, (sz, want) in STAGED.items():
            for base, tag in ((WLAN_DIR, "staged"), (PRISTINE_WLAN, "pristine")):
                p = base / nm
                ok = p.is_file() and p.stat().st_size == sz and sha(p) == want
                check(ok, f"{tag} {nm} size={sz} sha256={want[:12]}")
        for nm, (sz, want) in STOCK.items():
            p = HAKIOS_FW / nm
            ok = p.is_file() and p.stat().st_size == sz and sha(p) == want
            check(ok, f"stock-hakios {nm} size={sz} sha256={want[:12]} (mismatch vs staged expected)")
        check(STAGED["WLANMDSP.MBN"][1] != STOCK["wlanmdsp.mbn"][1]
              and STAGED["bdwlan.bin"][1] != STOCK["bdwlan.bin"][1],
              "staged vs stock sha mismatch (both files)")
        for nm in ("bdwlan30.bin", "regdb.bin"):
            check(not (WLAN_DIR / nm).is_file() and not (PRISTINE_WLAN / nm).is_file()
                  and not (HAKIOS_FW / nm).is_file(), f"{nm} absent staged+pristine+stock-fw-wifi")
        check(not (ROOT / "vendor" / "firmware").exists(), "vendor/firmware/ absent live")
        check(not (ROOT / "tmp" / "phase-drivers2" / "staging").exists(),
              "stage-drivers output tmp/phase-drivers2/staging absent live")

        def dec_inf(p):
            raw = p.read_bytes()
            return raw.decode("utf-16", errors="ignore") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8", errors="ignore")
        wlan_inf = dec_inf(WLAN_DIR / "qcwlan7150.inf")
        check("Local,, %13%\\WLANMDSP.MBN" in wlan_inf and "bdwlanFiles" in wlan_inf
              and "bdwlan.bin" in wlan_inf and "bdwlan30" not in wlan_inf and "regdb" not in wlan_inf.lower(),
              "qcwlan7150.inf Local WLANMDSP + bdwlanFiles, no bdwlan30/regdb")
        sub_inf = dec_inf(ROOT / "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf")
        check("\\rfs\\msm\\mpss\\readonly\\firmware\\image\\wlanmdsp.mbn" in sub_inf and "WlanPathMapping" in sub_inf,
              "qcsubsys7150.inf WlanPathMapping remote wlanmdsp.mbn")

        raw = (WLAN_DIR / "qcwlan7150.sys").read_bytes()
        check(len(raw) == 2604808 and sha(WLAN_DIR / "qcwlan7150.sys") == SYS_SHA, "qcwlan7150.sys size+sha")
        check(raw.count(b"bdwlan30.bin") == 1 and raw.count(b"regdb") == 0
              and raw.count("%sbdwlan.b%s".encode("utf-16le")) == 1
              and raw.count("%sbdwlanu.b%s".encode("utf-16le")) == 1,
              "sys tokens: bdwlan30.bin x1, %sbdwlan.b%s x1, %sbdwlanu.b%s x1, regdb x0")

        audit = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
        miss = audit_tokens_ok(audit)
        check(not miss, f"WIFI2-AUDIT.md tokens present (missing={miss})")

        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)")
            return 1
        print("HARNESS_PASS")
        return 0
    finally:
        cleanup()

if __name__ == "__main__":
    sys.exit(main())
