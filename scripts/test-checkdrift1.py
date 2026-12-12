#!/usr/bin/env python3
"""CHECKDRIFT1 harness: stdlib text re-reads only (no checker/iasl run).
Asserts live checker sha/size/lines, script count lines, absent linux-mainline
tree, FD18BUILD1/FD18SPEC1/GMUOVERLAP1 tokens, and category arithmetic
recomputed from stored checker logs. --seed flips warn=255 in a scratch
audit copy (tmp/phase-checkdrift1/seed/) -> token FAIL rc1; scratch removed."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-checkdrift1"
fails = []

def chk(name, cond):
    print(("ok  " if cond else "FAIL") + f" {name}")
    if not cond:
        fails.append(name)

def text(p):
    return pathlib.Path(p).read_text(errors="ignore")

def cats(logpath):
    c = {}
    for l in text(logpath).splitlines():
        m = re.match(r"(PASS|FAIL|WARN) (\S+)", l)
        if m:
            c.setdefault(m.group(2), {})[m.group(1)] = c.setdefault(m.group(2), {}).get(m.group(1), 0) + 1
    return c

def run(audit_path, label):
    global fails
    fails = []
    script = ROOT / "scripts/check-acpi.py"
    b = script.read_bytes()
    lines = b.decode(errors="ignore").splitlines()
    chk("checker sha256", hashlib.sha256(b).hexdigest() == "0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000")
    chk("checker size 63925", len(b) == 63925)
    chk("checker lines 1368", len(lines) == 1368)
    chk("counts line56", lines[55].strip() == 'counts = {"PASS": 0, "FAIL": 0, "WARN": 0}')
    chk("emit lines59-61", "counts[status] += 1" in lines[59] and 'f"{status} {check} {msg}"' in lines[60])
    chk("default_dts exists-filter 716-720",
        'Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom")' in lines[716]
        and "return [str(p) for p in cands if p.exists()]" in lines[719])
    chk("SUMMARY line1355", "SUMMARY pass={counts['PASS']} fail={counts['FAIL']} warn={counts['WARN']}" in lines[1354])
    chk("rc rule 1356-1358", 'bad = counts["FAIL"] > 0 or (args.strict and counts["WARN"] > 0)' in lines[1355]
        and "return 1 if bad else 0" in lines[1357])
    chk("linux-mainline absent", not pathlib.Path("/home/signalss/a71-mainline/linux-mainline").exists())
    chk("linux-android overlay present",
        pathlib.Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts").exists())

    fb = text(ROOT / "FD18BUILD1-AUDIT.md")
    chk("FD18BUILD1 patched actual", "SUMMARY pass=16 fail=0 warn=255" in fb and "checker_rc=0" in fb)
    chk("FD18BUILD1 baseline actual", "SUMMARY pass=16 fail=0 warn=247" in fb)
    chk("FD18BUILD1 patched dsl sha", "92f0bd22941d82b1e6e20f59ace960b432609541d88c1961c02658ec7298abd4" in fb)
    chk("FD18BUILD1 +8 delta note", "delta is +8 warn" in fb)
    fs = text(ROOT / "FD18SPEC1-AUDIT.md")
    chk("FD18SPEC1 G5 derivation", "74/0/38" in fs and "77/0/42" in fs and "check-acpi.py <patched scratch DSL>" in fs)
    gm = text(ROOT / "GMUOVERLAP1-AUDIT.md")
    chk("GMUOVERLAP1 baseline+v2", "Baseline merged9" in gm and "77/0/42 PASS" in gm)
    m9 = text(ROOT / "MERGED9-AUDIT.md")
    chk("MERGED9 74/0/38 origin", "SUMMARY pass=74 fail=0 warn=38" in m9)
    pp = text(ROOT / "patches/merged10-gpu0-crs-v2.patch")
    chk("gpu-v2 patch +8 lines (7 mem + 1 irq)",
        sum(1 for l in pp.splitlines() if l.startswith("+") and not l.startswith("+++")) == 8
        and "0x0000014C" in pp and "0x05060000, 0x0002D000" in pp)

    # Stored-log category arithmetic (actuals).
    new_b = cats(ROOT / "logs/phase-fd18build1-checker-baseline.log")
    new_p = cats(ROOT / "logs/phase-fd18build1-checker.log")
    old_b = cats(ROOT / "logs/phase-merged9-checker.log")
    old_v = cats(ROOT / "logs/phase-gmuoverlap1-v2.log")
    chk("FD18 logs SUMMARYs", "SUMMARY pass=16 fail=0 warn=247" in text(ROOT / "logs/phase-fd18build1-checker-baseline.log")
        and "SUMMARY pass=16 fail=0 warn=255" in text(ROOT / "logs/phase-fd18build1-checker.log"))
    chk("patched-baseline: addr-unmatched +7", new_p["addr-unmatched"]["WARN"] - new_b["addr-unmatched"]["WARN"] == 7)
    chk("patched-baseline: irq-unmatched +1", new_p["irq-unmatched"]["WARN"] - new_b["irq-unmatched"]["WARN"] == 1)
    chk("old->new baseline pass -58", sum(v.get("PASS", 0) for v in new_b.values()) - sum(v.get("PASS", 0) for v in old_b.values()) == -58)
    chk("old->new baseline warn +209", sum(v.get("WARN", 0) for v in new_b.values()) - sum(v.get("WARN", 0) for v in old_b.values()) == 209)
    chk("old gpu-v2 delta +3/+4", sum(v.get("PASS", 0) for v in old_v.values()) - sum(v.get("PASS", 0) for v in old_b.values()) == 3
        and sum(v.get("WARN", 0) for v in old_v.values()) - sum(v.get("WARN", 0) for v in old_b.values()) == 4)
    chk("INFO collapse reg_bases", "reg_bases=245 spi=193" in text(ROOT / "logs/phase-merged9-checker.log")
        and "reg_bases=66 spi=0" in text(ROOT / "logs/phase-fd18build1-checker-baseline.log"))

    au = text(audit_path)
    for tok in ["CHECKDRIFT-EXPLAINED", "0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000",
                "SUMMARY pass=16 fail=0 warn=255", "SUMMARY pass=16 fail=0 warn=247",
                "92f0bd22941d82b1e6e20f59ace960b432609541d88c1961c02658ec7298abd4",
                "reg_bases=245 spi=193", "+7 `addr-unmatched`"]:
        chk(f"audit token [{label}] {tok[:40]}", tok in au)
    print(f"RESULT {'PASS' if not fails else 'FAIL'} ({label}, {len(fails)} fails)")
    return 1 if fails else 0

if __name__ == "__main__":
    if "--seed" in sys.argv:
        seed_dir = SCRATCH / "seed"
        seed_dir.mkdir(parents=True, exist_ok=True)
        flipped = seed_dir / "CHECKDRIFT1-AUDIT.md"
        flipped.write_text(text(ROOT / "CHECKDRIFT1-AUDIT.md").replace("warn=255", "warn=254").replace("16/0/255", "16/0/254"))
        rc = run(flipped, "seed")
        shutil.rmtree(SCRATCH, ignore_errors=True)
        sys.exit(rc)
    sys.exit(run(ROOT / "CHECKDRIFT1-AUDIT.md", "live"))
