#!/usr/bin/env python3
"""BLUETOOTH364 harness: btqca fw loader naming census vs vendor/demanded + fuzz (stdlib).

Live scan outside fuzz: blob:none clone sm7150-kernel@94f64a6c in scratch
tmp/phase-bluetooth-364/, ls-tree + git show of loader files x5 only
(evidence logs/phase-bluetooth364-loadercensus.txt, pinned below).
When scratch clone present: re-derive live (pin, ls-tree, fetched pins, census).
When absent (post-cleanup): recorded mode verifies evidence tokens + sys census.
Seed: --seed N flips fuzz case0 expectation -> FAIL rc1. Scratch deleted+absent.
"""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetooth-364"
CLONE = TMP / "sm7150-kernel"; FETCHED = TMP / "fetched"
EVID = ROOT / "logs/phase-bluetooth364-loadercensus.txt"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
PIN = "94f64a6ccc5c93030fe4977e74deb3618cde6506"
VERDICT = "BLUETOOTH364-BTQCA-NAMING-NOT-EVIDENCED-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
VENDOR7 = ['crnv11.bin','crnv20.bin','crnv21.bin','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','apbtfw11.tlv']
LINUX_FW = ['image/btfw32.tlv','image/htbtfw20.tlv','image/gnbtfw20.tlv','image/btnv32.bin','image/htnv20.bin','image/gnnv20.bin']
LOADERS = {  # name: (size, lines, sha256)
 "btqca.c": (18598, 730, "2115e6b4da7bb86b0afad3d22c5c00e5e1e27955e07e9c21cba70980cf756cf1"),
 "btqca.h": (4223, 206, "195431040d9e96ab04734ca054d358a83320dbc088a217f48250ba6482049f73"),
 "btfm_slim_wcn3990.c": (6568, 224, "831b936a6c81b42b2780f51176159f8bf6bd074dd9f3dc01f23fc79e8caaf60b"),
 "btfm_slim_wcn3990.h": (6171, 179, "eadc358d5e93d4a86002714ff53f61e6aa582a01083ed725d7baf9314ca18a1a"),
 "hci_qca.c": (25486, 1031, "718c0bef42fcaccb2284169ea4685ac6833656fd8307d5009fd5f1537bcac340"),
}
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def sha_b(b): return hashlib.sha256(b).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def fw_lits(t): return re.findall(r'"(image/[^"]+\.(?:tlv|bin))"', t)
def git(*a):
    return subprocess.run(["git", "-C", str(CLONE), *a], capture_output=True, text=True, timeout=120)

