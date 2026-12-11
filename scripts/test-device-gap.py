#!/usr/bin/env python3
"""Device-gap harness: re-parse A71 DSLs, compare vs fixture sister sets
(surya/a52q @ d95abf4) and vs acpi/DEVICE-GAP-AUDIT.md classification table.
Stdlib only. Standalone: needs only acpi/DEVICE-GAP-AUDIT.md,
acpi/devicegap-fixture.json, acpi/perfect2/a71-perfect2.dsl,
acpi/merged2/a71-merged2.dsl. Usage: test-device-gap.py [audit.md]
Exit 0 = PASS, 1 = FAIL."""
import json, pathlib, re, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "acpi/DEVICE-GAP-AUDIT.md"
FIXTURE = ROOT / "acpi/devicegap-fixture.json"
DSLS = [ROOT / "acpi/perfect2/a71-perfect2.dsl", ROOT / "acpi/merged2/a71-merged2.dsl"]
COMMIT = "d95abf48088db3ee186d9c218d924fdfecd0673d"
CLASSES = {"A71-HARDWARE-ABSENT", "A71-PRESENT-MISSING-ACPI", "DEFERRED-BY-DESIGN", "UNKNOWN"}
failures = []

def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        failures.append(msg)
    return cond

def strip_comments(text):
    out, i, state = [], 0, None
    while i < len(text):
        c = text[i]; nxt = text[i+1] if i + 1 < len(text) else ""
        if state == "str":
            out.append(c)
            if c == "\\" and nxt: out.append(nxt); i += 2; continue
            if c == '"': state = None
            i += 1
        elif state == "line":
            if c == "\n": out.append(c); state = None
            i += 1
        elif state == "block":
            if c == "*" and nxt == "/": state = None; i += 2
            else:
                if c == "\n": out.append(c)
                i += 1
        else:
            if c == '"': state = "str"; out.append(c); i += 1
            elif c == "/" and nxt == "/": state = "line"; i += 2
            elif c == "/" and nxt == "*": state = "block"; i += 2
            else: out.append(c); i += 1
    return "".join(out)

def parse_devices(path):
    text = strip_comments(pathlib.Path(path).read_text(errors="ignore"))
    devices = []
    def find_block(s, e):
        depth, i, instr = 0, s, False
        while i < e:
            c = text[i]
            if instr:
                if c == "\\": i += 2; continue
                if c == '"': instr = False
            else:
                if c == '"': instr = True
                elif c == "{": depth += 1
                elif c == "}":
                    depth -= 1
                    if depth == 0: return i
            i += 1
        return e - 1
    def hid_of(body):
        hid = None; cid = []; uid = None
        m = re.search(r'Name\s*\(\s*_HID\s*,\s*"([^"]*)"', body)
        if m: hid = m.group(1)
        nm = re.search(r'Name\s*\(\s*_CID\b', body)
        if nm:
            openp = body.find('(', nm.start()); depth, j = 0, openp
            while j < len(body):
                if body[j] == '(': depth += 1
                elif body[j] == ')':
                    depth -= 1
                    if depth == 0: break
                j += 1
            cid = re.findall(r'"([^"]*)"', body[openp:j])
        um = re.search(r'Name\s*\(\s*_UID\s*,\s*([^)]+)\)', body)
        if um: uid = um.group(1).strip()
        return hid, cid, uid
    def split_path(arg):
        arg = arg.strip().lstrip("\\")
        return [x for x in arg.split(".") if x]
    def parse_range(s, e, base):
        i = s
        while i < e:
            m = re.search(r'\b(Device|ThermalZone|Processor|Scope)\s*\(', text[i:e])
            if not m: break
            kind = m.group(1); start = i + m.start(); paren = text.find('(', start)
            depth, j, instr = 0, paren, False
            while j < e:
                c = text[j]
                if instr:
                    if c == "\\": j += 2; continue
                    if c == '"': instr = False
                else:
                    if c == '"': instr = True
                    elif c == "(": depth += 1
                    elif c == ")":
                        depth -= 1
                        if depth == 0: break
                j += 1
            arg = text[paren+1:j].strip()
            brace = text.find('{', j, e)
            if brace == -1: break
            close = find_block(brace, e)
            body = text[brace+1:close]
            ln = text.count("\n", 0, start) + 1
            if kind == "Scope":
                parse_range(brace + 1, close, split_path(arg))
            else:
                name = arg.split()[0].strip() if arg else "?"
                full = "\\" + ".".join(base + [name])
                hid, cid, uid = hid_of(body)
                devices.append({"path": full, "name": name, "kind": kind,
                                "hid": hid, "cid": cid, "uid": uid, "line": ln})
                parse_range(brace + 1, close, base + [name])
            i = close + 1
    parse_range(0, len(text), [])
    return devices

