#!/usr/bin/env python3
"""BLUETOOTHLANE6 harness: dup corroboration + near-dup diff + sys .tlv/.bin census + fuzz (stdlib).

Basis quoted from lane5 (scripts/test-bluetoothlane5.py): present-8 (=Files11 minus crnv3) sizes/shas
crbtfw11 29368 d6532b99..., crbtfw21.tlv=apbtfw11.tlv identical 230260B 95630e0e..., sys cf02bd6e...
406280B; runs A>=6/U>=4 lane3-5 method. All re-derived/asserted here.
Prefix/suffix: byte-compare, prefix = first index differing (count equal leading bytes);
suffix from end scanned with cap=min(len) (full, cap stated in log; result 0 so cap immaterial).
Sys format runs: maximal A>=6/U>=4 runs containing .tlv/.bin (CI); class over run text itself:
format if '%' in text (tokens listed) > path if '/' or '\\' > plain.
Crbtfw contexts: window start-in [hit-64,hit+64] first6 A>=6/U>=4 runs, lane2 class precedence.
Ap* tokens: CI byte counts data.lower().count(tok) for A-form bytes and tok.encode('utf-16le') in lowered bytes.
Seed: --seed flips cr20/ap10 common-prefix expectation 1->2 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane6/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter, defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane6"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE6-SYSOK-DUP1PAIR-PREFIX1-FMT36PLAIN-APTOK0-FUZZ15"
PRESENT8 = [  # name,size,sha256
    ("crbtfw11.tlv", 29368, "d6532b99875890fb7969874ff6e904939ca0d6f2d2bd1e1fd3ae86470bebc9f5"),
    ("crbtfw20.tlv", 56180, "d9afa5d9facd528f437e83bcc8147681afd432296ebbba5e77904c13fab28209"),
    ("crbtfw21.tlv", 230260, "95630e0e36467a2eb00e0bbcfcc90333687014d797ca5f307cf1ce76a5667d35"),
    ("apnv10.bin", 1243, "4cb35fec741a3294f5c64d41aefba45cf899c42cc4c00800bba7029cca5919d9"),
    ("apnv11.bin", 4875, "9224718007bcc203b6e8b505f6bb178284776d7d47d72b7d155f4ea1e2597e36"),
    ("apbtfw10.tlv", 56052, "07f0f45cff57347a73ada68bf2bd564e17998383388ef27bd2e9de5269c1986f"),
    ("apbtfw11.tlv", 230260, "95630e0e36467a2eb00e0bbcfcc90333687014d797ca5f307cf1ce76a5667d35"),
    ("qcbtfmuart7150.sys", 406280, SYS_SHA)]
A_OCC = {"crbtfw11.tlv": 76, "crbtfw20.tlv": 197, "crbtfw21.tlv": 820, "apnv10.bin": 1,
         "apnv11.bin": 19, "apbtfw10.tlv": 195, "apbtfw11.tlv": 820, "qcbtfmuart7150.sys": 2368}
CRBTFW_CTX = [  # (offset, form, name, ctx-class) 12 runs / 6 distinct names U+A
    (0x4b4c8, "U", "crbtfw10.tlv", "format"), (0x4b4e8, "U", "crbtfw11.tlv", "plain"),
    (0x4b508, "U", "crbtfw20.tlv", "plain"), (0x4b528, "U", "crbtfw21.tlv", "plain"),
    (0x4b548, "U", "crbtfw30.tlv", "format"), (0x4b568, "U", "crbtfw32.tlv", "format"),
    (0x4b5a0, "A", "crbtfw10.tlv", "format"), (0x4b5b0, "A", "crbtfw11.tlv", "format"),
    (0x4b5c0, "A", "crbtfw20.tlv", "format"), (0x4b5d0, "A", "crbtfw21.tlv", "plain"),
    (0x4b5e0, "A", "crbtfw30.tlv", "plain"), (0x4b5f0, "A", "crbtfw32.tlv", "plain")]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data): return [(m.start(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def allruns(data):
    out = [(m.start(), m.end(), "A", m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
    out += [(m.start(), m.end(), "U", m.group().decode("utf-16le"))
            for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)]
    return sorted(out)
def common_prefix(a, b):
    n = min(len(a), len(b)); i = 0
    while i < n and a[i] == b[i]: i += 1
    return i
def common_suffix(a, b, cap=None):
    n = min(len(a), len(b)) if cap is None else min(len(a), len(b), cap); i = 0
    while i < n and a[-1 - i] == b[-1 - i]: i += 1
    return i

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    # Task 1: dup corroboration present-8
    print("TASK1 dup corroboration present-8 (full sha256+size re-derive)")
    by_sha, by_size = defaultdict(list), defaultdict(list)
    for nm, size, want in PRESENT8:
        p = BTDIR / nm
        assert p.stat().st_size == size and sha(p) == want, f"{nm} lane5 size/sha MATCH (drift if FAIL)"
        by_sha[want].append(nm); by_size[size].append(nm)
        print(f"  P8 {nm} size={size} sha256={want}")
    sha_groups = [sorted(v) for v in by_sha.values() if len(v) > 1]
    assert sha_groups == [["apbtfw11.tlv", "crbtfw21.tlv"]], "identical-sha groups exact x1 pair"
    size_only = []
    names = [r[0] for r in PRESENT8]
    for i, a_nm in enumerate(names):
        for b_nm in names[i + 1:]:
            sa, sb = (BTDIR / a_nm).stat().st_size, (BTDIR / b_nm).stat().st_size
            if sa == sb and sha(BTDIR / a_nm) != sha(BTDIR / b_nm):
                size_only.append((a_nm, b_nm, sa))
    assert size_only == [], "size-equality-only pairs x0 exact"
    print(f"  DUP identical-sha groups x{len(sha_groups)}: {sha_groups}; size-equality-only pairs x0 (230260B pair is sha-identical, counted above)")
    # Task 2: near-dup diffs
    print("TASK2 near-dup crbtfw20.tlv(56180) vs apbtfw10.tlv(56052): prefix=leading equal bytes, suffix=trailing equal bytes cap=min(len)")
    cr20 = (BTDIR / "crbtfw20.tlv").read_bytes(); ap10 = (BTDIR / "apbtfw10.tlv").read_bytes()
    cr11 = (BTDIR / "crbtfw11.tlv").read_bytes()
    pfx = common_prefix(cr20, ap10)
    exp_pfx = 2 if flip_first else 1
    assert pfx == exp_pfx, f"cr20/ap10 common-prefix x{exp_pfx} (baseline x1; seed flips to 2)"
    sfx = common_suffix(cr20, ap10)
    assert sfx == 0, "cr20/ap10 common-suffix x0"
    assert len(cr20) - len(ap10) == 128, "size delta 128B"
    d1, d2 = hashlib.sha256(cr20[:1024]).hexdigest(), hashlib.sha256(ap10[:1024]).hexdigest()
    assert d1 != d2, "first-1024B digests unequal"
    print(f"  NEAR crbtfw20 vs apbtfw10 common-prefix={pfx}B (@byte1 diverges) common-suffix={sfx}B cap=min(56180,56052) size-delta={len(cr20)-len(ap10)}B")
    print(f"  FIRSTDIFF @1 crbtfw20[1:33]hex={cr20[1:33].hex()} (64c) apbtfw10[1:33]hex={ap10[1:33].hex()} (64c)")
    print(f"  FIRST1024 equal=NO crbtfw20 sha256[:1024]={d1} apbtfw10={d2}")
    pfx2 = common_prefix(cr11, cr20)
    assert pfx2 == 1 and common_suffix(cr11, cr20) == 0, "cr11/cr20 prefix1 suffix0 exact"
    print(f"  NEAR crbtfw11 vs crbtfw20 common-prefix={pfx2}B common-suffix=0B (same byte-compare method)")
    # Task 3: sys .tlv/.bin format census
    print("TASK3 sys format census: maximal runs A>=6/U>=4 containing .tlv/.bin (CI); class over run text format(%)>path(/\\)>plain")
    sd = sp.read_bytes(); runs = allruns(sd)
    sel = [r for r in runs if re.search(r"\.tlv|\.bin", r[3], re.I)]
    assert len(sel) == 36, "format runs x36 exact"
    cnt = Counter((enc, ".tlv" if ".tlv" in t.lower() else ".bin") for _, _, enc, t in sel)
    assert dict(cnt) == {("A", ".bin"): 10, ("U", ".bin"): 10, ("A", ".tlv"): 8, ("U", ".tlv"): 8}, "per ext+form table exact"
    classes = []
    for s, e, enc, t in sel:
        toks = re.findall(r"%[-+0-9.]*[A-Za-z%]", t)
        cls = "format" if "%" in t else ("path" if ("/" in t or "\\" in t) else "plain")
        classes.append(cls)
        if len(classes) <= 15:
            print(f"  FMT @{hex(s)} {enc} class={cls} pct-tokens={toks} {t[:90]!r}")
    assert Counter(classes) == {"plain": 36}, "all 36 run texts plain (no %/path-sep in run text itself)"
    print(f"  FMT census total x36: .bin A10/U10, .tlv A8/U8; classes {dict(Counter(classes))} (first15 quoted above, rest same plain-filename form)")
    print("  CRBTFW contexts +-64B (A>=6/U>=4 start-in first6, lane2 precedence) condensed classification-only:")
    fmt_re = re.compile(r"%[-+0-9.]*[A-Za-z%]")
    for off, form, nm, want_cls in CRBTFW_CTX:
        win = [r for r in runs if off - 64 <= r[0] <= off + 64][:6]
        if any(fmt_re.search(x[3]) for x in win): cls = "format"
        elif any("/" in x[3] or "\\" in x[3] for x in win): cls = "path"
        else: cls = "plain"
        assert cls == want_cls, f"crbtfw ctx @{hex(off)} {nm} class {want_cls}"
        print(f"    CTX @{hex(off)} {form} {nm} class={cls} windowx{len(win)}")
    # Task 4: ap* byte tokens
    print("TASK4 ap* demand: CI byte counts in sys lowered bytes, A-form=tok bytes, U-form=tok utf16le bytes in lowered stream")
    low = sd.lower()
    for tok in ("apbtfw", "apnv", "apbt"):
        ca = low.count(tok.encode()); cu = low.count(tok.encode("utf-16le"))
        assert ca == 0 and cu == 0, f"{tok} x0 both forms"
        print(f"  APTOK {tok} A-form={ca} U-form={cu}")
    print("  APTOK table: apbtfw/apnv/apbt all x0 in both forms (ap-files demanded by INF Files11, never named in sys strings)")
    # Task 5: fuzz
    print("TASK5 FUZZ rng=random.Random(0xB16) present-8 mutated copies x15 (7 non-sys trunc+flip, sys flip) -> run/dup-prefix functions")
    rng = random.Random(0xB16); cases = []
    for nm, size, want in PRESENT8:
        d = (BTDIR / nm).read_bytes()
        if nm != "qcbtfmuart7150.sys":
            off = rng.randrange(100, len(d) - 100) if len(d) > 300 else len(d) // 2
            cases.append((f"{nm}-trunc@{off}", d[:off], nm))
        m = bytearray(d)
        for _ in range(rng.randrange(1, 5)):
            m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"{nm}-flip", bytes(m), nm))
    assert len(cases) == 15
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data, src) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        a = aruns(cp.read_bytes())
        pfx_case = common_prefix(data, (BTDIR / src).read_bytes()) if src in ("crbtfw20.tlv", "apbtfw10.tlv", "crbtfw11.tlv") else -1
        el = time.monotonic() - ts
        assert el < 2.0 and len(a) <= A_OCC[src] + 10 and (pfx_case == -1 or 0 <= pfx_case <= len(data)), f"fuzz {nm} bounded"
        print(f"  FUZZ {nm} len={len(data)} Aocc->{len(a)}(base{A_OCC[src]}) dup-prefix-vs-orig->{pfx_case} ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x15 no crash/hang total {tot:.3f}s; baseline reproduces prefix-lengths verbatim (cr20/ap10=1B, cr11/cr20=1B)")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; dup-pair crbtfw21=apbtfw11 95630e0e, near-dup prefix1B delta128B, fmt36 plain")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: cr20/ap10 common-prefix expectation 1->2\n")
            check_live(flip_first=True)  # must FAIL at Task2 prefix assert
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
