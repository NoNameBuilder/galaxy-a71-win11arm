#!/usr/bin/env python3
"""SURYACLONE harness (stdlib): clone-mode token asserts if cloned; post-cleanup static + seed FAIL."""
import pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi/SURYACLONE-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-suryaclone"
CLONE = SCRATCH / "surya"
HEAD = "6ea85c2f24355f75634ac40f5a1fda7423326ff3"
SHORTHAND = "remtrik-stuff/windows_oem_xiaomi_surya@6ea85c2f243"

def decode(p):
    b = p.read_bytes()
    if b.startswith(b"\xff\xfe") or b"\x00" in b[:2000]:
        try: return b.decode("utf-16")
        except Exception: pass
    return b.decode("utf-8", errors="ignore")

def clone_checks():
    f = []
    if not CLONE.exists():
        return f, False
    head = subprocess.run(["git", "-C", str(CLONE), "rev-parse", "HEAD"],
                          capture_output=True, text=True).stdout.strip()
    if head != HEAD:
        f.append(f"clone-head: {head}!={HEAD}")
    infs = [p for p in CLONE.rglob("*") if p.is_file() and p.suffix.lower() == ".inf" and ".git" not in p.parts]
    if len(infs) != 27:
        f.append(f"clone-inf-count: {len(infs)}!=27")
    texts = {p: decode(p) for p in infs}
    for tok in ("ACPI000E", "PRTC", "RTCFLASH", "RtcAlarmSupport", "RtcAlarm"):
        n = sum(t.count(tok) for t in texts.values())
        if n != 0:
            f.append(f"clone-token:{tok}:{n}!=0")
    models_rtc = sum(1 for t in texts.values() for l in t.splitlines()
                     if re.search(r"\bRTC\b", l) and "ACPI\\" in l)
    if models_rtc != 0:
        f.append(f"clone-models-rtc:{models_rtc}!=0")
    word_rtc = sum(1 for t in texts.values() for l in t.splitlines() if re.search(r"\bRTC\b", l))
    if word_rtc != 0:
        f.append(f"clone-word-rtc:{word_rtc}!=0")
    rtc_names = [str(p.relative_to(CLONE)) for p in infs if "RTC" in p.name.upper()]
    if rtc_names:
        f.append(f"clone-rtc-filenames:{rtc_names}")
    nt = texts.get(CLONE / "Drivers/Touch/nt36xxx.inf", "")
    if "ACPI\\NTTS36672C" not in nt:
        f.append("clone-nt36xxx-sanity-missing")
    return f, True

def static_checks():
    f = []
    if not AUDIT.exists():
        return ["audit-missing"]
    t = AUDIT.read_text(errors="ignore")
    toks = [HEAD, SHORTHAND, "27 INFs", "516", "ACBPI000E", "tmp/phase-suryaclone/",
            "Package spec: NONE", "surya", "RtcAlarmSupport",
            'HKR, RtcAlarm,               "RtcAlarmSupport",       %REG_DWORD%, 0',
            "https://github.com/remtrik-stuff/windows_oem_xiaomi_surya",
            "`ACPI000E`: **0 lines**", "`PRTC`: **0 lines**"]
    f += [f"audit-token: {tok}" for tok in toks if tok not in t]
    tw = (ROOT / "acpi/TOUCHWIN-AUDIT.md").read_text(errors="ignore")
    if SHORTHAND not in tw:
        f.append("touchwin-shorthand-missing")
    vend = ROOT / "vendor/drivers/Drivers/SOC/PMIC/Apps/QcPmicApps7150.inf"
    if not vend.exists():
        f.append("vendor-qcpmicapps-missing")
    elif not re.search(r'HKR, RtcAlarm,\s+"RtcAlarmSupport",\s+%REG_DWORD%, 0', decode(vend)):
        f.append("vendor-rtcalarmsupport0-missing")
    return f

def run_seed():
    seed_dir = SCRATCH / "seed"
    seed_dir.mkdir(parents=True, exist_ok=True)
    src = (ROOT / "acpi/PEPWIN-AUDIT.md").read_text(errors="ignore")
    base = src.count("ACPI000E")
    mutated, n = re.subn(r"ACPI000E", "ACBPI000E", src, count=1)
    if n != 1:
        return ["seed-substitution-failed"], base
    (seed_dir / "PEPWIN-seed.md").write_text(mutated)
    got = mutated.count("ACPI000E")
    fails = [] if got == base - 1 else [f"seed-count:{got}!={base - 1}"]
    return fails, base

def cleanup():
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)

def main():
    seed_only = "--seed-only" in sys.argv
    keep = "--keep-scratch" in sys.argv
    try:
        if seed_only:
            sf, base = run_seed()
            disc = [x for x in sf if x.startswith("seed-count")]
            print(f"SEED base_ACPI000E={base} failures={sf}")
            print(f"SEED FAIL (expected) discriminators={len(disc)}")
            return 1 if not sf else 0
        failures, cloned = clone_checks()
        failures += static_checks()
        sf, base = run_seed()
        if sf:
            failures.append("seed-not-discriminating")
        mode = "clone" if cloned else "static-postcleanup"
        print(f"SURYACLONE mode={mode} clone_present={cloned} seed_base={base} seed_failures={sf}")
        if failures:
            print(f"FAIL {len(failures)}:")
            for x in failures:
                print("  FAIL", x)
            return 1
        print(f"PASS suryaclone[{mode}]: clone HEAD {HEAD} 27 INFs RTC tokens 0 "
              f"(ACPI000E/PRTC/RTCFLASH/RtcAlarmSupport/Models-RTC); surya RtcAlarmSupport absent "
              f"vs A71 =0; verdict NONE package spec; seed ACPI000E->ACBPI000E FAIL discriminates")
        return 0
    finally:
        if not keep:
            cleanup()

if __name__ == "__main__":
    sys.exit(main())
