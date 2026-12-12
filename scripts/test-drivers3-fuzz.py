#!/usr/bin/env python3
"""DRIVERS3-FUZZ harness (permanent drivers lane): deterministic fuzzing of INF decode+census.
Stdlib only, vendor read-only. Baseline unmutated INFs must reproduce DRIVERS2 (110 UTF16LE-BOM,
pairing 273/257/16, QCOM distinct 129). Mutator: random.Random(FUZZ_SEED) over SCRATCH copies of
all 110 INFs x 5 mutations = 550 cases (BOM damage, mid-file truncation, UTF16 byte flips,
appended garbage, NUL runs). Invariants per case: no unhandled exception, <=2s/case, decode
classified decoded vs handled-error, token counts >=0 ints, pairing present+missing==referenced.
--seed flips verdict expectation -> FAIL rc1. Scratch tmp/phase-drivers3-fuzz/ self-cleaned+verified absent."""
import random, re, shutil, sys, time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers3-fuzz"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS3FUZZ-BASE273-QCOM129-CASES550"
FUZZ_SEED = 20261212
BIN_RE = r"[A-Za-z0-9][A-Za-z0-9._\-]*\.(?:sys|dll|cat|bin|mbn|dat)\b"
QCOM_RE = r"QCOM[0-9A-Z_]+"
SUBSYS = ["audio","wlan","adsp","modem","mpss","camera","camx","ufs","tas","touch","adreno","qcdx","display","panel","bluetooth","gnss","gps","nfc","sensor"]
MUTS = ["bom_damage","truncation","byte_flips","appended_garbage","nul_run"]
EXP_FILES, EXP_BOM = 770, 110
EXP_INF, EXP_INF_BOM = 110, 110
EXP_PAIR = (273, 257, 16)
EXP_QCOM = 129
PER_CASE_S = 2.0

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)

def decode_inf(data):
    """Return (text, klass) klass in {'decoded','handled-error'}. BOM->strict utf-16, on
    UnicodeDecodeError -> handled-error via errors='replace'. Non-BOM -> latin1 (never errors)."""
    if data[:2] == b"\xff\xfe":
        try: return data.decode("utf-16"), "decoded"
        except UnicodeDecodeError: return data.decode("utf-16", errors="replace"), "handled-error"
    return data.decode("latin1"), "decoded"

def census(text, present_set):
    """Token/pairing census for one INFs decoded text. Returns dict; raises only on bug."""
    low = text.lower()
    toks = {t: int(t in low) for t in SUBSYS}
    refs = {m.lower() for m in re.findall(BIN_RE, text, re.I)}
    pres = refs & present_set
    miss = refs - present_set
    qcom = {m.group(0).upper() for m in re.finditer(QCOM_RE, text, re.I)}
    return {"tokens": toks, "refs": refs, "present": pres, "missing": miss, "qcom": qcom}

