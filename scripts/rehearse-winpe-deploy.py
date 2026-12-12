#!/usr/bin/env python3
"""End-to-end WINPE deploy rehearsal on synthetic scratch images only.

Chain: make-gpt.py (subprocess) -> deploy-winpe-pe.py --execute ->
push-winpe-contents.py --execute -> GPT re-parse -> production-image plan.
Stdlib only, regular files only, no device/disk/emulation/build.

Workdir rule (stated): --workdir must resolve under
ROOT/tmp/phase-rehearse1/ (default ROOT/tmp/phase-rehearse1/run1).
Refused rc1: '/', any path under ROOT/out/, any path outside that scratch
tree. Nothing is created on refusal.

pe-image: deterministic synthetic bytes (65536 B, <=1 MiB), NOT the real
make-winpe-image.py 41943040 B baseline. Why: this proves the GPT/slice
chain (deploy creates pe, push slice-only sha-verifies); a real WinPE
image needs a PE tree + FAT tooling and proves nothing extra about the
chain, at 40 MiB cost. push-winpe-contents.py accepts any regular file.

ISO floor: 524288001 B (MIN_ISO_BYTES in make-production-image.py /
PRODIMG1-AUDIT.md: >524288000 B ISOHUNT class). Synthetic ISO is sparse.
"""
import argparse, hashlib, importlib.util, os, struct, subprocess, sys, zlib
from pathlib import Path

PE_IMAGE_BYTES = 65536
MIN_ISO_BYTES = 524288001  # PRODIMG1-AUDIT.md / make-production-image.py
EXPECTED = {"esp": (0, 34, 262177), "userdata": (1, 262178, 458785),
            "pe": (2, 458786, 2097117)}
SECTOR = 512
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
SCRATCH = ROOT / "tmp" / "phase-rehearse1"
SCRIPTS = ROOT / "scripts"


def fail(msg, rc=1):
    raise Fail(STEP, rc, msg)


def run(cmd):
    print(f"STEP{STEP} RUN " + " ".join(str(c) for c in cmd), flush=True)
    try:
        r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, timeout=55,
                           errors="backslashreplace",
                           env={**os.environ, "PYTHONIOENCODING": "utf-8:backslashreplace"})
    except (OSError, subprocess.TimeoutExpired) as e:
        fail(f"cannot run {cmd[1] if len(cmd) > 1 else cmd}: {e}")
    for ln in (r.stdout + r.stderr).splitlines():
        print("  | " + ln, flush=True)
    if r.returncode != 0:
        fail(f"subcommand failed rc={r.returncode}: {cmd[0]} {cmd[1] if len(cmd) > 1 else ''}", rc=r.returncode)
    return r


def passed(msg=""):
    print(f"STEP{STEP}-PASS rc=0 {msg}".rstrip(), flush=True)


def load_deploy():
    path = SCRIPTS / "deploy-winpe-pe.py"
    try:
        spec = importlib.util.spec_from_file_location("a71_deploy_winpe_pe", path)
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        return mod
    except (Exception, SystemExit) as e:
        fail(f"cannot import GPT parser {path}: {e}")


def rename_windows_userdata(image):
    # make-gpt.py names partition 2 'Windows'; rename to 'userdata' and fix
    # entries/header CRCs in primary+backup (synthetic prep only).
    def crc(b): return zlib.crc32(b) & 0xFFFFFFFF
    total = image.stat().st_size // SECTOR
    old = "Windows".encode("utf-16-le"); new = "userdata".encode("utf-16-le")
    with open(image, "r+b") as f:
        for hdr_lba in (1, total - 1):
            f.seek(hdr_lba * SECTOR); raw = bytearray(f.read(SECTOR))
            ent_lba, num, esize = struct.unpack_from("<Q", raw, 72)[0], struct.unpack_from("<I", raw, 80)[0], struct.unpack_from("<I", raw, 84)[0]
            f.seek(ent_lba * SECTOR); ents = bytearray(f.read(num * esize))
            i = bytes(ents).find(old)
            if i < 0: fail(f"'Windows' entry not found at header LBA {hdr_lba}")
            ents[i:i + len(new)] = new  # 16 vs 14 B: overwrite 2 pad zeros, length fixed
            f.seek(ent_lba * SECTOR); f.write(bytes(ents))
            struct.pack_into("<I", raw, 88, crc(bytes(ents)))
            struct.pack_into("<I", raw, 16, 0)
            f.seek(hdr_lba * SECTOR); f.write(raw[:16] + struct.pack("<I", crc(bytes(raw[:92]))) + raw[20:])