def section(md, start, end):
    a = md.find(start); b = md.find(end)
    if a == -1 or b == -1 or b < a: return None
    return md[a:b]

def main():
    check(AUDIT.exists(), f"audit exists: {AUDIT}")
    check(FIXTURE.exists(), f"fixture exists: {FIXTURE}")
    if failures: return finish()
    md = AUDIT.read_text(errors="ignore")
    fx = json.loads(FIXTURE.read_text())
    check(fx.get("source", {}).get("commit") == COMMIT, f"fixture commit == {COMMIT[:12]}")
    surya = fx.get("surya", []); a52q = fx.get("a52q", [])
    check(len(surya) == 135, f"fixture surya count == 135 (got {len(surya)})")
    check(len(a52q) == 139, f"fixture a52q count == 139 (got {len(a52q)})")
    S = {x["path"] for x in surya}; A = {x["path"] for x in a52q}
    check(len(S & A) == 126, f"sister intersection == 126 (got {len(S & A)})")

    a71 = set()
    for p in DSLS:
        devs = parse_devices(p)
        print(f"INFO parsed {p.relative_to(ROOT)}: {len(devs)} devices")
        a71 |= {x["path"] for x in devs}
    check(len(a71) == 60, f"A71 union (perfect2+merged2) == 60 (got {len(a71)})")
    computed = (S & A) - a71
    check(len(computed) == 79, f"computed sister-only == 79 (got {len(computed)})")

    sec = section(md, "<!-- classification-table-start -->", "<!-- classification-table-end -->")
    check(sec is not None, "classification table markers present")
    rows = {}
    if sec:
        for line in sec.splitlines():
            m = re.match(r"\|\s*(\\_SB[\w.]*)\s*\|\s*([A-Z0-9\-]+)\s*\|", line)
            if m and m.group(2) in CLASSES:
                if m.group(1) in rows:
                    check(False, f"duplicate audit row {m.group(1)}")
                rows[m.group(1)] = (m.group(2), line)
    check(set(rows) == computed,
          f"audit classified set == computed sister-only (audit {len(rows)}, computed {len(computed)}); "
          f"missing-in-audit={sorted(computed - set(rows))[:5]} extra-in-audit={sorted(set(rows) - computed)[:5]}")
    cnt = Counter(c for c, _ in rows.values())
    print(f"INFO class counts: {dict(cnt)}")
    check(sum(cnt.values()) == 79, "class counts sum to 79")
    dt_re = re.compile(r"(sm7150|sdmmagpie[\w-]*)\.dtsi?:\d+|sm7150-samsung-a71\.dts:\d+|sm7150-sec-a71-eur-overlay-r07\.dts:\d+")
    inf_re = re.compile(r"[\w\-]+\.inf")
    bad = [p for p, (c, line) in sorted(rows.items()) if c == "A71-PRESENT-MISSING-ACPI"
           and not (dt_re.search(line) and inf_re.search(line))]
    check(not bad, f"every PRESENT-MISSING row has DT file:line + INF citation (bad={bad})")

    sec2 = section(md, "<!-- a71only-start -->", "<!-- a71only-end -->")
    check(sec2 is not None, "A71-only sanity markers present")
    only = set()
    if sec2:
        for line in sec2.splitlines():
            m = re.match(r"\|\s*(\\_SB[\w.]*)\s*\|", line)
            if m: only.add(m.group(1))
    expect_only = a71 - (S | A)
    check(only == expect_only,
          f"A71-only list both-ways == union-minus-sisters (audit {len(only)}, expect {len(expect_only)}); "
          f"missing={sorted(expect_only - only)[:5]} extra={sorted(only - expect_only)[:5]}")
    return finish()

def finish():
    if failures:
        print(f"RESULT FAIL ({len(failures)} failures): {failures}")
        return 1
    print("RESULT PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