def mutate(kind, data, rng):
    b = bytearray(data)
    if kind == "bom_damage":
        if len(b) >= 2:
            off = rng.choice([0, 1]); b[off] ^= 0xFF
        return bytes(b)
    if kind == "truncation":
        cut = max(1, int(len(b) * rng.uniform(0.25, 0.75)))
        return bytes(b[:cut])
    if kind == "byte_flips":
        for _ in range(rng.randint(1, 8)):
            if b: b[rng.randrange(len(b))] ^= rng.randint(1, 255)
        return bytes(b)
    if kind == "appended_garbage":
        return bytes(b) + bytes(rng.randrange(256) for _ in range(rng.randint(16, 256)))
    if kind == "nul_run":
        n = rng.randint(16, 256)
        if len(b) > n:
            off = rng.randrange(len(b) - n)
            b[off:off+n] = b"\x00" * n
        else: b.extend(b"\x00" * n)
        return bytes(b)
    raise ValueError(kind)

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("BASE273", "BASE999")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print(f"DRIVERS3-FUZZ ROOT vendor/drivers (read-only) FUZZ_SEED={FUZZ_SEED}")
        print(f"DECODE BOM->utf-16 strict, UnicodeDecodeError->handled-error(replace), else latin1 decoded; BIN_RE={BIN_RE}")
        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        present_set = {p.name.lower() for p in files}
        bom = sum(1 for p in infs if p.read_bytes()[:2] == b"\xff\xfe")

        # Baseline: unmutated INFs reproduce DRIVERS2 verbatim
        refs_all = set(); qcom_all = set(); base_klass = Counter()
        for p in infs:
            text, klass = decode_inf(p.read_bytes()); base_klass[klass] += 1
            c = census(text, present_set); refs_all |= c["refs"]; qcom_all |= c["qcom"]
        pair = (len(refs_all), len(refs_all & present_set), len(refs_all - present_set))
        print(f"BASELINE files={len(files)} INF={len(infs)} BOM={bom} pairing={pair} QCOM_DISTINCT={len(qcom_all)} decode={dict(base_klass)}")
        check(len(files) == EXP_FILES, f"baseline total files {len(files)} == {EXP_FILES}")
        check(len(infs) == EXP_INF and bom == EXP_INF_BOM, f"baseline INF/BOM {len(infs)}/{bom} == {EXP_INF}/{EXP_INF_BOM}")
        check(pair == EXP_PAIR, f"baseline pairing {pair} == {EXP_PAIR}")
        check(len(qcom_all) == EXP_QCOM, f"baseline QCOM distinct {len(qcom_all)} == {EXP_QCOM}")

        # Fuzz: SCRATCH copies, all 110 INFs x 5 mutations, deterministic rng
        rng = random.Random(FUZZ_SEED)
        stats = {m: Counter() for m in MUTS}
        violations = []
        case_no = 0
        for p in infs:
            orig = p.read_bytes()
            for kind in MUTS:
                case_no += 1
                mut = mutate(kind, orig, rng)
                copy_path = SCRATCH / f"case{case_no:04d}_{kind}_{p.name}"
                copy_path.write_bytes(mut)
                st = stats[kind]; st["cases"] += 1
                t1 = time.monotonic()
                try:
                    data = copy_path.read_bytes()
                    text, klass = decode_inf(data)
                    st[klass] += 1
                    c = census(text, present_set)
                    bad = []
                    if klass not in ("decoded", "handled-error"): bad.append(f"klass={klass}")
                    if any(not isinstance(v, int) or v < 0 for v in c["tokens"].values()): bad.append("token-counts")
                    if len(c["refs"]) != len(c["present"]) + len(c["missing"]) or (c["present"] & c["missing"]): bad.append("pairing-arithmetic")
                    if len(c["refs"]) != len(c["present"] | c["missing"]): bad.append("pairing-union")
                    dt = time.monotonic() - t1
                    st["max_s"] = max(st["max_s"], round(dt, 4)) if "max_s" in st else dt
                    if dt > PER_CASE_S: bad.append(f"slow {dt:.3f}s>{PER_CASE_S}s")
                    if bad:
                        st["violations"] += 1
                        if len(violations) < 5: violations.append(f"{kind} {copy_path.name} {bad}")
                except Exception as e:  # unhandled = violation, classified, not propagated
                    st["exceptions"] += 1; st["violations"] += 1
                    if len(violations) < 5: violations.append(f"{kind} {copy_path.name} EXC {type(e).__name__}: {e}")
                finally:
                    try: copy_path.unlink(missing_ok=True)
                    except Exception: pass
        for kind in MUTS:
            st = stats[kind]
            print(f"FUZZ {kind} cases={st['cases']} decoded={st['decoded']} handled-error={st['handled-error']} exceptions={st['exceptions']} violations={st['violations']}")
        tot_cases = sum(stats[m]["cases"] for m in MUTS)
        tot_dec = sum(stats[m]["decoded"] for m in MUTS); tot_err = sum(stats[m]["handled-error"] for m in MUTS)
        tot_viol = sum(stats[m]["violations"] for m in MUTS)
        print(f"FUZZ_TOTAL cases={tot_cases} decoded={tot_dec} handled-error={tot_err} violations={tot_viol} examples={violations}")
        check(tot_cases == len(infs) * len(MUTS), f"fuzz cases {tot_cases} == {len(infs)}x{len(MUTS)}")
        check(tot_dec + tot_err == tot_cases, f"fuzz decode classified {tot_dec}+{tot_err} == {tot_cases}")
        check(tot_viol == 0, f"fuzz violations {tot_viol} == 0 examples={violations}")
        print(f"FUZZ_WALL_S={time.monotonic()-t0:.2f} (budget 45s)")
        check(time.monotonic() - t0 <= 45, f"fuzz wall {time.monotonic()-t0:.2f}s <= 45s")

        print(f"VERDICT {VERDICT}")
    finally:
        if SCRATCH.exists(): shutil.rmtree(SCRATCH)
        absent = not SCRATCH.exists()
        print(f"SCRATCH {'ABSENT' if absent else 'PRESENT'} {SCRATCH}")
        if not absent: failures.append("scratch not absent")
    if failures:
        print(f"RESULT FAIL ({len(failures)} failures)"); return 1
    print("RESULT PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
