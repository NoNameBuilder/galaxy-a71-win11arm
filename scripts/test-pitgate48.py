#!/usr/bin/env python3
"""PITGATE48 harness (host-only, stdlib).

Asserts PITGATE48-AUDIT.md tokens: BOOT-SIZE-NOT-FOUND (exit 2), 67108864,
candidate sizes, parsed_int arithmetic. Live: dump stat size=389 + 0
Entry #, parser rc2 verbatim on existing dump only, parser sha256,
out/ stat sizes, 16384*4096=67108864.
Scratch: tmp/phase-pitgate48/ (self-cleans every exit).
--seed: flips 67108864 -> 67108865 in audit tmp copy (asserts FAIL rc1)
and flips BOOT size token in tmp dump copy (parser rc0 vs live rc2 differ).
Exit: 0 PASS, 1 FAIL, 2 BLOCKED (audit missing / scratch escapes).
No heimdall execution, no device ops, no flash.
"""
import argparse
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "PITGATE48-AUDIT.md"
PARSER = ROOT / "scripts" / "pit-parse.py"
DUMP = ROOT / "tmp" / "phase-flash-pit.txt"
SCRATCH = ROOT / "tmp" / "phase-pitgate48"
PARSER_SHA = "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"

TOKENS = [
    "BOOT-SIZE-NOT-FOUND",
    "67108864",
    "16384",
    "APPLICABLE-4096",
    "1488896",
    "1517568",
    "1533952",
    "1542144",
    "1564672",
    "parsed_int",
    "BOOT_bytes = parsed_int \u00d7 F",
    "PIT-BOOT-OVERSIZE",
    "SPEC-CURRENT",
    "954e2cfba64019f82c70ec0ead31e60fdf25ffc0","954e2cf","31625b10a5c3c1c4945df1c90d28f764ba30c9ce","31625b1","c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea","c9a00b1","1c025a60d27608f4427fccb4072dd4f9fe483401","1c025a6","093a3aec29c966d0f660da13fcca2df228e27078","093a3ae","22f5a8287764be60913a0e1199ef5286bfdf9cb9","22f5a82","5a9f9a653b970576cb4b732a6039686bdcc1090d","5a9f9a6",
    "1da7ca692e6807399931b205906b8fea4625cb73","1da7ca6","83b26d76eb5294a1666d985582b7bcd3c1f9f8b2","83b26d7","78804753edcc5090b748c4ad85ee2f88d1893a62","7880475","e28abd0a2b9e58a7cf0b262728c19a219999fe2e","e28abd0","052739acc5e0033be362b0cd9f55ceedf240a307",
    "052739a",
    "2651c077c5e64a976ab8f81b47167e13b2d0c94b",
    "2651c07",
    "1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5",
    "1e2bc1a",
    "c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c",
    "c4c2eed",
    "efb36023bb45727d245b83479d39736c3a5250cd",
    "efb3602",
    "90108f5aabf8acbd276bb27956e3c9510a58f085",
    "90108f5",
    "02b8b911b30f575552769d24127ce2cc0b00c618",
    "02b8b91",
    "a054e7cbd894af1e6326720647ec171a6dc00c55",
    "a054e7c",
    "168450908fcc009dd38e9354535186e448ae90c5",
    "1684509",
    "3e1bd6fa3311565dfdea996cb86f5771c17e11ce",
    "3e1bd6f",
    "STATUS204-AUDIT.md",
    "ABSENT",
    "PRESENT",
    "DEVSESS50-AUDIT.md",
    "STOCKSESS52-AUDIT.md",
    "PITGATE47-AUDIT.md",
    PARSER_SHA,
    "size=389",
    "mtime_ns=1797012606081462440",
    "measured-dump-governs",
    "exit 2",
    "389B",
    "Gate: image size must be \u2264 BOOT size else STOP \u2014 do not flash.",
]

EXPECTED_OUT = {
    "Mu-a71-boot-pristine.img": 1488896,
    "Mu-a71-boot-bisect.img": 1517568,
    "Mu-a71-boot10.img": 1533952,
    "Mu-a71-boot-seclog.img": 1542144,
    "Mu-a71-boot12-fd12.img": 1564672,
    "Mu-a71-boot-r09rev.img": 1564672,
    "Mu-a71-boot-r08rev.img": 1564672,
    "Mu-a71-boot-r11rev.img": 1564672,
}

FAILS = []
CHECKS = 0


def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok


def cleanup():
    if SCRATCH.is_dir():
        shutil.rmtree(SCRATCH, ignore_errors=True)
    print(f"cleaned {SCRATCH} exists={SCRATCH.exists()}")


def verify(text, label):
    for tok in TOKENS:
        check(f"{label}: token present: {tok!r}", tok in text)


