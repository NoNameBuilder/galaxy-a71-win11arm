#!/usr/bin/env python3
"""A71DTSINC1 harness: live DTS head/includes + name-delta re-read (stdlib),
audit tokens. --seed flips token in scratch copy -> FAIL rc1, scratch removed.
ponytail: same-dir name-match spot only, no include-path/build resolution."""
import hashlib, os, shutil, sys
ROOT = "/home/signalss/galaxy-a71-win11arm"
AUDIT = os.path.join(ROOT, "A71DTSINC1-AUDIT.md")
DTS = "/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts"
DIR = os.path.dirname(DTS)
SIZE = 59218
SHA = "a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed"
HEAD40 = [
 '// SPDX-License-Identifier: GPL-2.0-only', '/*', ' * Samsung Galaxy A71 (SM-A715F)', ' *',
 ' * Hardware values are taken from the Samsung/LineageOS downstream A71 device',
 ' * tree (sm7150-sec-a71-eur-overlay-r06.dts, the overlay ABL applies on this',
 ' * unit: androidboot.dtbo_idx=6; r06/r07 content is identical) and the stock',
 ' * A71 boot image DTB.', ' */', '', '/dts-v1/;', '',
 '#include <dt-bindings/clock/qcom,rpmh.h>', '#include <dt-bindings/gpio/gpio.h>',
 '#include <dt-bindings/iio/qcom,spmi-vadc.h>', '#include <dt-bindings/input/linux-event-codes.h>',
 '#include <dt-bindings/leds/common.h>', '#include <dt-bindings/regulator/qcom,rpmh-regulator.h>',
 '#include <dt-bindings/usb/pd.h>', '#include <dt-bindings/sound/qcom,q6afe.h>',
 '#include <dt-bindings/sound/qcom,q6asm.h>', '#include <dt-bindings/thermal/thermal.h>',
 '#include "sm7150.dtsi"', '', '/ {',
 '\tmodel = "Samsung Galaxy A71 (SM-A715F)";', '\tcompatible = "samsung,a71", "qcom,sm7150";',
 '\tchassis-type = "handset";', '\t/* Stock root IDs (ABL/bootloader checks). */',
 '\tqcom,msm-id = <0x16d 0x00>;', '\tqcom,board-id = <0x00 0x00>;', '',
 '\t/* Label required for Samsung ABL ufdt overlay fixups (dtc -@ adds a',
 '\t * phandle here, which dtschema aliases.yaml rejects: the one known',
 '\t * dtbs_check error for this DTB; harmless at runtime). */', '\taliases: aliases {',
 '\t\tserial0 = &uart0;', '\t\t/* Stock adapter numbering: SE0/SE7/SE9 = i2c0/i2c1/i2c2. */',
 '\t\ti2c0 = &i2c0;', '\t\ti2c1 = &i2c7;',
]
# (lineno, target, same_dir_exists)
INCLUDES = [
 (13, "dt-bindings/clock/qcom,rpmh.h", False), (14, "dt-bindings/gpio/gpio.h", False),
 (15, "dt-bindings/iio/qcom,spmi-vadc.h", False), (16, "dt-bindings/input/linux-event-codes.h", False),
 (17, "dt-bindings/leds/common.h", False), (18, "dt-bindings/regulator/qcom,rpmh-regulator.h", False),
 (19, "dt-bindings/usb/pd.h", False), (20, "dt-bindings/sound/qcom,q6afe.h", False),
 (21, "dt-bindings/sound/qcom,q6asm.h", False), (22, "dt-bindings/thermal/thermal.h", False),
 (23, "sm7150.dtsi", True),
]
EXPECTED_NAME = "sm7150-samsung-a715f.dts"; FOUND_NAME = "sm7150-samsung-a71.dts"
TOKENS = ["A71DTSINC-HEAD-NAMED", SHA, "59218", DTS,
 'model = "Samsung Galaxy A71 (SM-A715F)";', 'compatible = "samsung,a71", "qcom,sm7150";',
 "* Samsung Galaxy A71 (SM-A715F)", '#include "sm7150.dtsi"',
 '#include <dt-bindings/clock/qcom,rpmh.h>', '#include <dt-bindings/thermal/thermal.h>',
 EXPECTED_NAME, FOUND_NAME,
 "/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a715f.dts",
 "common prefix", "2454", "no rename/copy executed"]
