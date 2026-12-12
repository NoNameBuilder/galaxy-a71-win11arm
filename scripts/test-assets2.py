#!/usr/bin/env python3
"""Live sha256/size asserts for 2 new boot imgs in out/ vs R08FD2/R11FD2 audits.

Stdlib only. Normal: PASS rc0. Per img: LIVE (sha+size assert vs pinned
R08FD2-AUDIT.md / R11FD2-AUDIT.md records) or ABSENT (missing file ->
ASSETS2-AUDIT.md `ABSENT-NOTE: <name>` token assert).
df-free: assert free > 2000000000 B (token; actual recorded in audit +
printed here). If free <= 2000000000, assert recorded-value token
`DF_RECORDED_BELOW_THRESHOLD` in ASSETS2-AUDIT.md instead (fallback
not triggered on the recorded run -- see audit).
Counts: total out/*.img == 13, literal size > 1533952 B count == 8
(6 boot imgs + 2 carriers), boot-only oversize == 6.
--seed: write tmp table with flipped sha prefixes, verify -> FAIL rc1.
Scratch only tmp/phase-assets2/ (seed table, self-cleaned).
"""
import argparse, hashlib, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS2-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets2"

EXPECTED = {
    "Mu-a71-boot-r08rev.img": (1564672, "7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb"),
    "Mu-a71-boot-r11rev.img": (1564672, "cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b"),
}
PROVEN_FIT = 1533952
DF_THRESHOLD = 2000000000
EXP_TOTAL = 13
EXP_OVERSIZE_ALL = 8    # literal >1533952 among all out/*.img (incl. 2 carriers)
EXP_OVERSIZE_BOOT = 6   # boot imgs only (excl. winpe/esp carriers)
CHECKS = 0
FAILS = []

def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok

def sha256_file(p):
    h = hashlib.sha256()
    with p.open("rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

def df_free_bytes():
    st = os.statvfs(ROOT)
    return st.f_bavail * st.f_frsize

def verify(table, audit_text):
    for name, (size, sha) in table.items():
        p = ROOT / "out" / name
        if p.is_file():
            live_sha, live_size = sha256_file(p), p.stat().st_size
            print(f"STATE {name}: LIVE size={live_size} sha256={live_sha} "
                  f"oversize_vs_boot10={live_size > PROVEN_FIT}")
            check(f"{name} sha256", live_sha == sha, f"live={live_sha} exp={sha}")
            check(f"{name} size", live_size == size, f"live={live_size} exp={size}")
        else:
            token = f"ABSENT-NOTE: {name}"
            print(f"STATE {name}: ABSENT (audit-note token assert instead)")
            check(f"{name} absent-audit-note", token in audit_text, f"missing {token!r} in ASSETS2-AUDIT.md")
    free = df_free_bytes()
    print(f"DF_FREE {free} threshold={DF_THRESHOLD}")
    if free > DF_THRESHOLD:
        check(f"df-free > {DF_THRESHOLD}", True)
    else:
        # Fallback per spec: below threshold, assert recorded-value token in audit.
        check("df-free > 2000000000 (fallback: recorded token)",
              "DF_RECORDED_BELOW_THRESHOLD" in audit_text,
              f"free={free} <= {DF_THRESHOLD} and no DF_RECORDED_BELOW_THRESHOLD token in audit")
    imgs = sorted((ROOT / "out").glob("*.img"))
    boot = [p for p in imgs if p.stat().st_size > PROVEN_FIT and "winpe" not in p.name and "esp-rehearsal" not in p.name]
    print(f"COUNTS total={len(imgs)} oversize_all={sum(p.stat().st_size > PROVEN_FIT for p in imgs)} oversize_boot={len(boot)}")
    check("total out/*.img == 13", len(imgs) == EXP_TOTAL, f"live={len(imgs)}")
    check("oversize_all (size>1533952) == 8", sum(p.stat().st_size > PROVEN_FIT for p in imgs) == EXP_OVERSIZE_ALL)
    check("oversize_boot == 6", len(boot) == EXP_OVERSIZE_BOOT)
    check("audit oversize footnote tokens",
          "margin uncomputable" in audit_text and "fit not claimed" in audit_text)

def flipped(sha):
    return ("1" if sha[0] == "0" else "0") + sha[1:]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.is_file() else ""
    check("ASSETS2-AUDIT.md present", AUDIT.is_file())
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        table_path = SCRATCH / "seed-table.txt"
        seeded = {n: (s, flipped(h)) for n, (s, h) in EXPECTED.items()}
        table_path.write_text("".join(f"{n}\t{s}\t{h}\n" for n, (s, h) in seeded.items()))
        print(f"SEED table={table_path} flipped sha prefixes (first char)")
        try:
            verify(seeded, audit_text)  # must FAIL on sha asserts
        finally:
            table_path.unlink(missing_ok=True)
            try:
                SCRATCH.rmdir()
            except OSError:
                pass
        print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS} seed rc1 expected={bool(FAILS)}")
        return 1 if FAILS else 0
    verify(EXPECTED, audit_text)
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS}")
    return 0 if not FAILS else 1

if __name__ == "__main__":
    sys.exit(main())
