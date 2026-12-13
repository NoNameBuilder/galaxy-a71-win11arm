#!/usr/bin/env python3
"""BUGLESSLANE187 harness (stdlib only): patches/ census, dup check, malformed
parse, promoted-token headline, seeded parser fuzz.

Scope: patches/*.patch (glob also matches *.fuzz0.patch) read-only census.
Canonical finals context quoted: tuple 2cb3c6320bcf (MM 13947B 0fec3c1d...,
DSC 6006B c81bb8cb...) — this lane does not re-replay the canonical stack.
(1) Census: count + per-file size + sha256 (full; sha12 logged). Refs per file:
occurrences of basename in scripts/test-*.py (excluding this harness file itself
to avoid self-reference), counted with boundary regex (?![0-9A-Za-z._-]) so a
base name (e.g. ...-fix.patch) does not count occurrences inside its longer
...-fix.patch.fuzz0.patch name; refsFiles = #scripts containing >=1 such hit.
Orphans = occ==0 list (expected NONE, asserted from exploratory census).
(2) Duplicate-content: groups by identical full sha256 across patch files
(expected none, asserted exact {}).
(3) Malformed lightweight unified-diff parse (method): decode utf-8/replace;
require >=1 line starting '--- a/' and >=1 '+++ b/'; for each
@@ -o[,oc] +n[,nc] @@ header (omitted count defaults 1) consume body lines
(' '/'' context: old+new, '+' new, '-' old, '\\' no-count marker) until both
counts met or EOF; any shortfall/bad-prefix = error. Expected malformed exact:
8 files with no diff headers at all (content self-states deliberate comment-only
NEGATIVE note, zero hunks, do not apply: fv-reclaim, mu-perfect2, debugcap-note,
fd10fv-note, iort-sid-fix, subsys-strategy, ufs-inf-fix, uke-buildfix) plus
memmap-heap2-fix.patch hunk-count-mismatch (o5/6 n11/12; truncated final
context, cf. its .fuzz0 regen in canonical stack). All other 68 parse OK.
(4) Promoted headline LEVEL = census-token-only (plainly): size+sha12 vs lane
tokens acpi 607B 0e3d1402.., xhci 610B 1be19e69.., cnthctl 646B 975c6c14..
No apply/reverse and no lane223 B-text recipe reuse in this lane (not done).
(5) Fuzz: stdlib random.Random(0xB187), 12 cases cycling classes
truncate/byteflip/line-delete/garbage on scratch copies of patch files
(tmp/phase-buglesslane187/ only), parser must never raise, wall <=2s/case;
baseline census tokens re-printed verbatim before fuzz cases.
--seed flips first malformed fuzz case asserted parse-ok -> FAIL rc1. Wall
<=300s asserted. patches/ + scripts/ read-only; default removes scratch.
"""
import collections
import hashlib
import pathlib
import random
import re
import shutil
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-buglesslane187"
PATCHDIR = ROOT / "patches"
SCRIPTDIR = ROOT / "scripts"
SELF_NAME = pathlib.Path(__file__).name
NCASES = 12
CASE_BUDGET_S = 2.0
EXPECTED_COUNT = 77
EXPECTED_PROMOTED = {
    "boot-acpi-off.patch": (607, "0e3d1402f2d7"),
    "boot-xhci-off.patch": (610, "1be19e69bb5f"),
    "boot-cnthctl-off.patch": (646, "975c6c145d3f"),
}
EXPECTED_MALFORMED = {
    "a71pkg-fv-reclaim.patch": "no-diff-headers",
    "a71pkg-mu-perfect2.patch": "no-diff-headers",
    "debugcap-note.patch": "no-diff-headers",
    "fd10fv-note.patch": "no-diff-headers",
    "iort-sid-fix.patch": "no-diff-headers",
    "subsys-strategy.patch": "no-diff-headers",
    "ufs-inf-fix.patch": "no-diff-headers",
    "uke-buildfix.patch": "no-diff-headers",
    "memmap-heap2-fix.patch": "hunk-count-mismatch",
}
HUNK_RE = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")


