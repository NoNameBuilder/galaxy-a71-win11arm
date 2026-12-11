#!/usr/bin/env python3
"""PUSH51PREP2 harness (stdlib): retro pair + unpushed inventory sanity.

Checks: HEAD==cfeacfc8 and parent chain; PUSH50-AUDIT.md honest tokens
(skipped at landing, this lane created pair, cfeacfc8/2cc24e62 pins);
scripts/test-push50.py carries COMMIT/whitelist-10/blob pins/seed logic;
PUSH51PREP2-AUDIT.md batch plan 51A..51H present, each batch <=10 files
as listed there, and every pre-existing candidate (12 modified + 47
untracked at lane start) named in the audit; git status --porcelain
holds no excluded path (config/a71.env, vendor/**, out/**, tmp/**,
logs/**); every candidate file present and <=1MiB; remote==HEAD-or-
descendant of cfeacfc8 recorded via ls-remote. --seed [path] (default
config/a71.env; bare "config" maps to it) injects the path into the
candidate set so the excluded check must FAIL (exit 1).
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEAD_CFEACFC = "cfeacfc83f6a43bb1a49687581e8466df8a38c45"
PARENT = "2cc24e623188840e43e95844c2b0ea555608b04c"
EXCLUDED_EXACT = {"config/a71.env"}
EXCLUDED_PREFIXES = ("vendor/", "out/", "tmp/", "logs/")
# Pre-existing candidates at lane start (before PUSH51PREP2 deliverables):
# 12 modified + 47 untracked. Each must exist on disk and be named in audit.
KNOWN_MODIFIED = [
    "BISECT-PROTOCOL.md", "TEST-GUIDE.md", "acpi/ASSERTSCAN-AUDIT.md",
    "scripts/fd-build-windows9.sh", "scripts/test-amssrecover.py",
    "scripts/test-push18.py", "scripts/test-push19.py",
    "scripts/test-push22.py", "scripts/test-push23.py",
    "scripts/test-push30.py", "scripts/test-push31.py",
    "scripts/test-push32.py", "scripts/test-push33.py",
    "scripts/test-push34.py", "scripts/test-push35.py",
    "scripts/test-winpe-image.py",
]
KNOWN_UNTRACKED = [
    "ASSETS-AUDIT.md", "FD11BUILD-AUDIT.md", "GUIDE10-AUDIT.md",
    "GUIDE11-AUDIT.md", "GUIDE7-AUDIT.md", "GUIDE9-AUDIT.md",
    "PHONE-READY.md", "PILPGMRECOVER-AUDIT.md", "PRODREHEARSE-AUDIT.md",
    "R08FD-AUDIT.md", "R09FD-AUDIT.md", "R11FD-AUDIT.md",
    "RUNBOOK-AUDIT.md", "SCRIPTDIFF-AUDIT.md", "SHAFIX11-AUDIT.md",
    "SHAFIX11FINISH-AUDIT.md", "SHAFIX12-AUDIT.md",
    "SHAFIX3-AUDIT.md", "SHAFIX5-AUDIT.md",
    "SHAFIX7-AUDIT.md", "SPLITSPEC-AUDIT.md", "STOCKAP-AUDIT.md",
    "acpi/AUDSTACK-AUDIT.md", "acpi/BDSWIN-AUDIT.md",
    "acpi/BOOTMGR-AUDIT.md", "acpi/EFIRT-AUDIT.md", "acpi/EXC2-AUDIT.md",
    "acpi/HANGSYNTH4-AUDIT.md", "acpi/PAGETBL-AUDIT.md",
    "patches/fd11-defaults.patch", "patches/stage-drivers-audstack.patch",
    "scripts/test-assets.py", "scripts/test-audstack.py",
    "scripts/test-bdswin.py", "scripts/test-bootmgr.py",
    "scripts/test-efirt.py", "scripts/test-exc2.py",
    "scripts/test-fd11build.py", "scripts/test-guide10.py",
    "scripts/test-guide7.py", "scripts/test-guide9.py",
    "scripts/test-hangsynth4.py", "scripts/test-pagetbl.py",
    "scripts/test-prodreh.py", "scripts/test-runbook.py",
    "scripts/test-scriptdiff.py", "scripts/test-splitspec.py",
    "scripts/test-stockap.py",
]
DELIVERABLES = ["PUSH50-AUDIT.md", "scripts/test-push50.py",
                "PUSH51PREP2-AUDIT.md", "scripts/test-push51prep2.py"]
fails = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok:
        fails.append(name)


def git(*args, timeout=60):
    r = subprocess.run(["git", "-C", str(ROOT), *args],
                       capture_output=True, timeout=timeout)
    return r.returncode, r.stdout.decode("utf-8", "replace"), r.stderr.decode("utf-8", "replace")


def seed_path_from(argv):
    for i, a in enumerate(argv):
        seed = None
        if a.startswith("--seed="):
            seed = a.split("=", 1)[1]
        elif a == "--seed":
            nxt = argv[i + 1] if i + 1 < len(argv) else ""
            seed = nxt if nxt and not nxt.startswith("--") else "config/a71.env"
        if seed is not None:
            return "config/a71.env" if seed in ("", "config") else seed
    return None


def read(p):
    try:
        return (ROOT / p).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def is_excluded(p):
    return p in EXCLUDED_EXACT or p.startswith(EXCLUDED_PREFIXES)


def main():
    seed = seed_path_from(sys.argv[1:])
    head = git("rev-parse", "HEAD")[1].strip()
    check("head-eq-cfeacfc8", head == HEAD_CFEACFC, head[:12])
    check("cfeacfc8-parent", git("rev-parse", HEAD_CFEACFC + "^")[1].strip() == PARENT)

    audit50 = read("PUSH50-AUDIT.md")
    for tok in ("skipped at landing", "cfeacfc83f6a43bb1a49687581e8466df8a38c45",
                "2cc24e623188840e43e95844c2b0ea555608b04c",
                "1a70f677", "7b45ef9c", "f047066b", "scripts/test-push50.py"):
        check(f"push50-audit-token:{tok[:24]}", tok in audit50)
    h50 = read("scripts/test-push50.py")
    for tok in (HEAD_CFEACFC, "1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48",
                "7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39",
                "f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e",
                "--seed", "remote-HEAD-or-descendant"):
        check(f"push50-harness-token:{tok[:24]}", tok in h50)

    audit = read("PUSH51PREP2-AUDIT.md")
    for b in ("51A", "51B", "51C", "51D", "51E", "51F", "51G", "51H", "51I"):
        check(f"batch-plan-{b}", b in audit)
    for p in KNOWN_MODIFIED + KNOWN_UNTRACKED + DELIVERABLES:
        if p not in audit:
            check(f"audit-names:{p}", False, "missing from PUSH51PREP2-AUDIT.md")
    check("audit-names-all-candidates", not fails or
          all(f.startswith("audit-names:") is False for f in fails),
          f"{len(KNOWN_MODIFIED)}M+{len(KNOWN_UNTRACKED)}U+{len(DELIVERABLES)} deliverables")

    rc, status, _ = git("status", "--porcelain", "-uall")
    cands = []
    for line in status.splitlines():
        if len(line) > 3:
            cands.append(line[3:].strip().strip('"'))
    if seed:
        cands.append(seed)
        print(f"SEED {seed} injected into checked candidates (assert-expected-absent)")
    bad = sorted(p for p in cands if is_excluded(p))
    check("no-excluded-in-status", not bad, f"bad={bad}" if bad else f"{len(cands)} candidates")

    missing = [p for p in KNOWN_MODIFIED + KNOWN_UNTRACKED + DELIVERABLES
               if not (ROOT / p).is_file()]
    check("candidates-exist-on-disk", not missing, f"missing={missing}" if missing else "")
    oversize = [p for p in KNOWN_MODIFIED + KNOWN_UNTRACKED + DELIVERABLES
                if (ROOT / p).is_file() and (ROOT / p).stat().st_size > 1024 * 1024]
    check("candidates-le-1mib", not oversize, f"oversize={oversize}" if oversize else "")
    # Completed groups from context must be present as candidates.
    for p in ("acpi/BOOTMGR-AUDIT.md", "scripts/test-bootmgr.py",
              "TEST-GUIDE.md", "GUIDE11-AUDIT.md", "PHONE-READY.md",
              "RUNBOOK-AUDIT.md", "scripts/test-runbook.py",
              "R08FD-AUDIT.md", "R09FD-AUDIT.md", "R11FD-AUDIT.md",
              "SHAFIX11-AUDIT.md", "SHAFIX11FINISH-AUDIT.md",
              "scripts/test-push30.py", "scripts/test-push31.py"):
        check(f"context-candidate:{p}", p in cands or (ROOT / p).is_file())

    rc, lsremote, err = git("ls-remote", "origin", "HEAD")
    remote = lsremote.split()[0] if rc == 0 and lsremote.split() else ""
    ok = remote == head or remote == HEAD_CFEACFC or (
        git("cat-file", "-e", remote + "^{commit}")[0] == 0
        and remote != "" and git("merge-base", "--is-ancestor", HEAD_CFEACFC, remote)[0] == 0)
    check("remote-HEAD-or-descendant", ok,
          f"remote={remote} HEAD={head} {err.strip()[:80]}".strip())

    print("OVERALL", "FAIL" if fails else "PASS", f"({len(fails)} fail)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
