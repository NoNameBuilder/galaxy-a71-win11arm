#!/usr/bin/env python3
"""SUITERUN3 meta-harness (stdlib only). Live mode parses the retained
report tmp/phase-suiterun3/full-report.json, reconciles totals, and
checks skip-runnable / skipped-snapshot / fail_real tokens against
SUITERUN3-AUDIT.md. fail_real token checked live is the on-disk
(suite-report.py at delivery) postfix token; the audit's launch-class
(81ce) SUITERUN3-FAIL-REAL=118 token is checked present + internally
consistent (count == names). --seed flips the postfix token in a tmp
copy under tmp/phase-suiterun3/ -> validation must FAIL rc1
(expected); the copy is removed. Does NOT rerun the suite.
Exit 0 PASS, 1 FAIL.
"""
import importlib.util
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPORT = ROOT / "tmp" / "phase-suiterun3" / "full-report.json"
AUDIT = ROOT / "SUITERUN3-AUDIT.md"
REPORTER = ROOT / "scripts" / "suite-report.py"
SCRATCH = ROOT / "tmp" / "phase-suiterun3"


def load_reporter():
    spec = importlib.util.spec_from_file_location("suite_report", REPORTER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def tokens_for(data):
    mod = load_reporter()
    counts, fail_real, timeout_real, clusters = mod.classify(data["results"])
    names = sorted(r["name"] for r in fail_real)
    token = ("SUITERUN3-FAIL-REAL-POSTFIX=%d:%s"
             % (len(names), ",".join(names) if names else "NONE"))
    ttoken = ("SUITERUN3-TIMEOUT-REAL-POSTFIX=%d:%s"
              % (len(timeout_real),
                 ",".join(sorted(r["name"] for r in timeout_real))
                 if timeout_real else "NONE"))
    summary = data.get("summary") or {}
    skip_tok = "SUITERUN3-SKIP-RUNNABLE=%s" % summary.get("RUN")
    snap_tok = ("SUITERUN3-SKIPPED-SNAPSHOT=%d"
                % len(data.get("skipped_snapshot") or []))
    return token, ttoken, skip_tok, snap_tok, counts, clusters


def validate(data, audit_text):
    fails = []
    try:
        token, ttoken, skip_tok, snap_tok, counts, _cl = tokens_for(data)
    except Exception as e:
        return [f"classify failed: {e}"]
    for tok in (token, ttoken, skip_tok, snap_tok):
        if tok not in audit_text:
            fails.append(f"audit missing token {tok[:80]}")
    m = re.search(r"^SUITERUN3-FAIL-REAL=(\d+):(\S+)$", audit_text, re.M)
    if not m:
        fails.append("audit missing launch SUITERUN3-FAIL-REAL token")
    elif int(m.group(1)) != len(m.group(2).split(",")):
        fails.append("launch fail_real token count != names in token")
    elif int(m.group(1)) != 118:
        fails.append(f"launch fail_real count {m.group(1)} != 118")
    results = data["results"]
    c = Counter(r["status"] for r in results)
    summary = data.get("summary") or {}
    if data.get("complete") is not True:
        fails.append("report complete != true")
    if data.get("skip_snapshot") is not True:
        fails.append("report skip_snapshot != true")
    if data.get("timeout_s") != 60:
        fails.append(f"timeout_s={data.get('timeout_s')} != 60")
    if c["PASS"] + c["FAIL"] + c["TIMEOUT"] != len(results):
        fails.append("PASS+FAIL+TIMEOUT != len(results)")
    for k in ("PASS", "FAIL", "TIMEOUT"):
        if summary.get(k) != c[k]:
            fails.append(f"summary {k}={summary.get(k)} != counted {c[k]}")
    if summary.get("RUN") != len(results):
        fails.append(f"summary RUN={summary.get('RUN')} != {len(results)}")
    if summary.get("DISCOVERED") != data.get("discovered"):
        fails.append("summary DISCOVERED != report discovered")
    if summary.get("SKIPPED-SNAPSHOT") != len(data.get("skipped_snapshot") or []):
        fails.append("summary SKIPPED-SNAPSHOT != len(skipped_snapshot)")
    recon = (len(results) + len(data.get("skip_excluded") or [])
             + len(data.get("skipped_snapshot") or []))
    if data.get("discovered") != recon:
        fails.append(f"discovered={data.get('discovered')} != RUN+SKIP-EXCLUDED+SKIPPED-SNAPSHOT={recon}")
    return fails


def main(argv):
    if "--seed" in argv:
        try:
            data = json.loads(REPORT.read_text(encoding="utf-8"))
            audit = AUDIT.read_text(encoding="utf-8")
            token, _t, _s, _sn, _c, _cl = tokens_for(data)
        except Exception as e:
            print(f"FAIL seed setup: {e}")
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        flipped = SCRATCH / "audit-seed-flip.md"
        try:
            flipped.write_text(audit.replace(token, token[:-1] + "Z"),
                               encoding="utf-8")
            fails = validate(data, flipped.read_text(encoding="utf-8"))
            if fails:
                print(f"SEED_EXPECTED_FAIL fails={fails}")
                return 1
            print("FAIL seed: flipped token accepted")
            return 1
        finally:
            flipped.unlink(missing_ok=True)
    try:
        data = json.loads(REPORT.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"FAIL report unparsable: {e}")
        return 1
    try:
        audit = AUDIT.read_text(encoding="utf-8")
    except OSError as e:
        print(f"FAIL audit unreadable: {e}")
        return 1
    fails = validate(data, audit)
    for f in fails:
        print(f"FAIL {f}")
    try:
        token, ttoken, skip_tok, snap_tok, counts, _cl = tokens_for(data)
        print(token)
        print(ttoken)
        print(skip_tok)
        print(snap_tok)
        print(f"COUNTS PASS={counts['PASS']} FAIL={counts['FAIL']} "
              f"TIMEOUT={counts['TIMEOUT']}")
    except Exception:
        pass
    print(f"RESULT {'PASS' if not fails else 'FAIL'}")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