def sha256_slice(path, off, n):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        f.seek(off); left = n
        while left > 0:
            c = f.read(min(1 << 20, left))
            if not c: break
            h.update(c); left -= len(c)
    return h.hexdigest()


def main(argv=None):
    global STEP
    try: sys.stdout.reconfigure(errors="backslashreplace")
    except Exception: pass
    ap = _Parser(description=__doc__)
    ap.add_argument("--workdir", default=str(SCRATCH / "run1"),
                    help="scratch workdir (default tmp/phase-rehearse1/run1)")
    a = ap.parse_args(argv)
    try:
        workdir = Path(a.workdir).expanduser().resolve()
    except Exception as e:
        print(f"REHEARSAL-FAIL step0 rc=1 workdir refused: {a.workdir!r} ({e})")
        return 1
    # Refusal BEFORE any creation: '/', ROOT/out/**, or outside scratch tree.
    # Line-break chars in the resolved path would let a path print forge a
    # col0 REHEARSAL-PASS line; refuse them (repr in the refuse line escapes).
    bad_break = any(c in "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029" for c in str(workdir))
    out_root = (ROOT / "out").resolve()
    try: inside = workdir.is_relative_to(SCRATCH)
    except AttributeError: inside = str(workdir).startswith(str(SCRATCH) + "/") or workdir == SCRATCH
    if bad_break or workdir == Path("/") or workdir == out_root or out_root in workdir.parents or not inside:
        print(f"REHEARSAL-FAIL step0 rc=1 workdir refused: {workdir!r} "
              f"(rule: must be under {SCRATCH}, never '/' or ROOT/out/)")
        return 1
    sentinels = {}
    try:
        workdir.mkdir(parents=True, exist_ok=True)
        image, pe_image, iso = workdir / "disk.img", workdir / "pe-synth.bin", workdir / "synth.iso"
        dep = load_deploy()
        # STEP1: synthetic GPT via make-gpt.py subprocess. 1024MiB/128MiB ESP:
        # ESP [34,262177], Windows/userdata [262178,2097117].
        STEP = 1
        if os.path.lexists(image):
            _res = image.resolve()
            if image.is_symlink() and not (str(_res).startswith(str(workdir) + "/") or _res == workdir):
                fail(f"image symlink escapes workdir: {image!r}")
            try: _nl = image.stat().st_nlink
            except OSError: _nl = 1
            if _nl > 1:
                fail(f"image has {_nl} links (inode shared beyond this file): {image!r}")
        if image.exists():
            print(f"INFO image exists, not rebuilding: {image} (deploy step will judge it)")
        else:
            run([sys.executable, SCRIPTS / "make-gpt.py", image, "--size-mib", "1024", "--esp-mib", "128"])
            rename_windows_userdata(image)
            marks = {"esp": 34 * SECTOR, "userdata_first": 262178 * SECTOR,
                     "before_slice": 458786 * SECTOR - SECTOR,
                     "after_write": 458786 * SECTOR + PE_IMAGE_BYTES,
                     "pe_tail": 2097117 * SECTOR}
            with open(image, "r+b") as f:
                for k, off in marks.items():
                    v = (f"REHEARSE1-SENTINEL-{k}\x00").encode().ljust(32, b"\x00")[:32]
                    f.seek(off); f.write(v); sentinels[k] = (off, v)
        passed(f"image={image}")

        # STEP2: deploy pe partition (shrink 1638332 sectors = 838825984 B).
        STEP = 2
        _bak0 = Path(str(image) + ".bak-gpt")
        if os.path.lexists(_bak0):
            _bres = _bak0.resolve()
            if _bak0.is_symlink() and not (str(_bres).startswith(str(workdir) + "/") or _bres == workdir):
                fail(f"GPT backup symlink escapes workdir: {_bak0!r}")
            try: _bnl = _bak0.stat().st_nlink
            except OSError: _bnl = 1
            if _bnl > 1:
                fail(f"GPT backup has {_bnl} links (inode shared beyond this file): {_bak0!r}")
        run([sys.executable, SCRIPTS / "deploy-winpe-pe.py", image, "--execute"])
        bak = Path(str(image) + ".bak-gpt")
        if not bak.is_file() or bak.stat().st_size == 0:
            fail(f"GPT backup not written: {bak}")
        passed(f"pe created, backup={bak} size={bak.stat().st_size}")

        # STEP3: deterministic synthetic pe-image (65536 B), push slice-only.
        STEP = 3
        if not pe_image.exists():
            pat = b"REHEARSE1-SYNTHETIC-PE\x00"
            pe_image.write_bytes((pat * (PE_IMAGE_BYTES // len(pat) + 1))[:PE_IMAGE_BYTES])
            with open(image, "r+b") as f:  # seed sentinels if step1 skipped them
                for k, off in {"before_slice": 458786 * SECTOR - SECTOR,
                               "after_write": 458786 * SECTOR + PE_IMAGE_BYTES}.items():
                    if k not in sentinels:
                        f.seek(off); v = f.read(32); sentinels[k] = (off, v)
        run([sys.executable, SCRIPTS / "push-winpe-contents.py", image,
             "--pe-image", pe_image, "--execute"])
        pe_off = 458786 * SECTOR
        if sha256_slice(image, pe_off, PE_IMAGE_BYTES) != sha256_slice(pe_image, 0, PE_IMAGE_BYTES):
            fail("slice sha256 != pe-image sha256 after push")
        passed(f"slice sha256 match bytes={PE_IMAGE_BYTES} offset={pe_off}")

        # STEP4: re-parse GPT (reuse deploy parser), final table + sentinels.
        STEP = 4
        with open(image, "rb") as f:
            g = dep.load_gpt(f, image.stat().st_size)
        parts = {e["name"].lower(): e for e in g["entries"] if e}
        canon = []
        for e in sorted((e for e in g["entries"] if e), key=lambda x: x["idx"]):
            print(f"ENTRY idx={e['idx']} name={e['name'].encode('unicode_escape', 'backslashreplace').decode('ascii', 'backslashreplace')} first={e['first']} last={e['last']} "
                  f"sectors={e['last'] - e['first'] + 1}")
            canon.append(f"{e['idx']}:{e['name']}:{e['first']}:{e['last']}")
        for name, (idx, first, last) in EXPECTED.items():
            e = parts.get(name)
            if not e or (e["idx"], e["first"], e["last"]) != (idx, first, last):
                fail(f"final entry {name}={e} expected idx={idx} [{first},{last}]")
        h = hashlib.sha256(("\n".join(canon) + "\n").encode()).hexdigest()
        print(f"ENTRYTABLE-HASH sha256={h}")
        with open(image, "rb") as f:
            for k, (off, v) in sentinels.items():
                f.seek(off)
                if f.read(len(v)) != v: fail(f"sentinel {k} changed at offset {off}")
        passed(f"entries match expected, sentinels={len(sentinels)} unchanged")

        # STEP5: production plan, dry-run only, synthetic sparse ISO >= floor.
        STEP = 5
        if not iso.exists():
            with open(iso, "wb") as f: f.truncate(MIN_ISO_BYTES)
        prod_out = workdir / "prod.img"
        run([sys.executable, SCRIPTS / "make-production-image.py", "--iso", iso,
             "--out", prod_out, "--dry-run"])
        if prod_out.exists(): fail(f"dry-run wrote output: {prod_out}")
        passed(f"plan rc0 ISO={MIN_ISO_BYTES} B (floor PRODIMG1)")

        print("REHEARSAL-PASS steps=5")
        return 0
    except Fail as e:
        print(f"REHEARSAL-FAIL step{e.step} rc={e.rc} {e.msg}")
        return 1
    except Exception as e:
        print(f"REHEARSAL-FAIL step{STEP} rc=1 clean error (no traceback): {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
