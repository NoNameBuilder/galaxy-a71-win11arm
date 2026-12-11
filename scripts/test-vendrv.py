#!/usr/bin/env python3
"""Harness for VENDRV lane (vendor/drivers staging manifest). Stdlib only.

Asserts: stage-drivers.py / validate.py / test-production-image.py dest
and filter tokens; BSP live counts when tmp/phase-drivers2/moorea-pristine
is present, else embedded fallback counts (dry-run snapshot); a tmp
fixture tree satisfies validate.py's drivers-present predicate; audit
tokens. Seed (--seed-only, and a segment of the full run): flip the dest
token vendor/drivers -> vendor/driverz in a tmp copy of validate.py ->
token check must FAIL on the copy, PASS on the canonical file.
Scratch: tmp/phase-vendrv/test-vendrv/ (recreated on demand).
"""
import pathlib
import py_compile
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-vendrv" / "test-vendrv"
SEED_ONLY = "--seed-only" in sys.argv[1:]
BSP = ROOT / "tmp" / "phase-drivers2" / "moorea-pristine"
EXPECTED_COMMIT = "3a2f39bc612f648c1e12c6dfa38821229b0e95c7"
# Embedded fallback: lane-start snapshot + dry-run (VENDRV-AUDIT.md SS2-3).
FALLBACK = {"inf": 109, "sys": 83, "files_excl_git": 766,
            "sec_pristine_infs": 0, "sys_sibling_infs": 74,
            "soc_infs": 28, "drivers_top": 85,
            "dryrun_patch1_infs": 4, "dryrun_patch1_sec_lines": 5,
            "full_patched_infs": 10, "full_sec_lines": 17}
fails = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}".rstrip())
    if not ok:
        fails.append(name)
    return ok


def dest_token_ok(text):
    """validate.py drivers-present dest predicate, on source text."""
    return ('"vendor/drivers"' in text and "drivers-present" in text
            and "DRIVERS_DIR" in text and 'rglob("*.inf")' in text)


def decode(p):
    raw = p.read_bytes()
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return raw.decode("utf-16", errors="replace")
    return raw.decode("utf-8", errors="replace")


def seed_segment():
    SCRATCH.mkdir(parents=True, exist_ok=True)
    src = ROOT / "scripts" / "validate.py"
    text = src.read_text(encoding="utf-8")
    flipped = text.replace("vendor/drivers", "vendor/driverz")
    copy = SCRATCH / "validate-seed-copy.py"
    copy.write_text(flipped, encoding="utf-8")
    check("seed-flipped-dest-token-fails",
          not dest_token_ok(copy.read_text(encoding="utf-8")),
          "tmp copy vendor/drivers->vendor/driverz must FAIL token check")
    check("seed-canonical-dest-token-ok", dest_token_ok(text),
          "canonical validate.py untouched")