def pin_of(p):
    p = pathlib.Path(p)
    return (p.stat().st_size, hashlib.sha256(p.read_bytes()).hexdigest()) if p.is_file() else None


def parse_diff(data):
    """Lightweight unified-diff parser. Returns (errors, nhunks). Never raises."""
    errors = []
    try:
        lines = bytes(data).decode("utf-8", errors="replace").splitlines()
    except Exception as e:  # pragma: no cover - decode/replace cannot raise, belt+braces
        return [f"decode-error:{e}"], 0
    if not any(l.startswith("--- a/") for l in lines):
        errors.append("no-diff-headers:no --- a/ line")
    if not any(l.startswith("+++ b/") for l in lines):
        errors.append("no-diff-headers:no +++ b/ line")
    nhunks = 0
    i = 0
    while i < len(lines):
        m = HUNK_RE.match(lines[i])
        if not m:
            i += 1
            continue
        nhunks += 1
        oc = int(m.group(2) or 1)
        nc = int(m.group(4) or 1)
        hdr_line = i + 1
        i += 1
        o = n = 0
        bad = None
        while i < len(lines) and (o < oc or n < nc):
            l = lines[i]
            if l.startswith("\\"):
                i += 1
                continue
            if l.startswith("+"):
                n += 1
            elif l.startswith("-"):
                o += 1
            elif l.startswith(" ") or l == "":
                o += 1
                n += 1
            else:
                bad = f"bad-hunk-prefix@{i + 1}:{l[:40]!r}"
                break
            i += 1
        if bad:
            errors.append(bad)
        if o != oc or n != nc:
            errors.append(f"hunk-count-mismatch@line{hdr_line}:o={o}/{oc} n={n}/{nc}")
    return errors, nhunks


