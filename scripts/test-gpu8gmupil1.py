#!/usr/bin/env python3
"""GPU8GMUPIL1 harness: live re-extract deep C4 window in qcdxkm7150.sys, assert GPU8GMUPIL1-AUDIT (actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-gpu8gmupil1/ self-cleaned (all paths).
Seed: --seed flips sys sha prefix in a tmp copy of GPU8GMUPIL1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "GPU8GMUPIL1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-gpu8gmupil1"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
SYS_SIZE = 2875504
C4_FIRST, C4_LAST, SUC_START = 0x2A3D0F, 0x2A3D1F, 0x2A3E28
WS, WE = C4_FIRST - 512, SUC_START  # [0x2a3b0f,0x2a3e28)
UNCAPPED_END = C4_LAST + 512        # 0x2a3f1f
FAILURES = []

GMU_OFFS = [0x1490CA, 0x149113, 0x14911F, 0x149134, 0x14914C, 0x14915B,
            0x16A99A, 0x16A9CC, 0x16A9DA, 0x16A9E6, 0x16AAB6, 0x16AAC2,
            0x16AAD7, 0x16AAEF, 0x16AAFE, 0x2A3148, 0x2A3150, 0x2A3160,
            0x2A3D0F, 0x2A3D1F]
RUNS = [
    (0x2A3B10, "A", "VertexFetchInterruptsActive"), (0x2A3B30, "A", "EnableTrash"),
    (0x2A3B40, "A", "FlushTLBOnEverySubmit"), (0x2A3B68, "U", "Offset"),
    (0x2A3B78, "U", "Address"), (0x2A3B98, "A", "DCVS\\%s"),
    (0x2A3BA0, "A", "AlgMaxClampPstate"), (0x2A3BB8, "A", "AlgMinClampPstate"),
    (0x2A3BD0, "A", "UseDefaultModel"), (0x2A3BE0, "A", "IncreaseFilterBw"),
    (0x2A3BF8, "A", "IncreaseFilterBwOffscreen"), (0x2A3C18, "A", "DecreaseFilterBw"),
    (0x2A3C30, "A", "DecreaseFilterBwOffscreen"), (0x2A3C50, "A", "TargetBusyPct"),
    (0x2A3C60, "A", "TargetBusyPctOffscreen"), (0x2A3C78, "A", "SampleRate"),
    (0x2A3C88, "A", "SampleRateOffscreen"), (0x2A3CA0, "A", "GpuResetValue"),
    (0x2A3CB0, "A", "BusResetValue"), (0x2A3CC0, "A", "PILRegistration"),
    (0x2A3CD0, "A", "PILActivation"), (0x2A3CE0, "A", "SleepMode"),
    (0x2A3CF8, "A", "DisableICG"), (0x2A3D08, "A", "DisableGmuCG"),
    (0x2A3D18, "A", "DisableGmuACD"),
    (0x2A3D28, "A", "EnableFallbackToDisableSecureMode"),
    (0x2A3D50, "A", "DisableCPCrashDump"), (0x2A3D68, "A", "Preemption"),
    (0x2A3D78, "A", "PreemptionCounter"), (0x2A3D90, "A", "UcheClientId"),
    (0x2A3DA0, "A", "ClearPageFaultOnReset"), (0x2A3DB8, "A", "ICBID_MASTER_GFX3D"),
    (0x2A3DD0, "A", "ICBID_SLAVE_EBI1"), (0x2A3DE8, "U", "GraphicsClientRegisterConfig"),
]

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILURES.append(label)
    return cond

def cleanup():
    shutil.rmtree(SCRATCH, ignore_errors=True)

def audit_tokens_ok(text):
    toks = ["GPU8GMUPIL-REGISTRATION-NAMED", SYS_SHA, "2875504",
            "PILRegistration", "PILActivation", "DisableGmuCG", "DisableGmuACD",
            "SleepMode", "DisableICG", "GraphicsClientRegisterConfig",
            "EnableFallbackToDisableSecureMode", "GpuResetValue", "BusResetValue",
            "VertexFetchInterruptsActive", "IncreaseFilterBwOffscreen",
            "SampleRateOffscreen", "TargetBusyPctOffscreen", "Offset", "Address",
            "SecureUcodeLoad", "SecureUcodeAuthenticate",
            "qcdxkmsuc850.mbn", "qcdxkmsuc8280.mbn",
            "0x2a3d0f", "0x2a3d1f", "0x2a3cc0", "0x2a3cd0", "0x2a3d08", "0x2a3d18",
            "0x2a3b0f", "0x2a3e28", "0x2a3f1f", "0x2a3ec8", "0x2a3ed8", "0x2a3de8",
            "0x2a3b98", "0x2a3ca0", "0x119", "0x109", "0xf7", "0xa0", "x34 <=50",
            "Missing interval", "%s", "%d", ".mbn", "VENUS", "GX"]
    return [t for t in toks if t not in text]

def window_runs(data, ws, we):
    chunk = data[ws:we]
    out = [(ws + m.start(), "A", m.group().decode())
           for m in re.finditer(rb"[\x20-\x7e]{4,}", chunk)]
    start = ws if ws % 2 == 0 else ws + 1  # absolute-even UTF-16LE offsets
    cur, s = [], 0
    for off in range(start, we - 1, 2):
        b0, b1 = data[off], data[off + 1]
        if 32 <= b0 < 127 and b1 == 0:
            if not cur: s = off
            cur.append(chr(b0))
        else:
            if len(cur) >= 4: out.append((s, "U", "".join(cur)))
            cur = []
    if len(cur) >= 4: out.append((s, "U", "".join(cur)))
    return sorted(out), chunk

def offs_of(data, tok):
    return [m.start() for m in re.finditer(re.escape(tok), data)]

def ci_runs(runs, needle):
    return [(o, e, s) for o, e, s in runs if needle.lower() in s.lower()]

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "GPU8GMUPIL1-AUDIT-seedbad.md"
            text = AUDIT.read_text(errors="ignore").replace(SYS_SHA[:8], "00000000")
            flipped.write_text(text)
            miss = audit_tokens_ok(flipped.read_text(errors="ignore"))
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if miss else 0

        check(SYS.is_file() and SYS.stat().st_size == SYS_SIZE
              and hashlib.sha256(SYS.read_bytes()).hexdigest() == SYS_SHA,
              f"qcdxkm7150.sys size={SYS_SIZE} sha256={SYS_SHA[:12]} MATCH (no mismatch headline)")
        data = SYS.read_bytes() if SYS.is_file() else b""
        chunk = data[WS:WE]

        check(offs_of(data, b"Gmu") == GMU_OFFS and data.count("Gmu".encode("utf-16le")) == 0,
              "whole-file Gmu x20 offsets exact; C4 x2 @0x2a3d0f/0x2a3d1f; UTF16 x0")
        check(offs_of(data, b"PILRegistration") == [0x2A3CC0]
              and offs_of(data, b"PILActivation") == [0x2A3CD0]
              and offs_of(data, b"DisableGmuCG") == [0x2A3D08]
              and offs_of(data, b"DisableGmuACD") == [0x2A3D18],
              "PILRegistration @0x2a3cc0, PILActivation @0x2a3cd0, DisableGmuCG @0x2a3d08, DisableGmuACD @0x2a3d18 (x1 each)")
        check(offs_of(data, b"SecureUcode") == [0x2A3EC8, 0x2A3ED8]
              and offs_of(data, b"SecureUcodeLoad") == [0x2A3EC8]
              and offs_of(data, b"SecureUcodeAuthenticate") == [0x2A3ED8]
              and chunk.count(b"SecureUcode") == 0,
              "SecureUcode whole-file x2 @0x2a3ec8/0x2a3ed8; x0 in capped window (missing interval)")

        check(WS == 0x2A3B0F and WE == SUC_START and UNCAPPED_END == 0x2A3F1F
              and UNCAPPED_END - WE == 0xF7
              and SUC_START - C4_FIRST == 0x119 and SUC_START - C4_LAST == 0x109
              and 0x2A3EC8 - SUC_START == 0xA0 and 0x2A3EC8 - 0x2A3D8F == 0x139,
              "cap arithmetic: window [0x2a3b0f,0x2a3e28), uncapped end 0x2a3f1f, missing 0xf7, C4->suc 0x119/0x109, suc->SecureUcodeLoad 0xa0, GPU7winEnd->Load 0x139")

        runs, _ = window_runs(data, WS, WE)
        check(runs == RUNS and len(RUNS) == 34 <= 50,
              f"deep capped window runs exact x34 (got {len(runs)}: {[(hex(o), e, s) for o, e, s in runs] if runs != RUNS else 'match'})")
        check(sum(e == "A" for _, e, _ in runs) == 31 and sum(e == "U" for _, e, _ in runs) == 3
              and [o for o, e, _ in runs if e == "U"] == [0x2A3B68, 0x2A3B78, 0x2A3DE8],
              "runs ASCII x31 + UTF-16LE x3 @0x2a3b68/0x2a3b78/0x2a3de8")
        check(data[WS] == 0 and data[RUNS[0][0] - 1] == 0 and data[WE - 1] == 0,
              "window edges in 0x00 padding; first run not edge-truncated")

        # name tokens: GMU/GX/VENUS exact list + neighbours (raw A+U, ci runs)
        exp_raw = {"Gmu": 2, "GMU": 0, "GX": 0, "Gx": 0, "VENUS": 0, "Venus": 0,
                   "GPU": 0, "Gpu": 1, "PIL": 2, "Graphics": 0, "SecureUcode": 0,
                   "Image": 0, "IOCTL": 0, ".mbn": 0}
        raw_ok = all(chunk.count(t.encode()) == n and chunk.count(t.encode("utf-16le")) == (1 if t == "Graphics" else 0)
                     for t, n in exp_raw.items())
        check(raw_ok, f"name-token raw A counts exact {exp_raw}; Graphics UTF16 x1 only")
        check([len(ci_runs(runs, k)) for k in ("gmu", "gx", "venus", "gpu", "pil", "graphics", "register")] == [2, 0, 0, 1, 2, 1, 1],
              "ci-run counts gmu/gx/venus/gpu/pil/graphics/register == 2/0/0/1/2/1/1")
        check([len(ci_runs(runs, k)) for k in ("image", "load", "auth", "firmware", "ioctl", "ucode", "secure")] == [0, 0, 0, 0, 0, 0, 1],
              "ci-run counts image/load/auth/firmware/ioctl/ucode/secure == 0/0/0/0/0/0/1 (secure = EnableFallback... only)")

        # format %s/%d per run
        fmt_hits = [(o, s) for o, _, s in runs if "%s" in s or "%d" in s]
        check(fmt_hits == [(0x2A3B98, "DCVS\\%s")] and chunk.count(b"%s") == 1
              and chunk.count(b"%d") == 0 and chunk.count("%d".encode("utf-16le")) == 0,
              "%s only in DCVS\\%s @0x2a3b98 (raw @0x2a3b9d); %d x0 raw+runs")

        seq = [(o, s) for o, _, s in runs if s in ("PILRegistration", "PILActivation", "SleepMode",
                                                   "DisableICG", "DisableGmuCG", "DisableGmuACD",
                                                   "GraphicsClientRegisterConfig")]
        check(seq == [(0x2A3CC0, "PILRegistration"), (0x2A3CD0, "PILActivation"),
                      (0x2A3CE0, "SleepMode"), (0x2A3CF8, "DisableICG"),
                      (0x2A3D08, "DisableGmuCG"), (0x2A3D18, "DisableGmuACD"),
                      (0x2A3DE8, "GraphicsClientRegisterConfig")]
              and not any("PIL" in s and "Gmu" in s for _, _, s in runs)
              and 0x2A3CD0 - 0x2A3CC0 == 0x10 and 0x2A3D08 - 0x2A3CD0 == 0x38
              and 0x2A3DE8 - 0x2A3CC0 == 0x128 and 0x2A3DE8 - 0x2A3D18 == 0xD0,
              "ordered sequence registration->activation->SleepMode->DisableICG->DisableGmuCG->DisableGmuACD->RegisterConfig; no joined PIL+Gmu run")

        audit = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
        miss = audit_tokens_ok(audit)
        check(not miss, f"GPU8GMUPIL1-AUDIT.md tokens present (missing={miss})")

        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)")
            return 1
        print("HARNESS_PASS")
        return 0
    finally:
        cleanup()

if __name__ == "__main__":
    sys.exit(main())
