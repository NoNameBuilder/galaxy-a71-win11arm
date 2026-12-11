#!/usr/bin/env python3
"""GENFWDIAG harness (stdlib only, host-only, existence checks only).

Verifies live GenFw/feed state (bounded BaseTools walks, depth<=6):
  config MU_EDK2_DIR feed ABSENT at every searched location, in-tree
  Mu_Basecore GenFw PRESENT (script gate + BinWrappers + extdep),
  R08/R11 build-log EDK_TOOLS_PATH/PACKAGES_PATH use config feed,
  R09 stop-log ScmDxe diag + in-tree build tokens, PREFLIGHT check 3c,
  GENFWDIAG-AUDIT.md tokens (each searched-path verdict, R08/R11 token).
No builds, no QEMU, no git ops except read-only rev-parse HEAD in
/home/signalss/a71/uefi/Mu_Basecore when .git present there.

Seed (--seed): audit copied to tmp/phase-genfwdiag/, config-feed path
token flipped (8f10084c -> 8f10084X) in the copy, seeded audit-token
verify must FAIL rc1; production audit untouched (sha before/after).

Exit: 0 PASS, 1 FAIL, 2 BLOCKED. (--seed returns 1 by design on success.)
"""
import argparse
import hashlib
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-genfwdiag"
AUDIT = ROOT / "GENFWDIAG-AUDIT.md"
CONFIG_FEED = "/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c"
INTREE = Path("/home/signalss/a71/uefi/Mu_Basecore")
INTREE_SHA = "b4c49a7fbd6172980d61960cb5a8eea5832b1fae"
fails = []
blocked = False


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def block(label, detail=""):
    global blocked
    blocked = True
    print(f"BLOCKED  {label}  {detail}")


def verdict(p):
    p = Path(p)
    if p.is_file():
        return f"PRESENT exec={os.access(p, os.X_OK)} size={p.stat().st_size}"
    if p.is_dir():
        return "PRESENT dir"
    return "ABSENT"


def bounded_genfw_hits(bt, max_rel=5):
    hits = []
    if not bt.is_dir():
        return hits
    for dirpath, dirnames, filenames in os.walk(bt):
        rel = Path(dirpath).relative_to(bt)
        if len(rel.parts) >= max_rel:
            dirnames[:] = []
        for fn in filenames:
            if "genfw" in fn.lower():
                hits.append(str(Path(dirpath) / fn))
    return sorted(hits)


AUDIT_TOKENS = (
    f"{CONFIG_FEED} ABSENT",
    "BaseTools/Source/C/bin/GenFw ABSENT",
    "BaseTools/BinWrappers/PosixLike/GenFw ABSENT",
    "BaseTools/Source/C/GenFw ABSENT",
    "/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw PRESENT",
    INTREE_SHA,
    f"EDK_TOOLS_PATH   = {CONFIG_FEED}/BaseTools",
    "File Type 'PE32' of File ScmDxe.efi",
    "DXE_DEPEX",
    "feed removed since R11",
    "MU_EDK2_DIR=/home/signalss/a71/uefi/Mu_Basecore",
    "3c MU_EDK2_DIR dir + MdeModulePkg + GenFw",
)


def check_audit_text(tag, t):
    start = len(fails)
    for tok in AUDIT_TOKENS:
        check(f"{tag} audit token {tok[:50]}", tok in t)
    return len(fails) > start


def parse_env_mu():
    p = ROOT / "config/a71.env"
    if not p.exists():
        block("config/a71.env", "missing")
        return ""
    names = []
    mu = ""
    for line in p.read_text(errors="ignore").splitlines():
        if "=" in line and not line.startswith("#"):
            k, v = line.split("=", 1)
            names.append(k.strip())
            if k.strip() == "MU_EDK2_DIR":
                mu = v.strip()
    check("config var names only (4 expected)",
          sorted(names) == ["A71_CLANG_BIN", "A71_STOCK_XBL", "MU_EDK2_DIR", "MU_SILICIUM_SRC"],
          ",".join(sorted(names)))
    print(f"MU_EDK2_DIR={mu}")
    return mu


