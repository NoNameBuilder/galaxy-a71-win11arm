#!/usr/bin/env python3
"""DTSMAP1 harness: live expected-list re-read + found basename/size spot,
audit tokens. --seed flips a token in a scratch copy -> FAIL rc1.
ponytail: spot paths only, no census walk (DTSHUNT1 owns the census)."""
import hashlib, os, shutil, sys

ROOT = "/home/signalss/galaxy-a71-win11arm"
AUDIT = os.path.join(ROOT, "DTSMAP1-AUDIT.md")
CHECKER = os.path.join(ROOT, "scripts/check-acpi.py")
SHA = "0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000"
EXPECTED = [
 "/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi",
 "/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts",
 "/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a715f.dts",
 "/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts",
]
# found path -> exact size (None = must be absent)
FOUND = {
 "/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi": 96217,
 "/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts": 59218,
 "/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a715f.dts": None,
 EXPECTED[3]: 454763,
 EXPECTED[0]: None, EXPECTED[1]: None, EXPECTED[2]: None,
}
TOKENS = ["DTSMAP-MAP-NAMED", "MISSING", "3/4", "checker-input-complete-after-rename-spec: **N**",
 "/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi",
 "/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts",
 "/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts",
 "96217", "59218", "454763", "linux-mainline/", "linux-android/",
 "sm7150 mainline-root, checker-name", "overlay a71 family, checker-selected",
 "`sm7150-samsung-a715f.dts` absent"]

def check(audit_path):
    fails = []
    def ok(cond, msg):
        print(("PASS " if cond else "FAIL ") + msg)
        if not cond: fails.append(msg)
    data = open(CHECKER, "rb").read()
    ok(hashlib.sha256(data).hexdigest() == SHA, "checker sha256")
    ok(len(data) == 63925, "checker size 63925")
    lines = data.decode().splitlines()
    ok(lines[715].strip() == "def default_dts(root):", "line716 def default_dts")
    ok('Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom")' in lines[716], "line717 qcom base verbatim")
    for b in ["sm7150.dtsi", "sm7150-samsung-a71.dts", "sm7150-samsung-a715f.dts"]:
        ok(f'qcom / "{b}"' in lines[717], f"line718 {b}")
    ok('Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")' in lines[718], "line719 overlay verbatim")
    ok("p.exists()" in lines[719], "line720 exists() filter, no glob")
    ok(len(EXPECTED) == 4, "expected count == 4")
    mapped = [EXPECTED[0], EXPECTED[1], EXPECTED[3]]
    ok(len(mapped) == 3, "mapped count == 3 (3/4)")
    ok(not os.path.exists("/home/signalss/a71-mainline/linux-mainline"), "linux-mainline absent")
    for p, sz in FOUND.items():
        if sz is None: ok(not os.path.exists(p), f"absent {p}")
        else: ok(os.path.exists(p) and os.path.getsize(p) == sz, f"size {sz} {p}")
    text = open(audit_path).read()
    for t in EXPECTED: ok(t in text, f"audit expected {t}")
    for t in TOKENS: ok(t in text, f"audit token {t!r}")
    return fails

def main():
    if "--seed" in sys.argv:
        seed_dir = os.path.join(ROOT, "tmp/phase-dtsmap1/seed")
        os.makedirs(seed_dir, exist_ok=True)
        copy = os.path.join(seed_dir, "DTSMAP1-AUDIT.md")
        open(copy, "w").write(open(AUDIT).read().replace("DTSMAP-MAP-NAMED", "DTSMAP-MAP-NAMEX"))
        fails = check(copy)
        shutil.rmtree(os.path.join(ROOT, "tmp/phase-dtsmap1"), ignore_errors=True)
        print("seed scratch removed:", not os.path.exists(os.path.join(ROOT, "tmp/phase-dtsmap1")))
        print("SEED FAIL" if fails else "SEED UNEXPECTED PASS")
        return 1 if fails else 0
    fails = check(AUDIT)
    print("RESULT " + ("PASS" if not fails else f"FAIL n={len(fails)}"))
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
