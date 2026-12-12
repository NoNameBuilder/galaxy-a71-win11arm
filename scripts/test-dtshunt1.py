#!/usr/bin/env python3
"""DTSHUNT1 harness: live re-census (stdlib os.walk/name-match), checker
sha/lines spot, audit tokens. --seed flips a token in a scratch copy -> FAIL rc1.
ponytail: scanned-total not asserted (build artifacts churn); hit counts only."""
import hashlib, os, shutil, sys

ROOT = "/home/signalss/galaxy-a71-win11arm"
SCOPES = [ROOT, "/home/signalss/a71-mainline"]
AUDIT = os.path.join(ROOT, "DTSHUNT1-AUDIT.md")
CHECKER = os.path.join(ROOT, "scripts/check-acpi.py")
SHA = "0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000"
TOKENS = ["DTSHUNT-INPUTS-FOUND", "96217", "59218", "454763", "215229",
          "22 hits", "18 genuine sm7150", "linux-mainline", "`sm7150-samsung-a715f.dts` absent"]
# path -> exact size (None = must be absent)
SIZES = {
 "/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi": 96217,
 "/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts": 59218,
 "/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71-uk01.dts": 911,
 "/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a715f.dts": None,
 "/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi": None,
 "/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts": None,
 "/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a715f.dts": None,
 "/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts": 454763,
 "/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom/sdmmagpie.dtsi": 82174,
 "/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom/sdmmagpie-usb.dtsi": 13866,
 "/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom/sdmmagpie-camera.dtsi": 33029,
}

def census():
    hits = []
    for scope in SCOPES:
        for dirpath, dirnames, filenames in os.walk(scope):
            dirnames[:] = [d for d in dirnames if d != ".git"]
            for fn in filenames:
                low = fn.lower()
                if ".dts" in low and ("sm7150" in low or "a71" in low or "7150" in low):
                    hits.append(os.path.join(dirpath, fn))
    return sorted(hits)

def check(audit_path):
    fails = []
    def ok(cond, msg):
        print(("PASS " if cond else "FAIL ") + msg)
        if not cond: fails.append(msg)
    data = open(CHECKER, "rb").read()
    ok(hashlib.sha256(data).hexdigest() == SHA, "checker sha256")
    ok(len(data) == 63925, "checker size 63925")
    lines = data.decode().splitlines()
    seg = "\n".join(lines[715:720])  # lines 716-720
    for t in ["linux-mainline/arch/arm64/boot/dts/qcom", "sm7150.dtsi",
              "sm7150-samsung-a71.dts", "sm7150-samsung-a715f.dts",
              "sm7150-sec-a71-eur-overlay-r07.dts"]:
        ok(t in seg, f"checker 716-720 token {t}")
    ok(not os.path.exists("/home/signalss/a71-mainline/linux-mainline"), "linux-mainline absent")
    ok(os.path.isdir("/home/signalss/a71-mainline/linux-android"), "linux-android present")
    for p, sz in SIZES.items():
        if sz is None: ok(not os.path.exists(p), f"absent {p}")
        else: ok(os.path.exists(p) and os.path.getsize(p) == sz, f"size {sz} {p}")
    hits = census()
    sm = [h for h in hits if "sm7150" in os.path.basename(h).lower()]
    proj = [h for h in hits if h.startswith(ROOT + "/")]
    print(f"census hits={len(hits)} sm7150={len(sm)} project={len(proj)}")
    ok(len(hits) == 22, "hits == 22")
    ok(len(sm) == 18, "sm7150 hits == 18")
    ok(len(hits) - len(sm) == 4, "a71-substring-only == 4")
    ok(len(proj) == 0, "project hits == 0")
    text = open(audit_path).read()
    for t in TOKENS: ok(t in text, f"audit token {t!r}")
    return fails

def main():
    if "--seed" in sys.argv:
        seed_dir = os.path.join(ROOT, "tmp/phase-dtshunt1/seed")
        os.makedirs(seed_dir, exist_ok=True)
        copy = os.path.join(seed_dir, "DTSHUNT1-AUDIT.md")
        open(copy, "w").write(open(AUDIT).read().replace("DTSHUNT-INPUTS-FOUND", "DTSHUNT-INPUTS-FOUNX"))
        fails = check(copy)
        shutil.rmtree(os.path.join(ROOT, "tmp/phase-dtshunt1"), ignore_errors=True)
        ok = not os.path.exists(os.path.join(ROOT, "tmp/phase-dtshunt1"))
        print("seed scratch removed:", ok)
        print("SEED FAIL" if fails else "SEED UNEXPECTED PASS")
        return 1 if fails else 0
    fails = check(AUDIT)
    print("RESULT " + ("PASS" if not fails else f"FAIL n={len(fails)}"))
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