def check(audit_path):
    fails = []
    def ok(cond, msg):
        print(("PASS " if cond else "FAIL ") + msg)
        if not cond: fails.append(msg)
    ok(os.path.exists(DTS), "found exists")
    data = open(DTS, "rb").read() if os.path.exists(DTS) else b""
    ok(len(data) == SIZE, f"size {SIZE} got={len(data)}")
    ok(hashlib.sha256(data).hexdigest() == SHA, "sha256")
    lines = data.decode(errors="replace").splitlines()
    ok(len(lines) == 2454, f"total lines 2454 got={len(lines)}")
    ok(lines[:40] == HEAD40, "lines1-40 verbatim")
    ok(lines[2].strip() == "* Samsung Galaxy A71 (SM-A715F)", "line3 MATCH A715FDTS1")
    ok(lines[25].strip() == 'model = "Samsung Galaxy A71 (SM-A715F)";', "line26 model MATCH")
    ok(lines[26].strip() == 'compatible = "samsung,a71", "qcom,sm7150";', "line27 compatible MATCH")
    inc = [(i+1, l.strip()) for i, l in enumerate(lines) if "#include" in l]
    want_inc = [(n, f'#include <{t}>' if t.startswith("dt-bindings/") else f'#include "{t}"') for n, t, _ in INCLUDES]
    ok(inc == want_inc, f"includes count={len(inc)}==11 verbatim")
    names = set(os.listdir(DIR)) if os.path.isdir(DIR) else set()
    for n, t, exists in INCLUDES:
        ok((os.path.join(DIR, t) and t.split("/")[-1] in names) == exists and (os.path.exists(os.path.join(DIR, t)) == exists),
           f"same-dir line{n} {t} exists={exists}")
    ok(EXPECTED_NAME != FOUND_NAME and len(EXPECTED_NAME) == 24 and len(FOUND_NAME) == 22, "name-delta lens 24/22 not equal")
    ok(os.path.basename(DTS) == FOUND_NAME, "found basename verbatim")
    cp = 0
    for a, b in zip(EXPECTED_NAME, FOUND_NAME):
        if a != b: break
        cp += 1
    ok(cp == 18 and EXPECTED_NAME[18:] == "5f.dts" and FOUND_NAME[18:] == ".dts", "common prefix 18, first diff")
    ok(not os.path.exists(os.path.join(DIR, EXPECTED_NAME)), "expected a715f absent in found dir")
    text = open(audit_path).read()
    for t in TOKENS: ok(t in text, f"audit token {t!r}")
    return fails
def main():
    if "--seed" in sys.argv:
        seed_dir = os.path.join(ROOT, "tmp/phase-a71dtsinc1/seed"); os.makedirs(seed_dir, exist_ok=True)
        copy = os.path.join(seed_dir, "A71DTSINC1-AUDIT.md")
        open(copy, "w").write(open(AUDIT).read().replace("A71DTSINC-HEAD-NAMED", "A71DTSINC-HEAD-NAMEX"))
        fails = check(copy)
        shutil.rmtree(os.path.join(ROOT, "tmp/phase-a71dtsinc1"), ignore_errors=True)
        print("seed scratch removed:", not os.path.exists(os.path.join(ROOT, "tmp/phase-a71dtsinc1")))
        print("SEED FAIL" if fails else "SEED UNEXPECTED PASS"); return 1 if fails else 0
    fails = check(AUDIT); print("RESULT " + ("PASS" if not fails else f"FAIL n={len(fails)}")); return 1 if fails else 0
if __name__ == "__main__": sys.exit(main())
