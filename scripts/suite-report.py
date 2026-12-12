#!/usr/bin/env python3
"""Print REAL signal from a run-host-tests.py report JSON.

Excludes snapshot-scoped-by-design FAILs (SUITETRIAGE1 taxonomy) so a
full-suite report is usable. Stdlib only. Input report is read-only.

Usage: suite-report.py REPORT.json [--json] [--include-snapshot]
Exit: 0 = report classified (even if fail_real non-empty; this is a
reporter, not a gate), 2 = missing/malformed/mismatched input (clean
ERROR line on stderr, no traceback).

--include-snapshot: grouped snapshot subcluster counts only (no member
names/lines). --json: machine output, clusters are grouped counts.
"""
import argparse
import json
import math
import sys
from collections import Counter
from pathlib import Path

# ponytail: size cap 16MiB (~100x the 454KB RUNNER1 report); raise with
# evidence if a legitimate runner report ever exceeds it.
MAX_REPORT_BYTES = 16 * 1024 * 1024

# Name-family prefixes -> granular snapshot cluster (SUITETRIAGE1 table:
# push 325, assets 316, release 289, status 14, shafix 12, hangsynth 11,
# feed 6; sum = 973 snapshot-scoped-by-design). Prefixes alone reproduce
# those counts exactly on tmp/phase-runner1/full-report.json.
SNAPSHOT_PREFIXES = (
    ("test-push", "snapshot-push"),
    ("test-assets", "snapshot-assets"),
    ("test-release", "snapshot-release"),
    ("test-status", "snapshot-status"),
    ("test-shafix", "snapshot-shafix"),
    ("test-hangsynth", "snapshot-hangsynth"),
    ("test-feed", "snapshot-feed"),
    # SUITETRIAGE2: remote==local HEAD snapshot-push mechanism (header
    # quote in SUITETRIAGE2-AUDIT.md); keep runner copy in sync.
    ("test-testguide-push", "snapshot-push"),
)
SNAPSHOT_CLUSTERS = tuple(dict.fromkeys(
    name for _, name in SNAPSHOT_PREFIXES))

# Exact-name clusters from SUITETRIAGE1 table (small clusters, no family).
LIVE_TMP_PREFIXES = ("test-tmpimage", "test-tmprm")  # 31 FAILs
# SUITETRIAGE2: scratch-absent precondition harnesses (own-scratch leftover
# from a killed/seed run instant-fails them; both rerun rc0 post-cleanup).
LIVE_TMP_EXACT = frozenset((
    "test-fuzzfix4.py", "test-fuzzfix8.py"))
RACE_GUIDE = frozenset((
    "test-guide7.py", "test-guide8.py", "test-safety1.py",
    "test-runner1.py", "test-runbook.py",  # 5 (SUITETRIAGE1)
    # SUITETRIAGE2: TEST-GUIDE census/token pins drifted by guide edits
    # (guide26/29 census 5->7; phoneready2 TEST-GUIDE:522-530 + parser sha;
    # espdest TEST-GUIDE dest token).
    "test-guide26.py", "test-guide29.py", "test-phoneready2.py",
    "test-espdest.py"))
SNAPSHOT_SHA = frozenset((
    "test-audint.py", "test-mcfgint.py", "test-manifest.py",
    "test-verify4.py", "test-fuzzfix1.py", "test-fdmemmap.py",  # 6
    # SUITETRIAGE2: live sha pins vs frozen audit tokens (check-acpi.py sha
    # for checkaml1/checkreg1/fuzz9; make-production-image.py sha in
    # SEAMFIX1-AUDIT for prodimg-payload/seamfix1; driver-manifest sha in
    # rehearsal ESP vs live manifest for image-rehearsal).
    "test-checkaml1.py", "test-checkreg1.py", "test-fuzz9.py",
    "test-prodimg-payload.py", "test-seamfix1.py",
    "test-image-rehearsal.py"))
