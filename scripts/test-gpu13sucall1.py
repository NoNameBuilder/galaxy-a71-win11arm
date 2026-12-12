#!/usr/bin/env python3
"""GPU13SUCALL1 harness: live re-scan Graphics *.sys/*.dll asserts GPU13SUCALL1-AUDIT (actuals).
Stdlib only, nice -n 10, <=45s/run. Scratch tmp/phase-gpu13sucall1/ self-cleaned (all paths).
Seed: --seed flips DXKM sha prefix 02b3e5ab in a tmp copy of GPU13SUCALL1-AUDIT.md -> FAIL rc1 (expected).
Hash method: alphabetical first 3 full sha256 in audit table; files 4-27 size+first-4KiB sha256;
DXKM sys additionally full sha256 asserted here (GPU4SUC1 control)."""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "GPU13SUCALL1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-gpu13sucall1"
GFX = ROOT / "vendor/drivers/Drivers/Graphics"
DXKM_SYS = GFX / "DXKM/qcdxkm7150.sys"
DXKM_FULL = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
INF = GFX / "DXKM/qcdx7150.inf"
INF_SHA = "f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b"
FAILURES = []

# name -> (size, table_hash, table_hash_is_full) ; first 3 alphabetical full, rest first-4KiB
EXPECTED = {
    "qcdx11arm32um7150.dll": (2003280, "bc89636220ad68e1629edbafa5821305bef71dd5c036183854dfb805f035cc58", True),
    "qcdx11arm64xum7150.dll": (6601256, "502b74ab64f0b4bf617de12c367553aa6e9470e9860c8723ec2e197836cc49b1", True),
    "qcdx11chpeum7150.dll": (3649088, "8d2d7c5fa0b46085ea69645902fe360034368370f953cf00d61069aa20d1f762", True),
    "qcdx11x86um7150.dll": (2759432, "36b8931dfeeade4d317a5671d807e297acf6b8e8265a4cc2b37e4b23e9b7689c", False),
    "qcdx12arm32um7185.dll": (2811032, "0883f10d5f0ef56ec17b0f9a1be713b247db4411c224a81a5ad379f531461942", False),
    "qcdx12arm64xum7150.dll": (8472512, "5fce132698399e130f5d17d5c7addb0a9f8e66278fe599d4c50e06c46343fdf5", False),
    "qcdx12chpeum7150.dll": (4532280, "5bf5853b86bf1d4b3ff183b97406431fbf32f4b19e053254b96c2cca998df143", False),
    "qcdx12x86um7150.dll": (3703544, "1462f0f794a5f7805464aa93e1cef89de06415672fd54f0405c72e54e83b771c", False),
    "qcdxarm32compiler7150.dll": (8122248, "5ff50e13dc8a14eaee3b0ab0f0b8f58c93c67d2af2844644e8fcd18497045a7d", False),
    "qcdxarm64xcompiler7150.dll": (23046080, "f8a458ecc7b6735b6122df0673ff0c924c637e24db836e2234f7254d33a1f51e", False),
    "qcdxchpecompiler7150.dll": (13517904, "b707d866b0d8c3abd4cb02a60f1e7f1c915b614a34281bea1413c289d325266e", False),
    "qcdxkm7150.sys": (2875504, "cb37b79c9e82089095d943e59ca3a1a05acf8ff76f2ffc21b5b0d60be3757201", False),
    "qcdxsdarm32.dll": (912432, "bad71f21834fe7dcaf212477e888d527b54282395361278a3f5fed43928221b3", False),
    "qcdxsdarm64x.dll": (5016600, "bea4415f81ef776235abb9326901b31aca82e0329323c68d468fe9a308ffbb6b", False),
    "qcdxsdchpe.dll": (2920216, "310eb0e0447bc1dc05def147cadd864db0867468b6fe6096e45f1c433a4585b0", False),
    "qcdxsdx86.dll": (1278608, "ee8d13ac34a315d798a5a2da42811c12c1b147b1f26b9e3f21cfc40a0d77cda2", False),
    "qcdxx86compiler7150.dll": (10083888, "ff9e28fbaae751449ca6a5f7c8d22efb5c55aba8688378f3f2f7e5f1a6734219", False),
    "qchdcpumd7150.dll": (72920, "b7b148e4d46e5cdc509a480f377ec6e6e9456db52e49bbc6c0d47ca184d9feec", False),
    "qcvidencarm64xmfth2647150.dll": (1018584, "fdafd8e893c534045c1d9f05132ba0a1479a893af94ba901e8c26ff6f10b124e", False),
    "qcvidencarm64xmfthevc7150.dll": (1018584, "e810b9aac0f58e5d389e3956db6ba8646144598be30db8751504102b60455b77", False),
    "qcvidencarm64xum7150.dll": (202352, "43b2b25c96e496563ca5d7f1d5685b96419a2b24d0bd6762aa831fda9be6106c", False),
    "qcvidencmfth2647150.dll": (404696, "16acac3b422175fb18ad872820c0e5d53621ee53a8244f417bcb528fcbb3ba62", False),
    "qcvidencmfthevc7150.dll": (404696, "5af2a4faac9c63c9a564d4cdfd63a374955b40b838895bf21573cf2679fbb9f0", False),
    "qcvidencum7150.dll": (89816, "0a0d26bb1396604557be2914b3d22b3b668d28386bf4c757200ec3748062aff9", False),
    "qcvidencx86mfth2647150.dll": (449752, "d40f7a29bf2b3dfc8964c6adb0ad9acdcb4193a84dbd67b32da61832059c9527", False),
    "qcvidencx86mfthevc7150.dll": (449752, "1c7bfac0e6c81dd633fdbd6d6710d6c13c3e89a1abe8fdbcf8ada8bf1b7c67cc", False),
    "qcvidencx86um7150.dll": (98008, "9cf210855ca49244fa23c464bed35a1b8d346fc22dac08afe51c5e07e4e1be8d", False),
}
# name -> (ASCII [qcvss7150,qcdxkmsuc7150,SecureUcode,.mbn], UTF16LE same order)
COUNTS = {
    "qcdx11arm32um7150.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qcdx11arm64xum7150.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qcdx11chpeum7150.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qcdx11x86um7150.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qcdx12arm32um7185.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qcdx12arm64xum7150.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qcdx12chpeum7150.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qcdx12x86um7150.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qcdxarm32compiler7150.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qcdxarm64xcompiler7150.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qcdxchpecompiler7150.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qcdxkm7150.sys": ([0, 0, 2, 1], [0, 0, 0, 18]),
    "qcdxsdarm32.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qcdxsdarm64x.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qcdxsdchpe.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qcdxsdx86.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qcdxx86compiler7150.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qchdcpumd7150.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qcvidencarm64xmfth2647150.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qcvidencarm64xmfthevc7150.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qcvidencarm64xum7150.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qcvidencmfth2647150.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qcvidencmfthevc7150.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qcvidencum7150.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qcvidencx86mfth2647150.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qcvidencx86mfthevc7150.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
    "qcvidencx86um7150.dll": ([0, 0, 0, 0], [0, 0, 0, 0]),
}
TOKENS = [b"qcvss7150", b"qcdxkmsuc7150", b"SecureUcode", b".mbn"]

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILURES.append(label)
    return cond