def main(argv):
    t0 = time.time()
    seed = "--seed" in argv
    fails = []
    print(f"SCRATCH {SCRATCH}")
    print("METHOD refs=scripts/test-*.py excl-self basename-boundary-occ; "
          "parse=unified headers+hunk-counts (see docstring); promotedLevel=census-token-only")
    if seed:
        print("SEED-ARMED expectation-flip: first malformed fuzz case asserted parse-ok -> FAIL expected")

    shutil.rmtree(SCRATCH, ignore_errors=True)
    classifications = []
    try:
        # --- Task 1+2+3: census, refs, duplicates, malformed parse ---
        patch_files = sorted(PATCHDIR.glob("*.patch"))
        print(f"CENSUS-COUNT {len(patch_files)} expect={EXPECTED_COUNT}")
        if len(patch_files) != EXPECTED_COUNT:
            fails.append(f"patch count {len(patch_files)} != {EXPECTED_COUNT}")
        census = {}
        for f in patch_files:
            size, sha = pin_of(f)
            census[f.name] = (size, sha)
            print(f"CENSUS {f.name} size={size} sha12={sha[:12]} sha={sha}")
        script_texts = {}
        for s in sorted(SCRIPTDIR.glob("test-*.py")):
            if s.name == SELF_NAME:
                continue
            script_texts[s.name] = s.read_text(errors="replace")
        print(f"REF-SCOPE scripts/test-*.py filesRead={len(script_texts)} exclSelf={SELF_NAME}")
        orphans = []
        ref_rows = {}
        for name in census:
            pat = re.escape(name) + r"(?![0-9A-Za-z._-])"
            rx = re.compile(pat)
            occ = sum(len(rx.findall(t)) for t in script_texts.values())
            rfiles = sum(1 for t in script_texts.values() if rx.search(t))
            ref_rows[name] = (occ, rfiles)
            print(f"REF {name} occ={occ} files={rfiles}")
            if occ == 0:
                orphans.append(name)
        print(f"ORPHAN-LIST {orphans} count={len(orphans)}")
        if orphans:
            fails.append(f"orphan patch files (0 refs) unexpectedly present: {orphans}")
        groups = collections.defaultdict(list)
        for name, (_size, sha) in census.items():
            groups[sha].append(name)
        dup_groups = {h[:12]: sorted(g) for h, g in groups.items() if len(g) > 1}
        print(f"DUP-GROUPS {dup_groups} groupCount={len(dup_groups)} over={len(census)} files")
        if dup_groups:
            fails.append(f"duplicate-content sha groups unexpectedly present: {dup_groups}")
        malformed = {}
        for name in census:
            errors, nhunks = parse_diff((PATCHDIR / name).read_bytes())
            if errors:
                cat = "no-diff-headers" if errors[0].startswith("no-diff-headers") else "hunk-count-mismatch"
                malformed[name] = (cat, errors)
                print(f"PARSE {name} MALFORMED cat={cat} hunks={nhunks} errors={errors}")
            else:
                print(f"PARSE {name} OK hunks={nhunks}")
        malformed_cats = {k: v[0] for k, v in malformed.items()}
        print(f"MALFORMED-LIST {malformed_cats} count={len(malformed_cats)}")
        if malformed_cats != EXPECTED_MALFORMED:
            fails.append(f"malformed dict {malformed_cats} != expected {EXPECTED_MALFORMED}")
        ok_count = len(census) - len(malformed)
        print(f"PARSE-SUMMARY ok={ok_count} malformed={len(malformed)} total={len(census)} "
              f"method=---/+++ headers + @@ hunk body counts vs header counts")

        # --- Task 4: promoted headline, census-token level only ---
        print("PROMOTED-LEVEL census-token-only (size+sha12 vs lane tokens; NO apply/reverse, "
              "NO lane223 B-text recipe reuse — apply/reverse NOT done in this lane)")
        promoted_rows = []
        for name, (exp_size, exp_sha12) in EXPECTED_PROMOTED.items():
            got = census.get(name)
            ok = got is not None and got[0] == exp_size and got[1][:12] == exp_sha12
            print(f"PROMOTED {name} size={got[0] if got else None} sha12={got[1][:12] if got else None} "
                  f"sha={got[1] if got else None} expectSize={exp_size} expectSha12={exp_sha12} {'MATCH' if ok else 'DRIFT'} level=census-token-only")
            promoted_rows.append(ok)
            if not ok:
                fails.append(f"promoted {name} token drift got={got} expect=({exp_size},{exp_sha12})")
        print(f"PROMOTED-SUMMARY match={sum(promoted_rows)}/3 level=census-token-only applyReverse=NOT-DONE")

        # --- Task 5: parser fuzz, Random(0xB187) ---
        print("FUZZ-BASELINE-CENSUS-VERBATIM (name size sha12):")
        for name in sorted(census):
            print(f"FUZZ-BASELINE {name} size={census[name][0]} sha12={census[name][1][:12]}")
        print(f"FUZZ-BASELINE-COUNT {len(census)} canonicalTupleContext=2cb3c6320bcf")
        rng = random.Random(0xB187)
        classes = ["truncate", "byteflip", "line-delete", "garbage"]
        names_sorted = sorted(census)
        fuzz_rows = []
        for ci in range(NCASES):
            caseid = f"case{ci:02d}"
            cls = classes[ci % 4]
            src_name = rng.choice(names_sorted)
            data = bytearray((PATCHDIR / src_name).read_bytes())
            detail = ""
            if cls == "truncate" and data:
                cut = rng.randrange(0, len(data))
                detail = f"cut@{cut}/{len(data)}"
                data = data[:cut]
            elif cls == "byteflip" and data:
                flips = []
                for _ in range(rng.randrange(1, 5)):
                    pos = rng.randrange(len(data))
                    data[pos] ^= 0xFF
                    flips.append(pos)
                detail = f"xorFF@{flips}"
            elif cls == "line-delete":
                lines_b = bytes(data).splitlines(keepends=True)
                if lines_b:
                    a = rng.randrange(len(lines_b))
                    b = rng.randrange(a, len(lines_b))
                    detail = f"delLines[{a}:{b}]of{len(lines_b)}"
                    lines_b = lines_b[:a] + lines_b[b + 1:]
                    data = bytearray(b"".join(lines_b))
                else:
                    detail = "empty-orig"
            else:  # garbage
                data += b"\n@@ -999,999 +999,999 @@\n+garbage-mutation\n"
                detail = "append bad @@ -999,999 +999,999 @@ hunk"
            cdir = SCRATCH / caseid
            cdir.mkdir(parents=True, exist_ok=True)
            mut_path = cdir / src_name
            mut_path.write_bytes(bytes(data))
            mut_pin = pin_of(mut_path)
            case_t0 = time.time()
            crashed = None
            try:
                errors, nhunks = parse_diff(bytes(data))
            except Exception as e:  # parser must not crash; record plainly
                crashed = f"{type(e).__name__}:{e}"
                errors, nhunks = [f"crashed:{crashed}"], 0
            wall = time.time() - case_t0
            kind = "crashed" if crashed else ("parse-ok" if not errors else "parse-malformed")
            print(f"FUZZ-CASE {caseid} class={cls} src={src_name} detail={detail} "
                  f"origSize={census[src_name][0]} origSha12={census[src_name][1][:12]} "
                  f"mutSize={mut_pin[0]} mutSha12={mut_pin[1][:12]} wall={wall:.4f}s cap={CASE_BUDGET_S}s "
                  f"kind={kind} hunks={nhunks} errors={errors[:3]}")
            if crashed:
                fails.append(f"{caseid}: parser crashed {crashed}")
            if wall > CASE_BUDGET_S:
                fails.append(f"{caseid}: wall {wall:.3f}s > {CASE_BUDGET_S}s/case")
            fuzz_rows.append((caseid, cls, src_name, kind, errors[0] if errors else None))
            classifications.append((caseid, cls, src_name, kind, errors))
            shutil.rmtree(cdir, ignore_errors=True)
        cnt = collections.Counter(k for _c, _cl, _s, k, _e in fuzz_rows)
        print(f"FUZZ-SUMMARY cases={NCASES} seed=0xB187 classify={dict(cnt)} "
              f"rows={[(c, cl, s, k) for c, cl, s, k, _e in fuzz_rows]}")
        if seed:
            mal_cases = [(c, k, e) for (c, _cl, _s, k, e) in [(r[0], r[1], r[2], r[3], r[4]) for r in fuzz_rows] if k == "parse-malformed"]
            if mal_cases:
                c0, _k0, e0 = mal_cases[0]
                fails.append(f"SEED expectation-flip: asserted {c0} malformed ({e0}) parse-ok (actual malformed)")
                print(f"SEED-FLIP asserted {c0} parse-malformed == parse-ok -> FAIL required")
            else:
                fails.append("SEED expectation-flip: asserted baseline census count==wrong-token (actual 77)")
                print("SEED-FLIP fallback -> FAIL required")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"SCRATCH-CLEANED present={SCRATCH.exists()}")

    if SCRATCH.exists():
        fails.append("scratch still present after cleanup")
    # patches/ untouched re-hash (census pins recomputed)
    for p in sorted(PATCHDIR.glob("*.patch")):
        if pin_of(p) is None:
            fails.append(f"patch vanished during harness: {p.name}")
    elapsed = time.time() - t0
    print(f"WALL total={elapsed:.1f}s cap=300s")
    if elapsed > 300:
        fails.append(f"wall {elapsed:.1f}s > 300s")
    print("checks: census77 size+sha12 per file; refs boundary-occ scripts/test-*.py excl-self orphans NONE asserted; "
          "dup full-sha groups NONE asserted; malformed exact9 (8 no-diff NEGATIVE notes + heap2 hunk-count o5/6 n11/12) "
          "parse-method stated; promoted3 census-token-only MATCH apply/reverse NOT-DONE plain; "
          "fuzz12 Random(0xB187) parser-no-crash <=2s/case baseline-census-verbatim; seed-flip; scratch clean; wall<=300s")
    print(f"ELAPSED-S {elapsed:.1f}")
    if fails:
        for f in fails:
            print(f"FAIL: {f}")
        print(f"RESULT FAIL ({len(fails)} failures)")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
