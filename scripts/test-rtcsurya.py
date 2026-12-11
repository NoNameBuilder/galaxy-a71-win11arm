#!/usr/bin/env python3
"""RTCSURYA harness (stdlib): live *.md record-grep counts vs expected set + seed FAIL."""
import pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "acpi/RTCSURYA-AUDIT.md"
SELF_REL = "acpi/RTCSURYA-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-rtcsurya"
EXCL4 = {"acpi/PRTC2-AUDIT.md", "acpi/PMICRTC-AUDIT.md",
         "acpi/INBOX12-AUDIT.md", "acpi/DEVSWEEP-AUDIT.md", SELF_REL}
TOKENS = ("ACPI000E", "PRTC", "RTCFLASH")
EXPECTED = {  # rel -> (ACPI000E, PRTC, RTCFLASH) occurrences, Task-1 set
    "MERGE2-REPORT.md": (0, 1, 0),
    "PUSH37-AUDIT.md": (0, 2, 0),
    "PUSH38-AUDIT.md": (0, 4, 0),
    "PUSH39-AUDIT.md": (1, 4, 0),
    "acpi/PEPWIN-AUDIT.md": (5, 8, 3),
    "acpi/RTCFLASH-AUDIT.md": (5, 19, 2),
}
EXPECTED_TOTALS = (11, 38, 5)

def md_files():
    out = []
    for p in sorted(ROOT.rglob("*.md")):
        rel = p.relative_to(ROOT)
        if "tmp" in rel.parts or ".git" in rel.parts or rel.parts[0] == "vendor":
            continue
        if str(rel) == SELF_REL:
            continue
        out.append(p)
    return out

def counts(text):
    return tuple(text.count(t) for t in TOKENS)

def task1_checks(texts):
    """texts: rel->text for Task-1 scope (already excluding EXCL4)."""
    f = []
    totals = [0, 0, 0]
    for rel, text in texts.items():
        c = counts(text)
        for i in range(3):
            totals[i] += c[i]
        exp = EXPECTED.get(rel)
        if exp is None:
            if any(c):
                f.append(f"task1-extra-hit-file: {rel} {c}")
            continue
        for tok, got, want in zip(TOKENS, c, exp):
            if got != want:
                f.append(f"count:{rel}:{tok}:{got}!={want}")
    for rel in EXPECTED:
        if rel not in texts:
            f.append(f"task1-missing-file: {rel}")
    if tuple(totals) != EXPECTED_TOTALS:
        f.append(f"task1-totals: {tuple(totals)}!={EXPECTED_TOTALS}")
    return f

def live_checks():
    f = []
    texts = {}
    surya_total = surya_files = luana_total = 0
    remtrik_url = 0
    for p in md_files():
        rel = str(p.relative_to(ROOT))
        t = p.read_text(errors="ignore")
        if rel not in EXCL4:
            texts[rel] = t
        s = len(re.findall(r"surya", t, re.I))
        surya_total += s
        surya_files += bool(s)
        luana_total += len(re.findall(r"luana", t, re.I))
        remtrik_url += len(re.findall(r"https://github\.com/remtrik-stuff", t))
    f += task1_checks(texts)
    if (surya_total, surya_files) != (233, 27):
        f.append(f"surya-counts: {(surya_total, surya_files)}!=(233, 27)")
    if luana_total != 0:
        f.append(f"luana-count: {luana_total}!=0")
    if remtrik_url != 0:
        f.append(f"remtrik-full-url-count: {remtrik_url}!=0")
    inv = (ROOT / "INVENTORY.md").read_text(errors="ignore")
    if len(re.findall(r"surya", inv, re.I)) != 0 or len(re.findall(r"luana", inv, re.I)) != 0:
        f.append("inventory-surya/luana-nonzero")
    tw = (ROOT / "acpi/TOUCHWIN-AUDIT.md").read_text(errors="ignore")
    if "remtrik-stuff/windows_oem_xiaomi_surya@6ea85c2f243" not in tw:
        f.append("touchwin-remtrik-shorthand-missing")
    tv = (ROOT / "TOUCHVENDOR-AUDIT.md").read_text(errors="ignore")
    if "https://github.com/Project-Aloha/windows_oem_samsung_a52sxq" not in tv:
        f.append("touchvendor-a52sxq-url-missing")
    return f, texts

def audit_checks():
    if not AUDIT.exists():
        return ["audit-missing"]
    t = AUDIT.read_text(errors="ignore")
    toks = ["233 occurrences / 27 files", "luana", "MERGE2-REPORT.md:75",
            "PRTC.FLD0", "remtrik-stuff/windows_oem_xiaomi_surya@6ea85c2f243",
            "https://github.com/remtrik-stuff/...",
            "https://github.com/Project-Aloha/windows_oem_samsung_a52sxq",
            "da4c28f26ea886c66691537d0c432cd2377d2309", "23 INFs",
            "0 lines", "ACBPI000E", "tmp/phase-rtcsurya/",
            "exists-in-records: NO", "NONE", "surya", "INVENTORY.md",
            "without an `ACPI000E` client", "PRTC:426", "0/109", "0/23",
            "`ACPI000E`=11", "`PRTC`=38", "`RTCFLASH`=5", "PUSH39-AUDIT.md"]
    return [f"audit-token: {tok}" for tok in toks if tok not in t]

def run_seed():
    seed_dir = SCRATCH / "seed"
    seed_dir.mkdir(parents=True, exist_ok=True)
    src = (ROOT / "acpi/PEPWIN-AUDIT.md").read_text(errors="ignore")
    mutated, n = re.subn(r"ACPI000E", "ACBPI000E", src, count=1)
    if n != 1:
        return ["seed-substitution-failed"]
    (seed_dir / "PEPWIN-seed.md").write_text(mutated)
    return task1_checks({"acpi/PEPWIN-AUDIT.md": mutated})

def cleanup():
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)

def main():
    seed_only = "--seed-only" in sys.argv
    keep = "--keep-scratch" in sys.argv
    try:
        if seed_only:
            sf = run_seed()
            print(f"SEED FAIL (expected) {len(sf)} failures:")
            for x in sf:
                print("  FAIL", x)
            disc = [x for x in sf if x.startswith("count:acpi/PEPWIN-AUDIT.md:ACPI000E")]
            print(f"SEED discriminators acpi000e-count: {len(disc)}")
            return 1 if disc else 0
        failures, texts = live_checks()
        failures += audit_checks()
        sf = run_seed()
        disc = [x for x in sf if x.startswith("count:acpi/PEPWIN-AUDIT.md:ACPI000E")]
        if not disc:
            failures.append("seed-not-discriminating")
        print(f"RTCSURYA task1-files={len(EXPECTED)} totals={EXPECTED_TOTALS} "
              f"seed-failures={len(sf)} seed-discriminators={len(disc)}")
        for x in sf:
            print("  SEED-FAIL", x)
        if failures:
            print(f"FAIL {len(failures)}:")
            for x in failures:
                print("  FAIL", x)
            return 1
        print("PASS rtcsurya: task1 counts live ACPI000E=11 PRTC=38 RTCFLASH=5 in 6 files; "
              "surya=233/27 luana=0/0 INVENTORY=0; remtrik URL absent (shorthand only), "
              "a52sxq full URL recorded, clone 0/23 INFs; verdict NO RTC driver in records; "
              "seed ACPI000E->ACBPI000E FAIL discriminates")
        return 0
    finally:
        if not keep:
            cleanup()

if __name__ == "__main__":
    sys.exit(main())
