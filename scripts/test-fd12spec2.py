#!/usr/bin/env python3
"""FD12SPEC2 harness (stdlib only, bounded reads; seed writes tmp copy).

Asserts audit tokens (MODE-B/MODE-A, in-tree GenFw path, ScmDxe +
exact PE32/DXE_DEPEX diag, STOP NEGATIVE, config-feed token, mixed
FORBIDDEN, MU_EDK2_DIR/EDK_TOOLS_PATH, in-tree + canonical FD shas,
disk tokens, boot12 collision + distinct name, R09FD3 snapshot) and
live bounded checks (one listdir of /home/signalss/a71, in-tree GenFw
exists+exec). --seed: flip MODE-B -> MODE-A in tmp audit copy under
tmp/phase-fd12spec2/; must FAIL rc1, production audit untouched
(sha before/after), seed copy + scratch dir removed.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import os
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-fd12spec2"
AUDIT = ROOT / "FD12SPEC2-AUDIT.md"
A71_DIR = pathlib.Path("/home/signalss/a71")
INTREE_GENFW = A71_DIR / "uefi" / "Mu_Basecore" / "BaseTools" / "Source" / "C" / "bin" / "GenFw"
INTREE_TOKEN = "/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw"
INTREE_SHA = "b4c49a7fbd6172980d61960cb5a8eea5832b1fae"
CANON_FD_SHA = "b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82"
BOOT12_SHA = "81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5"
SCMDXE_DIAG = ("File Type 'PE32' of File ScmDxe.efi in "
               "Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf is not same "
               "with file type 'DXE_DEPEX' from Rule in FDF")


def verify(text):
    fails = []

    def chk(cond, msg):
        if not cond:
            fails.append(msg)

    for tok in (
        "MODE-B",
        "MODE-A",
        INTREE_TOKEN,
        "ScmDxe",
        "ScmDxeLA",
        SCMDXE_DIAG,
        "STOP NEGATIVE",
        "mu_basecore-8f10084c",
        "/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/C/bin/GenFw",
        "mixed FORBIDDEN",
        "MU_EDK2_DIR+EDK_TOOLS_PATH both scratch copy",
        "MU_EDK2_DIR",
        "EDK_TOOLS_PATH",
        INTREE_SHA,
        "b4c49a7f",
        CANON_FD_SHA,
        "b6444567",
        "13989396480",
        "7441920000",
        "989855744",
        "81fbd008",
        BOOT12_SHA,
        "Mu-a71-boot12.img",
        "Mu-a71-boot12-fd12.img",
        "R09FD3-AUDIT.md",
        "MODE-B consistent in-tree feed did NOT cure the ScmDxeLA failure",
        "refutes the mixing-only hypothesis",
        "not another in-tree mode",
        "MU_EDK2_DIR=$PWD/tmp/phase-r09fd3/uefi/Mu_Basecore",
        "**89**",
        "FD12SPEC-AUDIT.md",
        "Gate 3A",
        "Gate 8",
        "Gate 9",
    ):
        chk(tok in text, f"audit missing token {tok!r}")

    # --- live bounded checks (single listdir + fixed-path exec) ---
    chk(A71_DIR.is_dir(), "/home/signalss/a71 missing")
    if A71_DIR.is_dir():
        names = os.listdir(A71_DIR)
        chk("uefi" in names, "a71 listdir missing uefi (bounded check)")
    chk(INTREE_GENFW.is_file(), f"in-tree GenFw missing {INTREE_GENFW}")
    if INTREE_GENFW.is_file():
        chk(bool(INTREE_GENFW.stat().st_mode & 0o111), "in-tree GenFw not exec")
    return fails


def main():
    if not AUDIT.exists():
        print("RESULT BLOCKED (audit missing)")
        return 2
    text = AUDIT.read_text(errors="ignore")
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        seed_text = text.replace("MODE-B", "MODE-A")
        flipped = seed_text != text and "MODE-B" not in seed_text
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        seed_path.write_text(seed_text)
        try:
            fails = verify(seed_text) if flipped else ["seed flip MODE-B->MODE-A did not apply"]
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
    print("PASS: MODE-A/MODE-B tree, in-tree GenFw path+exec, ScmDxe "
          "PE32/DXE_DEPEX STOP NEGATIVE, mixed FORBIDDEN, in-tree "
          "b4c49a7f + canonical FD b6444567 sentinels, disk "
          "13989396480 snapshot / 7441920000 gate, boot12 collision + "
          "distinct fd12 name, R09FD3 MODE-B imported known-negative")
    return 0


if __name__ == "__main__":
    sys.exit(main())
