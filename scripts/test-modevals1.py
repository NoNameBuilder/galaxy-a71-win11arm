#!/usr/bin/env python3
"""MODEVALS1 harness: live uint32-LE byte-scan re-asserts MODEVALS1-AUDIT.md actuals (stdlib only).
--seed flips one audited count in a scratch copy under tmp/phase-modevals1/ -> FAIL rc1 (expected).
Scratch self-cleaned + verified absent every run.
"""
import argparse, hashlib, pathlib, re, shutil, struct, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-modevals1"
AUDIT = ROOT / "MODEVALS1-AUDIT.md"
BIN = pathlib.Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
CHECKS = []

EXP_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
EXP_SIZE = 323584
VALUES = [1080, 2400, 4096, 800, 600]
EXP_COUNTS = {1080: 1, 2400: 0, 4096: 66, 800: 1, 600: 19}
EXP_CLUSTERS = [(0x2A6C0, [(0x2A6C0, 4096), (0x2A6E4, 1080)])]
EXP_TOP_OFF = 0x2A6B0
EXP_TOP_WORDS = [9312, 0, 9432, 0, 4096, 2160, 3840, 2160, 2560, 1440, 1920, 1280, 1920, 1080, 1280, 720]
EXP_VERDICT = "MODEVALS-TABLE-EVIDENCED"

def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond)))
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}".rstrip())

def scan(data):
    hits = []
    counts = {}
    for v in VALUES:
        pat = struct.pack("<I", v)
        offs, s = [], 0
        while True:
            i = data.find(pat, s)
            if i < 0:
                break
            offs.append(i); hits.append((i, v)); s = i + 1
        counts[v] = len(offs)
    hits.sort()
    chains, cur = [], []
    for h in hits:
        if cur and h[0] - cur[-1][0] > 64:
            chains.append(cur); cur = []
        cur.append(h)
    if cur:
        chains.append(cur)
    clusters = [(c[0][0], c) for c in chains if len({v for _, v in c}) >= 2]
    return counts, clusters

def top_window(data, clusters):
    if not clusters:
        return None, []
    start, c = max(clusters, key=lambda sc: (len({v for _, v in sc[1]}), len(sc[1]), -sc[0]))
    mid = (c[0][0] + c[-1][0]) // 2
    base = (mid & ~3) - 32
    return base, [struct.unpack_from("<I", data, base + 4 * i)[0] for i in range(16)]

def tokens(text):
    m = re.search(r"`BIN_SIZE=.*VERDICT=([A-Z\-]+)`", text, re.S)
    line = m.group(0) if m else ""
    return dict(re.findall(r"(\w+)=([^\s`]+)", line))

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_path = AUDIT
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "MODEVALS1-AUDIT.md"
        orig = AUDIT.read_text(errors="replace")
        flipped, n = re.subn(r"V4096=\d+", "V4096=67", orig, count=1)
        assert n == 1, "seed: V4096 token not found"
        seed.write_text(flipped)
        audit_path = seed
        print(f"SEED flipped V4096 count in {seed}")
    text = audit_path.read_text(errors="replace") if audit_path.exists() else ""
    tok = tokens(text)

    data = BIN.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    check("binary size+sha MATCH", len(data) == EXP_SIZE and sha == EXP_SHA, f"size={len(data)} sha={sha[:8]}..{sha[-6:]}")
    counts, clusters = scan(data)
    check("uint32 counts per value", counts == EXP_COUNTS, str(counts))
    exp_cl = [(o, list(c)) for o, c in EXP_CLUSTERS]
    check("clusters >=2 distinct (gap<=64B transitive)", clusters == exp_cl,
          str([(hex(o), h) for o, h in clusters]))
    top_off, words = top_window(data, clusters)
    check("top cluster window words", top_off == EXP_TOP_OFF and words == EXP_TOP_WORDS,
          f"off={hex(top_off) if top_off is not None else None} words={words}")
    verdict = "MODEVALS-TABLE-EVIDENCED" if clusters else "MODEVALS-SCATTERED"
    check("derived verdict", verdict == EXP_VERDICT, verdict)
    # pair-shape facts of the top window (pattern-match basis, live)
    check("top table pairs 4096x2160..1280x720", words[4:16] == [4096, 2160, 3840, 2160, 2560, 1440, 1920, 1280, 1920, 1080, 1280, 720])

    # audit tokens vs live scan (seed copy fails here by design)
    check("audit BIN_SIZE/BIN_SHA", tok.get("BIN_SIZE") == str(EXP_SIZE) and tok.get("BIN_SHA") == EXP_SHA)
    for v in VALUES:
        check(f"audit V{v} == live count", tok.get(f"V{v}") == str(counts[v]), f"audit={tok.get(f'V{v}')} live={counts[v]}")
    c0hits = ",".join(f"{v}@{hex(o)}" for o, v in EXP_CLUSTERS[0][1])
    check("audit CLUSTERS/C0_OFF/C0_VALS/C0_HITS",
          tok.get("CLUSTERS") == str(len(clusters)) and tok.get("C0_OFF") == hex(EXP_CLUSTERS[0][0])
          and tok.get("C0_VALS") == ",".join(str(v) for _, v in EXP_CLUSTERS[0][1]) and tok.get("C0_HITS") == c0hits)
    check("audit TOP_OFF/TOP_WORDS", tok.get("TOP_OFF") == hex(EXP_TOP_OFF)
          and tok.get("TOP_WORDS") == ",".join(str(w) for w in words))
    check("audit VERDICT", tok.get("VERDICT") == verdict, str(tok.get("VERDICT")))

    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    check("scratch absent after run", not SCRATCH.exists(), str(SCRATCH))
    failed = [n for n, ok in CHECKS if not ok]
    print(f"RESULT {'PASS' if not failed else 'FAIL'} checks={len(CHECKS)} failed={len(failed)} {failed}")
    return 1 if failed else 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    finally:
        if SCRATCH.exists():
            shutil.rmtree(SCRATCH, ignore_errors=True)
