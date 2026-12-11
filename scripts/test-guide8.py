#!/usr/bin/env python3
"""GUIDE8 harness: TEST-GUIDE.md GUIDE7 fix-spec tokens (R1-R10) + ok preserved.

Stdlib only. Default: check live TEST-GUIDE.md, exit 0/1.
--seed: strip R1 do-not-reflash token from a tmp copy -> must FAIL (exit 1).
Scratch only tmp/phase-guide8/.
"""
import argparse
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
R1_TOKEN = "do not reflash boot10/boot11 just to recreate Stage 0"
AP_PARENT = ("(exact AP tarball named in §3 below must be downloaded first "
             "— it is not present on this host yet; until it arrives the "
             "phone may not boot Android after a `--BOOT` flash, "
             "recovery/Download Mode remain reachable)")
EXPECTED_SHA = "939ca9dd426afe08d4afa3ef3d5e8d85a96c6fde4a8575f3cebc248152ff2920"

CHECKS = [
    # R1: BISECT order, FD2 first, do-not-reflash verbatim (BISECT-PROTOCOL Stage 0)
    ("R1 do-not-reflash verbatim", R1_TOKEN),
    ("R1 Stage0 skipped token", '"Stage 0 skipped — phone already off"'),
    ("R1 FD2 first", "FD2 bisect first"),
    ("R1 Stage1 heading", "Stage 1 — FD2 bisect first (always)"),
    ("R1 bisect flash cmd", "heimdall flash --BOOT out/Mu-a71-boot-bisect.img"),
    ("R1 sha verify cmd (boot12)", "sha256sum out/Mu-a71-boot-bisect.img out/Mu-a71-boot-pristine.img out/Mu-a71-boot12.img"),
    ("R1 old cmds only in do-not-run", "Do not run `heimdall flash --BOOT out/Mu-a71-boot10.img` or `heimdall flash --BOOT out/Mu-a71-boot11.img` to reproduce the frozen screen for the photo"),
    # R2: detect positive-only + BOOT overwrite / AP absent
    ("R2 detect positive-only", "Continue only on a positive `heimdall detect` (stop if it does not detect the phone)"),
    ("R2 BOOT overwrite AP absent", "BOOT overwrite risk — stock AP is absent:"),
    ("R2 AP not present + may not boot Android", "is **not present locally yet**, and until it arrives the phone may not boot Android after a bisect flash"),
    ("R2 stop on mismatch", "artifacts table first (stop on mismatch)"),
    # R1/R4 Stage 1.5 + Stage 2 gates, boot12 reconcile
    ("R6 pristine gate verbatim-ish", "Flash the pristine control **only if FD2 class A**"),
    ("R6 pristine flash cmd", "heimdall flash --BOOT out/Mu-a71-boot-pristine.img"),
    ("R4 boot12 gate", "Flash boot12 **only if FD2 passes DxeCore**"),
    ("R4 BISECT boot11 gate verbatim", "flash boot11 **only if FD2 passes DxeCore**"),
    ("R4 boot12 flash cmd", "heimdall flash --BOOT out/Mu-a71-boot12.img"),
    ("R4 equivalence note", "boot12 is the canonical repack of that boot11-class image, functionally the same, delta = embedded FD only"),
    ("R4 NOT a hang-fix", "NOT a hang-fix"),
    # R3: live FD sha, old FD marked prior/not-live; R4 boot11 superseded row kept
    ("R3 live windows11 FD sha", "FD `out/SILICIUM_UEFI-windows11.fd` 3145728 B, sha256 `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82`"),
    ("R3 prior FD not live", "prior FD sha256 `5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1` is **not** the live FD"),
    ("R4 boot12 sha row", "81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5"),
    ("R4 boot11 row superseded", "superseded by boot12 canonical repack (same size, embedded FD only differs)"),
    ("R4 boot11 sha kept historical", "592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17"),
    # R6: bisect + pristine status rows
    ("R6 bisect row sha/size", "`out/Mu-a71-boot-bisect.img` (FD2 bisect) | 1517568 B, sha256 `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` — Stage 1 first"),
    ("R6 pristine row sha/size", "`out/Mu-a71-boot-pristine.img` (pristine control) | 1488896 B, sha256 `d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7` — Stage 1.5 only if FD2 class (A)"),
    # R7/R8 drivers staging present-tense fix
    ("R7 tas build-then-stage", "build on the Windows host, then stage at `vendor/drivers/tas256X_win/` (not present on this host yet) holding exactly `tas256X_win.inf` + `tas256X_win.sys` + `tas256X_win.cat`"),
    ("R8 uke reconcile note", "this host currently has only `vendor/drivers/uke_ufs/README-STAGING.txt`, no uke INF staged; reconcile the subdir name with `WINDOWS-HOST-GUIDE` before staging"),
    ("R8 uke proposed subdir kept", "`vendor/drivers/Storage/UKEUFS/` per `WINDOWS-HOST-GUIDE.md` §4"),
    # R9 touch
    ("R9 no staged/proven touch", "No staged/proven Windows touch driver for the A71's touch controller exists in this project"),
    ("R9 fingertips trio ignored", "vendor holds an un-staged, allowlist-ignored `fingertips556a` trio"),
    ("R9 touch patch comment-only kept", "the touch patch is comment-only, documenting the absence of a staged/proven driver"),
    # R10 intro framing
    ("R10 boot10 device-flash framing", "boot10 was later device-flashed and hangs at the DxeCore Length ASSERT"),
    ("R10 still not Windows boot", "that is still not a Windows boot"),
    # G8-6 pointer (token prefix preserved for guide3/guide4)
    ("G8-6 bisect pointer hardened", "Full flash+photo bisect order: BISECT-PROTOCOL.md (Stages 0-3 incl. 1.5 pristine control; boot12 supersedes boot11 pending protocol update"),
    # R11-R18 ok rows preserved (spot tokens)
    ("R11 ISO export preserved", "export WIN11ARM_ISO=/home/signalss/Downloads/Win11_ARM64.iso"),
    ("R12 ESP nowhere preserved", "ESP slice — **not deployed anywhere.**"),
    ("R13 WinPE sha preserved", "b4147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7"),
    ("R14 boot10 sha preserved", "ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032"),
    ("R15 release verify preserved", "(cd out && sha256sum -c ../SHA256SUMS.txt)"),
    ("R16 PIT capture preserved", "heimdall print-pit > tmp/phase-flash-pit.txt"),
    ("R17 drivers-dir preserved", "`--drivers-dir vendor/drivers`"),
    ("R18 SM-A715F only preserved", "SM-A715F only"),
    # Absent: old wrong instructions (semantic phrases, not raw cmds kept in do-not context)
    ("absent old photo-reflash rationale", ("flashing again is only useful **to get the photo**", False)),
    ("absent old flash-only-to-reproduce", ("only to reproduce the frozen screen for the photo, not expecting it to boot further", False)),
    ("absent old FD presented as live", ("FD `out/SILICIUM_UEFI-windows11.fd` 3145728 B, sha256 `5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1`", False)),
    ("absent old absolute touch claim", ("No Windows touch driver for the A71's touch controller exists in this project", False)),
    ("absent old tas present-tense", ("**tas256X audio driver:** staged at", False)),
]


