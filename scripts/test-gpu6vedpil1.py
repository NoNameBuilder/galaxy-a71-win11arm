#!/usr/bin/env python3
"""GPU6VEDPIL1 harness: live re-extract VedPil windows in qcdxkm7150.sys, assert GPU6VEDPIL1-AUDIT (actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-gpu6vedpil1/ self-cleaned (all paths).
Seed: --seed flips sys sha prefix in a tmp copy of GPU6VEDPIL1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "GPU6VEDPIL1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-gpu6vedpil1"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
SYS_SIZE = 2875504
W = 256
FAILURES = []

VEDPIL_OFFS = [0x2AD1CE, 0x2AD1E3, 0x2AD1FE, 0x2AD213, 0x2AD26A, 0x2AD2B2,
               0x2AD590, 0x2AD5C8, 0x2AD60F, 0x2AD647,
               0x2ADEEE, 0x2ADF26, 0x2AE70E, 0x2AE73E]
PIL_OFFS = [0x2A3CC0, 0x2A3CD0, 0x2AD244, 0x2AD28C, 0x2AD4A6, 0x2AD574,
            0x2AD5AC, 0x2AD5F4, 0x2AD62C]
GMU_OFFS = [0x1490CA, 0x149113, 0x14911F, 0x149134, 0x14914C, 0x14915B,
            0x16A99A, 0x16A9CC, 0x16A9DA, 0x16A9E6, 0x16AAB6, 0x16AAC2,
            0x16AAD7, 0x16AAEF, 0x16AAFE, 0x2A3148, 0x2A3150, 0x2A3160,
            0x2A3D0F, 0x2A3D1F]
GPU_OFFS = [0x2A2D80, 0x2A2D90, 0x2A2D98, 0x2A2DA8, 0x2A2DB8, 0x2A2FA8,
            0x2A3A10, 0x2A3A20, 0x2A3A30, 0x2A3A38, 0x2A3A48]
VEDPIL_RUN_STARTS = [0x2AD1C8, 0x2AD1F8, 0x2AD238, 0x2AD280, 0x2AD568, 0x2AD5A0,
                     0x2AD5E8, 0x2AD620, 0x2ADEE8, 0x2ADF20, 0x2AE708, 0x2AE738]

R_U = [
    (0x2AD14E, "A", "%.8x "),
    (0x2AD158, "A", "VedParseSysProperty type"),
    (0x2AD178, "A", "VedHfiSessionInit FW Version:%s 0x%.8x"),
    (0x2AD1A0, "A", "VedParseSysProperty type unknown"),
    (0x2AD1C8, "A", "FATAL:VedPilLoad failed in VedPilLoadAndReset"),
    (0x2AD1F8, "A", "FATAL:VedPilLoad failed in VedPilLoadAndReset 0x%.8x 0x%.8x "),
    (0x2AD238, "A", "FATAL:IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET failed in VedPilLoadAndReset"),
]
R_W1 = R_U[:6] + [(0x2AD238, "A", "FATAL:IOCTL_PIL_TZ_AUT")]
R_W2 = [
    (0x2AD163, "A", "Property type"),
    (0x2AD178, "A", "VedHfiSessionInit FW Version:%s 0x%.8x"),
    (0x2AD1A0, "A", "VedParseSysProperty type unknown"),
    (0x2AD1C8, "A", "FATAL:VedPilLoad failed in VedPilLoadAndReset"),
    (0x2AD1F8, "A", "FATAL:VedPilLoad failed in VedPilLoadAndReset 0x%.8x 0x%.8x "),
    (0x2AD238, "A", "FATAL:IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET fai"),
]
R_W3 = [
    (0x2AD17E, "A", "SessionInit FW Version:%s 0x%.8x"),
    (0x2AD1A0, "A", "VedParseSysProperty type unknown"),
    (0x2AD1C8, "A", "FATAL:VedPilLoad failed in VedPilLoadAndReset"),
    (0x2AD1F8, "A", "FATAL:VedPilLoad failed in VedPilLoadAndReset 0x%.8x 0x%.8x "),
    (0x2AD238, "A", "FATAL:IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET failed in VedPilLoadAndReset"),
]
R_C2 = [
    (0x2AD510, "A", "iled to open Venus image file"),
    (0x2AD530, "A", "FATAL:Failed to open Venus image file 0x%.8x 0x%.8x "),
    (0x2AD568, "A", "FATAL:IOCTL_PIL_TZ_LOAD_IMAGE failed in VedPilLoad"),
    (0x2AD5A0, "A", "FATAL:IOCTL_PIL_TZ_LOAD_IMAGE failed in VedPilLoad 0x%.8x 0x%.8x "),
    (0x2AD5E8, "A", "FATAL:IOCTL_PIL_UNLOAD_IMAGE failed in V"),
]
R_C3 = [
    (0x2ADE6E, "A", "VedInitVideoCore"),
    (0x2ADE80, "A", "FATAL:VedTzWarmboot failed in VedInitVideoCore 0x%.8x 0x%.8x "),
    (0x2ADEC0, "A", "VedSmmuSetState NULL pVedTzWarmboot"),
    (0x2ADEE8, "A", "FATAL:VedPilLoadAndReset failed in VedInitVideoCore"),
    (0x2ADF20, "A", "FATAL:VedPilLoadAndReset failed in VedInitVideoCore 0x%.8x 0x%.8x "),
    (0x2ADF68, "A", "FATAL:"),
]
R_C4 = [
    (0x2AE698, "A", "FATAL:Venus not idle in VedDeInitVideoCore"),
    (0x2AE6C8, "A", "FATAL:Venus not idle in VedDeInitVideoCore 0x%.8x 0x%.8x "),
    (0x2AE708, "A", "FATAL:VedPilUnload failed in VedDeInitVideoCore"),
    (0x2AE738, "A", "FATAL:VedPilUnload failed in VedDeInitVideoCore 0x%.8x 0x%.8x "),
    (0x2AE778, "A", "FATAL:VedOcmemDeactiva"),
]
EXPECTED = {
    "w1": (0x2AD1CE - 128, W, R_W1),
    "w2": (0x2AD1E3 - 128, W, R_W2),
    "w3": (0x2AD1FE - 128, W, R_W3),
    "u": (0x2AD14E, 0x2AD27E - 0x2AD14E, R_U),
    "c2": (0x2AD590 - 128, W, R_C2),
    "c3": (0x2ADEEE - 128, W, R_C3),
    "c4": (0x2AE70E - 128, W, R_C4),
}
# per-window raw exact counts: VedPil, PIL, Gmu, Gpu, GPU, %s
RAW_EXP = {
    "w1": (4, 1, 0, 0, 0, 1), "w2": (4, 1, 0, 0, 0, 1), "w3": (5, 1, 0, 0, 0, 1),
    "u": (5, 1, 0, 0, 0, 1), "c2": (2, 3, 0, 0, 0, 0), "c3": (2, 0, 0, 0, 0, 0),
    "c4": (2, 0, 0, 0, 0, 0),
}
VED_RUNS_CI = {"w1": 2, "w2": 2, "w3": 3, "u": 3, "c2": 2, "c3": 2, "c4": 2}
PIL_RUNS_CI = {"w1": 3, "w2": 3, "w3": 3, "u": 3, "c2": 3, "c3": 2, "c4": 2}

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILURES.append(label)
    return cond

def cleanup():
    shutil.rmtree(SCRATCH, ignore_errors=True)

def audit_tokens_ok(text):
    toks = ["GPU6VEDPIL-LOADPATH-EVIDENCED", "NO-LITERAL", SYS_SHA, "2875504",
            "VedPilLoadAndReset", "VedPilLoad", "VedPilUnload",
            "IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET", "IOCTL_PIL_TZ_LOAD_IMAGE",
            "IOCTL_PIL_UNLOAD_IMAGE", "FATAL:VedPilLoad failed in VedPilLoadAndReset",
            "FATAL:IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET failed in VedPilLoadAndReset",
            "FATAL:IOCTL_PIL_TZ_LOAD_IMAGE failed in VedPilLoad",
            "FATAL:Failed to open Venus image file", "Venus image file",
            "VedInitVideoCore", "VedDeInitVideoCore", "VedHfiSessionInit FW Version:%s",
            "VedParseSysProperty type", "VedSmmuSetState NULL pVedTzWarmboot",
            "FATAL:VedPilUnload failed in VedDeInitVideoCore",
            "FATAL:Venus not idle in VedDeInitVideoCore",
            "0x2ad1ce", "0x2ad1e3", "0x2ad1fe", "0x2ad213", "0x2ad26a", "0x2ad2b2",
            "0x2ad590", "0x2ad5c8", "0x2ad60f", "0x2ad647",
            "0x2adeee", "0x2adf26", "0x2ae70e", "0x2ae73e",
            "0x2ad244", "0x2ad574", "0x2ad5ac", "0x2ad5f4",
            "0x2ad14e", "0x2ad27e", "0x2ad510", "0x2ad610", "0x2ade6e", "0x2ae68e",
            ".mbn", "qcvss", "7150", "sampleap", "23 <= 30"]
    return [t for t in toks if t not in text]

def window_runs(data, ws, length):
    chunk = data[ws:ws + length]
    out = [(ws + m.start(), "A", m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{4,}", chunk)]
    cur, start = [], 0
    for off in range(ws, ws + length - 1, 2):
        b0, b1 = data[off], data[off + 1]
        if 32 <= b0 < 127 and b1 == 0:
            if not cur: start = off
            cur.append(chr(b0))
        else:
            if len(cur) >= 4: out.append((start, "U", "".join(cur)))
            cur = []
    if len(cur) >= 4: out.append((start, "U", "".join(cur)))
    return sorted(out), chunk

def ci(hay_runs, needle):
    return [(o, e, s) for o, e, s in hay_runs if needle.lower() in s.lower()]

def offs_of(data, tok):
    return [m.start() for m in re.finditer(re.escape(tok), data)]

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "GPU6VEDPIL1-AUDIT-seedbad.md"
            text = AUDIT.read_text(errors="ignore").replace(SYS_SHA[:8], "00000000")
            flipped.write_text(text)
            miss = audit_tokens_ok(flipped.read_text(errors="ignore"))
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if miss else 0

        check(SYS.is_file() and SYS.stat().st_size == SYS_SIZE
              and hashlib.sha256(SYS.read_bytes()).hexdigest() == SYS_SHA,
              f"qcdxkm7150.sys size={SYS_SIZE} sha256={SYS_SHA[:12]}")
        data = SYS.read_bytes() if SYS.is_file() else b""

        # whole-file counts/offsets live (GPU2SYS1 match)
        check(offs_of(data, b"VedPil") == VEDPIL_OFFS and data.count("VedPil".encode("utf-16le")) == 0,
              f"whole-file VedPil ASCII x14 offsets exact {[hex(o) for o in VEDPIL_OFFS]} MATCH GPU2SYS1; UTF16 x0")
        check(offs_of(data, b"PIL") == PIL_OFFS,
              f"whole-file PIL exact x9 offsets exact {[hex(o) for o in PIL_OFFS]} MATCH GPU2SYS1")
        check(offs_of(data, b"Gmu") == GMU_OFFS and data.count("Gmu".encode("utf-16le")) == 0,
              "whole-file Gmu ASCII x20 offsets exact MATCH GPU2SYS1; UTF16 x0")
        check(offs_of(data, b"Gpu") == [0x2A30E0, 0x2A3136, 0x2A3A69, 0x2A3CA0]
              and offs_of(data, b"GPU") == GPU_OFFS,
              "whole-file Gpu x4 / GPU x10 offsets exact (all far from VedPil hits)")

        # clusters: gap >0x100 between successive VedPil hits -> x4 clusters 6/4/2/2
        clusters = [[VEDPIL_OFFS[0]]]
        for prev, cur in zip(VEDPIL_OFFS, VEDPIL_OFFS[1:]):
            if cur - prev > 0x100: clusters.append([])
            clusters[-1].append(cur)
        check([len(c) for c in clusters] == [6, 4, 2, 2]
              and [c[0] for c in clusters] == [0x2AD1CE, 0x2AD590, 0x2ADEEE, 0x2AE70E],
              f"clusters x4 (gap>0x100) sizes 6/4/2/2 first-hits 0x2ad1ce/0x2ad590/0x2adeee/0x2ae70e (got {[len(c) for c in clusters]})")
        check(max(clusters[i][-1] - clusters[i][0] for i in range(4)) < 0x200
              and VEDPIL_OFFS[6] - VEDPIL_OFFS[5] == 0x2DE,
              "within-cluster spans <0x200; C1->C2 gap 0x2de (>0x100 split)")

        # distinct whole-file runs containing VedPil: x12, all FATAL:... failed in ...
        starts, run_texts = [], {}
        for o in VEDPIL_OFFS:
            s = o
            while s > 0 and 32 <= data[s - 1] < 127: s -= 1
            e = o
            while e < len(data) and 32 <= data[e] < 127: e += 1
            if s not in run_texts:
                starts.append(s); run_texts[s] = data[s:e].decode()
        check(starts == VEDPIL_RUN_STARTS and len(starts) == 12,
              f"distinct VedPil-containing runs x12 starts exact {[hex(s) for s in VEDPIL_RUN_STARTS]}")
        check(all(t.startswith("FATAL:") and " failed in " in t and "VedPil" in t for t in run_texts.values()),
              "all x12 VedPil runs are FATAL:... failed in ... error strings (role class c)")

        # per-window live re-extraction exact
        runs_by, chunk_by = {}, {}
        for name, (ws, length, exp) in EXPECTED.items():
            r, c = window_runs(data, ws, length)
            runs_by[name], chunk_by[name] = r, c
            check(r == exp, f"{name} window {ws:#x}..{ws+length:#x} runs exact x{len(exp)} (got {len(r)}: {[(hex(o), e, s) for o, e, s in r] if r != exp else 'match'})")
        check(len(R_U) + len(R_C2) + len(R_C3) + len(R_C4) == 23 <= 30,
              "audit table rows U7+C2x5+C3x6+C4x5 = 23 <=30 (W1/W2/W3 clips = same runs, asserted above)")
        check(all(e == "A" for name in EXPECTED for _, e, _ in runs_by[name]),
              "UTF-16LE runs x0 in all windows W1/W2/W3/U/C2/C3/C4 (all runs ASCII)")

        # per-window raw co-occurrence actuals
        for name, (ws, length, _) in EXPECTED.items():
            c = chunk_by[name]
            got = (c.count(b"VedPil"), c.count(b"PIL"), c.count(b"Gmu"),
                   c.count(b"Gpu"), c.count(b"GPU"), c.count(b"%s"))
            check(got == RAW_EXP[name],
                  f"{name} raw VedPil/PIL/Gmu/Gpu/GPU/%s == {RAW_EXP[name]} (got {got})")
            check(len(ci(runs_by[name], "vedpil")) == VED_RUNS_CI[name]
                  and len(ci(runs_by[name], "pil")) == PIL_RUNS_CI[name],
                  f"{name} run-ci vedpil x{VED_RUNS_CI[name]} / pil x{PIL_RUNS_CI[name]} (pil-ci includes VedPil-internal Pil)")
        check([hex(o) for o in offs_of(chunk_by['w1'], b"VedPil")] == ['0x80', '0x95', '0xb0', '0xc5']
              and offs_of(chunk_by['w1'], b"PIL") == [0xF6],
              "W1 VedPil raw offsets rel 0x80,0x95,0xb0,0xc5 (abs 0x2ad1ce..0x2ad213); PIL rel 0xf6 (abs 0x2ad244)")
        check(all(not ci(runs_by[n], "gmu") and not ci(runs_by[n], "gpu") for n in EXPECTED),
              "Gmu/Gpu/GPU (ci) x0 in all window runs — no GMU/GPU co-occurrence")

        # filename/format tokens absent (both encodings) in every window
        fn_ok = True
        for name, c in chunk_by.items():
            for tok in (".mbn", ".elf", ".mdt", ".bin", "qcvss", "qcdxkmsuc", "7150", "sampleap", "%d"):
                if c.count(tok.encode()) or c.count(tok.encode("utf-16le")):
                    fn_ok = False
            if ci(runs_by[name], ".mbn") or ci(runs_by[name], "7150"):
                fn_ok = False
        check(fn_ok, ".mbn/.elf/.mdt/.bin/qcvss/qcdxkmsuc/7150/sampleap/%d x0 raw A+U and runs, all windows")
        check(chunk_by['u'].count(b"%s") == 1 and [hex(0x2AD14E + m.start()) for m in re.finditer(rb"%s", chunk_by['u'])] == ['0x2ad195']
              and all(chunk_by[n].count(b"%s") == 0 for n in ("c2", "c3", "c4")),
              "only %s token: x1 @0x2ad195 in W1/W2/W3/U (VedHfiSessionInit FW Version:%s), x0 in C2/C3/C4")

        # role classes
        loaders = ("VedPilLoad", "VedPilLoadAndReset", "VedPilUnload",
                   "IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET", "IOCTL_PIL_TZ_LOAD_IMAGE", "IOCTL_PIL_UNLOAD_IMAGE")
        all_runs = [s for n in ("u", "c2", "c3", "c4") for _, _, s in runs_by[n]]
        check(all(any(t in s for s in all_runs) for t in loaders),
              "loader tokens present in windows: " + "/".join(loaders))
        check(all(s.strip() not in loaders and s not in loaders for s in all_runs),
              "no standalone loader-name run in U/C2/C3/C4 (loader names only inside FATAL:...failed in... strings)")
        check(len(ci(runs_by['c2'], "venus")) == 2 and len(ci(runs_by['c3'], "video")) == 4
              and len(ci(runs_by['c4'], "venus")) == 2 and len(ci(runs_by['c4'], "video")) == 4
              and not ci(runs_by['u'], "venus") and not ci(runs_by['u'], "video"),
              "peripheral names: Venus C2x2/C4x2 runs, VideoCore C3x4/C4x4 runs; U x0 Venus/Video (VedHfi only)")
        check(len(ci(runs_by['u'], "vedpil")) == 3
              and runs_by['u'][-1] == (0x2AD238, "A", "FATAL:IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET failed in VedPilLoadAndReset")
              and offs_of(chunk_by['w1'], b"PIL") and offs_of(chunk_by['w2'], b"PIL") and offs_of(chunk_by['w3'], b"PIL"),
              "LOADPATH basis: U ends IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET/VedPilLoadAndReset run; PIL raw inside each W1/W2/W3")

        audit = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
        miss = audit_tokens_ok(audit)
        check(not miss, f"GPU6VEDPIL1-AUDIT.md tokens present (missing={miss})")

        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)")
            return 1
        print("HARNESS_PASS")
        return 0
    finally:
        cleanup()

if __name__ == "__main__":
    sys.exit(main())