def normal():
    mu = parse_env_mu()
    feed = Path(mu) if mu else Path(CONFIG_FEED)
    check("config MU_EDK2_DIR == expected feed path", mu == CONFIG_FEED, mu)
    # 1. config feed: every searched location ABSENT
    print(f"config_feed_root {verdict(feed)} {feed}")
    check("config feed root ABSENT", not feed.exists())
    check("config ancestor UniXNU ABSENT", not Path("/home/signalss/a71/UniXNU").exists())
    for rel in ("BaseTools/Source/C/bin/GenFw",
                "BaseTools/BinWrappers/PosixLike/GenFw",
                "BaseTools/Source/C/GenFw",
                "BaseTools/Source/C/GenFw/GenFw.c"):
        p = feed / rel
        print(f"config_search {p} {verdict(p)}")
        check(f"config absent {rel}", not p.exists())
    binroot = feed / "BaseTools/Bin"
    print(f"config_search {binroot} {verdict(binroot)}")
    check("config absent BaseTools/Bin (no *GenFw* hits)", not binroot.exists()
          and bounded_genfw_hits(feed / "BaseTools") == [])
    # 2. in-tree feed: GenFw PRESENT at script gate + wrappers + extdep
    print(f"intree_root {verdict(INTREE)} {INTREE}")
    check("in-tree Mu_Basecore dir PRESENT", INTREE.is_dir())
    gate = INTREE / "BaseTools/Source/C/bin/GenFw"
    print(f"intree_search {gate} {verdict(gate)}")
    check("in-tree script-gate GenFw PRESENT exec", gate.is_file() and os.access(gate, os.X_OK))
    wrap = INTREE / "BaseTools/BinWrappers/PosixLike/GenFw"
    print(f"intree_search {wrap} {verdict(wrap)}")
    check("in-tree BinWrappers GenFw PRESENT exec", wrap.is_file() and os.access(wrap, os.X_OK))
    srcc = INTREE / "BaseTools/Source/C/GenFw/GenFw.c"
    print(f"intree_search {srcc} {verdict(srcc)}")
    check("in-tree Source/C/GenFw source PRESENT", srcc.is_file())
    hits = bounded_genfw_hits(INTREE / "BaseTools")
    print(f"intree bounded GenFw hits={len(hits)}")
    for h in hits:
        print(f"  hit {h} {verdict(h)}")
    check("in-tree bounded walk finds script-gate GenFw", str(gate) in hits)
    extdep = INTREE / "BaseTools/Bin/Mu-Basetools_extdep/Linux-x86/GenFw"
    check("in-tree Bin extdep Linux-x86 GenFw PRESENT exec",
          extdep.is_file() and os.access(extdep, os.X_OK), verdict(extdep))
    check("in-tree MdeModulePkg PRESENT", (INTREE / "MdeModulePkg").is_dir())
    brotli = INTREE / "MdeModulePkg/Library/BrotliCustomDecompressLib/brotli"
    print(f"intree brotli dir {verdict(brotli)} entries={len(list(brotli.iterdir())) if brotli.is_dir() else '-'}")
    check("in-tree brotli/c/include ABSENT (empty brotli dir)",
          brotli.is_dir() and not (brotli / "c/include").exists()
          and len(list(brotli.iterdir())) == 0)
    if (INTREE / ".git").exists():
        r = subprocess.run(["git", "-C", str(INTREE), "rev-parse", "HEAD"],
                           capture_output=True, text=True, timeout=15)
        check("in-tree git rev-parse HEAD == b4c49a7f token",
              r.returncode == 0 and r.stdout.strip() == INTREE_SHA, r.stdout.strip())
    else:
        block("in-tree .git", "absent, cannot rev-parse")
    # 3. R08/R11 success method + R09 diff (log tokens)
    logs = ROOT / "logs"
    def logtext(name):
        p = logs / name
        if p.exists():
            return p.read_text(errors="ignore")
        block(f"log {name}", "missing")
        return ""
    for name in ("phase-r08fd2-build.log", "phase-r11fd2-build.log"):
        t = logtext(name)
        edk = [ln.strip() for ln in t.splitlines() if "EDK_TOOLS_PATH" in ln]
        check(f"{name} EDK_TOOLS_PATH=config feed",
              any(EDK_TOOLS_PATH_TOKEN in ln for ln in edk), edk[:1])
        check(f"{name} PACKAGES_PATH has config feed, not in-tree segment",
              CONFIG_FEED in t and f":{INTREE}:" not in t.replace(" ", ""))
    t09 = logtext("phase-r09fd2-build.log")
    edk09 = [ln.strip() for ln in t09.splitlines() if "EDK_TOOLS_PATH" in ln]
    check("r09 retry EDK_TOOLS_PATH=in-tree Mu_Basecore",
          any(f"EDK_TOOLS_PATH   = {INTREE}/BaseTools" in ln for ln in edk09), edk09[:1])
    stop = logtext("phase-r09fd2-stop.log")
    check("r09 stop ScmDxe PE32/DXE_DEPEX exact line",
          "File Type 'PE32' of File ScmDxe.efi" in stop and "DXE_DEPEX" in stop)
    check("r09 stop BUILD_RC=1 + patch phase PASS context",
          "BUILD_RC=1" in stop and "probe PASS" in stop)
    gate_log = logtext("phase-r09fd2-gate.log")
    check("r09 gate GenFw missing under config feed",
          "GenFw missing" in gate_log and CONFIG_FEED in gate_log)
    # PREFLIGHT check 3c exact
    pre = (ROOT / "scripts/test-preflight.py").read_text(errors="ignore")
    check("preflight harness 3c MU_EDK2_DIR+MdeModulePkg+GenFw",
          "3c MU_EDK2_DIR dir + MdeModulePkg + GenFw" in pre
          and "BaseTools/Source/C/bin/GenFw" in pre)
    prea = (ROOT / "PREFLIGHT-AUDIT.md").read_text(errors="ignore") if (ROOT / "PREFLIGHT-AUDIT.md").exists() else ""
    check("preflight audit records GenFw file PASS under MU_EDK2_DIR",
          "BaseTools/Source/C/bin/GenFw" in prea and "MU_EDK2_DIR" in prea)
    # audit tokens
    if AUDIT.exists():
        check_audit_text("live", AUDIT.read_text(errors="ignore"))
    else:
        block("audit GENFWDIAG-AUDIT.md", "missing")


