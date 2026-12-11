#!/usr/bin/env python3
"""Stdlib harness: README/TEST-GUIDE device-test status honesty.

Asserts:
- README contains FD9 device-hang facts (DXE Heap, FD9, SM-A715F,
  Download Mode + stock boot recovery) and FD8 NOT-device-tested note.
- TEST-GUIDE has a DXE Heap troubleshooting row naming FD9.
- No unqualified "windows boots"/"bootable" claims in README.md or
  TEST-GUIDE.md. Allowlist (same-line negation tokens):
  ALLOWED_NEGATIONS below — a hit line containing any token passes.
- Release asset sha256(s) quoted in README (same line as the exact
  asset name, `Mu-a71-boot.img` / `SILICIUM_UEFI-windows8.fd`) match
  the RELEASE-AUDIT.md table. `Mu-a71-boot9.img` lines are excluded
  (FD9 is not a v0.1.0-alpha release asset).

--seed: writes a tmp copy of README with the DXE Heap hang sentence
lines removed and re-runs checks: must FAIL (exit 1).

Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

ALLOWED_NEGATIONS = [
    "not bootable",
    "no windows boots",
    "never boots",
    "not proven",
    "no windows boot proof",
    "unproven",
    "do not flash",
    "hangs",
    "not device-tested",
    "no uefi ui",
    "unbootable",
    "\u274c",  # ❌
]

CLAIM_PATTERNS = [
    r"\bwindows\s+boots\b",
    r"\bboots\s+windows\b",
    r"\bbootable\b",
]

FAILS = []


def check(label, ok, detail=""):
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {label}" + (f" -- {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(label)


def unqualified_claims(text, name):
    hits = []
    for pat in CLAIM_PATTERNS:
        for m in re.finditer(pat, text, re.IGNORECASE):
            line = text[: m.start()].count("\n") + 1
            line_text = text.splitlines()[line - 1]
            low = line_text.lower()
            if any(tok in low for tok in ALLOWED_NEGATIONS):
                continue
            hits.append(f"{name}:{line}: {line_text.strip()[:120]}")
    return hits


def release_shas(release_text):
    table = {}
    hexpat = r"[0-9a-f]{64}"
    for asset in ("Mu-a71-boot.img", "SILICIUM_UEFI-windows8.fd"):
        for line in release_text.splitlines():
            if asset in line:
                m = re.search(hexpat, line)
                if m:
                    table[asset] = m.group(0)
                    break
    return table


def run_checks(readme_path, guide_path, release_path):
    global FAILS
    FAILS = []
    for p, label in ((readme_path, "README"), (guide_path, "TEST-GUIDE"),
                     (release_path, "RELEASE-AUDIT")):
        if not p.exists():
            print(f"BLOCKED: {label} missing: {p}")
            return 2
    readme = readme_path.read_text(encoding="utf-8", errors="replace")
    guide = guide_path.read_text(encoding="utf-8", errors="replace")
    release = release_path.read_text(encoding="utf-8", errors="replace")

    for token in ("DXE Heap", "FD9", "SM-A715F", "Download Mode", "stock boot"):
        check(f"README contains {token!r}", token in readme)
    check("README names DXE Heap hang (hangs/no UEFI UI)",
          bool(re.search(r"DXE Heap", readme)) and
          bool(re.search(r"hangs|no UEFI UI", readme, re.IGNORECASE)))
    check("README warns do-not-flash boot9",
          bool(re.search(r"Do not flash[^\n]*Mu-a71-boot9\.img|do not flash[^\n]*boot9", readme, re.IGNORECASE)))
    check("README FD8 asset NOT device-tested",
          bool(re.search(r"Mu-a71-boot\.img[^\n]*NOT device-tested|NOT device-tested[^\n]*Mu-a71-boot\.img|FD8[^\n]*not[^\n]*device-tested", readme, re.IGNORECASE)))

    dxe_rows = [ln for ln in guide.splitlines()
                if ln.startswith("|") and "DXE Heap" in ln]
    check("TEST-GUIDE DXE Heap troubleshooting row present", bool(dxe_rows))
    check("TEST-GUIDE DXE Heap row names FD9 + Download Mode recovery",
          any("FD9" in ln and "Download Mode" in ln for ln in dxe_rows))
    check("TEST-GUIDE DXE Heap row warns not repeatedly flash",
          any("not** repeatedly flash" in ln or "not repeatedly flash" in ln
              or "Do **not** repeatedly flash" in ln for ln in dxe_rows))

    for text, name in ((readme, "README.md"), (guide, "TEST-GUIDE.md")):
        bad = unqualified_claims(text, name)
        check(f"no unqualified windows-boots/bootable claims in {name}",
              not bad, "; ".join(bad[:5]))

    table = release_shas(release)
    check("RELEASE-AUDIT asset shas parsed", len(table) == 2, f"got {len(table)}")
    hexpat = r"[0-9a-f]{64}"
    mismatches = []
    for asset, expect in table.items():
        exact = re.escape(asset) + r"(?![0-9])"  # exclude Mu-a71-boot9.img
        for line in readme.splitlines():
            if re.search(exact, line):
                for h in re.findall(hexpat, line):
                    if h != expect:
                        mismatches.append(f"{asset}: README sha {h[:12]}.. != RELEASE {expect[:12]}..")
    check("README quoted release asset shas match RELEASE-AUDIT (if present)",
          not mismatches, "; ".join(mismatches[:3]))
    return 1 if FAILS else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--readme", type=pathlib.Path, default=ROOT / "README.md")
    ap.add_argument("--guide", type=pathlib.Path, default=ROOT / "TEST-GUIDE.md")
    ap.add_argument("--release", type=pathlib.Path, default=ROOT / "RELEASE-AUDIT.md")
    ap.add_argument("--seed", action="store_true",
                    help="remove DXE Heap hang lines from a tmp README copy; must FAIL")
    args = ap.parse_args()

    if args.seed:
        if not args.readme.exists():
            print(f"BLOCKED: README missing: {args.readme}")
            return 2
        lines = args.readme.read_text(encoding="utf-8", errors="replace").splitlines(keepends=True)
        kept = [ln for ln in lines if "DXE Heap" not in ln]
        removed = len(lines) - len(kept)
        if removed == 0:
            print("BLOCKED: seed found no DXE Heap lines to remove")
            return 2
        tmp = ROOT / "tmp" / "phase-readme" / "README-seed.md"
        tmp.parent.mkdir(parents=True, exist_ok=True)
        tmp.write_text("".join(kept), encoding="utf-8")
        print(f"seed: removed {removed} DXE Heap line(s) -> {tmp}")
        rc = run_checks(tmp, args.guide, args.release)
        if rc == 0:
            print("RESULT FAIL (seed unexpectedly passed)")
            return 1
        print("RESULT FAIL (seed, expected)")
        return 1

    rc = run_checks(args.readme, args.guide, args.release)
    print("RESULT PASS" if rc == 0 else "RESULT FAIL")
    return rc


if __name__ == "__main__":
    sys.exit(main())
