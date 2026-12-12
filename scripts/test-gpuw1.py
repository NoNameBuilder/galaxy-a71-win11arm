#!/usr/bin/env python3
"""GPUFW1 harness: live re-hash staged GMU .mbn asserts audit tokens (actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-gpuw1/ self-cleaned (all paths).
Seed: --seed flips qcvss7150.mbn sha prefix in a tmp copy of GPUFW1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "GPUFW1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-gpuw1"
DXKM = ROOT / "vendor" / "drivers" / "Drivers" / "Graphics" / "DXKM"
PRISTINE = ROOT / "tmp" / "phase-drivers2" / "moorea-pristine" / "Drivers" / "Graphics" / "DXKM"
STAGED = {
    "qcdxkmsuc7150.mbn": (14272, "7f0744e28c89aaaa27d02c5314ceb7555d080cdc5a3a1e9183f62285a4734771"),
    "qcvss7150.mbn": (1159200, "da69392bbbb13acb6bb1cf339a449a04f23341cbdf841b3c681ee00adebcaf1d"),
}
SYS = (2875504, "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c")
CAT_SHA = "049e703b7251c7501b15f4cf7570a434f3c27cc2e8c449d0a15c158b507f3970"
FAILURES = []

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILURES.append(label)
    return cond

def cleanup():
    shutil.rmtree(SCRATCH, ignore_errors=True)

def audit_tokens_ok(text):
    toks = ["GPUFW-GAP-NAMED", "STOCK-UNAVAILABLE", "NOT-LOCATED",
            "SubsystemLoad\\GFXSUC", "VedPilLoadAndReset", "IOCTL_PIL_TZ_LOAD_IMAGE",
            "gmu_token_hits_all_infs=0", "WIFI-BLOCKED-PIL"]
    toks += [v[1] for v in STAGED.values()] + [SYS[1], CAT_SHA]
    return [t for t in toks if t not in text]

def dec(p):
    raw = p.read_bytes()
    return raw.decode("utf-16", errors="ignore") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8", errors="ignore")

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "GPUFW1-AUDIT-seedbad.md"
            text = AUDIT.read_text(errors="ignore").replace(STAGED["qcvss7150.mbn"][1][:8], "00000000")
            flipped.write_text(text)
            miss = audit_tokens_ok(flipped.read_text(errors="ignore"))
            detected = bool(miss)
            print(f"SEED FLIP {STAGED['qcvss7150.mbn'][1][:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if detected else "PASS (UNEXPECTED, flip missed)"))
            return 1 if detected else 0

        for nm, (sz, want) in STAGED.items():
            for base, tag in ((DXKM, "staged"), (PRISTINE, "pristine")):
                p = base / nm
                check(p.is_file() and p.stat().st_size == sz and sha(p) == want,
                      f"{tag} {nm} size={sz} sha256={want[:12]}")
        check(sha(DXKM / "qcdxkm7150.sys") == SYS[1] and (DXKM / "qcdxkm7150.sys").stat().st_size == SYS[0],
              "staged qcdxkm7150.sys size+sha")
        check((DXKM / "qcdx7150.cat").stat().st_size == 893233 and sha(DXKM / "qcdx7150.cat") == CAT_SHA
              and sha(PRISTINE / "qcdx7150.cat") == CAT_SHA, "qcdx7150.cat staged==pristine sha")
        check(not (ROOT / "tmp" / "phase-drivers2" / "staging").exists(), "stage-drivers output staging absent live")
        check(not (ROOT / "vendor" / "firmware").exists(), "vendor/firmware/ absent live")

        # INF tokens + all-INF GMU census
        infs = sorted((ROOT / "vendor" / "drivers").rglob("*.inf"))
        gmu_hits = 0
        texts = {}
        for p in infs:
            t = dec(p); texts[p] = t
            gmu_hits += t.count("GMU") + t.count("gmu")
        inf = texts.get(DXKM / "qcdx7150.inf", "")
        check(len(infs) == 110 and gmu_hits == 0, f"inf_total=110 gmu_token_hits_all_infs=0 (got {len(infs)}/{gmu_hits})")
        check(inf.count("qcvss7150.mbn") == 2 and inf.count("qcdxkmsuc7150.mbn") == 2
              and "ServiceBinary = %13%\\qcdxkm7150.sys" in inf and "ACPI\\QCOM143A" in inf
              and "Class       = Display" in inf, "qcdx7150.inf CopyFiles x2 each + ServiceBinary + QCOM143A")
        pil_ext = texts.get(ROOT / "vendor/drivers/Extensions/HexagonLoader/qcpilEXT7150.inf", "")
        check("SubsystemLoad\\GFXSUC, MemoryAlignment, %REG_DWORD%, 0x00001000" in pil_ext
              and "SubsystemLoad\\GFXSUC, MemoryReservation, %REG_DWORD%, 0x00005000" in pil_ext,
              "qcpilEXT7150.inf GFXSUC alignment 0x1000 / reservation 0x5000")

        # DXKM sys load-evidence tokens (incl. named gaps)
        raw = (DXKM / "qcdxkm7150.sys").read_bytes()
        check(raw.count(b"Gmu") == 20 and b"GmuPwrStart" in raw and b"VedPilLoadAndReset" in raw
              and b"IOCTL_PIL_TZ_LOAD_IMAGE" in raw, "sys tokens: Gmu x20, GmuPwrStart, VedPilLoadAndReset, IOCTL_PIL_TZ_LOAD_IMAGE")
        check(raw.count(b"qcvss7150.mbn") == 0 and raw.count(b"qcdxkmsuc7150.mbn") == 0 and raw.count(b"GFXSUC") == 0
              and raw.count("qcvss7150.mbn".encode("utf-16le")) == 0
              and raw.count("qcdxkmsuc7150.mbn".encode("utf-16le")) == 0
              and raw.count("qcvss850.mbn".encode("utf-16le")) == 1,
              "sys named gaps: 7150 .mbn x0 ascii+utf16, GFXSUC x0, other-SoC qcvss850.mbn x1 utf16")

        # Stock NOT-LOCATED: fast targeted walks (hakios trees); wide roots asserted via census log tokens
        targets = {k.lower() for k in STAGED}
        for root_s in ("/home/signalss/a71/hakios", "/home/signalss/a71/hakios-devices"):
            root = pathlib.Path(root_s); hits = []
            for dp, dn, fn in __import__("os").walk(root):
                dn[:] = [d for d in dn if d != ".git"]
                hits += [str(pathlib.Path(dp) / f) for f in fn if f.lower() in targets]
            check(not hits, f"stock {root_s} same-named .mbn NOT-LOCATED (hits={hits})")
        clog = (ROOT / "logs" / "phase-gpuw1-census.log").read_text(errors="ignore") if (ROOT / "logs" / "phase-gpuw1-census.log").is_file() else ""
        check("files_seen=183294 hits=[]" in clog and "files_seen=18946 hits=[]" in clog,
              "census log: a71-mainline 183294 / uefi 18946 files_seen, 0 hits")

        audit = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
        miss = audit_tokens_ok(audit)
        check(not miss, f"GPUFW1-AUDIT.md tokens present (missing={miss})")

        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)")
            return 1
        print("HARNESS_PASS")
        return 0
    finally:
        cleanup()

if __name__ == "__main__":
    sys.exit(main())