def norm(text):
    return re.sub(r"\s+", " ", text)


def run(text, label):
    flat = norm(text)
    fails = 0
    for entry in CHECKS:
        name, token = entry[0], entry[1]
        want = True
        if isinstance(token, tuple):
            token, want = token
        ok = (token in flat) == want
        print(f"{'PASS' if ok else 'FAIL'} {label} {name}")
        fails += 0 if ok else 1
    count = flat.count(norm(AP_PARENT))
    ok = count >= 3
    print(f"{'PASS' if ok else 'FAIL'} {label} R5 AP-absent parenthetical x3 (count={count})")
    fails += 0 if ok else 1
    return fails


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    ap.add_argument("--guide", default=str(ROOT / "TEST-GUIDE.md"))
    args = ap.parse_args()
    guide = pathlib.Path(args.guide)
    text = guide.read_text(encoding="utf-8")
    if args.seed:
        scratch = ROOT / "tmp" / "phase-guide8"
        scratch.mkdir(parents=True, exist_ok=True)
        seeded = scratch / "seed-guide.md"
        seeded.write_text(text.replace(R1_TOKEN, "R1_TOKEN_REMOVED"), encoding="utf-8")
        print(f"SEED guide={seeded} stripped {R1_TOKEN}")
        fails = run(seeded.read_text(encoding="utf-8"), "seed")
        print(f"SEED RESULT fails={fails} expectedFAIL={'YES' if fails else 'NO'}")
        return 1 if fails else 0
    fails = run(text, "live")
    sha = hashlib.sha256(guide.read_bytes()).hexdigest()
    sha_ok = sha == EXPECTED_SHA
    print(f"{'PASS' if sha_ok else 'FAIL'} live TEST-GUIDE sha256 ({sha})")
    fails += 0 if sha_ok else 1
    total = len(CHECKS) + 1 + 1
    print(f"RESULT pass={total - fails}/{total} fail={fails}")
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