EDK_TOOLS_PATH_TOKEN = f"EDK_TOOLS_PATH   = {CONFIG_FEED}/BaseTools"


def seed():
    if not AUDIT.exists():
        block("seed audit", "missing")
        print("RESULT BLOCKED")
        return 2
    prod_before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
    t = AUDIT.read_text(errors="ignore")
    assert CONFIG_FEED in t
    t2 = t.replace(CONFIG_FEED, "/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084X")
    SCRATCH.mkdir(parents=True, exist_ok=True)
    seed_path = SCRATCH / "seed-audit.md"
    seed_path.write_text(t2)
    try:
        seeded_fails = check_audit_text("seeded", seed_path.read_text(errors="ignore"))
    finally:
        seed_path.unlink(missing_ok=True)
    prod_ok = hashlib.sha256(AUDIT.read_bytes()).hexdigest() == prod_before
    check("seed production audit untouched", prod_ok)
    check("seed tmp copy removed", not seed_path.exists())
    try:
        SCRATCH.rmdir()
    except OSError:
        pass
    if seeded_fails and prod_ok and not blocked:
        print("seeded verify FAILed as required (rc1 by design)")
        print("RESULT FAIL (seeded copy, rc=1 as required)")
        return 1
    print("RESULT FAIL (seed did not discriminate)")
    return 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true",
                    help="flip config-feed path token in tmp audit copy; seeded verify must FAIL")
    args = ap.parse_args()
    if args.seed:
        return seed()
    normal()
    if blocked:
        print("RESULT BLOCKED")
        return 2
    print("RESULT " + ("FAIL" if fails else "PASS") + (f" ({len(fails)} fails)" if fails else ""))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