# Triage MISSING-ARTIFACT = 9 incl. test-muperfect.py; muperfect is
# deliberately NOT here: SUITETRIAGE1 sec.4 / SUITEFIX1 target it as a
# real harness bug (unhandled FileNotFoundError, no missing-input
# guard), so it surfaces in fail_real. Excluded count is therefore 8.
MISSING_ARTIFACT = frozenset((
    "test-gpu-imm.py", "test-audio-acpi.py", "test-sdslot-acpi.py",
    "test-touchwin.py", "test-merged6.py", "test-sensors-acpi.py",
    "test-r09fd2.py", "test-r09fd3.py"))  # 8 of triage's 9
OTHER_SINGLETONS = frozenset((
    "test-audstack.py", "test-audwin.py", "test-cleanup.py",
    "test-diskguard.py", "test-docpush.py", "test-dxepost.py",
    "test-efirt.py", "test-fd11prep.py", "test-flashcmd.py",
    "test-flashdry.py", "test-fuzz8.py", "test-genfwdiag.py",
    "test-heap2int.py", "test-mcfg.py", "test-mcfgstack.py",
    "test-merge8.py", "test-pilwin.py", "test-pit.py",
    "test-prodimg.py", "test-prodimg2.py", "test-production-image.py",
    "test-relrc1.py", "test-rtcsurya.py", "test-scmdiag.py",
    "test-specx.py", "test-taswimint.py", "test-testguide.py",
    "test-touchint.py", "test-ukeint.py", "test-verify2.py",
    "test-verify3.py", "test-wim-stage.py", "test-winimg.py",
    "test-winpeint.py", "test-winpesynth.py",  # 35, triage sec.2 list
    # SUITETRIAGE2: frozen REPO_COUNTS corpus-count pins (live drift proven).
    "test-bootmgr.py"))

# TIMEOUT named lists (SUITETRIAGE1 sec.3): 11 legit-heavy + 5 ls-remote
# git-stalls excluded; any other TIMEOUT (guide12 on the real report)
# is real.
KNOWN_SLOW = frozenset((
    "test-bootmgr.py", "test-dsdtfix.py", "test-espdest.py",
    "test-fuzzfix4.py", "test-image-rehearsal.py",
    "test-preinjected-wim.py", "test-prodimg1.py", "test-prodreh.py",
    "test-production-e2e.py", "test-winpe-real1.py",
    "test-winpebuild.py"))  # 11
GIT_STALL = frozenset((
    "test-push328.py", "test-push329.py", "test-push44.py",
    "test-push45.py", "test-testguide-push.py"))  # 5


class InputError(ValueError):
    pass


def fail_cluster(name):
    """Granular excluded-cluster name for a FAIL, or None if real."""
    for prefix, cluster in SNAPSHOT_PREFIXES:
        if name.startswith(prefix):
            return cluster
    if name.startswith(LIVE_TMP_PREFIXES) or name in LIVE_TMP_EXACT:
        return "live-tmp-state"
    if name in RACE_GUIDE:
        return "race-concurrent-edit"
    if name in SNAPSHOT_SHA:
        return "snapshot-sha"
    if name in MISSING_ARTIFACT:
        return "missing-artifact"
    if name in OTHER_SINGLETONS:
        return "other-singletons"
    return None