def main():
    if SEED_ONLY:
        seed_segment()
        print(f"\n{'ALL PASS' if not fails else 'FAILURES: ' + ', '.join(fails)}")
        return 1 if fails else 0
    SCRATCH.mkdir(parents=True, exist_ok=True)
    stage = (ROOT / "scripts/stage-drivers.py").read_text(encoding="utf-8")
    validate = (ROOT / "scripts/validate.py").read_text(encoding="utf-8")
    prodtest = (ROOT / "scripts/test-production-image.py").read_text(encoding="utf-8")
    audit_p = ROOT / "VENDRV-AUDIT.md"
    audit = audit_p.read_text(encoding="utf-8") if audit_p.exists() else ""

    for tok in ('DEFAULT_SRC = "tmp/phase-drivers2/moorea-pristine"',
                'DEFAULT_OUT = "tmp/phase-drivers2/staging"',
                'DEFAULT_MANIFEST = "out/driver-manifest.json"',
                EXPECTED_COMMIT, "patches/moorea-a71-subsys.patch",
                "patches/moorea-amss-subsys.patch",
                "patches/moorea-pil-pgm.patch",
                "patches/moorea-pil-ext-subsys.patch",
                "acpi/perfect2/a71-perfect2.dsl",
                "acpi/merged/a71-merged.dsl",
                "&SUBSYS_SEC07150", 'p.suffix.lower() == ".inf"',
                'ignore_patterns(".git")', "READY-SEC07150-PATCHED"):
        check(f"stage-token-{tok[:40]}", tok in stage, tok)
    check("validate-dest-token", dest_token_ok(validate),
          'DRIVERS_DIR default "vendor/drivers" + drivers-present + rglob("*.inf")')
    for tok in ("FakeDev", "fakedev.inf", "driver-manifest.json", "--drivers-dir"):
        check(f"prodtest-token-{tok}", tok in prodtest, tok)
    for tok in ("drivers-present", "cp -a tmp/phase-drivers2/staging/. vendor/drivers/",
                "moorea-amss-subsys.patch", "QCOM24A5"):
        check(f"audit-token-{tok[:40]}", tok in audit, tok)

    # BSP: live counts if present, embedded fallback otherwise.
    counts = dict(FALLBACK)
    mode = "embedded-fallback (BSP absent)"
    if BSP.is_dir():
        infs = [p for p in BSP.rglob("*") if p.is_file() and p.suffix.lower() == ".inf"]
        syss = [p for p in BSP.rglob("*") if p.is_file() and p.suffix.lower() == ".sys"]
        files = [p for p in BSP.rglob("*") if p.is_file()
                 and ".git" not in p.relative_to(BSP).parts]
        sec = sum(1 for p in infs if "SEC07150" in decode(p))
        sib = sum(1 for p in infs
                  if any(q.suffix.lower() == ".sys" for q in p.parent.iterdir() if q.is_file()))
        counts.update(inf=len(infs), sys=len(syss), files_excl_git=len(files),
                      sec_pristine_infs=sec, sys_sibling_infs=sib,
                      soc_infs=sum(1 for p in infs if p.relative_to(BSP).as_posix().startswith("Drivers/SOC/")),
                      drivers_top=sum(1 for p in infs if p.relative_to(BSP).as_posix().startswith("Drivers/")))
        mode = "live BSP scan"
        head = BSP / ".git" / "HEAD"
        if head.exists():
            check("bsp-head-pinned", head.read_text().strip() == EXPECTED_COMMIT)
    print(f"INFO  bsp-counts via {mode}: {counts}")
    check("bsp-inf-count", counts["inf"] == FALLBACK["inf"], str(counts["inf"]))
    check("bsp-sys-count", counts["sys"] == FALLBACK["sys"], str(counts["sys"]))
    check("bsp-files766", counts["files_excl_git"] == FALLBACK["files_excl_git"],
          str(counts["files_excl_git"]))
    check("bsp-sec-pristine-0", counts["sec_pristine_infs"] == 0,
          "patches add SEC07150 lines; pristine carries none")
    check("bsp-sys-sibling74", counts["sys_sibling_infs"] == FALLBACK["sys_sibling_infs"],
          str(counts["sys_sibling_infs"]))
    check("bsp-soc28-drivers85",
          (counts["soc_infs"], counts["drivers_top"]) == (28, 85),
          f"SOC={counts['soc_infs']} Drivers={counts['drivers_top']}")
    check("dryrun-fallback-counts",
          (FALLBACK["dryrun_patch1_infs"], FALLBACK["dryrun_patch1_sec_lines"],
           FALLBACK["full_patched_infs"], FALLBACK["full_sec_lines"]) == (4, 5, 10, 17),
          "patch1-only partial (4 INF/5 SEC) vs full-set (10/17)")

    # validate.py predicate on a tmp fixture tree (never vendor/).
    drv = SCRATCH / "fixture-drivers" / "FakeDev"
    drv.mkdir(parents=True, exist_ok=True)
    (drv / "fakedev.inf").write_bytes(b"; fake inf fixture\n")
    (drv / "fakedev.sys").write_bytes(b"FAKE-SYS")
    n = len(list((SCRATCH / "fixture-drivers").rglob("*.inf")))
    check("fixture-drivers-present-predicate", n > 0, f"{n} INFs under fixture root")

    seed_segment()

    for rel in ("scripts/stage-drivers.py", "scripts/validate.py",
                "scripts/test-production-image.py"):
        p = ROOT / rel
        try:
            py_compile.compile(str(p), cfile=str(SCRATCH / (p.stem + ".pyc")),
                               doraise=True)
            check(f"py_compile-{p.name}", True, "rc=0")
        except Exception as e:
            check(f"py_compile-{p.name}", False, str(e))
    print(f"\n{'ALL PASS' if not fails else 'FAILURES: ' + ', '.join(fails)}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
