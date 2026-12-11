#!/usr/bin/env python3
"""ASSETS3 live census tokens: out/*.img names/sizes vs ASSETS2, audit tokens.

Stdlib only. No re-hash (single sha256sum pass owns live shas, recorded in
ASSETS3-AUDIT.md + logs/phase-assets3-live.log). Checks: each ASSETS2 img
name+sha token in audit, live listdir names/sizes census, oversize recount,
r09rev/boot12-fd12 absent live+audit, DF_FREE recorded token in audit and
live free > 7441920000 gate. --seed: flip first sha prefix in tmp audit
copy under tmp/phase-assets3/, verify -> FAIL rc1; seed copy self-cleans.
"""
import argparse, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS3-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets3"
EXPECTED = {
    "Mu-a71-boot-bisect.img": (1517568, "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"),
    "Mu-a71-boot-pristine.img": (1488896, "d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7"),
    "Mu-a71-boot-seclog.img": (1542144, "75bfa64ccfa38ca780d7d000f40a3a114162e1b4cef5cac44bc36ddb5dd979e3"),
    "Mu-a71-boot-memmaprev.img": (1564672, "731d8033f04e418cb1a4f73328b027abd5a79d0d06ec2c8b8823d28077fe01d4"),
    "Mu-a71-boot12.img": (1564672, "81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5"),
    "Mu-a71-boot11.img": (1564672, "592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17"),
    "Mu-a71-boot10.img": (1533952, "ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032"),
    "Mu-a71-boot9.img": (1533952, "4e8d31c83ecf82762b187b8b5994f28ac8a2de16e4f4fa0c457a0aa0d39c4143"),
    "Mu-a71-boot.img": (1519616, "f2cd324ddc4b9f31d82a714c1dbb8d537ef8d952a1d4a81a4e3757bf076ef5aa"),
    "a71-esp-rehearsal.img": (805340672, "e7b5dc9ec37080b57000d00673bb013d43fe95de1d4f8345f9701d61762415be"),
    "a71-winpe.img": (1677721600, "b4147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7"),
    "Mu-a71-boot-r08rev.img": (1564672, "7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb"),
    "Mu-a71-boot-r11rev.img": (1564672, "cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b"),
}
ABSENT = ["Mu-a71-boot-r09rev.img", "Mu-a71-boot12-fd12.img"]
PROVEN_FIT = 1533952
GATE = 7441920000
DF_TOKEN = "DF_FREE 8724459520"
CHECKS = 0
FAILS = []

def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok

def verify(audit_text):
    for name, (size, sha) in EXPECTED.items():
        check(f"{name} name in audit", name in audit_text)
        check(f"{name} sha in audit", sha in audit_text, f"missing sha token for {name}")
    for name in ABSENT:
        check(f"{name} ABSENT in audit", f"{name} ABSENT" in audit_text)
        check(f"{name} absent live", not (ROOT / "out" / name).exists())
    live = {p.name: p.stat().st_size for p in sorted((ROOT / "out").glob("*.img"))}
    print(f"CENSUS live={sorted(live.items())}")
    check("live img names == ASSETS2 13", set(live) == set(EXPECTED), f"live={sorted(live)}")
    for name, (size, sha) in EXPECTED.items():
        if name in live:
            check(f"{name} live size", live[name] == size, f"live={live[name]} exp={size}")
    over = sum(1 for s in live.values() if s > PROVEN_FIT)
    print(f"OVERSIZE count={over} threshold={PROVEN_FIT}")
    check("oversize >1533952 count == 8", over == 8, f"live={over}")
    check("audit oversize count token", "oversize count 8" in audit_text.lower())
    st = os.statvfs(ROOT)
    free = st.f_bavail * st.f_frsize
    print(f"DF_FREE_LIVE {free} gate={GATE}")
    check("live free > 7441920000 gate", free > GATE, f"free={free}")
    check("df token as found in audit", DF_TOKEN in audit_text, f"missing {DF_TOKEN!r}")
    check("embedded-FD not repeated token", "Embedded-FD checks NOT repeated" in audit_text)

def flipped(sha):
    return ("1" if sha[0] == "0" else "0") + sha[1:]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.is_file() else ""
    check("ASSETS3-AUDIT.md present", AUDIT.is_file())
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-audit.md"
        first_name = next(iter(EXPECTED))
        orig = EXPECTED[first_name][1]
        seeded = audit_text.replace(orig, flipped(orig), 1)
        seed_path.write_text(seeded)
        print(f"SEED audit copy={seed_path} flipped sha-prefix {orig[:8]}->{flipped(orig)[:8]} for {first_name}")
        try:
            verify(seed_path.read_text(errors="replace"))  # must FAIL on sha token
        finally:
            seed_path.unlink(missing_ok=True)
            try:
                SCRATCH.rmdir()
            except OSError:
                pass
        print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS} seed rc1 expected={bool(FAILS)}")
        return 1 if FAILS else 0
    verify(audit_text)
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS}")
    return 0 if not FAILS else 1

if __name__ == "__main__":
    sys.exit(main())
