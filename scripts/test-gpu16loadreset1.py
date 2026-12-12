#!/usr/bin/env python3
"""GPU16LOADRESET1 harness: live re-extract +-128B LoadAndReset windows asserts GPU16LOADRESET1-AUDIT (actuals).
Stdlib only, nice -n 10, <=30s/run. Scratch tmp/phase-gpu16loadreset1/ self-cleaned (all paths).
Seed: --seed flips DXKM sha prefix 02b3e5ab in a tmp copy of GPU16LOADRESET1-AUDIT.md -> FAIL rc1 (expected)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "GPU16LOADRESET1-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-gpu16loadreset1"
DXKM = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
SC = 0x2A3EC8
W = 256
FAILURES = []

HITS = [0x2AD1E9, 0x2AD219, 0x2AD270, 0x2AD2B8, 0x2ADEF4, 0x2ADF2C]

# format-variant runs keep trailing space (invisible in audit tables)
FMT = " 0x%.8x 0x%.8x "
R_1C8 = "FATAL:VedPilLoad failed in VedPilLoadAndReset"
R_1F8 = R_1C8 + FMT
R_238 = "FATAL:IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET failed in VedPilLoadAndReset"
R_280 = R_238 + FMT
R_2D8 = "FATAL:VedHfiInterfaceQueuesInit failed in VedHfiReset"
R_E80 = "FATAL:VedTzWarmboot failed in VedInitVideoCore" + FMT
R_EC0 = "VedSmmuSetState NULL pVedTzWarmboot"
R_EE8 = "FATAL:VedPilLoadAndReset failed in VedInitVideoCore"
R_F20 = R_EE8 + FMT
R_F68 = "FATAL:VedTzSetCPAStart failed in VedVcmCreate"

# hit -> ALL live runs in its +-128B window (incl. clipped variants)
EXPECTED = {
    HITS[0]: [(0x2AD169, "A", "ty type"),
              (0x2AD178, "A", "VedHfiSessionInit FW Version:%s 0x%.8x"),
              (0x2AD1A0, "A", "VedParseSysProperty type unknown"),
              (0x2AD1C8, "A", R_1C8), (0x2AD1F8, "A", R_1F8),
              (0x2AD238, "A", "FATAL:IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET failed in")],
    HITS[1]: [(0x2AD199, "A", "x%.8x"),
              (0x2AD1A0, "A", "VedParseSysProperty type unknown"),
              (0x2AD1C8, "A", R_1C8), (0x2AD1F8, "A", R_1F8),
              (0x2AD238, "A", R_238),
              (0x2AD280, "A", "FATAL:IOCTL_PIL_TZ_AUTH_I")],
    HITS[2]: [(0x2AD1F0, "A", "Reset"), (0x2AD1F8, "A", R_1F8),
              (0x2AD238, "A", R_238), (0x2AD280, "A", R_280),
              (0x2AD2D8, "A", "FATAL:VedHfiInterfaceQue")],
    HITS[3]: [(0x2AD238, "A", R_238), (0x2AD280, "A", R_280),
              (0x2AD2D8, "A", R_2D8),
              (0x2AD310, "A", "FATAL:VedHfiInterfaceQueuesInit failed i")],
    HITS[4]: [(0x2ADE74, "A", "tVideoCore"), (0x2ADE80, "A", R_E80),
              (0x2ADEC0, "A", R_EC0), (0x2ADEE8, "A", R_EE8),
              (0x2ADF20, "A", R_F20), (0x2ADF68, "A", "FATAL:VedTzS")],
    HITS[5]: [(0x2ADEAC, "A", "re 0x%.8x 0x%.8x "), (0x2ADEC0, "A", R_EC0),
              (0x2ADEE8, "A", R_EE8), (0x2ADF20, "A", R_F20),
              (0x2ADF68, "A", R_F68), (0x2ADF98, "A", "FATAL:VedTzSetCPASta")],
}

# union intervals -> ALL live runs; quoted = non-edge subset in audit tables
UNIONS = {
    (HITS[0] - 128, HITS[3] + 128): [
        (0x2AD169, "A", "ty type"),
        (0x2AD178, "A", "VedHfiSessionInit FW Version:%s 0x%.8x"),
        (0x2AD1A0, "A", "VedParseSysProperty type unknown"),
        (0x2AD1C8, "A", R_1C8), (0x2AD1F8, "A", R_1F8),
        (0x2AD238, "A", R_238), (0x2AD280, "A", R_280),
        (0x2AD2D8, "A", R_2D8),
        (0x2AD310, "A", "FATAL:VedHfiInterfaceQueuesInit failed i")],
    (HITS[4] - 128, HITS[5] + 128): [
        (0x2ADE74, "A", "tVideoCore"), (0x2ADE80, "A", R_E80),
        (0x2ADEC0, "A", R_EC0), (0x2ADEE8, "A", R_EE8),
        (0x2ADF20, "A", R_F20), (0x2ADF68, "A", R_F68),
        (0x2ADF98, "A", "FATAL:VedTzSetCPASta")],
}
EDGE_OMITTED = [0x2AD169, 0x2AD310, 0x2ADE74, 0x2ADF98]

# hit -> (PIL, IMAGE, AUTH, RESET, Reset) raw exact counts in window chunk
CLASS_COUNTS = {
    HITS[0]: (1, 1, 1, 1, 2), HITS[1]: (2, 1, 2, 1, 3),
    HITS[2]: (2, 2, 2, 2, 4), HITS[3]: (2, 2, 2, 2, 3),
    HITS[4]: (0, 0, 0, 0, 2), HITS[5]: (0, 0, 0, 0, 2),
}
FW_TOKENS = [".mbn", ".img", ".elf", "7150"]
SOC_CI = [0x13360D, 0x13363D, 0x133DB3, 0x133DDB, 0x2B1E43, 0x2B1E6B, 0x2B1F7D, 0x2B1FAD]
DIST = {HITS[0]: 37665, HITS[1]: 37713, HITS[2]: 37800,
        HITS[3]: 37872, HITS[4]: 41004, HITS[5]: 41060}

def offs(data, tok):
    out, i = [], data.find(tok)
    while i != -1:
        out.append(i); i = data.find(tok, i + 1)
    return out

def cioffs(data, s):
    return [m.start() for m in re.finditer(re.escape(s.encode()), data, flags=re.I)]

def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond

def audit_missing(text):
    toks = ["GPU16LOADRESET-NO-FW-ADJACENCY", SHA, "2875504",
            "0x2ad1e9", "0x2ad219", "0x2ad270", "0x2ad2b8", "0x2adef4", "0x2adf2c",
            "0x2a3ec8", "SecureUcodeLoad", "0x2a66b8",
            "VedHfiSessionInit FW Version:%s 0x%.8x", "VedParseSysProperty type unknown",
            R_1C8, R_1F8.strip(), R_238, R_280.strip(), R_2D8,
            R_E80.strip(), R_EC0, R_EE8, R_F20.strip(), R_F68,
            "0x2ad169", "0x2ad310", "0x2ade74", "0x2adf98",
            "37665", "37713", "37800", "37872", "41004", "41060",
            "0x9321", "0x9351", "0x93a8", "0x93f0", "0xa02c", "0xa064",
            ".mbn", ".img", ".elf", "7150", "soc (ci)"]
    return [t for t in toks if t not in text]

def window_runs(data, ws, we):
    chunk = data[ws:we]
    out = [(ws + m.start(), "A", m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{4,}", chunk)]
    cur, start = [], 0
    for off in range(ws, we - 1, 2):
        b0, b1 = data[off], data[off + 1]
        if 32 <= b0 < 127 and b1 == 0:
            if not cur: start = off
            cur.append(chr(b0))
        else:
            if len(cur) >= 4: out.append((start, "U", "".join(cur)))
            cur = []
    if len(cur) >= 4: out.append((start, "U", "".join(cur)))
    return sorted(out), chunk

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "GPU16LOADRESET1-AUDIT-seedbad.md"
            flipped.write_text(AUDIT.read_text(errors="ignore").replace(SHA[:8], "00000000"))
            miss = audit_missing(flipped.read_text(errors="ignore"))
            print(f"SEED FLIP {SHA[:8]}->00000000 in tmp copy: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if miss else 0

        data = DXKM.read_bytes() if DXKM.is_file() else b""
        check(len(data) == 2875504 and hashlib.sha256(data).hexdigest() == SHA,
              "DXKM size=2875504 sha256 MATCH 02b3e5ab...")

        check(offs(data, b"LoadAndReset") == HITS,
              "LoadAndReset exact x6 @0x2ad1e9,0x2ad219,0x2ad270,0x2ad2b8,0x2adef4,0x2adf2c (GPU14 MATCH)")
        check(data.count("LoadAndReset".encode("utf-16le")) == 0 and cioffs(data, "LoadAndReset") == HITS,
              "LoadAndReset UTF-16LE x0; ci x6 == exact")
        check(offs(data, b"SecureUcodeLoad") == [SC],
              "control SecureUcodeLoad x1 @0x2a3ec8")
        check(offs(data, b".mbn") == [0x2A66B8] and offs(data, b".img") == []
              and offs(data, b".elf") == [] and offs(data, b"7150") == [],
              "FW whole-file: .mbn x1 @0x2a66b8; .img/.elf/7150 exact x0")
        check(cioffs(data, "soc") == SOC_CI,
              "FW whole-file: soc ci x8 (listed), none in any window (below)")

        total_all = 0
        intervals = []
        for hit in HITS:
            ws = hit - 128
            runs, chunk = window_runs(data, ws, ws + W)
            intervals.append((hit, ws, ws + W))
            total_all += len(runs)
            check(runs == EXPECTED[hit],
                  f"hit {hit:#x} window {ws:#x}..{ws+W:#x} runs exact x{len(EXPECTED[hit])} (incl. clipped)")
            check(all(e == "A" for _, e, _ in runs),
                  f" hit {hit:#x} UTF-16LE runs x0")
            got = tuple(chunk.count(t) for t in (b"PIL", b"IMAGE", b"AUTH", b"RESET", b"Reset"))
            check(got == CLASS_COUNTS[hit],
                  f" hit {hit:#x} class counts PIL/IMAGE/AUTH/RESET/Reset {CLASS_COUNTS[hit]}")
            fw_ok = all(chunk.count(t.encode()) == 0 and chunk.count(t.encode("utf-16le")) == 0
                        for t in FW_TOKENS)
            soc_ok = (re.findall(rb"soc", chunk, flags=re.I) == []
                      and all(chunk.count(s.encode("utf-16le")) == 0 for s in ("soc", "Soc", "SOC")))
            check(fw_ok and soc_ok,
                  f" hit {hit:#x} FW adjacency N: .mbn/.img/.elf/7150/soc-ci x0 ASCII+UTF-16LE")
        check(total_all == 33 and [len(EXPECTED[h]) for h in HITS] == [6, 6, 5, 4, 6, 6],
              f"runs total per-hit actual x{total_all} (33 = 6/6/5/4/6/6)")

        iv = {h: (s, e) for h, s, e in intervals}
        chain_ok = all(iv[HITS[i]][0] < iv[HITS[j]][1] and iv[HITS[j]][0] < iv[HITS[i]][1]
                       for i in range(4) for j in range(i + 1, 4))
        check(chain_ok and iv[HITS[4]][0] < iv[HITS[5]][1] and iv[HITS[5]][0] < iv[HITS[4]][1]
              and iv[HITS[4]][0] - iv[HITS[3]][1] == 2876,
              "overlaps: W1-W4 pairwise chain, W5-W6 overlap, groups disjoint gap 2876")

        total_union = total_quoted = 0
        for (ws, we), exp in UNIONS.items():
            runs, _ = window_runs(data, ws, we)
            total_union += len(runs)
            quoted = [r for r in runs if r[0] != ws and r[0] + len(r[2]) != we]
            total_quoted += len(quoted)
            check(runs == exp, f"union {ws:#x}..{we:#x} runs exact x{len(exp)}")
            check(all(r[0] in EDGE_OMITTED for r in runs if r[0] == ws or r[0] + len(r[2]) == we),
                  f" union {ws:#x} edge-truncated runs omitted from tables (offsets in EDGE_OMITTED)")
        check(total_union == 16 and total_quoted == 12 <= 30,
              f"union runs deduped x{total_union} (16), quoted non-edge x{total_quoted} (12 <=30); 4 edge omitted")

        check(all(h - SC == DIST[h] for h in HITS),
              "distances vs SecureUcodeLoad @0x2a3ec8 exact (+37665/+37713/+37800/+37872/+41004/+41060)")
        check(min(DIST.values()) == 37665 and DIST[HITS[0]] == 37665,
              "nearest hit to SC: #1 @0x2ad1e9 +37665 (0x9321), none within +-128B")
        check(0x2AD1E9 - 0x2A66B8 == 27441,
              "whole-file .mbn @0x2a66b8 is 27441B before hit #1 (outside every window)")

        miss = audit_missing(AUDIT.read_text(errors="ignore") if AUDIT.is_file() else "")
        check(not miss, f"GPU16LOADRESET1-AUDIT.md tokens present (missing={miss})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
