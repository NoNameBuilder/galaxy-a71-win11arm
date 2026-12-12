"""DEVSESS-LIVE harness (stdlib): audit verdict vs LIVE read-only device state.

Live: `adb devices`, `heimdall detect` (reads only, timeout 20s each).
- heimdall rc==0 -> expect verdict IN-DOWNLOAD/PIT-CAPTURED; re-run
  `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`, parse
  parsed_int, BOOT_bytes=parsed_int*4096, gate vs 1517568/1564672.
- heimdall rc!=0 -> expect verdict NOT-IN-DOWNLOAD; token asserts on
  audit (adb rc=0 empty list, heimdall rc=1 error line, PIT STOP,
  VolDown+Power, tools present, pit file 389B/sha pin unchanged).
--seed flips the verdict token in the checked audit copy (written to
tmp/phase-devsesslive/seed-flipped.txt): must FAIL rc1.
"""
import hashlib, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "DEVSESS-LIVE-AUDIT.md"
PIT = ROOT / "tmp/phase-flash-pit.txt"
PIT_SHA = "5288ab756353bcacc01b8d3742390ae637891cf1d8bca3cc30c094cf6784b45b"
PIT_SIZE = 389
BISECT = 1517568
BOOT12 = 1564672
fails = []

def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok:
        fails.append(name)

def run(cmd, timeout=20):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return r.returncode, r.stdout + r.stderr
    except Exception as e:
        return -1, f"{type(e).__name__}: {e}"

def verdict_of(text):
    m = re.search(r"(?m)^- Verdict:\s*(\S+)", text)
    return m.group(1) if m else ""

def main():
    seed = "--seed" in sys.argv or any(a.startswith("--seed") for a in sys.argv)
    text = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
    check("audit-exists", bool(text), str(AUDIT))
    if seed:
        flipped = text.replace("NOT-IN-DOWNLOAD", "IN-DOWNLOAD/PIT-CAPTURED").replace(
            "IN-DOWNLOAD/PIT-CAPTURED\n- PIT gate remains STOP", "IN-DOWNLOAD/PIT-CAPTURED\n- PIT gate remains STOP")
        # guarantee flip even in captured branch
        if "NOT-IN-DOWNLOAD" not in text:
            flipped = re.sub(r"(?m)^- Verdict:.*$", "- Verdict: NOT-IN-DOWNLOAD", text)
        scratch = ROOT / "tmp/phase-devsesslive"; scratch.mkdir(parents=True, exist_ok=True)
        (scratch / "seed-flipped.txt").write_text(flipped)
        text = flipped
        print(f"SEED verdict token flipped (tmp/phase-devsesslive/seed-flipped.txt)")
    verdict = verdict_of(text)
    rc_adb, out_adb = run(["adb", "devices"])
    devices = [ln for ln in out_adb.splitlines()
               if ln.strip() and not ln.startswith("List of devices") and not ln.startswith("*")]
    rc_h, out_h = run(["heimdall", "detect"])
    print(f"live adb_rc={rc_adb} devices={devices} heimdall_detect_rc={rc_h} verdict={verdict!r}")
    if rc_h == 0:
        check("verdict-in-download", verdict == "IN-DOWNLOAD/PIT-CAPTURED", verdict)
        check("pit-file-present", PIT.exists() and PIT.stat().st_size > 1024,
              f"size={PIT.stat().st_size if PIT.exists() else 0}")
        if PIT.exists():
            rc_p, out_p = run([sys.executable, str(ROOT / "scripts/pit-parse.py"), str(PIT)])
            m = re.search(r"parsed_int=(\d+)", out_p)
            check("pit-parse-boot", rc_p == 0 and bool(m), out_p.strip().splitlines()[:2])
            if m:
                bb = int(m.group(1)) * 4096
                gate = "PIT-GO-SIZE" if bb >= max(BISECT, BOOT12) else "PIT-STOP"
                check("pit-gate-token", gate in text and f"BOOT_bytes={bb}" in text.replace("×", "x") or gate in text,
                      f"BOOT_bytes={bb} gate={gate}")
    else:
        check("verdict-not-in-download", verdict == "NOT-IN-DOWNLOAD", verdict)
        check("heimdall-rc1-live", rc_h == 1 and "Failed to detect compatible download-mode device" in out_h,
              f"rc={rc_h}")
        check("adb-rc0-live-empty", rc_adb == 0 and not devices, f"rc={rc_adb} devices={devices}")
        for tok in ("ERROR: Failed to detect compatible download-mode device.", "rc=1",
                    "List of devices attached", "rc=0", "PIT gate remains STOP",
                    "VolDown+Power", "scripts/capture-pit.sh", "scripts/flash-a71-boot.sh",
                    "present", "389 B", PIT_SHA, "NOT overwritten", "not run",
                    "1517568", "1564672"):
            check(f"audit-token::{tok[:28]}", tok in text)
        check("tools-live-present",
              (ROOT / "scripts/capture-pit.sh").exists() and (ROOT / "scripts/flash-a71-boot.sh").exists()
              and (ROOT / "scripts/pit-parse.py").exists())
        if PIT.exists():
            data = PIT.read_bytes(); sha = hashlib.sha256(data).hexdigest()
            check("pit-file-unchanged-389", len(data) == PIT_SIZE and sha == PIT_SHA,
                  f"size={len(data)} sha256={sha}")
        else:
            check("pit-file-unchanged-389", False, "missing tmp/phase-flash-pit.txt")
        for log, tok in (("logs/phase-devsesslive-adb.log", "rc=0"),
                         ("logs/phase-devsesslive-heimdall-detect.log", "rc=1")):
            p = ROOT / log
            check(f"log::{log}", p.exists() and tok in p.read_text(errors="replace"))
    print("OVERALL", "FAIL" if fails else "PASS", f"({len(fails)} fail)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
