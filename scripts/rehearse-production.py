#!/usr/bin/env python3
"""End-to-end production rehearsal on synthetic scratch images only.

Chain: make-production-image.py --execute (raw ISO payload path) ->
deploy-winpe-pe.py --execute -> push-winpe-contents.py --execute.
Stdlib only, regular files only, no device/disk/emulation/build.

Workdir rule: --workdir must resolve under ROOT/tmp/phase-prod-rehearse2/
(default .../run1) or ROOT/tmp/phase-seamfix1/. Refused rc1 before
creating anything.

Layout math (512 B sectors, prodimg constants): 34 front + ESP 1048576
(512 MiB) + Windows 10240 (5 MiB synthetic ISO) + userdata 1640380
(includes future pe 1638332 = 838825984 B + remainder min 2048) + 34 tail
= 2699264 sectors = 1382023168 B. Prodimg's ESP+pe-reserve floor forces
>1 GiB logical size even for a 5 MiB ISO; the image is sparse
(truncate), written regions only are real bytes.
Window rule (PRODPAYLOAD1): window = min(ISO size, Windows capacity); an
ISO larger than capacity is refused rc1, so on success window = whole ISO.
Here capacity == ISO size exactly, so windows-slice sha256 == ISO sha256.

Seam closed (SEAMFIX1): prodimg creates NO pe entry (userdata covers the
future pe region); deploy-winpe-pe.py creates pe by shrinking userdata
(userdata [1058850,1060897] 2048s, pe [1060898,2699229] 1638332s);
push then writes the pe slice. Final verdict REHEARSAL-PASS steps=6.
"""
import argparse, hashlib, importlib.util, os, subprocess, sys
from pathlib import Path

SECTOR = 512
ESP_SECTORS = 1048576
WIN_SECTORS = 10240            # 5 MiB synthetic ISO, ceil(5242880/512)
PE_SECTORS = 1638332           # 838825984 B
MIN_USERDATA_SECTORS = 2048
ISO_BYTES = 5242880
PE_IMAGE_BYTES = 65536         # <=1 MiB synthetic pe-image
TOTAL_SECTORS = 34 + ESP_SECTORS + WIN_SECTORS + (PE_SECTORS + MIN_USERDATA_SECTORS) + 34
# After prodimg, before deploy: NO pe; userdata covers future pe region.
EXPECTED = [("ESP", 0, 34, 1048609), ("Windows", 1, 1048610, 1058849),
            ("userdata", 2, 1058850, 2699229)]
# After deploy: userdata shrunk by PE_SECTORS, pe is the tail (free slot idx3).
EXPECTED_FINAL = [("ESP", 0, 34, 1048609), ("Windows", 1, 1048610, 1058849),
                  ("userdata", 2, 1058850, 1060897), ("pe", 3, 1060898, 2699229)]
STEP = 0


class _Parser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(1, f"{self.prog}: error: {message}\n")


class Fail(Exception):
    def __init__(self, step, rc, msg):
        super().__init__(msg); self.step, self.rc, self.msg = step, rc, msg


def find_root():
    p = Path(__file__).resolve()
    for anc in [p.parent.parent, *p.parents]:
        if (anc / "scripts" / "make-gpt.py").exists():
            return anc
    return p.parent.parent


ROOT = find_root()
SCRATCH = ROOT / "tmp" / "phase-prod-rehearse2"
SCRATCH2 = ROOT / "tmp" / "phase-seamfix1"
SCRIPTS = ROOT / "scripts"


def fail(msg, rc=1):
    raise Fail(STEP, rc, msg)


def run_raw(cmd):
    print(f"STEP{STEP} RUN " + " ".join(str(c) for c in cmd), flush=True)
    try:
        r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, errors="replace", timeout=55)
    except (OSError, subprocess.TimeoutExpired) as e:
        fail(f"cannot run {cmd}: {e}")
    for ln in (r.stdout + r.stderr).splitlines():
        print("  | " + ln, flush=True)
    return r


def run(cmd):
    r = run_raw(cmd)
    if r.returncode != 0:
        fail(f"subcommand failed rc={r.returncode}: {cmd[0]} {cmd[1] if len(cmd)>1 else ''}", rc=r.returncode)
    return r


def passed(msg=""):
    print(f"STEP{STEP}-PASS rc=0 {msg}".rstrip(), flush=True)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def sha256_slice(path, off, n):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        f.seek(off); left = n
        while left > 0:
            c = f.read(min(1 << 20, left))
            if not c: break
            h.update(c); left -= len(c)
    return h.hexdigest()


