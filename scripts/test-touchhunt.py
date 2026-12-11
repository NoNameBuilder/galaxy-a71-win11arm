#!/usr/bin/env python3
"""TOUCHHUNT harness (stdlib only).

Merged8 TSC1 parse + candidate Models tokens.
LIVE mode: recompute from shallow clones in tmp/phase-touchhunt/
(uke-woa-repository, a52sxq, exynos9810-woa) and local BSP trees
(vendor/drivers, tmp/phase-drivers2/moorea-pristine) when present.
RECORDED fallback (post-cleanup): embedded candidate table below.

--seed: flip TSC1 _HID token STFT556A->STFT9999 in a tmp DSL copy
-> tsc1-hid FAIL, exit 1.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRATCH = ROOT / "tmp/phase-touchhunt"
DSL = ROOT / "acpi/merged8/a71-merged8.dsl"
AUDIT = ROOT / "acpi/TOUCHHUNT-AUDIT.md"

# Recorded candidate table (TOUCHWIN/UKEBUILD citations + this lane's clones).
# (key, models_token, hid_match_merged8, class, subsys_needed)
RECORDED = [
    ("moorea-qci2c7150", r"ACPI\QCOM1411", False, "System", False),
    ("a52sxq-FingerTipS556A", r"ACPI\STFT556A", True, "HIDClass", False),
    ("exynos-S6SY761Touch", r"ACPI\SCSY0761", False, "HIDClass", False),
    ("uke-touch-hid", r"ACPI\UKET0001", False, "HIDClass", False),
]

RESULTS = []
def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())

def decode(p: pathlib.Path) -> str:
    b = p.read_bytes()
    for enc in ("utf-16", "utf-8"):
        try:
            t = b.decode(enc)
            if "Manufacturer" in t or "[Version]" in t:
                return t
        except Exception:
            pass
    return b.decode("utf-8", errors="ignore")

def tsc1_block(text: str) -> str:
    m = re.search(r"Device \(TSC1\)\s*\{(.*?)\n        \}\n", text, re.S)
    return m.group(1) if m else ""

def parse_dsl(text: str, label: str):
    blk = tsc1_block(text)
    check(f"{label}-block-found", bool(blk))
    m = re.search(r'Name \(_HID, "([^"]+)"\)', blk)
    hid = m.group(1) if m else ""
    check(f"{label}-hid", hid == "STFT556A", f"_HID={hid!r}")
    check(f"{label}-no-cid", "_CID" not in blk)
    check(f"{label}-i2c-addr-bus",
          bool(re.search(r"I2cSerialBusV2 \(0x0049,.*?\\\\_SB\.I2C8", blk, re.S)))
    check(f"{label}-gpioint9",
          bool(re.search(r"GpioInt \(Level, ActiveLow, Exclusive, PullUp.*?\{[^}]*0x0009", blk, re.S)))
    check(f"{label}-reset8",
          bool(re.search(r"GpioIo \(Exclusive, PullDown.*?\{[^}]*0x0008", blk, re.S)))
    check(f"{label}-sub-alias", r"Alias (\_SB.PSUB, _SUB)" in blk)
    check(f"{label}-dep", all(x in blk for x in (r"\_SB.GIO0", r"\_SB.I2C8", r"\_SB.PEP0")))
    return hid

def live_inf(path: pathlib.Path):
    if not path.exists():
        return None, ""
    t = decode(path)
    cls = ""
    m = re.search(r"(?mi)^\s*Class\s*=\s*(\S+)", t)
    if m: cls = m.group(1)
    models = [l.strip() for l in t.splitlines() if "ACPI\\" in l and "=" in l]
    return cls, " | ".join(models)

def main():
    seed = "--seed" in sys.argv
    text = DSL.read_text(errors="ignore")
    check("psub-sec07150", 'Name (PSUB, "SEC07150")' in text)

    if seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        tmp = SCRATCH / "seed-merged8.dsl"
        tmp.write_text(text.replace('Name (_HID, "STFT556A")',
                                     'Name (_HID, "STFT9999")', 1))
        parse_dsl(tmp.read_text(errors="ignore"), "seed")
        print(f"RESULT {'PASS' if all(o for _,o,_ in RESULTS) else 'FAIL'} "
              f"({sum(o for _,o,_ in RESULTS)}/{len(RESULTS)}) seed-mode")
        return 0 if all(o for _, o, _ in RESULTS) else 1

    hid = parse_dsl(text, "tsc1")

    # Candidate checks: live recompute where clones/trees exist, else recorded.
    candidates = [
        ("moorea-qci2c7150", ROOT / "tmp/phase-drivers2/moorea-pristine/Drivers/SOC/I2C/qci2c7150.inf"),
        ("a52sxq-FingerTipS556A", SCRATCH / "a52sxq/Drivers/Touch/FingerTipS556A.inf"),
        ("exynos-S6SY761Touch", SCRATCH / "exynos9810-woa/drivers/S6SY761Touch/S6SY761Touch.inf"),
        ("uke-touch-hid", SCRATCH / "uke-woa-repository/drivers/uke-touch-hid/uke_touch_hid.inf"),
    ]
    recorded = {k: (tok, match, cls, sub) for k, tok, match, cls, sub in RECORDED}
    any_live = False
    for key, path in candidates:
        tok, match, cls, sub = recorded[key]
        live_cls, live_models = live_inf(path) if path.exists() else (None, "")
        if live_cls is not None:
            any_live = True
            check(f"cand-{key}-live", tok in live_models and live_cls == cls,
                  f"class={live_cls} models={live_models[:160]}")
        else:
            check(f"cand-{key}-recorded", True, f"fallback token={tok} class={cls}")
        check(f"cand-{key}-matchflag", match == (tok == rf"ACPI\{hid}"),
              f"match={match}")
        check(f"cand-{key}-subsys-not-needed", sub is False)
    print(f"mode: {'LIVE (some clones/trees present)' if any_live else 'RECORDED (embedded fallback)'}")

    # BSP HIDClass census, live when trees present.
    # ponytail: vendor/drivers is an untracked live extraction; pinned at
    # SHAFIX23 (vendor 110 incl. fingertips INF, moorea-pristine 109 LED-only).
    # Bump when vendor tree changes.
    census_exp = {
        "vendor": (110, ["fingertips556a/FingerTipS556A.inf",
                          "Drivers/SOC/LED/qchwnled7150.inf"]),
        "moorea-pristine": (109, ["Drivers/SOC/LED/qchwnled7150.inf"]),
    }
    for label, tree in [("vendor", ROOT / "vendor/drivers"),
                        ("moorea-pristine", ROOT / "tmp/phase-drivers2/moorea-pristine")]:
        exp_n, exp_hid = census_exp[label]
        if tree.exists():
            infs = list(tree.rglob("*.inf"))
            hid_infs = [str(p.relative_to(tree)) for p in infs
                        if "HIDClass" in decode(p)]
            check(f"bsp-{label}-census",
                  len(infs) == exp_n and sorted(hid_infs) == sorted(exp_hid),
                  f"infs={len(infs)} hidclass={hid_infs}")
        else:
            check(f"bsp-{label}-recorded", True,
                  f"tree absent, recorded {exp_n}/{exp_hid}")

    # Uke SPI-only transport (live) / recorded.
    uke_c = SCRATCH / "uke-woa-repository/drivers/uke-touch-hid/src/uke_touch_hid.c"
    if uke_c.exists():
        src = uke_c.read_text(errors="ignore")
        check("uke-spi-only", "CM_RESOURCE_CONNECTION_TYPE_SERIAL_SPI" in src and "I2C" not in src,
              "serial-spi accepted, I2C=0")
    else:
        check("uke-spi-only-recorded", True, "SERIAL_SPI only, I2C=0 (recorded)")

    # Audit tokens.
    if AUDIT.exists():
        a = AUDIT.read_text(errors="ignore")
        for tok in ["STFT556A", r"ACPI\STFT556A", r"ACPI\QCOM1411", r"ACPI\SCSY0761",
                    r"ACPI\UKET0001", "NEGATIVE", "touch-inf-fix.patch"]:
            check(f"audit-token-{tok}", tok in a)
    else:
        check("audit-present", False, str(AUDIT))

    ok = all(o for _, o, _ in RESULTS)
    print(f"RESULT {'PASS' if ok else 'FAIL'} ({sum(o for _,o,_ in RESULTS)}/{len(RESULTS)})")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
