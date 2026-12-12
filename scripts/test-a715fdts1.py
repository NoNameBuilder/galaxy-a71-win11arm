#!/usr/bin/env python3
"""A715FDTS1 harness: live re-grep (stdlib) of 18 DTSHUNT1 genuine-sm7150
files — CI substring counts per token, a715f/model lines, audit tokens.
--seed flips a token in a scratch copy -> FAIL rc1, scratch removed.
ponytail: raw substring counts (hex a71 noise in overlays) — pinned as-is."""
import os, shutil, sys

ROOT = "/home/signalss/galaxy-a71-win11arm"
AUDIT = os.path.join(ROOT, "A715FDTS1-AUDIT.md")
QCOM = "/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/"
SAMS = "/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/"
TOKENS = ["a715f", "a71", "galaxy", "samsung"]
# basename -> (size, a715f, a71, galaxy, samsung)
FILES = {
 ".sm7150-samsung-a71-uk01.dtb.dts.tmp": (133892, 1, 32, 2, 37),
 ".sm7150-samsung-a71.dtb.dts.tmp": (133460, 1, 29, 2, 33),
 "sm7150-samsung-a71-uk01.dts": (911, 1, 4, 1, 4),
 "sm7150-samsung-a71.dts": (59218, 2, 15, 3, 16),
 "sm7150.dtsi": (96217, 0, 5, 0, 2),
 "sm7150-sec-a71-eur-overlay-r00.dts": (422743, 0, 10, 0, 53),
 "sm7150-sec-a71-eur-overlay-r01.dts": (425114, 0, 10, 0, 67),
 "sm7150-sec-a71-eur-overlay-r02.dts": (433240, 0, 10, 0, 77),
 "sm7150-sec-a71-eur-overlay-r03.dts": (434062, 0, 10, 0, 77),
 "sm7150-sec-a71-eur-overlay-r04.dts": (449892, 0, 10, 0, 137),
 "sm7150-sec-a71-eur-overlay-r05.dts": (450080, 0, 10, 0, 137),
 "sm7150-sec-a71-eur-overlay-r06.dts": (454575, 0, 10, 0, 139),
 "sm7150-sec-a71-eur-overlay-r07.dts": (454763, 0, 10, 0, 139),
 "sm7150-sec-m51-eur-overlay-r00.dts": (458653, 0, 3, 0, 122),
 "sm7150-sec-m51-eur-overlay-r01.dts": (458935, 0, 3, 0, 122),
 "sm7150-sec-m51-eur-overlay-r02.dts": (497734, 0, 3, 0, 215),
 "sm7150-sec-m51-eur-overlay-r04.dts": (497976, 0, 3, 0, 215),
 "sm7150-sec-m51-eur-overlay-r05.dts": (498026, 0, 3, 0, 207),
}
TOTALS = (5, 180, 8, 1799)
# (basename, 1-based line, exact stripped content)
LINES = [
 ("sm7150-samsung-a71.dts", 3, '* Samsung Galaxy A71 (SM-A715F)'),
 ("sm7150-samsung-a71.dts", 26, 'model = "Samsung Galaxy A71 (SM-A715F)";'),
 ("sm7150-samsung-a71.dts", 27, 'compatible = "samsung,a71", "qcom,sm7150";'),
 ("sm7150-samsung-a71-uk01.dts", 3, '* Samsung Galaxy A71 (SM-A715F), board revisions r02/r03.'),
 (".sm7150-samsung-a71-uk01.dtb.dts.tmp", 4114, 'model = "Samsung Galaxy A71 (SM-A715F)";'),
 (".sm7150-samsung-a71-uk01.dtb.dts.tmp", 4115, 'compatible = "samsung,a71", "qcom,sm7150";'),
 (".sm7150-samsung-a71.dtb.dts.tmp", 4112, 'model = "Samsung Galaxy A71 (SM-A715F)";'),
 ("sm7150-sec-a71-eur-overlay-r07.dts", 4, 'model = "Samsung A71 PROJECT Rev0.7 (board-id,07)";'),
]
AUDIT_TOKENS = ["A715FDTS-CONTENT-FOUND", "sm7150-samsung-a715f.dts",
                'model = "Samsung Galaxy A71 (SM-A715F)";', "1799", "18/18"]

def path_of(name):
    return os.path.join(QCOM, name) if name in FILES and list(FILES).index(name) < 5 else os.path.join(SAMS, name)

def check(audit_path):
    fails = []
    def ok(cond, msg):
        print(("PASS " if cond else "FAIL ") + msg)
        if not cond: fails.append(msg)
    totals = [0, 0, 0, 0]; skipped = 0
    for name, (size, *counts) in FILES.items():
        p = path_of(name)
        ok(os.path.exists(p) and os.path.getsize(p) == size, f"exists+size {size} {name}")
        if not os.path.exists(p) or size > 2_000_000:
            skipped += 1; continue
        text = open(p, errors="replace").read().lower()
        got = tuple(text.count(t) for t in TOKENS)
        ok(got == tuple(counts), f"counts {name} {got} == {tuple(counts)}")
        for i in range(4): totals[i] += got[i]
    print(f"scanned={len(FILES)-skipped} skipped_gt2mb={skipped} totals={tuple(totals)}")
    ok(tuple(totals) == TOTALS, f"totals {TOTALS}")
    ok(skipped == 0, "skipped == 0")
    for name, ln, want in LINES:
        lines = open(path_of(name), errors="replace").read().splitlines()
        got = lines[ln-1].strip() if ln <= len(lines) else ""
        ok(got == want, f"line {name}:{ln}")
    ok(not os.path.exists(os.path.join(QCOM, "sm7150-samsung-a715f.dts")), "a715f filename absent in qcom")
    text = open(audit_path).read()
    for t in AUDIT_TOKENS: ok(t in text, f"audit token {t!r}")
    return fails

def main():
    if "--seed" in sys.argv:
        seed_dir = os.path.join(ROOT, "tmp/phase-a715fdts1/seed")
        os.makedirs(seed_dir, exist_ok=True)
        copy = os.path.join(seed_dir, "A715FDTS1-AUDIT.md")
        open(copy, "w").write(open(AUDIT).read().replace("A715FDTS-CONTENT-FOUND", "A715FDTS-CONTENT-FOUNX"))
        fails = check(copy)
        shutil.rmtree(os.path.join(ROOT, "tmp/phase-a715fdts1"), ignore_errors=True)
        print("seed scratch removed:", not os.path.exists(os.path.join(ROOT, "tmp/phase-a715fdts1")))
        print("SEED FAIL" if fails else "SEED UNEXPECTED PASS")
        return 1 if fails else 0
    fails = check(AUDIT)
    print("RESULT " + ("PASS" if not fails else f"FAIL n={len(fails)}"))
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