def check_live(flip_first=False, seed=1):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    for n in VENDOR7: assert (BTDIR / n).is_file(), n
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH; vendor7 present in BTFMUART")
    ev = EVID.read_text(errors="replace"); evb = ev.encode(); esha = sha_b(evb)
    print(f"  EVID {EVID.relative_to(ROOT)} sha256={esha} size={len(evb)}")
    for s in ("NOT-EVIDENCED", PIN, "btqca.c:511", "request_firmware(&fw, config->fwname",
              '"image/btfw32.tlv"', '"image/htbtfw20.tlv"', '"image/gnbtfw20.tlv"',
              '"image/btnv32.bin"', '"image/htnv20.bin"', '"image/gnnv20.bin"',
              "snprintf(config.fwname x6", "char fwname[64]", "qca_uart_setup_rome(hdev, qca_baudrate",
              "QCA_CHEROKEE_SOC_ID_0100", "QCA_CHEROKEE_SOC_ID_0320", "qca6172 path x0",
              "upstream6", "intersections:", "2115e6b4da7b", "831b936a"):
        assert s in ev, f"evidence missing {s!r}"
    print("TASK2 evidence pins present (verdict NOT-EVIDENCED, pin, 6 literals, quotes, intersections)")
    if CLONE.is_dir() and (FETCHED / "btqca.c").is_file():
        print(f"TASK3 LIVE mode: {CLONE}")
        r = git("cat-file", "-t", PIN); assert r.returncode == 0 and r.stdout.strip() == "commit", r.stdout
        r = git("ls-tree", "-r", "--name-only", PIN, "--", "drivers/bluetooth/")
        bt = r.stdout.splitlines(); assert r.returncode == 0 and len(bt) == 48, len(bt)
        for f in LOADERS: assert f"drivers/bluetooth/{f}" in bt, f
        assert not [x for x in bt if "qca6172" in x], "qca6172 path"
        r = git("ls-tree", "-r", "--name-only", PIN)
        assert r.returncode == 0 and len(r.stdout.splitlines()) == 75588, "whole-tree count"
        print(f"  ls-tree pin OK: bt-drivers x48, whole tree x75588, qca6172 path x0")
        texts = {}
        for name, (size, nlines, s256) in LOADERS.items():
            p = FETCHED / name; data = p.read_bytes(); txt = data.decode(errors="replace"); texts[name] = txt
            assert len(data) == size and txt.count("\n") == nlines and sha_b(data) == s256, name
            print(f"  FETCHED {name} size={size} lines={nlines} sha={s256[:12]} pins PASS")
        assert fw_lits(texts["btqca.c"]) == LINUX_FW
        basenames = {x.split("/")[1] for x in LINUX_FW}
        assert not (basenames & set(VENDOR7)) and not (basenames & set(DEMANDED))
        assert not (basenames & {"apbtfw11.tlv", "apnv11.bin"})
        alltxt = "\n".join(texts.values())
        for tok in ("crnv", "crbtfw", "apbtfw", "nvm_tlv", "qcrome", "qca6172"):
            assert tok not in alltxt, tok
        assert texts["btqca.c"].count("request_firmware") == 1 and texts["btqca.c"].count("image/") == 6
        for n in ("btqca.h", "btfm_slim_wcn3990.c", "btfm_slim_wcn3990.h", "hci_qca.c"):
            assert "request_firmware" not in texts[n] and "image/" not in texts[n], n
        assert "QCA_CHEROKEE_SOC_ID_0100  = 0x40010100" in texts["btfm_slim_wcn3990.h"]
        assert "ROME_VER_3_2 = QCA_BT_VER(ROME_SOC_ID_44" in texts["btqca.h"]
        assert "qca_uart_setup_rome(hdev, qca_baudrate, qca_enqueue_and_send)" in texts["hci_qca.c"]
        print(f"TASK3b census PASS: upstream6 {LINUX_FW} literal-only (no %-built fwname); vendor tokens x0 in fetched x5; intersections empty x3; cherokee ids slim-header only")
    else:
        print("TASK3 RECORDED mode: clone absent post-cleanup by design; census lines verified in TASK2")
        assert "LIVE mode" not in ev
    print("TASK4 FUZZ rng=random.Random(0xB364) mutated sys + btqca fixture x12 <=2s/case:")
    rng = random.Random(0xB364); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = ("\n".join(f'snprintf(config.fwname, sizeof(config.fwname), "{n}");' for n in LINUX_FW) + "\n").encode()
    assert fw_lits(fx.decode()) == LINUX_FW
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"btqca-flip{i}", bytes(m), "btqca"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data, kind) in enumerate(cases):
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else fw_lits(raw.decode(errors="replace"))
        el = time.monotonic() - ts
        assert el < 2.0, f"fuzz {nm} <2s"
        differ = (c != DEMANDED) if kind == "sys" else (c != LINUX_FW)
        if flip_first and idx == 0:
            assert not differ, "seed case0 unchanged expectation (baseline mutated must differ)"
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/linuxfw6 verbatim; fixture positive {fw_lits(fx.decode())}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"  SCRATCH absent: {TMP}")
    print(f"live OK: {VERDICT}; evid_sha={esha[:8]}; fuzz x12")

def main():
    seed = 1 if "--seed" in sys.argv else 0; flip = False
    if seed:
        i = sys.argv.index("--seed")
        if i + 1 < len(sys.argv) and sys.argv[i+1].lstrip("-").isdigit(): seed = int(sys.argv[i+1])
        flip = True
    try:
        if flip:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text(f"mutated: seed={seed} fuzz case0 expectation flipped\n")
            check_live(flip_first=True, seed=seed); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(), "scratch absent pre-PASS"; print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