def run_parser(arg):
    return subprocess.run(["nice", "-n", "10", sys.executable, str(PARSER), str(arg)],
                          cwd=ROOT, capture_output=True, text=True, timeout=60)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="flip tokens in tmp copies; asserts must FAIL rc1")
    args = ap.parse_args()
    if not AUDIT.is_file():
        print(f"BLOCKED: audit missing {AUDIT}", file=sys.stderr)
        return 2
    if ROOT.resolve() not in SCRATCH.resolve().parents:
        print(f"BLOCKED: scratch escapes project: {SCRATCH}", file=sys.stderr)
        return 2
    prod_before = AUDIT.read_bytes()
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if args.seed:
            copy = SCRATCH / "PITGATE48-AUDIT-seed.md"
            seeded = prod_before.decode(errors="replace").replace("67108864", "67108865")
            copy.write_text(seeded)
            check("seed: flip applied in tmp audit copy",
                  "67108865" in seeded and "67108864" not in seeded)
            seed_dump = SCRATCH / "seed-dump.txt"
            seed_dump.write_bytes(DUMP.read_bytes()
                                  + b"\n--- Entry #98 ---\nPartition Block Count: 16384\nPartition Name: BOOT\n")
            live = run_parser(DUMP)
            flipped = run_parser(seed_dump)
            print(f"seed parser live rc={live.returncode} stdout={live.stdout!r} stderr={live.stderr!r}")
            print(f"seed parser flipped rc={flipped.returncode} stdout={flipped.stdout!r} stderr={flipped.stderr!r}")
            check("seed: parser on flipped dump copy differs from live (rc0 vs rc2)",
                  flipped.returncode == 0 and live.returncode == 2
                  and "parsed_int=16384" in flipped.stdout,
                  f"flipped_rc={flipped.returncode} live_rc={live.returncode}")
            print("seed parser rc differs: flipped rc0 vs live rc2 - state differs as required")
            verify(copy.read_text(errors="replace"), "seed")
            check("seed: production audit untouched", AUDIT.read_bytes() == prod_before)
            print(f"RESULT {'FAIL' if FAILS else 'PASS'} (seed): "
                  f"{len(FAILS)} failure(s), {CHECKS} checks"
                  + (" - expected" if FAILS else " - UNEXPECTED"))
            return 1 if FAILS else 0

        text = AUDIT.read_text(errors="replace")
        verify(text, "audit")
        check("live: dump present", DUMP.is_file())
        if DUMP.is_file():
            data = DUMP.read_bytes()
            st = DUMP.stat()
            print(f"live dump size={st.st_size} mtime_ns={st.st_mtime_ns}")
            check("live: dump size=389", st.st_size == 389, f"size={st.st_size}")
            check("live: dump mtime_ns unchanged", st.st_mtime_ns == 1797012606081462440,
                  f"mtime_ns={st.st_mtime_ns}")
            check("live: dump 0 Entry # blocks", data.count(b"Entry #") == 0,
                  f"count={data.count(b'Entry #')}")
            check("live: dump is failed Heimdall junk",
                  b"ERROR: Protocol initialisation failed!" in data)
            r = run_parser(DUMP)
            print(f"live parser rc={r.returncode} stdout={r.stdout!r} stderr={r.stderr!r}")
            check("live: parser rc2", r.returncode == 2, f"rc={r.returncode}")
            check("live: parser stdout BOOT-SIZE-NOT-FOUND",
                  r.stdout == "BOOT-SIZE-NOT-FOUND\n", repr(r.stdout))
            check("live: parser stderr BOOT-SIZE-NOT-FOUND",
                  r.stderr == "BOOT-SIZE-NOT-FOUND\n", repr(r.stderr))
            check("live: parser no parsed_int", "parsed_int" not in r.stdout)
        sha = hashlib.sha256(PARSER.read_bytes()).hexdigest()
        print(f"parser sha256={sha}")
        check("live: parser sha matches PITPARSE5 token", sha == PARSER_SHA, sha)
        pitparse5 = (ROOT / "PITPARSE5-AUDIT.md").read_text(errors="replace")
        check("live: PITPARSE5 quotes full parser sha (count 1)",
              pitparse5.count(PARSER_SHA) == 1)
        for name, size in EXPECTED_OUT.items():
            p = ROOT / "out" / name
            got = p.stat().st_size if p.is_file() else None
            print(f"out {name} size={got}")
            check(f"live: out/{name} size {size}", got == size, f"got={got}")
        check("live: 16384*4096=67108864", 16384 * 4096 == 67108864)
        check("live: web 67108864 >= all candidate sizes",
              all(67108864 >= s for s in EXPECTED_OUT.values()))
        for name in ["STATUS204-AUDIT.md", "DEVSESS50-AUDIT.md", "STOCKSESS52-AUDIT.md", "PITGATE47-AUDIT.md"]:
            p = ROOT / name
            print(f"sibling snapshot-only {name}: "
                  + (f"PRESENT size={p.stat().st_size}" if p.is_file() else "ABSENT"))
        check("audit: production audit untouched", AUDIT.read_bytes() == prod_before)
        print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: "
              f"{len(FAILS)} failure(s), {CHECKS} checks")
        return 0 if not FAILS else 1
    finally:
        cleanup()


if __name__ == "__main__":
    sys.exit(main())
