#!/usr/bin/env python3
"""Live harness WINPEREAL1: REAL out/a71-winpe.img pe-slice -> synthetic GPT.

Spec (TEST-GUIDE.md Step 2 steps 3+5, quoted in WINPEREAL1-AUDIT.md):
  carrier out/a71-winpe.img 1677721600 B sha b4147c3c...; pe LBA
  1638434-3276765 byte offset 838878208, 1638332 sectors = 838825984 B;
  `dd if=out/a71-winpe.img bs=512 skip=1638434 count=1638332` host slice;
  dest `pe` slot exactly 1638332 sectors = 838825984 B (shrink).

Normal: parse carrier GPT live, hash full+window (streamed), assert spec
tokens; if any mismatch -> SPEC-MISMATCH branch (print both sides, NO push,
rc1). Else build synthetic GPT in scratch (make-gpt 1024MiB/ESP128 ->
rename Windows->userdata -> deploy-winpe-pe --execute), stream-copy the
window to a scratch slice file, push-winpe-contents.py --execute, verify
dest slice sha == source window sha (re-hashed live), sentinels outside
slice unchanged, final GPT table. Then FULL-CHAIN tail: fresh
rehearse-winpe-deploy.py run (its own 65536B-synthetic chain, workdir
under tmp/phase-rehearse1/ per its rule) must PASS with same final
layout. Source opened read-only only.
--seed: copy self to scratch, flip full-sha token one hex char, run copy;
expect-success assert must FAIL -> harness rc1 (as designed), fast (fails
at spec check before any push). Scratch tmp/phase-winpe-real1/ +
tmp/phase-rehearse1/ removed at exit; both absent checked.
Stdlib only, nice -n 10, timeout 60s/subrun.
Exit 0 PASS / 1 FAIL.
"""
import argparse, hashlib, importlib.util, shutil, struct, subprocess, sys, zlib
from pathlib import Path

def find_root():
    for p in Path(__file__).resolve().parents:
        if (p / "scripts" / "deploy-winpe-pe.py").is_file() and (p / "out" / "a71-winpe.img").is_file():
            return p
    print("FAIL cannot locate project root (scripts/deploy-winpe-pe.py + out/a71-winpe.img)")
    sys.exit(1)

ROOT = find_root()
SCRATCH = (ROOT / "tmp" / "phase-winpe-real1").resolve()
# rehearse-winpe-deploy.py hard-requires workdir under tmp/phase-rehearse1/
REHEARSE_SCRATCH = (ROOT / "tmp" / "phase-rehearse1").resolve()
REHEARSE_RUN = REHEARSE_SCRATCH / "run-real1"
SRC = ROOT / "out" / "a71-winpe.img"
SECTOR = 512
SPEC_SRC_SIZE = 1677721600
SPEC_FULL_SHA = "b4147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7"
SPEC_PE_FIRST, SPEC_PE_LAST, SPEC_PE_SECTORS = 1638434, 3276765, 1638332
WIN_OFF = SPEC_PE_FIRST * SECTOR            # 838878208
WIN_LEN = SPEC_PE_SECTORS * SECTOR          # 838825984
SPEC_PE_CAP = 838825984                     # dest pe slot (deploy SHRINK_BYTES)
# Synthetic dest (REHEARSE1 shape): ESP [34,262177] userdata [262178,2097117]
# -> deploy: userdata [262178,458785], pe [458786,2097117] off 234898432.
DEST_PE_FIRST, DEST_PE_LAST, DEST_PE_OFF = 458786, 2097117, 458786 * SECTOR
FAILURES, CHECKS = [], 0


def check(name, ok, detail=""):
    global CHECKS; CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""), flush=True)
    if not ok: FAILURES.append(name)
    return ok


class _R:  # timeout result: clean rc124, no traceback
    def __init__(self): self.returncode, self.stdout, self.stderr = 124, "", "TIMEOUT60\n"