def cleanup():
    shutil.rmtree(SCRATCH, ignore_errors=True)

def audit_missing(text):
    toks = ["GPU13SUCALL-NO-FILENAME-ANYWHERE", DXKM_FULL, INF_SHA,
            "106515064", "0x2a3ec8", "0x2a3ed8", "qcvss7150.mbn", "qcdxkmsuc7150.mbn"]
    toks += [v[1] for v in EXPECTED.values()]
    return [t for t in toks if t not in text]

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "GPU13SUCALL1-AUDIT-seedbad.md"
            text = AUDIT.read_text(errors="ignore").replace(DXKM_FULL[:8], "00000000")
            flipped.write_text(text)
            miss = audit_missing(flipped.read_text(errors="ignore"))
            detected = bool(miss)
            print(f"SEED FLIP {DXKM_FULL[:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if detected else "PASS (UNEXPECTED, flip missed)"))
            return 1 if detected else 0

        files = sorted(p for p in GFX.rglob("*") if p.is_file() and p.suffix.lower() in {".sys", ".dll"})
        names = [p.name for p in files]
        check(len(files) == 27 and names == sorted(EXPECTED),
              f"Graphics *.sys/*.dll count=27 alphabetical (got {len(files)})")
        check(sum(p.stat().st_size for p in files) == 106515064,
              "Graphics total_bytes=106515064")

        for p in files:
            data = p.read_bytes()
            size, thash, is_full = EXPECTED[p.name]
            got_hash = hashlib.sha256(data if is_full else data[:4096]).hexdigest()
            a = [data.count(t) for t in TOKENS]
            u = [data.count(t.decode().encode("utf-16le")) for t in TOKENS]
            ea, eu = COUNTS[p.name]
            check(len(data) == size and got_hash == thash and a == ea and u == eu,
                  f"{p.name} size={size} hash={'full' if is_full else 'first4k'}:{thash[:12]} A={ea} U={eu} (got A={a} U={u})")

        dx = DXKM_SYS.read_bytes() if DXKM_SYS.is_file() else b""
        check(len(dx) == 2875504 and hashlib.sha256(dx).hexdigest() == DXKM_FULL,
              "DXKM control full sha256 matches GPU4SUC1 (2875504 B)")
        check(dx.count(b"SecureUcodeLoad") == 1 and dx.find(b"SecureUcodeLoad") == 0x2a3ec8
              and dx.count(b"SecureUcodeAuthenticate") == 1 and dx.find(b"SecureUcodeAuthenticate") == 0x2a3ed8
              and dx.count(b"SecureUcode") == 2,
              "DXKM SecureUcodeLoad x1 @0x2a3ec8 Authenticate x1 @0x2a3ed8 SecureUcode x2 (GPU4 match)")
        check(dx.count(b"qcvss7150") == 0 and dx.count("qcvss7150".encode("utf-16le")) == 0
              and dx.count(b"qcdxkmsuc7150") == 0 and dx.count("qcdxkmsuc7150".encode("utf-16le")) == 0
              and dx.count(b".mbn") == 1 and dx.count(".mbn".encode("utf-16le")) == 18
              and dx.find("qcdxkmsuc850.mbn".encode("utf-16le")) == 0x2a3e28
              and dx.find("qcvss8974.mbn".encode("utf-16le")) == 0x2b6090,
              "DXKM 7150 filenames x0/x0, .mbn A1/U18, suc850 U@0x2a3e28 qcvss8974 U@0x2b6090")

        check(INF.is_file() and INF.stat().st_size == 77110
              and hashlib.sha256(INF.read_bytes()).hexdigest() == INF_SHA,
              "INF qcdx7150.inf size=77110 sha256 matches GPU12 (dests :310/:311)")

        for rel in ["vendor/drivers/Drivers/SOC/IOMMU/qciommu7150.sys",
                    "vendor/drivers/Drivers/SOC/SMMU/qcsmmu7150.sys",
                    "vendor/drivers/Drivers/SOC/SMMU/qcsmmuti7150.sys"]:
            p = ROOT / rel
            d = p.read_bytes() if p.is_file() else b""
            a = [d.count(t) for t in TOKENS]
            u = [d.count(t.decode().encode("utf-16le")) for t in TOKENS]
            check(p.is_file() and a == [0, 0, 0, 0] and u == [0, 0, 0, 0],
                  f"supplemental SOC {p.name} all-token counts zero A/U")

        audit = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
        miss = audit_missing(audit)
        check(not miss, f"GPU13SUCALL1-AUDIT.md tokens+all table hashes present (missing={miss})")

        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)")
            return 1
        print("HARNESS_PASS")
        return 0
    finally:
        cleanup()

if __name__ == "__main__":
    sys.exit(main())