def write_pattern(path, size, pat):
    block = (pat * ((1 << 20) // len(pat) + 1))[:1 << 20]
    with open(path, "wb") as f:
        left = size
        while left > 0:
            n = min(left, len(block)); f.write(block[:n]); left -= n


def load_deploy():
    try:
        spec = importlib.util.spec_from_file_location("a71_deploy_winpe_pe", SCRIPTS / "deploy-winpe-pe.py")
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        return mod
    except (Exception, SystemExit) as e:
        fail(f"cannot import GPT parser scripts/deploy-winpe-pe.py: {e}")


def parse_entries(dep, image):
    with open(image, "rb") as f:
        g = dep.load_gpt(f, image.stat().st_size)
    return [(e["name"], e["idx"], e["first"], e["last"]) for e in g["entries"] if e]


def refuse_escaping_link(path, workdir, what):
    if not os.path.lexists(path):
        return
    if path.is_symlink():
        res = path.resolve()
        if res != workdir and not str(res).startswith(str(workdir) + "/"):
            fail(f"{what} symlink escapes workdir: {path!r}")
    if path.is_file():
        try: _nl = path.stat().st_nlink
        except OSError: _nl = 1
        if _nl > 1:
            fail(f"{what} has {_nl} links (inode shared beyond this file): {path!r}")


def print_entries(entries):
    canon = []
    for name, idx, first, last in sorted(entries, key=lambda x: x[1]):
        print(f"ENTRY idx={idx} name={name.encode('unicode_escape', 'backslashreplace').decode('ascii', 'backslashreplace')} first={first} last={last} sectors={last-first+1}")
        canon.append(f"{idx}:{name}:{first}:{last}")
    print(f"ENTRYTABLE-HASH sha256={hashlib.sha256((chr(10).join(canon)+chr(10)).encode()).hexdigest()}")
    return entries


def main(argv=None):
    global STEP
    try: sys.stdout.reconfigure(errors="backslashreplace")
    except Exception: pass
    ap = _Parser(description=__doc__)
    ap.add_argument("--workdir", default=str(SCRATCH / "run1"),
                    help="scratch workdir (default tmp/phase-prod-rehearse2/run1)")
    a = ap.parse_args(argv)
    try:
        workdir = Path(a.workdir).expanduser().resolve()
    except Exception as e:
        print(f"REHEARSAL-FAIL step0 rc=1 workdir refused: {a.workdir!r} ({e!r})")
        return 1
    # Line-break chars in the resolved path would let a path print forge a
    # col0 REHEARSAL-PASS line; refuse them (repr in the refuse line escapes).
    bad_break = any(c in "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029" for c in str(workdir))
    inside = workdir == SCRATCH or str(workdir).startswith(str(SCRATCH) + "/") \
        or workdir == SCRATCH2 or str(workdir).startswith(str(SCRATCH2) + "/")
    if bad_break or workdir == Path("/") or not inside:
        print(f"REHEARSAL-FAIL step0 rc=1 workdir refused: {workdir!r} (rule: must be under {SCRATCH} or {SCRATCH2})")
        return 1
    iso, img, pe_image = workdir / "synth.iso", workdir / "prod.img", workdir / "pe-synth.bin"
    try:
        workdir.mkdir(parents=True, exist_ok=True)
        dep = load_deploy()
        # STEP1: synthetic ISO (real deterministic bytes, streamed) + layout math.
        STEP = 1
        assert TOTAL_SECTORS * SECTOR == 1382023168
        refuse_escaping_link(iso, workdir, "synthetic ISO")
        if not iso.exists():
            write_pattern(iso, ISO_BYTES, b"PRODREHEARSE2-SYNTH-ISO\x00")
        if iso.stat().st_size != ISO_BYTES:
            fail(f"synthetic ISO size {iso.stat().st_size} != {ISO_BYTES}")
        refuse_escaping_link(pe_image, workdir, "pe-image")
        if not pe_image.exists():
            write_pattern(pe_image, PE_IMAGE_BYTES, b"PRODREHEARSE2-SYNTHETIC-PE\x00")
        iso_sha = sha256_file(iso)
        win_capacity = WIN_SECTORS * SECTOR
        window = min(ISO_BYTES, win_capacity)
        print(f"STEP1-LAYOUT sectors: 34 front + ESP {ESP_SECTORS} + Windows {WIN_SECTORS} "
              f"+ userdata {PE_SECTORS + MIN_USERDATA_SECTORS} (incl future pe {PE_SECTORS} "
              f"= 838825984 B + remainder min {MIN_USERDATA_SECTORS}) + 34 tail "
              f"= {TOTAL_SECTORS} sectors = {TOTAL_SECTORS*SECTOR} B "
              f"(prodimg ESP/pe-reserve floor forces it; image sparse truncate, real written bytes only)")
        print(f"STEP1-WINDOWRULE window=min(ISO size,Windows capacity)=min({ISO_BYTES},{win_capacity})"
              f"={window} (PRODPAYLOAD1: oversize refused preflight, never truncated; "
              f"success window = whole ISO)")
        passed(f"iso={iso} bytes={ISO_BYTES} sha256={iso_sha} pe_image_bytes={PE_IMAGE_BYTES}")

        # STEP2: prodimg --execute, payload path. No --force: rerun fails here rc1.
        STEP = 2
        refuse_escaping_link(img, workdir, "prodimg output")
        run([sys.executable, SCRIPTS / "make-production-image.py", "--iso", iso, "--out", img,
             "--size-bytes", str(TOTAL_SECTORS * SECTOR), "--allow-small-iso", "--execute"])
        if not img.is_file() or img.stat().st_size != TOTAL_SECTORS * SECTOR:
            fail(f"prodimg output missing/wrong size: {img}")
        passed(f"img={img} size={img.stat().st_size}")

        # STEP3: GPT re-parse vs plan + windows slice sha == ISO sha (window rule above).
        STEP = 3
        entries = parse_entries(dep, img)
        if sorted(entries, key=lambda x: x[1]) != EXPECTED:
            fail(f"GPT entries {sorted(entries, key=lambda x: x[1])} != expected plan {EXPECTED}")
        with open(img, "rb") as f:
            f.seek(EXPECTED[0][2] * SECTOR); marker = f.read(64)
        if b"A71PRODIMG1 PLACEHOLDER partition=ESP" not in marker:
            fail(f"ESP placeholder marker missing: {marker!r}")
        win_off = EXPECTED[1][2] * SECTOR
        win_sha = sha256_slice(img, win_off, window)
        print(f"STEP3-SHA windows_slice_sha256={win_sha} iso_sha256={iso_sha} window_bytes={window}")
        if win_sha != iso_sha:
            fail(f"windows slice sha256 != ISO sha256 (window rule above)")
        passed(f"partitions match plan (NO pe yet), windows slice sha == ISO sha")

        # STEP4: deploy --execute creates pe by shrinking userdata (SEAMFIX1).
        STEP = 4
        r = run([sys.executable, SCRIPTS / "deploy-winpe-pe.py", img, "--execute"])
        fin = sorted(parse_entries(dep, img), key=lambda x: x[1])
        if fin != EXPECTED_FINAL:
            fail(f"post-deploy GPT entries {fin} != expected {EXPECTED_FINAL}")
        passed("pe created by deploy")

        # STEP5: sentinels outside written slice, push pe-image, slice sha + sentinels.
        STEP = 5
        pe_off = EXPECTED_FINAL[3][2] * SECTOR
        marks = {"esp_tail": (EXPECTED_FINAL[0][3] * SECTOR),
                 "userdata_first": (EXPECTED_FINAL[2][2] * SECTOR),
                 "pe_after_write": pe_off + PE_IMAGE_BYTES,
                 "pe_tail": (EXPECTED_FINAL[3][3] * SECTOR)}
        sentinels = {}
        with open(img, "r+b") as f:
            for k, off in marks.items():
                v = f"PRODREHEARSE2-SENTINEL-{k}\x00".encode().ljust(40, b"\x00")[:40]
                f.seek(off); f.write(v); sentinels[k] = (off, v)
        run([sys.executable, SCRIPTS / "push-winpe-contents.py", img,
             "--pe-image", pe_image, "--execute"])
        pe_sha = sha256_slice(img, pe_off, PE_IMAGE_BYTES)
        pe_file_sha = sha256_file(pe_image)
        print(f"STEP5-SHA pe_slice_sha256={pe_sha} pe_image_sha256={pe_file_sha} offset={pe_off}")
        if pe_sha != pe_file_sha:
            fail("pe slice sha256 != pe-image sha256 after push")
        if sha256_slice(img, win_off, window) != iso_sha:
            fail("windows slice changed by push")
        with open(img, "rb") as f:
            for k, (off, v) in sentinels.items():
                f.seek(off)
                if f.read(len(v)) != v:
                    fail(f"sentinel {k} changed at offset {off}")
        passed(f"pe slice sha match, sentinels={len(sentinels)} unchanged, windows unchanged")

        # STEP6: final GPT entry table.
        STEP = 6
        entries = parse_entries(dep, img)
        print_entries(entries)
        if sorted(entries, key=lambda x: x[1]) != EXPECTED_FINAL:
            fail(f"final GPT entries {sorted(entries, key=lambda x: x[1])} != expected {EXPECTED_FINAL}")
        passed("final GPT table printed, matches plan")

        print("REHEARSAL-PASS steps=6")
        return 0
    except Fail as e:
        print(f"REHEARSAL-FAIL step{e.step} rc={e.rc} {e.msg}")
        return 1
    except Exception as e:
        print(f"REHEARSAL-FAIL step{STEP} rc=1 clean error (no traceback): {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