def run(args, retries=0, timeout=60):
    exe = shutil.which("nice")
    cmd = ([exe, "-n", "10"] if exe else []) + [sys.executable] + [str(a) for a in args]
    for attempt in range(retries + 1):
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
            break
        except subprocess.TimeoutExpired:
            print(f"  | TIMEOUT{timeout} attempt={attempt + 1} cmd={' '.join(cmd[2:] if exe else cmd)}", flush=True)
            if attempt == retries: return _R()
    for ln in (r.stdout + r.stderr).splitlines(): print("  | " + ln, flush=True)
    return r


def load_deploy():
    path = ROOT / "scripts" / "deploy-winpe-pe.py"
    spec = importlib.util.spec_from_file_location("a71_deploy_winpe_pe", path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


def h_range(path, off, n):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        f.seek(off); left = n
        while left > 0:
            c = f.read(min(1 << 20, left))
            if not c: break
            h.update(c); left -= len(c)
    return h.hexdigest()


def h_full(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            c = f.read(1 << 20)
            if not c: break
            h.update(c)
    return h.hexdigest()


def gpt_entries(dep, path):
    st = path.stat()
    with open(path, "rb") as f:
        g = dep.load_gpt(f, st.st_size)
    return [(e["idx"], e["name"], e["first"], e["last"]) for e in g["entries"] if e]


def rename_windows_userdata(image):
    # make-gpt names partition 2 'Windows'; rename to 'userdata', fix CRCs.
    def crc(b): return zlib.crc32(b) & 0xFFFFFFFF
    total = image.stat().st_size // SECTOR
    old = "Windows".encode("utf-16-le"); new = "userdata".encode("utf-16-le")
    with open(image, "r+b") as f:
        for hdr_lba in (1, total - 1):
            f.seek(hdr_lba * SECTOR); raw = bytearray(f.read(SECTOR))
            ent_lba = struct.unpack_from("<Q", raw, 72)[0]
            num = struct.unpack_from("<I", raw, 80)[0]; esize = struct.unpack_from("<I", raw, 84)[0]
            f.seek(ent_lba * SECTOR); ents = bytearray(f.read(num * esize))
            i = bytes(ents).find(old)
            if i < 0: raise SystemExit(f"FAIL Windows entry not found at LBA {hdr_lba}")
            ents[i:i + len(new)] = new
            f.seek(ent_lba * SECTOR); f.write(bytes(ents))
            struct.pack_into("<I", raw, 88, crc(bytes(ents)))
            struct.pack_into("<I", raw, 16, 0)
            f.seek(hdr_lba * SECTOR); f.write(raw[:16] + struct.pack("<I", crc(bytes(raw[:92]))) + raw[20:])


def cleanup():
    shutil.rmtree(SCRATCH, ignore_errors=True)
    shutil.rmtree(REHEARSE_SCRATCH, ignore_errors=True)
    check("cleanup scratch absent", not SCRATCH.exists(), str(SCRATCH))
    check("cleanup rehearse scratch absent", not REHEARSE_SCRATCH.exists(), str(REHEARSE_SCRATCH))


def mismatch(msg, live, spec):
    print(f"SPEC-MISMATCH {msg}: live={live} spec={spec}")
    check(f"SPEC-MISMATCH {msg} (no push)", False, f"live={live} spec={spec}")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); a = ap.parse_args()
    shutil.rmtree(SCRATCH, ignore_errors=True); shutil.rmtree(REHEARSE_SCRATCH, ignore_errors=True); SCRATCH.mkdir(parents=True)
    try:
        if a.seed:
            seeddir = SCRATCH / "seedcopy" / "scripts"; seeddir.mkdir(parents=True)
            dst = seeddir / "test-winpe-real1.py"
            txt = Path(__file__).resolve().read_text()
            check("seed sha token present", SPEC_FULL_SHA in txt)
            dst.write_text(txt.replace(SPEC_FULL_SHA, "b5147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7", 1))
            print("seed: flipped full-sha token b414...->b514... in tmp copy, expect FAIL rc1 at spec check")
            r = run([dst], retries=1)
            check("seed copy succeeds (must FAIL by design)", r.returncode == 0, f"rc={r.returncode}")
            check("seed SPEC-MISMATCH token printed", "SPEC-MISMATCH" in r.stdout)
            check("seed no traceback", "Traceback" not in (r.stdout + r.stderr))
        else:
            dep = load_deploy()
            # --- spec vs live carrier ---
            st0 = SRC.stat()
            print(f"SRC size={st0.st_size} win_off={WIN_OFF} win_len={WIN_LEN} win_end={WIN_OFF + WIN_LEN} pe_cap={SPEC_PE_CAP}")
            ents = gpt_entries(dep, SRC)
            print(f"CARRIER-GPT entries={ents}")
            pe = [e for e in ents if e[1].lower() == "pe"]
            spec_ok = True
            if st0.st_size != SPEC_SRC_SIZE:
                mismatch("src size", st0.st_size, SPEC_SRC_SIZE); spec_ok = False
            if not (len(pe) == 1 and pe[0][2] == SPEC_PE_FIRST and pe[0][3] == SPEC_PE_LAST
                    and pe[0][3] - pe[0][2] + 1 == SPEC_PE_SECTORS and pe[0][2] * SECTOR == WIN_OFF):
                mismatch("carrier pe entry", pe, (SPEC_PE_FIRST, SPEC_PE_LAST, WIN_OFF)); spec_ok = False
            if WIN_LEN > SPEC_PE_CAP or WIN_OFF + WIN_LEN > st0.st_size:
                mismatch("window vs cap/src", (WIN_OFF, WIN_LEN, SPEC_PE_CAP, st0.st_size),
                         f"len<={SPEC_PE_CAP} and end<={SPEC_SRC_SIZE}"); spec_ok = False
            full_sha = h_full(SRC)
            print(f"SRC-FULL-SHA {full_sha}")
            if full_sha != SPEC_FULL_SHA:
                mismatch("full sha256", full_sha, SPEC_FULL_SHA); spec_ok = False
            win_sha = None  # hashed streaming during slice copy below (no extra 800MB pass)
            check("spec tokens match live carrier", spec_ok)
            if not spec_ok:
                print("SPEC-MISMATCH no push performed (dry-run only verdict)")
            else:
                # --- synthetic dest GPT + deploy ---
                dest = SCRATCH / "disk.img"
                r = run([ROOT / "scripts" / "make-gpt.py", dest, "--size-mib", "1024", "--esp-mib", "128"])
                check("make-gpt rc0", r.returncode == 0, f"rc={r.returncode}")
                rename_windows_userdata(dest)
                print(f"DEST sparse size={dest.stat().st_size} (make-gpt truncate, 1024 MiB)")
                marks = {"esp": 34 * SECTOR, "userdata_first": 262178 * SECTOR,
                         "before_slice": DEST_PE_OFF - SECTOR, "after_slice": (DEST_PE_LAST + 1) * SECTOR}
                sent = {}
                with open(dest, "r+b") as f:
                    for k, off in marks.items():
                        v = (f"WINPE-REAL1-SENTINEL-{k}\x00").encode().ljust(32, b"\x00")[:32]
                        f.seek(off); f.write(v); sent[k] = (off, v)
                r = run([ROOT / "scripts" / "deploy-winpe-pe.py", dest, "--execute"])
                check("deploy rc0", r.returncode == 0, f"rc={r.returncode}")
                dents = gpt_entries(dep, dest)
                for idx, nm, fr, la in dents:
                    print(f"ENTRY idx={idx} name={nm} first={fr} last={la} sectors={la - fr + 1} bytes={(la - fr + 1) * SECTOR}")
                dpe = [e for e in dents if e[1].lower() == "pe"]
                check("dest pe entry per spec", len(dpe) == 1 and dpe[0][2:] == (DEST_PE_FIRST, DEST_PE_LAST)
                      and (DEST_PE_LAST - DEST_PE_FIRST + 1) * SECTOR == SPEC_PE_CAP == WIN_LEN,
                      f"pe={dpe} cap={SPEC_PE_CAP} win_len={WIN_LEN}")
                check("window fits dest pe exactly (remainder 0)", WIN_LEN == SPEC_PE_CAP and DEST_PE_OFF + WIN_LEN <= dest.stat().st_size)
                # --- slice copy (streaming, scratch only) ---
                sl = SCRATCH / "pe.slice"
                wh = hashlib.sha256()
                with open(SRC, "rb") as sf, open(sl, "wb") as df:
                    sf.seek(WIN_OFF); left = WIN_LEN
                    while left > 0:
                        c = sf.read(min(1 << 20, left))
                        if not c: break
                        df.write(c); wh.update(c); left -= len(c)
                win_sha = wh.hexdigest()
                print(f"SRC-WINDOW-SHA off={WIN_OFF} len={WIN_LEN} sha256={win_sha} (during slice copy)")
                check("slice file size", sl.stat().st_size == WIN_LEN, f"{sl.stat().st_size} vs {WIN_LEN}")
                print(f"SLICE size={sl.stat().st_size} sha_expected_from_src_window={win_sha}")
                # --- dry-run then execute push ---
                r = run([ROOT / "scripts" / "push-winpe-contents.py", dest, "--pe-image", sl])
                check("push dry-run rc0 + plan", r.returncode == 0 and f"bytes_to_write={WIN_LEN}" in r.stdout
                      and "remainder_untouched_bytes=0" in r.stdout, f"rc={r.returncode}")
                # push-execute ceiling 120s: 800MB hash+write+verify; calm-env runs finish <60s,
                # retry once on timeout anyway (idempotent seek-write of same bytes + sha verify)
                r = run([ROOT / "scripts" / "push-winpe-contents.py", dest, "--pe-image", sl, "--execute"], retries=1, timeout=120)
                check("push execute rc0", r.returncode == 0, f"rc={r.returncode}")
                check("push DONE sha == src window sha", f"pe-image sha256 = {win_sha}" in r.stdout)
                # --- verify dest vs source window, live re-hash ---
                dst_sha = h_range(dest, DEST_PE_OFF, WIN_LEN)
                src_sha2 = h_range(SRC, WIN_OFF, WIN_LEN)
                print(f"DEST-SLICE-SHA {dst_sha}")
                print(f"SRC-WINDOW-SHA2 {src_sha2}")
                check("dest slice sha == source window sha", dst_sha == src_sha2 == win_sha)
                with open(dest, "rb") as f:
                    for k, (off, v) in sent.items():
                        f.seek(off); ok = f.read(len(v)) == v
                        check(f"sentinel {k} unchanged", ok, f"off={off}")
                check("final GPT entries stable", gpt_entries(dep, dest) == dents)
                st1 = SRC.stat()
                check("source size+mtime unchanged (read-only)", (st1.st_size, st1.st_mtime_ns) == (st0.st_size, st0.st_mtime_ns))
                # --- full chain tail: rehearse-winpe-deploy.py fresh run ---
                # (its own make-gpt->deploy->push(65536B synth)->plan chain;
                #  workdir must be under tmp/phase-rehearse1/ per its rule)
                shutil.rmtree(REHEARSE_RUN, ignore_errors=True)
                print(f"REHEARSE fresh workdir={REHEARSE_RUN}")
                r = run([ROOT / "scripts" / "rehearse-winpe-deploy.py", "--workdir", REHEARSE_RUN])
                check("rehearse rc0", r.returncode == 0, f"rc={r.returncode}")
                check("rehearse REHEARSAL-PASS steps=5", "REHEARSAL-PASS steps=5" in r.stdout)
                for n in range(1, 6):
                    check(f"rehearse STEP{n}-PASS", f"STEP{n}-PASS" in r.stdout)
                relines = [ln for ln in r.stdout.splitlines() if ln.startswith("ENTRY idx=")]
                for ln in relines: print("REHEARSE-" + ln)
                check("rehearse final GPT table == real-chain layout", relines == [
                    "ENTRY idx=0 name=ESP first=34 last=262177 sectors=262144",
                    "ENTRY idx=1 name=userdata first=262178 last=458785 sectors=196608",
                    "ENTRY idx=2 name=pe first=458786 last=2097117 sectors=1638332"], f"{relines}")
                check("rehearse no traceback", "Traceback" not in (r.stdout + r.stderr))
    finally:
        cleanup()
    print(f"CHECKS {CHECKS} FAILURES {len(FAILURES)} {FAILURES}")
    print("HARNESS-PASS" if not FAILURES else "HARNESS-FAIL")
    return 0 if not FAILURES else 1


if __name__ == "__main__":
    sys.exit(main())
