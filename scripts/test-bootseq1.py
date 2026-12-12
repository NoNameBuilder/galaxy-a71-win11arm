#!/usr/bin/env python3
"""BOOTSEQ1 harness (stdlib only). Recomputes image sha256+size live for
the BOOTSEQ1 sequence images and asserts the full values quoted in
BOOTSEQ1-AUDIT.md; checks flash-plan table_match for orig+bisect(+FD16);
runs validator on real PHOTO-INTAKE.md asserting rc1 INTAKE-INCOMPLETE
matches the audit token; checks FD17 READY-PENDING live state.
--seed flips the orig sha token in a tmp copy of the audit -> FAIL rc1.
Scratch: tmp/phase-bootseq1/ (seed copy only, removed).
"""
import argparse
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "BOOTSEQ1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-bootseq1"

IMAGES = {
    "out/Mu-hakios-orig.img": (1488896, "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188"),
    "out/Mu-a71-boot-bisect.img": (1517568, "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"),
    "out/Mu-a71-boot16-fd16.img": (1564672, "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a"),
    "out/Mu-a71-boot-r08rev.img": (1564672, "7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb"),
    "out/Mu-a71-boot-r11rev.img": (1564672, "cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b"),
    "out/Mu-a71-boot-r09rev.img": (1564672, "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d"),
}
TOKENS = [
    "BOOTSEQ1-STEP1-ORIG=82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188",
    "BOOTSEQ1-STEP2-BISECT=c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82",
    "BOOTSEQ1-STEP3-FD16=daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a",
    "FD17HAKIOS1-STATUS=READY-PENDING",
    "BOOTSEQ1-VALIDATOR-REAL=INTAKE-INCOMPLETE",
    "BOOTSEQ1-VALIDATOR-TARGET=INTAKE-COMPLETE",
    "BOOTSEQ1-WORST-FLASHES=6",
    "PIT-GO",
    "VolDn+Power",
    "5ed9f29eb5c14461825aceb9b23ef876bd80cbfa8bf95ecdf3b3398f4d9305bb",
    "51c38c40f1e14975dfb9a32edf28d6ae9301260afbedbd81ab0236315d8a0270",
]


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def validate(audit_text):
    fails = []
    for tok in TOKENS:
        if tok not in audit_text:
            fails.append(f"audit missing token {tok[:60]}")
    for rel, (size, want) in IMAGES.items():
        p = ROOT / rel
        if not p.is_file():
            fails.append(f"missing image {rel}")
            continue
        if p.stat().st_size != size:
            fails.append(f"{rel} size {p.stat().st_size} != {size}")
        got = sha256(p)
        if got != want:
            fails.append(f"{rel} sha {got[:16]} != pinned {want[:16]}")
        if want not in audit_text:
            fails.append(f"audit missing full sha for {rel}")
    # flash-plan: orig + bisect (+fd16) table_match=true with sha
    for rel in ("out/Mu-hakios-orig.img", "out/Mu-a71-boot-bisect.img",
                "out/Mu-a71-boot16-fd16.img"):
        r = subprocess.run([sys.executable, str(ROOT / "scripts/flash-plan.py"), rel],
                           cwd=str(ROOT), capture_output=True, text=True, timeout=60)
        out = (r.stdout or "") + (r.stderr or "")
        base = Path(rel).name
        if r.returncode != 0 or "table_match=true" not in out or base not in out \
                or IMAGES[rel][1] not in out:
            fails.append(f"flash-plan {rel} rc={r.returncode} no table_match/sha")
    # validator on real intake: rc1 INTAKE-INCOMPLETE (blank template)
    r = subprocess.run([sys.executable, str(ROOT / "scripts/validate-photo-intake.py"),
                        str(ROOT / "PHOTO-INTAKE.md")],
                       cwd=str(ROOT), capture_output=True, text=True, timeout=60)
    out = (r.stdout or "") + (r.stderr or "")
    if r.returncode != 1 or "INTAKE-INCOMPLETE" not in out:
        fails.append(f"validator real intake rc={r.returncode} (want rc1 INTAKE-INCOMPLETE)")
    if "BOOTSEQ1-VALIDATOR-REAL=INTAKE-INCOMPLETE" not in audit_text:
        fails.append("audit validator token != live rc1 outcome")
    # FD17 state: audit says READY-PENDING; fail loudly if it landed
    fd17_audit = ROOT / "FD17HAKIOS1-AUDIT.md"
    fd17_imgs = [p for p in (ROOT / "out").glob("*fd17*")] + \
                [p for p in (ROOT / "out").glob("*boot17*")]
    if (fd17_audit.exists() or fd17_imgs) and \
            "FD17HAKIOS1-STATUS=READY-PENDING" in audit_text:
        fails.append("FD17 landed but audit still READY-PENDING (stale audit)")
    return fails


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    audit_text = AUDIT.read_text(encoding="utf-8")
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        flipped = SCRATCH / "BOOTSEQ1-flip.md"
        try:
            flipped.write_text(
                audit_text.replace(IMAGES["out/Mu-hakios-orig.img"][1], "0" * 64),
                encoding="utf-8")
            fails = validate(flipped.read_text(encoding="utf-8"))
            if fails:
                print(f"SEED_EXPECTED_FAIL fails={fails[:3]}")
                return 1
            print("FAIL seed: flipped audit accepted")
            return 1
        finally:
            flipped.unlink(missing_ok=True)
    fails = validate(audit_text)
    for f in fails:
        print(f"FAIL {f}")
    print(f"RESULT {'PASS' if not fails else 'FAIL'} fails={len(fails)}")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
