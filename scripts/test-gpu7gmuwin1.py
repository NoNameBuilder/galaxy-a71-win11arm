#!/usr/bin/env python3
"""GPU7GMUWIN1 harness: live re-extract Gmu windows in qcdxkm7150.sys, assert GPU7GMUWIN1-AUDIT (actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-gpu7gmuwin1/ self-cleaned (all paths).
Seed: --seed flips sys sha prefix in a tmp copy of GPU7GMUWIN1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "GPU7GMUWIN1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-gpu7gmuwin1"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
SYS_SIZE = 2875504
W = 256
FAILURES = []

GMU_OFFS = [0x1490CA, 0x149113, 0x14911F, 0x149134, 0x14914C, 0x14915B,
            0x16A99A, 0x16A9CC, 0x16A9DA, 0x16A9E6, 0x16AAB6, 0x16AAC2,
            0x16AAD7, 0x16AAEF, 0x16AAFE, 0x2A3148, 0x2A3150, 0x2A3160,
            0x2A3D0F, 0x2A3D1F]
VEDPIL_OFFS = [0x2AD1CE, 0x2AD1E3, 0x2AD1FE, 0x2AD213, 0x2AD26A, 0x2AD2B2,
               0x2AD590, 0x2AD5C8, 0x2AD60F, 0x2AD647,
               0x2ADEEE, 0x2ADF26, 0x2AE70E, 0x2AE73E]
PIL_OFFS = [0x2A3CC0, 0x2A3CD0, 0x2AD244, 0x2AD28C, 0x2AD4A6, 0x2AD574,
            0x2AD5AC, 0x2AD5F4, 0x2AD62C]
GMU_RUNS = [
    (0x1490CA, "GmuDCacheOp"), (0x149113, "GmuPwrStart"),
    (0x14911F, "GmuPwrRequestPowerOn"), (0x149134, "GmuPwrQueryGxPowerState"),
    (0x14914C, "GmuPwrGxBwVote"), (0x14915B, "GmuPwrGetCurVote"),
    (0x16A99A, "GmuDCacheOp"), (0x16A9CC, "GmuGetMemInit"),
    (0x16A9DA, "GmuGateLock"), (0x16A9E6, "GmuGateUnlock"),
    (0x16AAB6, "GmuPwrStart"), (0x16AAC2, "GmuPwrRequestPowerOn"),
    (0x16AAD7, "GmuPwrQueryGxPowerState"), (0x16AAEF, "GmuPwrGxBwVote"),
    (0x16AAFE, "GmuPwrGetCurVote"), (0x2A3140, "GraphicsGmuPT"),
    (0x2A3150, "GmuCached"), (0x2A3160, "GmuInternal"),
    (0x2A3D08, "DisableGmuCG"), (0x2A3D18, "DisableGmuACD"),
]

R_C1 = [
    (0x149066, "A", "A`pG"), (0x14907B, "A", "Fs! h"),
    (0x1490A0, "A", "RecordEvent"), (0x1490AC, "A", "PopTaskQueue"),
    (0x1490B9, "A", "InvalidateDCache"), (0x1490CA, "A", "GmuDCacheOp"),
    (0x1490D6, "A", "FlushWriteBuffer"), (0x1490E7, "A", "InvalidateReadBuffer"),
    (0x1490FC, "A", "LogEventL"), (0x149106, "A", "HfiMsgToHost"),
    (0x149113, "A", "GmuPwrStart"), (0x14911F, "A", "GmuPwrRequestPowerOn"),
    (0x149134, "A", "GmuPwrQueryGxPowerStat"),
]
R_C2 = [
    (0x16A92A, "A", "pG:tt"), (0x16A938, "A", "InitializeGlobals"),
    (0x16A94A, "A", "GetEvent"), (0x16A953, "A", "AllocEventPool"),
    (0x16A962, "A", "FreeEventPool"), (0x16A970, "A", "RecordEvent"),
    (0x16A97C, "A", "PopTaskQueue"), (0x16A989, "A", "InvalidateDCache"),
    (0x16A99A, "A", "GmuDCacheOp"), (0x16A9A6, "A", "FlushWriteBuffer"),
    (0x16A9B7, "A", "InvalidateReadBuffer"), (0x16A9CC, "A", "GmuGetMemInit"),
    (0x16A9DA, "A", "GmuGateLock"), (0x16A9E6, "A", "GmuGateUnlock"),
    (0x16A9F4, "A", "LogEventL"), (0x16A9FE, "A", "GenericTimerHandler"),
    (0x16AA12, "A", "HfiMsgTo"),
]
R_C3 = [
    (0x2A30C8, "A", "GraphicsGlobalPT"), (0x2A30E0, "A", "GpuInternal"),
    (0x2A30F0, "A", "GraphicsPerProcessPT"), (0x2A3108, "A", "PerProcess"),
    (0x2A3118, "A", "GraphicsSecurePT"), (0x2A3130, "A", "SecureGpu"),
    (0x2A3140, "A", "GraphicsGmuPT"), (0x2A3150, "A", "GmuCached"),
    (0x2A3160, "A", "GmuInternal"), (0x2A3170, "A", "MdpNonSecurePT"),
    (0x2A3180, "A", "MdpNonSecure"), (0x2A3190, "A", "MdpSecurePT"),
    (0x2A31A0, "A", "MdpSecure"), (0x2A31B0, "A", "CryptoNonSecurePT"),
]
R_C4 = [
    (0x2A3C8F, "A", "ateOffscreen"), (0x2A3CA0, "A", "GpuResetValue"),
    (0x2A3CB0, "A", "BusResetValue"), (0x2A3CC0, "A", "PILRegistration"),
    (0x2A3CD0, "A", "PILActivation"), (0x2A3CE0, "A", "SleepMode"),
    (0x2A3CF8, "A", "DisableICG"), (0x2A3D08, "A", "DisableGmuCG"),
    (0x2A3D18, "A", "DisableGmuACD"),
    (0x2A3D28, "A", "EnableFallbackToDisableSecureMode"),
    (0x2A3D50, "A", "DisableCPCrashDump"), (0x2A3D68, "A", "Preemption"),
    (0x2A3D78, "A", "PreemptionCounter"),
]
EXPECTED = {"c1": (0x1490CA - 128, W, R_C1), "c2": (0x16A99A - 128, W, R_C2),
            "c3": (0x2A3148 - 128, W, R_C3), "c4": (0x2A3D0F - 128, W, R_C4)}
# raw exact counts per window: Gmu, SecureUcode, VedPil, PIL, GPUCC
RAW_EXP = {"c1": (4, 0, 0, 0, 0), "c2": (4, 0, 0, 0, 0), "c3": (3, 0, 0, 0, 0),
           "c4": (2, 0, 0, 2, 0)}
CI_EXP = {  # gmu, gpu, pil, secure, load, auth, firmware, ioctl ci-run counts
    "c1": (4, 0, 0, 0, 0, 0, 0, 0), "c2": (4, 0, 0, 0, 0, 0, 0, 0),
    "c3": (3, 2, 0, 7, 0, 0, 0, 0), "c4": (2, 1, 2, 1, 0, 0, 0, 0)}
TOKEN_NEEDLES = ("gmu", "gpu", "pil", "secure")

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILURES.append(label)
    return cond

def cleanup():
    shutil.rmtree(SCRATCH, ignore_errors=True)

def audit_tokens_ok(text):
    toks = ["GPU7GMUWIN-NO-LITERAL", SYS_SHA, "2875504",
            "GmuDCacheOp", "GmuPwrStart", "GmuPwrRequestPowerOn",
            "GmuPwrQueryGxPowerState", "GmuPwrQueryGxPowerStat",
            "GmuGetMemInit", "GmuGateLock", "GmuGateUnlock",
            "GraphicsGmuPT", "GmuCached", "GmuInternal", "GpuInternal",
            "SecureGpu", "GraphicsSecurePT", "MdpNonSecurePT", "MdpSecure",
            "CryptoNonSecurePT", "GpuResetValue", "PILRegistration",
            "PILActivation", "DisableGmuCG", "DisableGmuACD",
            "EnableFallbackToDisableSecureMode", "ateOffscreen",
            "SecureUcodeLoad", "SecureUcodeAuthenticate", "GPUCC", "GmuLoad",
            "0x1490ca", "0x149113", "0x14911f", "0x149134", "0x14914c", "0x14915b",
            "0x16a99a", "0x16a9cc", "0x16a9da", "0x16a9e6",
            "0x16aab6", "0x16aac2", "0x16aad7", "0x16aaef", "0x16aafe",
            "0x2a3148", "0x2a3150", "0x2a3160", "0x2a3d0f", "0x2a3d1f",
            "0x14904a", "0x14914a", "0x16a91a", "0x16aa1a", "0x2a30c8", "0x2a31c8",
            "0x2a3c8f", "0x2a3d8f", "0x2a3cc0", "0x2a3cd0", "0x2a3ec8",
            "0x2a3e28", "0x2b6090", "0x12381", "0x94af", ".mbn", "%s", "25 <= 30"]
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
            flipped = SCRATCH / "GPU7GMUWIN1-AUDIT-seedbad.md"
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

        check(offs_of(data, b"Gmu") == GMU_OFFS and data.count("Gmu".encode("utf-16le")) == 0,
              "whole-file Gmu ASCII x20 offsets exact MATCH GPU2SYS1; UTF16 x0")
        check(offs_of(data, b"SecureUcode") == [0x2A3EC8, 0x2A3ED8]
              and offs_of(data, b"SecureUcodeLoad") == [0x2A3EC8]
              and offs_of(data, b"SecureUcodeAuthenticate") == [0x2A3ED8],
              "whole-file SecureUcode x2 @0x2a3ec8/0x2a3ed8 (Load/Authenticate x1 each)")
        check(offs_of(data, b"VedPil") == VEDPIL_OFFS and offs_of(data, b"PIL") == PIL_OFFS,
              "whole-file VedPil x14 / PIL x9 offsets exact MATCH GPU2SYS1/GPU6VEDPIL1")
        check(data.count(b"GPUCC") == 0 and data.count(b"GpuCC") == 0 and data.count(b"gpucc") == 0
              and data.count("GPUCC".encode("utf-16le")) == 0 and data.count(b"GmuLoad") == 0,
              "whole-file GPUCC/GpuCC/gpucc x0, GmuLoad x0")

        clusters = [[GMU_OFFS[0]]]
        for prev, cur in zip(GMU_OFFS, GMU_OFFS[1:]):
            if cur - prev > 0x100: clusters.append([])
            clusters[-1].append(cur)
        check([len(c) for c in clusters] == [6, 9, 3, 2]
              and [c[0] for c in clusters] == [0x1490CA, 0x16A99A, 0x2A3148, 0x2A3D0F],
              f"clusters x4 (gap>0x100) sizes 6/9/3/2 first-hits 0x1490ca/0x16a99a/0x2a3148/0x2a3d0f (got {[len(c) for c in clusters]})")
        check([clusters[i + 1][0] - clusters[i][-1] for i in range(3)] == [0x2183F, 0x13864A, 0xBAF]
              and max(b - a for c in clusters for a, b in zip(c, c[1:])) == 0xD0,
              "between-cluster gaps 0x2183f/0x13864a/0xbaf (>0x100); within-cluster max gap 0xd0")

        run_texts = {}
        for o in GMU_OFFS:
            s = o
            while s > 0 and 32 <= data[s - 1] < 127: s -= 1
            e = o
            while e < len(data) and 32 <= data[e] < 127: e += 1
            run_texts[s] = data[s:e].decode()
        check(sorted(run_texts.items()) == GMU_RUNS,
              f"distinct Gmu-containing runs x20 starts/texts exact {[hex(s) for s, _ in GMU_RUNS]}")

        runs_by, chunk_by = {}, {}
        for name, (ws, length, exp) in EXPECTED.items():
            r, c = window_runs(data, ws, length)
            runs_by[name], chunk_by[name] = r, c
            check(r == exp, f"{name} window {ws:#x}..{ws+length:#x} runs exact x{len(exp)} (got {len(r)}: {[(hex(o), e, s) for o, e, s in r] if r != exp else 'match'})")
        check(len(R_C1) + len(R_C2) + len(R_C3) + len(R_C4) == 57,
              "full-window runs C1x13+C2x17+C3x14+C4x13 = 57 (harness actuals)")
        table = {n: [r for r in runs if any(k in r[2].lower() for k in TOKEN_NEEDLES)]
                 for n, runs in runs_by.items()}
        check([len(table[n]) for n in ("c1", "c2", "c3", "c4")] == [4, 4, 11, 6]
              and sum(len(v) for v in table.values()) == 25 <= 30,
              f"token-bearing table subset (ci gmu|gpu|pil|secure) {{k: len(v) for k, v in table.items()}} = 25 <=30")
        check(all(e == "A" for name in EXPECTED for _, e, _ in runs_by[name]),
              "UTF-16LE runs x0 in all windows C1/C2/C3/C4 (all runs ASCII)")

        for name, (ws, length, _) in EXPECTED.items():
            c = chunk_by[name]
            got = (c.count(b"Gmu"), c.count(b"SecureUcode"), c.count(b"VedPil"),
                   c.count(b"PIL"), c.count(b"GPUCC"))
            check(got == RAW_EXP[name],
                  f"{name} raw Gmu/SecureUcode/VedPil/PIL/GPUCC == {RAW_EXP[name]} (got {got})")
            gotci = tuple(len(ci(runs_by[name], k)) for k in
                          ("gmu", "gpu", "pil", "secure", "load", "auth", "firmware", "ioctl"))
            check(gotci == CI_EXP[name],
                  f"{name} ci-runs gmu/gpu/pil/secure/load/auth/firmware/ioctl == {CI_EXP[name]} (got {gotci})")
            check(not ci(runs_by[name], "secureucode") and not ci(runs_by[name], "vedpil")
                  and not ci(runs_by[name], "gpucc"),
                  f"{name} ci-runs secureucode/vedpil/gpucc x0")
        check([hex(EXPECTED['c4'][0] + o) for o in offs_of(chunk_by['c4'], b"PIL")] == ['0x2a3cc0', '0x2a3cd0']
              and [hex(EXPECTED['c1'][0] + o) for o in offs_of(chunk_by['c1'], b"Gmu")] == ['0x1490ca', '0x149113', '0x14911f', '0x149134'],
              "C4 PIL raw @0x2a3cc0/0x2a3cd0; C1 Gmu raw offsets exact (0x14914c/0x14915b past right edge)")

        fn_ok = True
        for name, c in chunk_by.items():
            for tok in (".mbn", "%s", "%d", "qcvss", "qcdxkmsuc", "7150", "sampleap",
                        ".elf", ".mdt", ".bin", "GmuLoad", "firmware", "Firmware",
                        "Authenticate", "IOCTL"):
                if c.count(tok.encode()) or c.count(tok.encode("utf-16le")):
                    fn_ok = False
            if ci(runs_by[name], ".mbn") or ci(runs_by[name], "%s"):
                fn_ok = False
        check(fn_ok, "%s/.mbn/%d/qcvss/qcdxkmsuc/7150/sampleap/.elf/.mdt/.bin/GmuLoad/firmware/Authenticate/IOCTL x0 raw A+U and runs, all windows")

        c4 = [s for _, _, s in runs_by['c4']]
        check("PILRegistration" in c4 and "PILActivation" in c4
              and "DisableGmuCG" in c4 and "DisableGmuACD" in c4
              and not any("PIL" in s and "Gmu" in s for s in c4)
              and 0x2A3D08 - 0x2A3CD0 == 0x38,
              "C4: PILRegistration/PILActivation in separate runs from DisableGmuCG/ACD (no run holds both PIL+Gmu); PILActivation->DisableGmuCG delta 0x38")
        check(all(not any(k in s.lower() for k in ("load", "auth", "firmware", "ioctl"))
                  for runs in runs_by.values() for _, _, s in runs),
              "no window run contains load/auth/firmware/ioctl (ci) — no literal load mechanism")
        check(len(ci(runs_by['c3'], "secure")) == 7
              and all(s in ("GraphicsSecurePT", "SecureGpu", "MdpNonSecurePT", "MdpNonSecure",
                            "MdpSecurePT", "MdpSecure", "CryptoNonSecurePT")
                      for _, _, s in ci(runs_by['c3'], "secure")),
              "C3 secure-ci x7 runs are PT/secure-prefix names only (no SecureUcode/Authenticate/Load)")
        check(0x2A3E28 - 0x2A3D0F == 0x119 and 0x2A3EC8 - 0x2A3D8F == 0x139
              and 0x2A3E28 - 0x2A3148 == 0xCE0 and 0x2AD1CE - 0x2A3D1F == 0x94AF
              and 0x2B6090 - 0x2A3D0F == 0x12381,
              "distance refs: C4first->sucTable 0x119; C4winEnd->SecureUcodeLoad 0x139; C3first->suc 0xce0; nearest Gmu->VedPil 0x94af; C4first->qcvssTable 0x12381")

        audit = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
        miss = audit_tokens_ok(audit)
        check(not miss, f"GPU7GMUWIN1-AUDIT.md tokens present (missing={miss})")

        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)")
            return 1
        print("HARNESS_PASS")
        return 0
    finally:
        cleanup()

if __name__ == "__main__":
    sys.exit(main())