def classify(results):
    counts = Counter(r["status"] for r in results)
    fail_real, timeout_real = [], []
    clusters = Counter()
    for r in results:
        name, status = r["name"], r["status"]
        if status == "PASS":
            continue
        if status == "FAIL":
            cluster = fail_cluster(name)
            if cluster is None:
                fail_real.append(r)
            else:
                clusters[cluster] += 1
        else:  # TIMEOUT
            if name in KNOWN_SLOW:
                clusters["timeout-known-slow"] += 1
            elif name in GIT_STALL:
                clusters["timeout-infra-git-stall"] += 1
            else:
                timeout_real.append(r)
    # Internal reconciliation: every result accounted for exactly once.
    fail_total = counts["FAIL"]
    fail_excluded = sum(v for k, v in clusters.items()
                         if not k.startswith("timeout-"))
    timeout_total = counts["TIMEOUT"]
    timeout_excluded = sum(v for k, v in clusters.items()
                            if k.startswith("timeout-"))
    if (len(fail_real) + fail_excluded != fail_total
            or len(timeout_real) + timeout_excluded != timeout_total
            or counts["PASS"] + fail_total + timeout_total != len(results)):
        raise InputError("totals mismatch: classification does not "
                         "reconcile with report counts")
    return counts, fail_real, timeout_real, clusters


def _has_lone_surrogate(s):
    try:
        s.encode("utf-8")
        return False
    except UnicodeEncodeError:
        return True


