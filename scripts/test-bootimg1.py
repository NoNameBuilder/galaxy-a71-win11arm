#!/usr/bin/env python3
"""BOOTIMG1 harness (stdlib only). Live re-hash BOOTSEQ1 candidate imgs;
assert exist+size+sha MATCH+fit, embedded FD (ANDROID! v1, page from header,
zlib31, plain=464+FD), standalone equality, flash-table token counts, FD17 landed-mid-lane check.
--seed flips orig size token in tmp copy of audit -> FAIL rc1.
Writes only under tmp/phase-bootimg1/."""
import argparse, hashlib, struct, sys, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "BOOTIMG1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-bootimg1"
BOOT_PART = 67108864
SHIM_SHA = "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
# name: (size, img_sha, expected_embedded_fd_sha, standalone_fd_or_None)
CAND = {
 "Mu-hakios-orig.img": (1488896, "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188", "b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721", None),
 "Mu-a71-boot-bisect.img": (1517568, "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82", "0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f", "SILICIUM_UEFI-windows2.fd"),
 "Mu-a71-boot16-fd16.img": (1564672, "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a", "1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d", None),
 "Mu-a71-boot-r08rev.img": (1564672, "7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb", "676167cc503ae2de423cfbf50302fa9979af5c93dbee4821c0c2d0b3e680a1a3", None),
 "Mu-a71-boot-r11rev.img": (1564672, "cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b", "001cf95bd2ed1cbc4c4d69ad8ae94a3b0e1aa736720daad37a90a4346d25753e", None),
 "Mu-a71-boot-r09rev.img": (1564672, "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa", None),
 "Mu-a71-boot15-fd15.img": (1564672, "d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed", "9d5cf2e455a7e1f07b32208293245c763fde8f988ebe49b7329324d558815013", None),
 "Mu-hakios-fd17.img": (1564672, "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56", "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c", None),
}
FLASH_ZERO = set()  # FD17 entry landed mid-lane; final measure 1/1 for all candidates

def sha(b): return hashlib.sha256(b).hexdigest()
def fsha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""): h.update(c)
    return h.hexdigest()

def validate(text):
    fails = []
    for tok in ("BOOTIMG1-VERDICT=BOOTIMG-READY", "BOOTIMG1-STEP1=READY", "BOOTIMG1-STEP2=READY",
                "BOOTIMG1-STEP3-FD16-FALLBACK=READY", "BOOTIMG1-STEP3-FD17=READY",
                "BOOTIMG1-STEP4-R08REV=READY", "BOOTIMG1-STEP4-R11REV=READY", "BOOTIMG1-STEP4-R09REV=READY",
                f"BOOTIMG1-BOOT-PARTITION-BYTES={BOOT_PART}"):
        if tok not in text: fails.append(f"audit missing token {tok}")
    flash = (ROOT / "scripts/flash-a71-boot.sh").read_text(encoding="utf-8")
    fd_hashes = {p.name: fsha(p) for p in sorted((ROOT / "out").glob("*.fd"))}
    for name, (size, isha, fdsha, standalone) in CAND.items():
        tok = f"BOOTIMG1-SIZE-{name}={size}"
        if tok not in text: fails.append(f"audit missing size token {tok}")
        if isha not in text: fails.append(f"audit missing sha for {name}")
        if fdsha not in text: fails.append(f"audit missing embedded-FD sha for {name}")
        p = ROOT / "out" / name
        if not p.is_file():
            fails.append(f"missing {name}"); continue
        data = p.read_bytes()
        if len(data) != size: fails.append(f"{name} size {len(data)} != {size}")
        if len(data) > BOOT_PART: fails.append(f"{name} fit FAIL {len(data)} > {BOOT_PART}")
        if sha(data) != isha: fails.append(f"{name} sha mismatch {sha(data)[:12]}")
        want_flash = 0 if name in FLASH_ZERO else 1
        if flash.count(name) != want_flash: fails.append(f"{name} flash basename count {flash.count(name)} != {want_flash}")
        if flash.count(isha) != want_flash: fails.append(f"{name} flash sha count {flash.count(isha)} != {want_flash}")
        # embedded FD per documented method
        try:
            ks, _ka, _rs, _ra, _ss, _sa, _ta, ps, hv = struct.unpack_from("<9I", data, 8)
            assert data[:8] == b"ANDROID!" and hv == 1 and ps == 2048
            kern = data[ps:ps + ks]
            d = zlib.decompressobj(31); plain = d.decompress(kern)
            assert d.eof and kern[4:8] == b"\x00\x00\x00\x00"
            assert len(plain) == 3146192, len(plain)
            assert sha(plain[:464]) == SHIM_SHA
            emb = plain[464:]
            assert len(emb) == 3145728 and sha(emb) == fdsha, "embedded FD sha/size mismatch"
            if standalone:
                sp = ROOT / "out" / standalone
                if not sp.is_file() or sp.read_bytes() != emb:
                    fails.append(f"{name} embedded != standalone {standalone}")
            else:
                if fdsha in fd_hashes.values():
                    fails.append(f"{name} unexpected standalone FD hit")
        except AssertionError as e:
            fails.append(f"{name} embedded check: {e}")
    # FD17 landed mid-lane: its audit must exist and pin the live sha (asserted in CAND loop)
    if not (ROOT / "FD17HAKIOS1-AUDIT.md").is_file():
        fails.append("FD17 audit absent but img/token claim VERIFIED")
    return fails

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    text = AUDIT.read_text(encoding="utf-8")
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        flip = SCRATCH / "BOOTIMG1-flip.md"
        orig_size = CAND["Mu-hakios-orig.img"][0]
        try:
            flip.write_text(text.replace(f"BOOTIMG1-SIZE-Mu-hakios-orig.img={orig_size}",
                                         f"BOOTIMG1-SIZE-Mu-hakios-orig.img={orig_size + 1}", 1), encoding="utf-8")
            fails = validate(flip.read_text(encoding="utf-8"))
            if fails:
                print(f"SEED_EXPECTED_FAIL fails={fails[:3]}"); return 1
            print("FAIL seed: flipped size token accepted"); return 1
        finally:
            flip.unlink(missing_ok=True)
    fails = validate(text)
    for f in fails: print(f"FAIL {f}")
    print(f"RESULT {'PASS' if not fails else 'FAIL'} fails={len(fails)} candidates={len(CAND)}")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
