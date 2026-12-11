#!/usr/bin/env python3
"""ThermalZone duplicate-detection harness (stdlib only).

Copies scripts/check-acpi.py to tmp/phase-tzcheck/, applies
patches/check-acpi-thermalzone.patch there (subprocess `patch`), runs
unpatched vs patched checker on merged2/perfect2/a71 and on seeded
merged2 copies, asserts only the ThermalZone duplicate class changes.
Real checker is never edited. Exit 1 on any failed assertion.

If the live checker already parses ThermalZone (AP v5 lane landed the
fix), patch application is skipped and before==after is asserted
instead (negative-report branch; see acpi/TZCHECK-AUDIT.md).
"""
import hashlib
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-tzcheck"
PATCH = ROOT / "patches" / "check-acpi-thermalzone.patch"
CHECKER = ROOT / "scripts" / "check-acpi.py"
DSLS = {
    "merged2": ROOT / "acpi" / "merged2" / "a71-merged2.dsl",
    "perfect2": ROOT / "acpi" / "perfect2" / "a71-perfect2.dsl",
    "a71": ROOT / "acpi" / "a71.dsl",
}
FAILURES = []


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {label} {detail}".rstrip())
    if not ok:
        FAILURES.append(label)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def run_checker(checker, dsl):
    r = subprocess.run([sys.executable, str(checker), str(dsl)],
                       capture_output=True, text=True, cwd=ROOT, timeout=600)
    out = r.stdout + r.stderr
    verdicts = [ln for ln in out.splitlines()
                if ln.startswith(("PASS ", "FAIL ", "WARN "))]
    m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", out)
    counts = tuple(int(x) for x in m.groups()) if m else None
    return r.returncode, out, verdicts, counts


def norm(line):
    # DTS inputs outside this repo drift concurrently (line shifts);
    # verdict identity must not depend on DTS line numbers.
    return re.sub(r"\.(dtsi|dts):\d+", r".\1:N", line)


def block_from(text, start):
    """Text[start:first '{' .. matching '}' inclusive]."""
    op = text.index("{", start)
    depth = 0
    for j in range(op, len(text)):
        depth += (text[j] == "{") - (text[j] == "}")
        if depth == 0:
            return text[start:j + 1], j + 1
    raise AssertionError("unbalanced block")


