#!/usr/bin/env python3
"""HOSTGUIDE harness (stdlib only).

Static mode (post-cleanup default): parses HOSTGUIDE-AUDIT.md claim
rows (| C..) and contradiction rows (| R..), recomputes severity
counts vs the declared CLAIMS=/SEVERITY-COUNTS lines; asserts live
stage-drivers.py sha + allowlist/DSDT tokens, vendor layout, and
guide tokens. No scratch writes in default mode.

Seed (--seed): copies the audit to tmp/phase-hostguide/seed-audit.md,
flips the first blocks-user severity cell to ok in the copy, re-runs
the severity-count check on the copy -> must FAIL (exit 1). Copy and
scratch dir (if empty) removed.
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "HOSTGUIDE-AUDIT.md"
GUIDE = ROOT / "WINDOWS-HOST-GUIDE.md"
STAGE = ROOT / "scripts" / "stage-drivers.py"
SCRATCH = ROOT / "tmp" / "phase-hostguide"
STAGE_SHA = "7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39"
SEVERITIES = ("blocks-user", "stale-harmless", "ok")

failures = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" {detail}" if detail else ""))
    if not ok:
        failures.append(name)
    return ok


def parse_counts(text):
    m = re.search(r"SEVERITY-COUNTS blocks-user=(\d+) stale-harmless=(\d+) ok=(\d+) total=(\d+)", text)
    if not m:
        return None
    return {"blocks-user": int(m.group(1)), "stale-harmless": int(m.group(2)),
            "ok": int(m.group(3)), "total": int(m.group(4))}


def parse_claims_declared(text):
    m = re.search(r"^CLAIMS=(\d+)$", text, re.M)
    return int(m.group(1)) if m else None


def row_severities(text):
    """Severity cell of each '| Rnn |' contradiction row, in order."""
    sevs, ids = [], []
    for line in text.splitlines():
        m = re.match(r"\| (R\d+) \|", line)
        if not m:
            continue
        cells = line.split("|")
        # ['', ' R01 ', claim, truth, source, severity, '']
        sevs.append(cells[5].strip() if len(cells) > 5 else "")
        ids.append(m.group(1))
    return ids, sevs


def claim_ids(text):
    return re.findall(r"^\| (C\d+) \|", text, re.M)


def severity_check(text, label):
    declared = parse_counts(text)
    ids, sevs = row_severities(text)
    counts = {s: sevs.count(s) for s in SEVERITIES}
    bad = [s for s in sevs if s not in SEVERITIES]
    ok = (declared is not None and not bad
          and counts == {k: declared[k] for k in SEVERITIES}
          and declared["total"] == len(sevs) == sum(counts.values())
          and ids == [f"R{i:02d}" for i in range(1, len(ids) + 1)])
    check(f"{label} severity-counts blocks-user={counts['blocks-user']} "
          f"stale-harmless={counts['stale-harmless']} ok={counts['ok']} "
          f"total={len(sevs)} declared={declared}", ok)
    return ok


def audit_checks(text, label):
    severity_check(text, label)
    cids = claim_ids(text)
    declared_claims = parse_claims_declared(text)
    check(f"{label} claim-rows={len(cids)} declared={declared_claims}",
          declared_claims == len(cids)
          and cids == [f"C{i:02d}" for i in range(1, len(cids) + 1)])
    for sec in ["## 1. Claim inventory", "## 2. Contradiction table",
                "## 3. Windows-side gaps", "## 4. Fix spec",
                "vendor/drivers/uke_ufs/", "UKEWINBUILD2 absent"]:
        check(f"{label} audit token {sec!r}", sec in text)


def flip_first_severity(text):
    return text.replace("| blocks-user |", "| ok |", 1)


def main():
    seed = "--seed" in sys.argv
    print(f"mode={'seed' if seed else 'static'} seed={seed}")
    check("HOSTGUIDE-AUDIT.md exists", AUDIT.is_file())
    check("WINDOWS-HOST-GUIDE.md exists", GUIDE.is_file())
    check("scripts/stage-drivers.py exists", STAGE.is_file())
    if failures:
        print("failures:", len(failures))
        return 1
    audit = AUDIT.read_text(encoding="utf-8")
    guide = GUIDE.read_text(encoding="utf-8", errors="ignore")
    stage = STAGE.read_text(encoding="utf-8", errors="ignore")

    if seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        tmp = SCRATCH / "seed-audit.md"
        try:
            flipped = flip_first_severity(audit)
            check("seed flip changed text", flipped != audit)
            tmp.write_text(flipped, encoding="utf-8")
            # must FAIL against the flipped tmp copy (records a failure)
            ok = severity_check(tmp.read_text(encoding="utf-8"), "seed-copy")
            check("seed detector (flipped copy rejected)", ok is False)
        finally:
            tmp.unlink(missing_ok=True)
            try:
                SCRATCH.rmdir()
            except OSError:
                pass
        print("failures:", len(failures))
        return 1 if failures else 0

    audit_checks(audit, "audit")
    # live stage script: sha + allowlist + DSDT candidate (DSDTFIX record)
    sha = hashlib.sha256(STAGE.read_bytes()).hexdigest()
    check(f"stage-drivers sha256={sha[:8]}…", sha == STAGE_SHA)
    for tok in ['"tas256X_win/tas256X_win.inf"', '"uke_ufs/uke_ufs.inf"',
                '"fingertips556a/FingerTipS556A.inf"',
                '"acpi/merged8/a71-merged8.dsl"', "EXTRA-IGNORED"]:
        check(f"stage-drivers token {tok!r}", tok in stage)
    # vendor layout snapshot
    uke_dir = ROOT / "vendor" / "drivers" / "uke_ufs"
    check("vendor uke_ufs/ README-only (no trio yet)",
          uke_dir.is_dir()
          and [p.name for p in uke_dir.iterdir()] == ["README-STAGING.txt"])
    check("vendor tas256X_win/ absent (spec only)",
          not (ROOT / "vendor" / "drivers" / "tas256X_win").exists())
    check("vendor Storage/ absent (R01 superseded path)",
          not (ROOT / "vendor" / "drivers" / "Storage").exists())
    check("merged8 dsl present", (ROOT / "acpi" / "merged8" / "a71-merged8.dsl").is_file())
    check("UKEWINBUILD2 absent", not list(ROOT.rglob("*UKEWINBUILD2*")))
    # guide tokens under audit
    for tok in ["14.51.36231", "10.0.26100.0", "Python 3.11+",
                "17.9.34622.214", "WindowsKernelModeDriver10.0",
                "7051f4a6b0376fd01fc9b2f9d90ec65c7d826060",
                "f195c267f47cefc3c554bc14de00ee6f35b3f064",
                "signtool sign", "bcdedit /set testsigning on",
                "python build.py", "msbuild tas256X_win.sln",
                "vendor/drivers/Storage/UKEUFS",
                "vendor/drivers/tas256X_win"]:
        check(f"guide token {tok!r}", tok in guide)
    # in-memory seed self-check: detector must catch a flipped severity
    flipped = flip_first_severity(audit)
    _, sevs = row_severities(flipped)
    check("seed detector (in-memory flip blocks-user 9->8)",
          sevs.count("blocks-user") == 8 and sevs.count("ok") == 12)
    print("failures:", len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
