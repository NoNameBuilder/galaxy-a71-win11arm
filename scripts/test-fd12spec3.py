#!/usr/bin/env python3
"""FD12SPEC3 harness (stdlib only, bounded reads of audits/logs only).

Asserts FD12SPEC3-AUDIT.md tokens (STOP v2 S1/S2/S3 + emitter
provenance FfsInfStatement.py:519/620, Section.py:134 + format string,
VERDICT-A-IN-TREE-GENFDS, Any-match STOP NEGATIVE, MODE-A feed GenFds
presence-only gate, NF1-NF3 non-fixes, unchanged pack/89/collision,
FEEDRESTORE snapshot) and live log checks (S1/S2/S3 in both r09fd2/3
edk2diag logs, S1 in both stop logs). --seed: flip FfsInfStatement ->
FfsInfStatementX in tmp audit copy under tmp/phase-fd12spec3/; must
FAIL rc1, production audit untouched (sha before/after), seed copy +
scratch dir removed.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-fd12spec3"
AUDIT = ROOT / "FD12SPEC3-AUDIT.md"
FD3_DIAG = ROOT / "logs" / "phase-r09fd3-edk2diag.log"
FD2_DIAG = ROOT / "logs" / "phase-r09fd2-edk2diag.log"
FD3_STOP = ROOT / "logs" / "phase-r09fd3-stop.log"
FD2_STOP = ROOT / "logs" / "phase-r09fd2-stop.log"
S1 = ("File Type 'PE32' of File ScmDxe.efi in "
      "Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf is not same "
      "with file type 'DXE_DEPEX' from Rule in FDF")
S2 = ("Trying to apply common rule RULE.COMMON.DXE_DRIVER.BINARY for INF "
      "Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf")
S3 = ("Packing binaries from inf file : "
      "Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf")
INTREE_SHA = "b4c49a7fbd6172980d61960cb5a8eea5832b1fae"
BOOT12_SHA = "81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5"


def verify(text):
    fails = []

    def chk(cond, msg):
        if not cond:
            fails.append(msg)

    for tok in (
        S1,
        S2,
        S3,
        "FfsInfStatement.py:519",
        "FfsInfStatement.py:620",
        "/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/Python/GenFds/FfsInfStatement.py:620",
        "GenFdsGlobalVariable.VerboseLogger ('Trying to apply common rule %s for INF %s' % (RuleName, self.InfFileName))",
        'GenFdsGlobalVariable.VerboseLogger( "Packing binaries from inf file : %s" %self.InfFileName)',
        "Section.py:134",
        "/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/Python/GenFds/Section.py:134",
        "is not same with file type \\'%s\\' from Rule in FDF",
        "VERDICT-A-IN-TREE-GENFDS",
        "STOP NEGATIVE",
        "Any-match",
        "Want To Find Rule Name is : RULE.COMMON.DXE_DRIVER.BINARY",
        "ScmDxeLA",
        "mu_basecore-8f10084c",
        "/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/Python/GenFds/FfsInfStatement.py",
        "/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/Python/GenFds/Section.py",
        "FEED_GENFDS_FFS_OK",
        "FEED_GENFDS_SECTION_OK",
        "head -n 20",
        "presence-only",
        "INF DEPEX patch in COPY only",
        "NOT RECOMMENDED / not needed",
        "DEPEX is PRESENT",
        "[Depex]",
        "TRUE",
        "Alternate GenFw binary — insufficient alone",
        "does not address the GenFds failure",
        "mixed FORBIDDEN",
        "refutes mixing-only",
        INTREE_SHA,
        "b4c49a7f",
        "b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82",
        "7441920000",
        "13989396480",
        "Mu-a71-boot12.img",
        "Mu-a71-boot12-fd12.img",
        BOOT12_SHA,
        "81fbd008",
        "**89**",
        "pack-bootimg.py",
        "FD12SPEC2-AUDIT.md",
        "FEEDRESTORE-AUDIT.md",
        "FEEDRESTORE_VERDICT=STOP-NEGATIVE-FETCH-RC1-FEED-ABSENT",
        "FEED_ABSENT",
        "Gate 9",
        "Gate 3A",
    ):
        chk(tok in text, f"audit missing token {tok!r}")

    # --- live log checks (bounded reads of evidence logs only) ---
    for path, toks in ((FD3_DIAG, (S1, S2, S3)),
                       (FD2_DIAG, (S1, S2, S3)),
                       (FD3_STOP, (S1,)),
                       (FD2_STOP, (S1,))):
        chk(path.is_file(), f"evidence log missing {path}")
        if path.is_file():
            log_text = path.read_text(errors="ignore")
            for tok in toks:
                chk(tok in log_text, f"{path.name} missing token {tok[:40]!r}")
    return fails


def main():
    if not AUDIT.exists():
        print("RESULT BLOCKED (audit missing)")
        return 2
    text = AUDIT.read_text(errors="ignore")
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        seed_text = text.replace("FfsInfStatement", "FfsInfStatementX")
        flipped = ("FfsInfStatement.py" not in seed_text
                   and "FfsInfStatementX.py" in seed_text)
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        seed_path.write_text(seed_text)
        try:
            fails = verify(seed_text) if flipped else ["seed flip FfsInfStatement->FfsInfStatementX did not apply"]
            after = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
            if after != before:
                fails.append("production audit changed during seed")
            if fails:
                print(f"SEED FAIL as required ({len(fails)} failures):")
                for f in fails:
                    print(f"  FAIL {f}")
                return 1
            print("SEED UNEXPECTEDLY PASSED")
            return 2
        finally:
            seed_path.unlink(missing_ok=True)
            try:
                SCRATCH.rmdir()
            except OSError:
                pass
    fails = verify(text)
    if fails:
        print(f"FAIL ({len(fails)} failures):")
        for f in fails:
            print(f"  FAIL {f}")
        return 1
    print("PASS: STOP v2 S1/S2/S3 any-match STOP NEGATIVE, GenFds emitter "
          "FfsInfStatement.py:519/620 + Section.py:134 provenance, MODE-A "
          "feed GenFds presence-only gate, NF1-NF3 non-fixes, unchanged "
          "MODE tree/collision/89-desc/pack, FEEDRESTORE snapshot")
    return 0


if __name__ == "__main__":
    sys.exit(main())
