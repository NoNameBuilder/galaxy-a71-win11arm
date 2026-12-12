#!/usr/bin/env python3
"""BLUETOOTHLANE23 harness: dump! oid x5 full table + label/placeholder structure + fuzz (stdlib).

Basis quoted from lane22 (scripts/test-bluetoothlane22.py): maximal A-runs>=6 in qcbtfmuart7150.sys;
dump! oid exact-case runs x5 @0x58c18..0x58cf0; link-handle @0x58c70 len71.
Methods: head = text before first '=(0x%x)'; label segments = for each ') ' occurring at/after
the first placeholder, raw text from just after ') ' up to next '=' (or end) — the first such
segment is the task-stated primary segment, trailing space kept verbatim; placeholders regex
%[0-9a-zA-Z%]* (wide, occ order). Seed: --seed flips dump-count expectation 5->6 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane23/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane23"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE23-SYSOK-DUMP5-PAT2-LENS31-71-FUZZ12"
DUMP5 = [  # (offset, len, text, labels-raw, pattern-joined)
    (0x58C18, 31, "dump! oid =(0x%x) action = (%d)", ["action "], "%x|%d"),
    (0x58C40, 38, "dump! oid =(0x%x) connectAction = (%d)", ["connectAction "], "%x|%d"),
    (0x58C70, 71, "dump! oid =(0x%x) link handle = (%d) _profileType = (%d) _action = (%d)",
     ["link handle ", "_profileType ", "_action "], "%x|%d|%d|%d"),
    (0x58CC0, 40, "dump! oid =(0x%x) SCO/ESCO handle = (%d)", ["SCO/ESCO handle "], "%x|%d"),
    (0x58CF0, 44, "dump! oid =(0x%x) A2DP/PAN/HID handle = (%d)", ["A2DP/PAN/HID handle "], "%x|%d")]
SL_LO, SL_HI = 0x58C00, 0x58E00
PH_RE = re.compile(r"%[0-9a-zA-Z%]*")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def dump_count(data):
    return sum(1 for _, _, t in aruns(data) if "dump! oid" in t)
def labels_of(t):
    out = []
    for m in re.finditer(r"\) ", t):
        eq = t.find("=", m.end())
        out.append(t[m.end():(eq if eq >= 0 else len(t))])
    return out

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); ar = aruns(sd)
    # Task 1: dump5 full table
    print("TASK1 dump5 table: maximal A-runs>=6 containing exact 'dump! oid' — ALL 5 rows offset/len/FULL text verbatim:")
    dump = [(s, e - s, t) for s, e, t in ar if "dump! oid" in t]
    exp_n = 6 if flip_first else 5
    assert len(dump) == exp_n, f"dump runs x{exp_n} (baseline x5; seed flips to 6; drift headline if set differs)"
    assert dump == [(o, ln, t) for o, ln, t, _, _ in DUMP5], "dump5 set exact MATCH lane22 (no drift)"
    for s, ln, t in dump:
        print(f"  DUMP @{hex(s)} len={ln} {t!r}")
    print(f"  DUMP count={len(dump)} offset-sorted {[hex(s) for s, _, _ in dump]}")
    # Task 2: head + labels
    print("TASK2 label structure: head=text before first '=(0x%x)'; labels=raw segment after each ') ' up to next '=' (first=stated primary):")
    n_head = 0
    for (s, ln, t), (_, _, _, labs, _) in zip(dump, DUMP5):
        idx = t.find("=(0x%x)")
        head = t[:idx] if idx >= 0 else ""
        ok = (head == "dump! oid ")
        n_head += 1 if ok else 0
        got = labels_of(t)
        assert got == labs, f"labels exact @{hex(s)}"
        print(f"  LAB @{hex(s)} head={head!r} head-exact={'YES' if ok else 'NO'} labels={got} (first-segment={got[0]!r})")
    assert n_head == 5, "head 'dump! oid ' exact x5/5 exact"
    print(f"  LAB head-exact x{n_head}/5; labels per run as logged (link-handle has 3)")
    # Task 3: placeholder patterns
    print("TASK3 placeholder patterns: regex %[0-9a-zA-Z%]* occ-order (0x%x includes %x), joined with '|':")
    pats = []
    for (s, ln, t), (_, _, _, _, pat) in zip(dump, DUMP5):
        got = "|".join(PH_RE.findall(t))
        assert got == pat, f"pattern exact @{hex(s)}"
        pats.append(got)
        print(f"  PAT @{hex(s)} pattern={got!r} placeholders={PH_RE.findall(t)}")
    assert len(set(pats)) == 2 and pats.count("%x|%d") == 4 and pats.count("%x|%d|%d|%d") == 1, "patterns distinct x2 exact"
    print(f"  PAT distinct x{len(set(pats))}: %x|%d x4, %x|%d|%d|%d x1")
    # Task 4: lengths
    print("TASK4 run lengths: min/max + link-handle len (expect71 lane22):")
    lens = sorted(ln for _, ln, _ in dump)
    link_len = [ln for s, ln, t in dump if s == 0x58C70][0]
    assert lens == [31, 38, 40, 44, 71] and link_len == 71, "lengths sorted + link71 exact (no drift)"
    shortest = min(dump, key=lambda r: r[1])
    assert shortest == (0x58C18, 31, "dump! oid =(0x%x) action = (%d)"), "shortest run exact"
    print(f"  LEN sorted={lens} min=31 max=71 link-handle=71 MATCH lane22 (no drift)")
    print(f"  LEN shortest @{hex(shortest[0])} {shortest[2]!r}")
    # Task 5: fuzz
    print("TASK5 FUZZ rng=random.Random(0xB33) mutated dump-slice copies x12 (6 trunc + 6 flip in 0x58c00-0x58e00 bytes) -> extractor, bounded <=10:")
    buf = sd[SL_LO:SL_HI]
    base = dump_count(buf)
    assert base == 5, f"slice baseline dump x5 verbatim {base}"
    rng = random.Random(0xB33); cases = []
    hot = [o - SL_LO for o, _, _ in dump]
    for i in range(6):
        cut = rng.randrange(200, len(buf))
        cases.append((f"slice-trunc{i}@{cut}", buf[:cut]))
    for i in range(6):
        m = bytearray(buf)
        for _ in range(rng.randrange(1, 5)):
            pos = max(0, min(len(m) - 1, rng.choice(hot) + rng.randrange(0, 40)))
            m[pos] ^= rng.randrange(1, 256)
        cases.append((f"slice-flip{i}indump", bytes(m)))
    assert len(cases) == 12
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = dump_count(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 10, f"fuzz {nm} bounded dump={c}<=10"
        print(f"  FUZZ {nm} len={len(data)} dump!oid->{c} (base5) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces dump5 count x5 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; heads x5/5, patterns distinct2, lens31..71")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: dump-count expectation 5->6\n")
            check_live(flip_first=True)  # must FAIL at Task1 dump assert
            print("FAIL unexpected: seed passed"); return 1
        check_live()
        assert not TMP.exists(), "scratch absent pre-PASS"
        print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
