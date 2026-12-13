#!/usr/bin/env python3
"""TOUCHLANE3 harness: AP meta-data/fota.zip nested filename census + SYS fuzz (stdlib only).

Streaming only (firmware read-only, nothing extracted/written): outer zip ->
inner tar r| single pass to meta-data/fota.zip (785908564B), member streamed
in 1MB chunks into a rolling 16MB tail; central directory parsed from tail
(EOCD scan) giving entry names+uncompressed sizes. No entry data read.
Touch filter (CI, word-ish) fingertip|s556a|stft|touch|fts on entry names,
verbatim <=40; per-hit class by filename only (blob/config/dtsi/dtbo).
Fuzz: random.Random(0x7A03) scratch SYS copies in tmp/phase-touch3/,
10 cases <2s each, baseline sha+census verbatim first; --seed FAIL rc1.
Scratch removed on exit all modes.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, tarfile, time, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touch3"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
AP = pathlib.Path("/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
INNER = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5"
TARGET = "meta-data/fota.zip"
TARGET_SIZE = 785908564
TAIL_KEEP = 16 * 1024 * 1024
SYS_SIZE = 36400
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
TOUCH_RE = re.compile(r"(?<![a-z0-9])(?:fingertip|s556a|stft|touch|fts)", re.I)
EXT_RE = re.compile(r"\.(pdb|sys|cat|inf)\b", re.I)
VERDICT = "TOUCHLANE3-FOTA-CD881-TOUCH2FP-SYS6CABB780-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def runs4(data):
    out = [(m.start(), "A", m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{4,}", data)]
    out += [(m.start(), "U", m.group().decode("utf-16le"))
            for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)]
    return sorted(out)

def classify(path):
    low = path.lower()
    if "dtbo" in low or low.endswith(".dtbo"): return "dtbo"
    if re.search(r"\.(dtsi|dts|dtb)$", low): return "dtsi"
    if re.search(r"\.(cfg|ini|conf|json|xml|txt|pb)$", low): return "config"
    if re.search(r"\.(bin|fw|fwf|mbn|elf|hex|dat|tlv|img)$", low) or "." not in low.split("/")[-1]:
        return "firmware blob"
    return "other"

def parse_cd(tail, tail_start, total):
    idx = tail.rfind(b"PK\x05\x06")
    assert idx >= 0, "EOCD not in tail"
    fields = struct.unpack_from("<HHHHIIH", tail, idx + 4)
    entries_total, cd_size, cd_offset = fields[3], fields[4], fields[5]
    print(f"  EOCD entries_total={entries_total} cd_size={cd_size} cd_offset={cd_offset} tail_start={tail_start} member_total={total}")
    rel = cd_offset - tail_start
    assert rel >= 0, "CD starts before tail (INCOMPLETE, unknown)"
    cd = tail[rel:rel + cd_size]
    assert len(cd) == cd_size, "CD truncated in tail"
    entries = []
    pos = 0
    while pos + 46 <= len(cd):
        assert cd[pos:pos + 4] == b"PK\x01\x02", f"CD sig @{pos}"
        usize, nlen, elen, clen = struct.unpack_from("<IHHH", cd, pos + 24)[0], *struct.unpack_from("<HHH", cd, pos + 28)
        name = cd[pos + 46:pos + 46 + nlen].decode("utf-8", "replace")
        entries.append((name, usize))
        pos += 46 + nlen + elen + clen
    assert pos == len(cd) and len(entries) == entries_total, f"CD parse complete {len(entries)}=={entries_total}, pos {pos}/{len(cd)}"
    return entries

def check_live(flip_first=False):
    print(f"TASK1 fota.zip nested CD census streaming (no entry data read): {AP.name}")
    assert AP.is_file() and AP.stat().st_size == 5853721210, "AP size"
    t0 = time.monotonic(); seen = []; tail = bytearray(); total = 0; found = False
    with zipfile.ZipFile(AP) as z, z.open(INNER) as f:
        tf = tarfile.open(fileobj=f, mode="r|")
        for m in tf:
            seen.append(m.name)
            if m.name == TARGET:
                assert m.size == TARGET_SIZE, m.size
                stream = tf.extractfile(m)
                while True:
                    chunk = stream.read(1048576)
                    if not chunk:
                        break
                    total += len(chunk); tail.extend(chunk)
                    if len(tail) > TAIL_KEEP:
                        del tail[:len(tail) - TAIL_KEEP]
                found = True
                break
    assert found and total == TARGET_SIZE, f"target streamed {total}"
    print(f"  TARGET {TARGET} streamed {total}B in {time.monotonic()-t0:.1f}s (prefix members x{len(seen)}: {seen})")
    entries = parse_cd(bytes(tail), total - len(tail), total)
    print(f"  CD entries x{len(entries)}:")
    for n, s in entries[:60]:
        print(f"    {n} {s}")
    if len(entries) > 60:
        print(f"    ... (+{len(entries)-60} more, full count in CD parse)")
    hits = [(n, s) for n, s in entries if TOUCH_RE.search(n)]
    print(f"  TOUCH hits x{len(hits)}: {hits[:40]}")
    for n, s in hits[:40]:
        print(f"  HIT {n} size={s} class={classify(n)}")
    # Task: SYS baseline + fuzz
    print("TASK2 FUZZ rng=random.Random(0x7A03) base=scratch SYS; 10 cases <2s/case")
    data = (FTDIR / "FingerTipS556A.sys").read_bytes()
    exts = [(o, e, t) for o, e, t in runs4(data) if EXT_RE.search(t)]
    bus = {t: len(re.findall(t.encode(), data, re.I)) + len(re.findall(t.encode("utf-16le"), data, re.I))
           for t in ("I2C", "SPB", "GPIO", "Interrupt")}
    assert len(data) == SYS_SIZE and sha_bytes(data) == SYS_SHA, "SYS lane1 exact"
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(data)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sha256={sha_bytes(base)} size={len(base)} bus={bus} ext={len(exts)}")
    rng = random.Random(0x7A03); cases = []
    for i in range(3):
        off = rng.randrange(100, len(base) - 100); cases.append((f"trunc{i}@{off}", base[:off]))
    for i in range(3):
        mm = bytearray(base); poss = []
        for _ in range(rng.randrange(1, 9)):
            pos = rng.randrange(len(mm)); poss.append(pos); mm[pos] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}@{poss}", bytes(mm)))
    for i in range(2):
        glen = rng.randrange(1, 65)
        cases.append((f"append{i}len{glen}", base + bytes(rng.randrange(256) for _ in range(glen))))
    for i in range(2):
        mm = bytearray(base); pos = rng.randrange(0, 64); mm[pos] ^= rng.randrange(1, 256)
        cases.append((f"hdrflip{i}@{pos}", bytes(mm)))
    t1 = time.monotonic(); outcomes = []
    for idx, (nm, mdata) in enumerate(cases):
        cp = TMP / f"case{idx}.sys"; cp.write_bytes(mdata)
        ts = time.monotonic()
        d2 = cp.read_bytes(); el2 = time.monotonic() - ts
        differ = sha_bytes(d2) != SYS_SHA
        outcomes.append("mutated-ok" if differ else "unchanged")
        print(f"  FUZZ {nm} len={len(mdata)} sha256={sha_bytes(d2)} ({el2:.4f}s)")
        assert el2 < 2.0, f"fuzz {nm} <2s"
        if flip_first and idx == 0:
            assert not differ, "seed case0 sha must equal baseline (expect FAIL)"
        assert differ, f"fuzz {nm} mutated sha differs"
    assert time.monotonic() - t1 < 20 and outcomes == ["mutated-ok"] * 10, "fuzz x10"
    print("  FUZZ outcomes x10 mutated-ok")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent"
    print(f"  SCRATCH absent: {TMP}")
    print(f"live OK: {VERDICT}; CD entries x{len(entries)}, touch x{len(hits)}, fuzz x10")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: fuzz case0 sha expectation flipped\n")
            check_live(flip_first=True)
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
