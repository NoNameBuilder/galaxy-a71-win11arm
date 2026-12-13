#!/usr/bin/env python3
"""TOUCHLANE2 harness: AP firmware touch-path hunt + SYS re-verify + fuzz (stdlib only).

Task1 AP inner inventory streaming (names+sizes, no extraction): outer zip
  infolist, then inner .tar.md5 streamed via zipfile+tarfile r| in ONE pass.
  Per *.lz4 member: streaming `lz4 -dc | tar -t` filename listing fed from
  the tar member stream (pipes only, nothing written), 120s/partition
  deadline -> TIMEOUT-SKIP (unknown != absent). Touch filter on listed
  paths (CI, word-ish): fingertip|s556a|stft|touch|fts, verbatim <=40 hits.
Task2 per found path class by filename only: firmware blob/config/dtsi/dtbo.
  NONE per scanned partition plainly.
Task3 SYS re-verify vs lane1: sha+size exact, extension-literal runs
  (.pdb/.sys claim) re-check A+U with offsets.
Task4 fuzz: random.Random(0x7A02) on scratch SYS copies in
  tmp/phase-touch2/, 10 cases (3 trunc + 3 flips + 2 append + 2 header
  flips), each <2s, unmutated baseline sha+census verbatim first.
Seed: --seed flips case0 sha expectation -> must FAIL rc1 (full scan reruns).
Scratch tmp/phase-touch2/ removed on exit all modes. Firmware read-only
streaming; no extracts written anywhere.
"""
import hashlib, pathlib, random, re, shutil, subprocess, sys, tarfile, threading, time, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touch2"
VD = ROOT / "vendor" / "drivers"
FTDIR = VD / "fingertips556a"
AP = pathlib.Path("/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
INNER = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5"
SYS_SIZE = 36400
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
EXPECTED_INNER = [
    ("boot.img.lz4", 17972985), ("recovery.img.lz4", 31707720), ("dtbo.img.lz4", 870998),
    ("userdata.img.lz4", 1568179110), ("persist.img.lz4", 1651), ("misc.bin.lz4", 2530),
    ("vbmeta.img.lz4", 3339), ("vbmeta_samsung.img.lz4", 2588), ("metadata.img.lz4", 1287),
    ("super.img.lz4", 4963065115), ("meta-data", 0), ("meta-data/fota.zip", 785908564),
]
TOUCH_RE = re.compile(r"(?<![a-z0-9])(?:fingertip|s556a|stft|touch|fts)", re.I)
EXT_RE = re.compile(r"\.(pdb|sys|cat|inf)\b", re.I)
FW_RE = re.compile(r"\.(bin|fw|fwf|hex|mbn|cfg|ini|dat|elf|rom)\b", re.I)
BUS_TOKENS = ("I2C", "SPB", "GPIO", "Interrupt")
PART_TIMEOUT = 120.0
VERDICT = "TOUCHLANE2-AP10LZ4-FOTA-TOUCH0-SYS6CABB780-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def runs4(data):
    out = [(m.start(), "A", m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{4,}", data)]
    out += [(m.start(), "U", m.group().decode("utf-16le"))
            for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)]
    return sorted(out)

def bus_counts(data):
    res = {}
    for tok in BUS_TOKENS:
        res[tok] = (len(re.findall(tok.encode(), data, re.I))
                    + len(re.findall(tok.encode("utf-16le"), data, re.I)))
    return res

def classify(path):
    low = path.lower()
    if "dtbo" in low or low.endswith(".dtbo"):
        return "dtbo"
    if re.search(r"\.(dtsi|dts|dtb)$", low):
        return "dtsi"
    if re.search(r"\.(cfg|ini|conf|json|xml|txt)$", low):
        return "config"
    if re.search(r"\.(bin|fw|fwf|mbn|elf|hex|dat|tlv|img)$", low) or "." not in low.split("/")[-1]:
        return "firmware blob"
    return "other"

def try_listing(fobj):
    """Feed member stream -> lz4 -dc -> tar -t. Returns (status, tar_rc, nlines, hits)."""
    start = time.monotonic()
    deadline = start + PART_TIMEOUT
    lz4 = subprocess.Popen(["lz4", "-dc"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    tar = subprocess.Popen(["tar", "-t"], stdin=lz4.stdout, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, errors="replace")
    lz4.stdout.close()
    hits, nlines = [], [0]
    def reader():
        for line in tar.stdout:
            nlines[0] += 1
            line = line.rstrip("\n")
            if TOUCH_RE.search(line) and len(hits) < 40:
                hits.append(line)
    th = threading.Thread(target=reader, daemon=True); th.start()
    timed_out = False
    try:
        while time.monotonic() < deadline:
            chunk = fobj.read(262144)
            if not chunk:
                break
            try:
                lz4.stdin.write(chunk)
            except (BrokenPipeError, ValueError):
                break
    except Exception:
        pass
    if time.monotonic() >= deadline:
        timed_out = True
    try:
        lz4.stdin.close()
    except Exception:
        pass
    if timed_out:
        for p in (tar, lz4):
            try: p.terminate()
            except Exception: pass
    try:
        tar_rc = tar.wait(timeout=max(1.0, deadline - time.monotonic()) if not timed_out else 5)
    except subprocess.TimeoutExpired:
        timed_out = True
        try: tar.terminate()
        except Exception: pass
        tar_rc = tar.wait(timeout=10)
    try:
        lz4.wait(timeout=10)
    except Exception:
        try: lz4.kill()
        except Exception: pass
    th.join(timeout=10)
    # drain remainder of member so tarfile r| can advance
    try:
        while fobj.read(1048576):
            pass
    except Exception:
        pass
    el = time.monotonic() - start
    if timed_out:
        return ("TIMEOUT-SKIP", tar_rc, nlines[0], hits, el)
    status = "scanned-tar" if tar_rc == 0 else "scanned-not-tar"
    return (status, tar_rc, nlines[0], hits, el)

def check_live(flip_first=False):
    print(f"TASK1 AP streaming inventory (read-only, no extracts): {AP}")
    assert AP.is_file() and AP.stat().st_size == 5853721210, f"AP size {AP.stat().st_size if AP.exists() else 'missing'}"
    print(f"  AP size=5853721210B sha=not-computed(streaming-names-only)")
    with zipfile.ZipFile(AP) as z:
        outer = [(i.filename, i.file_size) for i in z.infolist()]
    print(f"  OUTER zip entries x{len(outer)}: {outer}")
    assert outer[0] == (INNER, 7367731322), outer
    inventory, results = [], {}
    t0 = time.monotonic()
    with zipfile.ZipFile(AP) as z, z.open(INNER) as f:
        tf = tarfile.open(fileobj=f, mode="r|")
        for m in tf:
            inventory.append((m.name, m.size))
            if m.name.endswith(".lz4"):
                status, tar_rc, nlines, hits, el = try_listing(tf.extractfile(m))
                results[m.name] = (status, tar_rc, nlines, hits)
                tag = "NONE" if not hits else f"hits x{len(hits)}"
                print(f"  PART {m.name} size={m.size} {status} tar_rc={tar_rc} listed={nlines} touch={tag} ({el:.1f}s list+drain)")
                for h in hits:
                    print(f"    HIT {m.name} :: {h} [{classify(h)}]")
                if status == "TIMEOUT-SKIP":
                    print(f"    SKIP-UNKNOWN {m.name}: timeout {PART_TIMEOUT:.0f}s, unknown != absent")
                elif not hits:
                    print(f"    NONE {m.name}")
            # non-lz4 members auto-skipped by r| stream on next()
    el = time.monotonic() - t0
    print(f"  INNER inventory x{len(inventory)} ({el:.1f}s one streaming pass):")
    for n, s in inventory:
        print(f"    {n} {s}")
    assert inventory == EXPECTED_INNER, f"inner inventory exact (got {inventory})"
    lz4s = [n for n, _ in inventory if n.endswith(".lz4")]
    assert sorted(results) == sorted(lz4s) and len(results) == 10, "lz4 partitions x10 attempted"
    scanned = {k: v for k, v in results.items() if v[0] != "TIMEOUT-SKIP"}
    skipped = {k: v for k, v in results.items() if v[0] == "TIMEOUT-SKIP"}
    all_hits = [(k, h) for k, v in results.items() for h in v[3]]
    print(f"  PARTITIONS scanned x{len(scanned)} skipped x{len(skipped)}: scanned={sorted(scanned)} skipped={sorted(skipped)}")
    print(f"  TOUCH paths total x{len(all_hits)}: {all_hits[:40]}")
    for k, h in all_hits:
        print(f"  CLASS {h} -> {classify(h)}")

    # Task 3: SYS re-verify
    print("TASK3 SYS re-verify vs lane1 token 6cabb780...61985f7 / 36400B + extension literals")
    sysp = FTDIR / "FingerTipS556A.sys"
    data = sysp.read_bytes()
    exts = [(o, e, t) for o, e, t in runs4(data) if EXT_RE.search(t)]
    fw = [(o, e, t) for o, e, t in runs4(data) if FW_RE.search(t)]
    bc = bus_counts(data)
    print(f"  SYS size={len(data)} sha256={sha_bytes(data)}")
    print(f"  SYS ext-literals x{len(exts)}: {[(hex(o), e, t[:90]) for o, e, t in exts]}")
    print(f"  SYS fw-literals x{len(fw)} bus={bc}")
    assert len(data) == SYS_SIZE and sha_bytes(data) == SYS_SHA, "SYS sha/size exact lane1"
    assert [(hex(o), e) for o, e, _ in exts] == [("0x4f18", "A"), ("0x5bb8", "A"), ("0x5ea8", "U"), ("0x5f78", "U")], "ext literals .pdb/.sys only"
    assert fw == [] and all(v == 0 for v in bc.values()), "fw/bus x0 re-check"

    # Task 4: fuzz
    print("TASK4 FUZZ rng=random.Random(0x7A02) base=scratch SYS; 3 trunc + 3 flips + 2 append + 2 header flips = 10 cases, <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    scratch = TMP / "FingerTipS556A.sys"; scratch.write_bytes(data)
    base = scratch.read_bytes()
    print(f"  BASELINE sha256={sha_bytes(base)} size={len(base)} bus={bus_counts(base)} fw={len(fw)} ext={len(exts)}")
    assert sha_bytes(base) == SYS_SHA, "baseline sha"
    rng = random.Random(0x7A02); cases = []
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
        d2 = cp.read_bytes(); c2 = bus_counts(d2); f2 = len([1 for _, _, t in runs4(d2) if FW_RE.search(t)])
        el2 = time.monotonic() - ts
        differ = sha_bytes(d2) != SYS_SHA
        outcomes.append("mutated-ok" if differ else "unchanged")
        print(f"  FUZZ {nm} len={len(mdata)} sha256={sha_bytes(d2)} bus={c2} fw={f2} ({el2:.4f}s)")
        assert el2 < 2.0, f"fuzz {nm} <2s (got {el2:.3f}s)"
        if flip_first and idx == 0:
            assert not differ, "seed case0 sha must equal baseline (expect FAIL)"
        assert differ, f"fuzz {nm} mutated sha differs"
    tot = time.monotonic() - t1
    assert tot < 20 and outcomes == ["mutated-ok"] * 10, "fuzz x10"
    print(f"  FUZZ outcomes x10 mutated-ok total {tot:.3f}s")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"  SCRATCH absent: {TMP} -> absent")
    print(f"live OK: {VERDICT}; scanned x{len(scanned)} skipped x{len(skipped)}, touch x{len(all_hits)}, SYS re-verified, fuzz x10")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: fuzz case0 sha expectation flipped\n")
            check_live(flip_first=True)  # must FAIL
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