def load_report(path):
    p = Path(path)
    try:
        size = p.stat().st_size
    except OSError as exc:
        raise InputError(f"cannot read report {_one_line(str(path))}: {exc}") from None
    if size > MAX_REPORT_BYTES:
        raise InputError(f"report too large: {size} bytes > cap "
                         f"{MAX_REPORT_BYTES} bytes")
    try:
        text = p.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError as exc:
        raise InputError(f"report is not valid UTF-8: {exc}") from None
    except OSError as exc:
        raise InputError(f"cannot read report {_one_line(str(path))}: {exc}") from None
    try:
        data = json.loads(text)
    except ValueError as exc:
        raise InputError(f"malformed JSON in {_one_line(str(path))}: {exc}") from None
    if not isinstance(data, dict):
        raise InputError("report is not a JSON object")
    if "complete" not in data:
        raise InputError("report missing complete flag")
    if data["complete"] is not True:
        raise InputError("report incomplete (complete != true)")
    results = data.get("results")
    if not isinstance(results, list):
        raise InputError("report missing results list")
    seen = set()
    for i, r in enumerate(results):
        if not isinstance(r, dict):
            raise InputError(f"results[{i}] is not an object")
        for key in ("name", "rc", "status", "duration_s", "fail_head_line"):
            if key not in r:
                raise InputError(f"results[{i}] missing {key}")
        name, status = r["name"], r["status"]
        if not isinstance(name, str) or not name.strip():
            raise InputError(f"results[{i}] missing name")
        if _has_lone_surrogate(name):
            raise InputError(f"results[{i}] name contains lone surrogate")
        if status not in ("PASS", "FAIL", "TIMEOUT"):
            raise InputError(f"results[{i}] {_one_line(name)}: bad status {status!r}")
        rc = r["rc"]
        if rc is not None and type(rc) is not int:
            raise InputError(f"results[{i}] {_one_line(name)}: rc must be int "
                             f"or null, got {rc!r}")
        # Runner semantics (run-host-tests.py): PASS rc=0, TIMEOUT rc=null,
        # FAIL rc!=0 (null only on the OSError path).
        if ((status == "PASS" and rc != 0)
                or (status == "TIMEOUT" and rc is not None)
                or (status == "FAIL" and rc == 0)):
            raise InputError(f"results[{i}] {_one_line(name)}: rc={rc!r} inconsistent "
                             f"with status {status}")
        dur = r["duration_s"]
        if isinstance(dur, bool) or not isinstance(dur, (int, float)):
            raise InputError(f"results[{i}] {_one_line(name)}: duration_s must be "
                             f"a number, got {dur!r}")
        if isinstance(dur, float) and not math.isfinite(dur):
            raise InputError(f"results[{i}] {_one_line(name)}: duration_s not "
                             f"finite: {dur!r}")
        if dur < 0:
            raise InputError(f"results[{i}] {_one_line(name)}: duration_s negative: "
                             f"{dur!r}")
        head = r["fail_head_line"]
        if not isinstance(head, str):
            raise InputError(f"results[{i}] {_one_line(name)}: fail_head_line "
                             "is not a string")
        if _has_lone_surrogate(head):
            raise InputError(f"results[{i}] {_one_line(name)}: fail_head_line "
                             "contains lone surrogate")
        if name in seen:
            raise InputError(f"duplicate result name: {_one_line(name)}")
        seen.add(name)
    if "summary" not in data:
        raise InputError("report missing summary")
    summary = data["summary"]
    if not isinstance(summary, dict):
        raise InputError("summary is not an object")
    for key in ("PASS", "FAIL", "TIMEOUT", "RUN",
                "SKIP-EXCLUDED", "DISCOVERED"):
        if key not in summary:
            raise InputError(f"summary missing {key}")
        if type(summary[key]) is not int or summary[key] < 0:
            raise InputError(f"summary {key} must be a non-negative int, "
                             f"got {summary[key]!r}")
    counts = Counter(r["status"] for r in results)
    for key in ("PASS", "FAIL", "TIMEOUT"):
        if summary[key] != counts[key]:
            raise InputError(
                f"summary mismatch {key}: report summary="
                f"{summary[key]!r} computed={counts[key]}")
    if summary["RUN"] != len(results):
        raise InputError(
            f"summary mismatch RUN: report summary="
            f"{summary['RUN']!r} computed={len(results)}")
    # Runner semantics (run-host-tests.py): DISCOVERED = all globbed,
    # RUN = runnable subset, SKIP-EXCLUDED = excluded present, so
    # DISCOVERED >= RUN + SKIP-EXCLUDED always.
    if summary["DISCOVERED"] < summary["RUN"] + summary["SKIP-EXCLUDED"]:
        raise InputError(
            f"summary mismatch DISCOVERED: report summary="
            f"{summary['DISCOVERED']!r} < RUN+SKIP-EXCLUDED="
            f"{summary['RUN'] + summary['SKIP-EXCLUDED']!r}")
    # RUNNERSKIP1 fields (absent on pre-skip reports): when present they
    # must satisfy runner invariants (run-host-tests.py: summary
    # SKIPPED-SNAPSHOT == len(skipped_snapshot); DISCOVERED >= RUN +
    # SKIP-EXCLUDED + SKIPPED-SNAPSHOT pool-level, even under --only).
    if "SKIPPED-SNAPSHOT" in summary:
        skipped_n = summary["SKIPPED-SNAPSHOT"]
        if type(skipped_n) is not int or skipped_n < 0:
            raise InputError(f"summary SKIPPED-SNAPSHOT must be a "
                             f"non-negative int, got {skipped_n!r}")
        if summary["DISCOVERED"] < (summary["RUN"]
                                     + summary["SKIP-EXCLUDED"]
                                     + skipped_n):
            raise InputError(
                f"summary mismatch DISCOVERED: report summary="
                f"{summary['DISCOVERED']!r} < RUN+SKIP-EXCLUDED+"
                f"SKIPPED-SNAPSHOT={summary['RUN'] + summary['SKIP-EXCLUDED'] + skipped_n!r}")
    if "skip_snapshot" in data and type(data["skip_snapshot"]) is not bool:
        raise InputError(f"report skip_snapshot must be a bool, got "
                         f"{data['skip_snapshot']!r}")
    if "skipped_snapshot" in data:
        skipped_list = data["skipped_snapshot"]
        if not isinstance(skipped_list, list) or any(
                not isinstance(x, str) or _has_lone_surrogate(x)
                for x in skipped_list):
            raise InputError("report skipped_snapshot must be a list "
                             "of strings")
        expected = summary.get("SKIPPED-SNAPSHOT", 0)
        if len(skipped_list) != expected:
            raise InputError(f"report skipped_snapshot mismatch: "
                             f"len={len(skipped_list)} != "
                             f"SKIPPED-SNAPSHOT={expected!r}")
    return results


