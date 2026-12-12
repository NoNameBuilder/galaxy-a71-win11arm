#!/usr/bin/env python3
"""WIFI5CTX1 harness: live re-extract bdwlan30 window from qcwlan7150.sys.
Stdlib only. --seed flips audit token in tmp copy -> must FAIL rc1.
Scratch tmp/phase-wifi5ctx1/ removed on exit in all modes."""
import hashlib, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BIN = ROOT / "vendor/drivers/Drivers/WLAN/qcwlan7150.sys"
AUDIT = ROOT / "WIFI5CTX1-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-wifi5ctx1"
SHA = "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16"
SIZE = 2604808
TARGET = r"\SystemRoot\System32\DRIVERS\bdwlan30.bin"
START, SUB = 0x1F7908, 0x1F7925

PREV = [
    (0x1F7758, "%s: no firmware file defined"),
    (0x1F7778, "%s: Firmware file %wZ"),
    (0x1F7790, "%s: no Patch file defined"),
    (0x1F77B0, "%s: Configured board data file %s"),
    (0x1F77D8, "%s: Cached board data file found! Buffer = %p, Len = %d"),
    (0x1F7818, "%s: no Board data file defined"),
    (0x1F7838, "BoarddataFileName registry exist failed,  get from DPP"),
    (0x1F7870, r"\SystemRoot\System32\drivers\qca61x4.bin"),
    (0x1F78A0, r"\SystemRoot\System32\drivers\fakeBoardData_AR6320.bin"),
    (0x1F78D8, r"\SystemRoot\System32\DRIVERS\qwlan30.bin"),
]
NEXT = [
    (0x1F7938, "%s: Eeprom memory allocation failed"),
    (0x1F7960, "%s: BMI operation failed: %d"),
    (0x1F7980, "Board extended Data download address: 0x%x"),
    (0x1F79B0, "%s: file size error!"),
    (0x1F79C8, "%s: one binary magic num is error: %d"),
    (0x1F79F0, "%s: one binary first tag offset is error: %d"),
    (0x1F7A20, "%s: bin id: %X, bin len: %X, next tag offset: %X"),
    (0x1F7A60, "%s: tag offset is error: bin id: %d, bin len: %d, tag offset: %d "),
    (0x1F7AA8, "fw sign is true."),
    (0x1F7AC0, "fw sign is false."),
]
WINDOW = [PREV[4], PREV[5], PREV[6], PREV[7], PREV[8], PREV[9],
          (START, TARGET)] + NEXT[:6]

TOKENS = ["WIFI5CTX-PATHSPEC-NAMED", "0x1f7908", "0x1f7925", "0x1f78d8",
          TARGET, SHA, "2604808", "[0x1f7808, 0x1f7a08)",
          "BoarddataFileName", "WLANMDSP"]


def check_audit(path):
    txt = path.read_text(encoding="utf-8")
    for tok in TOKENS:
        assert tok in txt, f"audit token missing: {tok!r} in {path}"


def main():
    seed = "--seed" in sys.argv
    try:
        data = BIN.read_bytes()
        assert len(data) == SIZE, len(data)
        assert hashlib.sha256(data).hexdigest() == SHA
        assert [m.start() for m in re.finditer(b"bdwlan30", data, re.I)] == [SUB]
        assert not re.search(rb"(?:b\x00d\x00w\x00l\x00a\x00n\x003\x000\x00)", data, re.I)
        tb = TARGET.encode()
        assert data[START:START + len(tb)] == tb
        assert data[START - 1] == 0 and data[START + len(tb)] == 0
        assert data.lower().count(b"wlanmdsp") == 0
        assert not re.search(rb"(?:w\x00l\x00a\x00n\x00m\x00d\x00s\x00p\x00)", data, re.I)

        ascii_s = [(m.start(), m.group().decode())
                   for m in re.finditer(rb"[\x20-\x7e]{4,}", data)]
        utf16_s = [(m.start(), m.group().decode("utf-16le"))
                   for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)]
        u16 = {o for o, _ in utf16_s}
        merged = sorted(ascii_s + utf16_s)
        idx = [i for i, (o, t) in enumerate(merged) if t == TARGET]
        assert idx == [16085], idx
        i = idx[0]
        assert merged[i - 10:i] == PREV, merged[i - 10:i]
        assert merged[i + 1:i + 11] == NEXT, merged[i + 1:i + 11]
        lo, hi = START - 256, START + 256
        win = [(o, t) for o, t in merged
               if o < hi and o + (len(t) * 2 if o in u16 else len(t)) > lo]
        assert win == WINDOW, win

        audit = AUDIT
        if seed:
            SCRATCH.mkdir(parents=True, exist_ok=True)
            copy = SCRATCH / "WIFI5CTX1-AUDIT-seed.md"
            copy.write_text(AUDIT.read_text(encoding="utf-8")
                            .replace("0x1f7908", "0x1f7909"), encoding="utf-8")
            audit = copy
        check_audit(audit)
        print(f"PASS size={SIZE} sha256={SHA[:12]}.. string@{hex(START)} "
              f"substr@{hex(SUB)} window_runs={len(win)} prev=10 next=10 "
              f"wlanmdsp=0/0 audit_tokens=ok seed={seed}")
        return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