def main():
    sha_start = sha(CHECKER)
    print(f"INFO checker_sha256_start={sha_start}")
    print(f"INFO patch={PATCH} exists={PATCH.exists()}")
    already_fixed = any("ThermalZone" in ln and ("Device" in ln or "TOKEN_RE" in ln)
                        for ln in CHECKER.read_text(errors="ignore").splitlines())
    print(f"INFO already_fixed_by_AP_lane={already_fixed}")

    work = SCRATCH / "work"
    if work.exists():
        shutil.rmtree(work)
    (work / "scripts").mkdir(parents=True)
    shutil.copy2(CHECKER, work / "scripts" / "check-acpi.py")
    patched = work / "scripts" / "check-acpi.py"
    if already_fixed:
        print("INFO negative branch: live checker already handles ThermalZone; no patch hunks applied")
    else:
        r = subprocess.run(["patch", "-d", str(work), "-p1", "-i", str(PATCH)],
                           capture_output=True, text=True)
        print(f"INFO patch rc={r.returncode} out={r.stdout.strip()} err={r.stderr.strip()}")
        check("patch-applies", r.returncode == 0)
    # unpatched copy for paired before-runs
    before_dir = SCRATCH / "before"
    if before_dir.exists():
        shutil.rmtree(before_dir)
    (before_dir / "scripts").mkdir(parents=True)
    shutil.copy2(CHECKER, before_dir / "scripts" / "check-acpi.py")
    unpatched = before_dir / "scripts" / "check-acpi.py"

    results = {}
    for name, dsl in DSLS.items():
        rc_b, out_b, v_b, c_b = run_checker(unpatched, dsl)
        rc_a, out_a, v_a, c_a = run_checker(patched, dsl)
        results[name] = (c_b, c_a, v_b, v_a)
        print(f"INFO {name} unpatched counts={c_b} rc={rc_b} | patched counts={c_a} rc={rc_a}")
        nb, na = [norm(x) for x in v_b], [norm(x) for x in v_a]
        dup_b = [x for x in nb if x.startswith("FAIL duplicate")]
        dup_a = [x for x in na if x.startswith("FAIL duplicate")]
        if name == "merged2" and not already_fixed:
            check("merged2-before-54-tz-dups", len(dup_b) == 54, f"got={len(dup_b)}")
            check("merged2-after-0-dups", dup_a == [])
            check("merged2-after-pass-duplicate-453",
                  any(x.startswith("PASS duplicate 0 duplicate paths among 453 objects") for x in na))
            check("merged2-fail-set-minus-dups-equal",
                  sorted([x for x in na if x.startswith("FAIL")]) ==
                  sorted([x for x in nb if x.startswith("FAIL") and not x.startswith("FAIL duplicate")]))
            check("merged2-warn-set-equal",
                  sorted([x for x in na if x.startswith("WARN")]) ==
                  sorted([x for x in nb if x.startswith("WARN")]))
            check("merged2-pass-set-plus-duplicate",
                  sorted([x for x in na if x.startswith("PASS")]) ==
                  sorted([x for x in nb if x.startswith("PASS")] +
                         [x for x in na if x.startswith("PASS duplicate")]))
        elif name == "merged2":
            check("merged2-already-fixed-0-dups", dup_b == [] and dup_a == [])
            check("merged2-already-fixed-verdicts-equal", sorted(nb) == sorted(na))
        else:
            check(f"{name}-verdicts-unchanged", sorted(nb) == sorted(na),
                  f"before={c_b} after={c_a}")
            if sorted(nb) != sorted(na):
                only_b = sorted(set(nb) - set(na))[:4]
                only_a = sorted(set(na) - set(nb))[:4]
                print(f"INFO {name} only-before={only_b}")
                print(f"INFO {name} only-after={only_a}")

    # ---- seeds (on merged2 copies, patched checker) ----
    base = DSLS["merged2"].read_text(errors="ignore")
    seeds = SCRATCH / "seeds"
    seeds.mkdir(parents=True, exist_ok=True)

    tz_start = base.index("ThermalZone (TZ1)")
    tz_block, tz_end = block_from(base, tz_start)
    seed_tz = base[:tz_end] + "\n" + tz_block + base[tz_end:]
    p = seeds / "seed-dup-tz1.dsl"
    p.write_text(seed_tz)
    _, out, _, _ = run_checker(patched, p)
    check("seed-duplicate-ThermalZone-TZ1",
          bool(re.search(r"^FAIL duplicate \S+TZ1 defined at lines", out, re.M)),
          next((ln for ln in out.splitlines() if "FAIL duplicate" in ln and "TZ1" in ln), "")[:120])
    # tzapply audit note: once the patch is LIVE, the "unpatched" copy above is
    # the patched checker itself (negative branch), so the blind control is
    # invalid and would false-FAIL. Skip it in that branch only; the patched
    # seed-detection assert above remains unconditional.
    if not already_fixed:
        _, out_u, _, _ = run_checker(unpatched, p)
        check("seed-TZ1-unpatched-blind(no _SB.TZ1 dup)",
              not re.search(r"^FAIL duplicate \S+TZ1 defined at lines", out_u, re.M))
    else:
        print("INFO seed-TZ1-unpatched-blind SKIPPED already_fixed=True (live checker patched; control copy is patched too)")

    seed_dev = base[:tz_start] + "    Device (PEP0)\n    {\n    }\n" + base[tz_start:]
    p = seeds / "seed-dup-device.dsl"
    p.write_text(seed_dev)
    _, out, _, _ = run_checker(patched, p)
    check("seed-duplicate-Device-PEP0-regression",
          bool(re.search(r"^FAIL duplicate _SB\.PEP0 defined at lines", out, re.M)))

    pr_start = base.index("PowerResource (WRST")
    pr_block, pr_end = block_from(base, pr_start)
    seed_pr = base[:pr_end] + "\n" + pr_block + base[pr_end:]
    p = seeds / "seed-dup-powerresource.dsl"
    p.write_text(seed_pr)
    _, out, _, _ = run_checker(patched, p)
    check("seed-duplicate-PowerResource-WRST",
          bool(re.search(r"^FAIL duplicate \S*WRST defined at lines", out, re.M)),
          next((ln for ln in out.splitlines() if "WRST" in ln and "duplicate" in ln), "")[:120])

    sha_end = sha(CHECKER)
    print(f"INFO checker_sha256_end={sha_end} unchanged={sha_end == sha_start}")
    print(f"INFO summary_table=" + "; ".join(
        f"{k} before={v[0]} after={v[1]}" for k, v in results.items()))
    print("RESULT " + ("FAIL" if FAILURES else "PASS") +
          (f" failures={FAILURES}" if FAILURES else ""))
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