_ONE_LINE_TABLE = {i: 32 for i in range(32) if i != 9}
_ONE_LINE_TABLE[127] = 32
_ONE_LINE_TABLE.update({i: 32 for i in range(128, 160)})
_ONE_LINE_TABLE.update({0x2028: 32, 0x2029: 32})


def _one_line(s):
    # Text mode only: collapse CR/LF, C0/C1 controls (tab kept) and
    # U+2028/U+2029 separators so a crafted name/head cannot forge
    # extra output lines. --json unchanged.
    return s.translate(_ONE_LINE_TABLE)


def head_of(r):
    head = _one_line(r.get("fail_head_line", ""))
    return f" : {head}" if head else ""


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="suite-report.py",
        description="REAL-signal summary of a run-host-tests.py report.")
    parser.add_argument("report", metavar="REPORT.json")
    parser.add_argument("--json", action="store_true", dest="json_out",
                        help="machine-readable JSON output")
    parser.add_argument("--include-snapshot", action="store_true",
                        help="also print grouped snapshot subcluster "
                             "counts (never member names)")
    args = parser.parse_args(argv)
    try:  # keep rc0 complete under non-UTF-8 stdout encodings
        sys.stdout.reconfigure(errors="backslashreplace")
    except (AttributeError, OSError, ValueError):
        pass
    try:
        results = load_report(args.report)
        counts, fail_real, timeout_real, clusters = classify(results)
    except InputError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    snapshot_total = sum(clusters.get(c, 0) for c in SNAPSHOT_CLUSTERS)
    totals = {"PASS": counts["PASS"], "FAIL": counts["FAIL"],
              "TIMEOUT": counts["TIMEOUT"], "RUN": len(results),
              "snapshot_scoped_by_design": snapshot_total,
              "fail_real": len(fail_real),
              "timeout_real": len(timeout_real)}
    if args.json_out:
        payload = {
            "pass": counts["PASS"],
            "fail_real": [r["name"] for r in fail_real],
            "timeout_real": [r["name"] for r in timeout_real],
            "clusters": {k: clusters[k] for k in sorted(clusters)},
            "totals": totals,
        }
        print(json.dumps(payload, indent=2))
        return 0

    print(f"PASS {counts['PASS']}")
    print(f"FAIL-REAL {len(fail_real)}")
    for r in fail_real:
        print(f"- {_one_line(r['name'])}{head_of(r)}")
    print(f"TIMEOUT-REAL {len(timeout_real)}")
    for r in timeout_real:
        print(f"- {_one_line(r['name'])}{head_of(r)}")
    print(f"EXCLUDED snapshot-scoped-by-design {snapshot_total}")
    print(f"EXCLUDED live-tmp-state {clusters.get('live-tmp-state', 0)}")
    print(f"EXCLUDED race-concurrent-edit "
          f"{clusters.get('race-concurrent-edit', 0)}")
    print(f"EXCLUDED snapshot-sha {clusters.get('snapshot-sha', 0)}")
    print(f"EXCLUDED missing-artifact "
          f"{clusters.get('missing-artifact', 0)}")
    print(f"EXCLUDED other-singletons "
          f"{clusters.get('other-singletons', 0)}")
    print(f"EXCLUDED-TIMEOUT timeout-known-slow "
          f"{clusters.get('timeout-known-slow', 0)}")
    print(f"EXCLUDED-TIMEOUT timeout-infra-git-stall "
          f"{clusters.get('timeout-infra-git-stall', 0)}")
    if args.include_snapshot:
        print("SNAPSHOT-INCLUDED grouped-counts-only")
        for c in SNAPSHOT_CLUSTERS:
            print(f"{c} {clusters.get(c, 0)}")
    print("TOTALS PASS={PASS} FAIL={FAIL} TIMEOUT={TIMEOUT} "
          "RUN={RUN} RECONCILED".format(**totals))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(2)
    except Exception as exc:  # own error: clean rc2, no traceback
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(2)
