#!/usr/bin/env python3
"""STABILITY200 harness (heap2 stacked re-verify, ex-lane188) (stdlib only): memmap-heap2-fix.patch anatomy,
stacked apply/reverse, deliberate-negative-note classification, parser fuzz.

Inputs read-only: patches/, /home/signalss/a71/uefi (scratch copies only in
tmp/phase-stability200/). Basis imported live from scripts/test-buglesslane10.py
(lane6 verbatim PATCHES/FORWARD_SEQ/SOURCE_PINS/POST_SHA/MM_POST15). Lane187
census context: 77 patch files, heap2 original flagged hunk-count mismatch,
8 deliberate negative notes without diff headers; canonical finals tuple
2cb3c6320bcf (MM 13947B 0fec3c1d.., DSC 6006B c81bb8cb..). This harness does
not edit any patch file.
(1) Anatomy of patches/memmap-heap2-fix.patch (original, not .fuzz0 regen):
print its ---/+++/@@ headers verbatim; recount body lines (+/-/context/'\\')
with the same lightweight parser method as lane187 (decode replace; @@ counts,
omitted=1). Measured expectation: header @@ -106,6 +106,12 @@ declares old6/
new12, body has context5 +add6 -del0 backslash0 = counted old5/new11: exactly
ONE context line short on both sides symmetrically. Cause evidenced, not
speculated: file contains zero '\\ No newline' lines and ends with a newline
(last context line complete), so mismatch is a missing context line in the
body vs header counts — NOT a backslash-marker exclusion. Stacked evidence:
in the s1..s11 scratch tree the 5 body context lines match source lines
107..111 verbatim ("Name this Conv segment" .. "Display Reserved"), while
header start 106 names the preceding source line ("// so that lookup failed
and SEC returned before HOBs."). GNU patch behaviour in that stacked position:
  --fuzz=0 dry-run rc1 "Hunk #1 FAILED at 106."; --fuzz=0 apply rc1 same,
  MM unchanged (== after-s11 pin), .rej saved, end sha != expected stacked
  step12 MM (13937B 8e35e293.. == MM_POST15/lane185 token).
  default fuzz (no --fuzz flag) dry-run rc0 "Hunk #1 succeeded at 107 with
  fuzz 1 (offset 1 line)." and apply rc0 same line; end MM sha == expected
  stacked step12 sha (13937B 8e35e293..) TRUE (same 6 inserted lines land
  between source lines 108/109).
  Canonical regen memmap-heap2-fix.patch.fuzz0.patch (@@ -108,2 +108,8 @@,
  ctx1+add6+ctx1 counts exact): --fuzz=0 dry/apply rc0, end MM == step12 sha.
(2) Reverse in stacked position: original after default-fuzz apply —
  reverse --fuzz=0 dry-run rc1 FAILED at 106 (symmetric count/offset defect);
  reverse default-fuzz rc0 "succeeded at 107 with fuzz 1 (offset 1 line)",
  MM restored == after-s11 pin (13521B 9854437d.. measured in-harness).
  Regen reverse --fuzz=0 rc0, same restored after-s11 sha. No inverse rc0
  claim is made for original+fuzz0 (it never applied under fuzz0).
(3) Negative-note 8: first non-empty line verbatim per file + class:
  DELIBERATE-NOTE if file has no diff headers/hunks AND text states NEGATIVE
  with comment-only/zero-diff/0-hunks/no-hunks wording; else BROKEN. All 8
  expected DELIBERATE-NOTE (asserted exact): fv-reclaim, mu-perfect2,
  debugcap-note, fd10fv-note, iort-sid-fix, subsys-strategy, ufs-inf-fix,
  uke-buildfix.
(4) Baseline census verbatim (count + per-file size/sha12; lane187 count was
77, lane188 measures 78 — patches/boot-uiapp-off.patch 514B appeared after
lane187, reported plainly, not hidden) printed before
fuzz. Fuzz: stdlib random.Random(0xB200), 12 cases cycling
truncate/byteflip/line-delete/garbage on scratch copies of patch files,
parser (same parse_diff) must never raise, wall <=2s/case. --seed flips first
malformed fuzz case asserted parse-ok -> FAIL rc1. Wall <=300s asserted.
patches/ heap2+notes+regen pins re-hashed unchanged at end. Default removes
scratch. nice -n 10 patch.
"""
import collections
import hashlib
import importlib.util
import pathlib
import random
import re
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp/phase-stability200"
PATCHDIR = ROOT / "patches"
LANE10_SCRIPT = ROOT / "scripts/test-buglesslane10.py"
NCASES = 12
CASE_BUDGET_S = 2.0
HEAP2_NAME = "memmap-heap2-fix.patch"
HEAP2_REGEN_NAME = "memmap-heap2-fix.patch.fuzz0.patch"
MM_AFTER_S11 = (13521, "9854437d23ee07c35adeb43a134c3b96fffaca91c0fb83aee9903cc1e2a45d3b")
MM_AFTER_S12 = (13937, "8e35e293d3a50e4746f997a801fe40dfc182a407b9c83714081d65d84ef68121")
NOTE_FILES = [
    "a71pkg-fv-reclaim.patch",
    "a71pkg-mu-perfect2.patch",
    "debugcap-note.patch",
    "fd10fv-note.patch",
    "iort-sid-fix.patch",
    "subsys-strategy.patch",
    "ufs-inf-fix.patch",
    "uke-buildfix.patch",
]
HUNK_RE = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")


def load_basis():
    spec = importlib.util.spec_from_file_location("lane10basis", LANE10_SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def pin_of(p):
    p = pathlib.Path(p)
    return (p.stat().st_size, hashlib.sha256(p.read_bytes()).hexdigest()) if p.is_file() else None


def fmt_pin(pin):
    return "ABSENT" if pin is None else f"size={pin[0]} sha={pin[1]}"


def parse_diff(data):
    """Lane187 lightweight unified-diff parser. Returns (errors, nhunks). Never raises."""
    errors = []
    try:
        lines = bytes(data).decode("utf-8", errors="replace").splitlines()
    except Exception as e:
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


def recount(data_bytes):
    """Per-hunk recount + header lines verbatim. Returns dict."""
    text = bytes(data_bytes).decode("utf-8", errors="replace")
    lines = text.splitlines()
    headers = [l for l in lines if l.startswith(("--- a/", "+++ b/")) or HUNK_RE.match(l)]
    declared = None
    ctx = add = dele = backslash = 0
    ctx_texts = []
    in_hunk = False
    for l in lines:
        m = HUNK_RE.match(l)
        if m:
            declared = (int(m.group(1)), int(m.group(2) or 1), int(m.group(3)), int(m.group(4) or 1))
            in_hunk = True
            continue
        if not in_hunk:
            continue
        if l.startswith("\\"):
            backslash += 1
        elif l.startswith("+"):
            add += 1
        elif l.startswith("-"):
            dele += 1
        elif l.startswith(" ") or l == "":
            ctx += 1
            ctx_texts.append(l[1:] if l.startswith(" ") else l)
    return {"headers": headers, "declared": declared, "ctx": ctx, "add": add, "del": dele,
            "backslash": backslash, "old_counted": ctx + dele, "new_counted": ctx + add,
            "ctx_texts": ctx_texts, "ends_newline": bytes(data_bytes).endswith(b"\n"),
            "nlines": len(lines)}


def run_patch_x(tree, patch_path, tag, timeout=2, reverse=False, fuzz="0", dry=False, label="APPLY", show=False):
    cmd = ["nice", "-n", "10", "patch", "--batch"]
    if dry:
        cmd.append("--dry-run")
    if reverse:
        cmd.append("-R")
    if fuzz is not None:
        cmd.append(f"--fuzz={fuzz}")
    cmd += ["-p1", "-d", str(tree), "-i", str(pathlib.Path(patch_path).resolve())]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
        rc, out = r.returncode, r.stdout + r.stderr
    except subprocess.TimeoutExpired as e:
        rc, out = "TIMEOUT", ""
        for part in (getattr(e, "stdout", None), getattr(e, "stderr", None)):
            if part:
                out += part.decode(errors="replace") if isinstance(part, bytes) else str(part)
    if show or rc != 0:
        print(f"{label} {tag} rc={rc} fuzz={fuzz} reverse={reverse} dry={dry}")
        for line in out.splitlines()[:12]:
            print(f"  | {line}")
    return rc, out


def first_failed(out):
    for line in out.splitlines():
        if "FAILED" in line or "succeeded" in line:
            return line.strip()
    ls = [l for l in out.splitlines() if l.strip()]
    return ls[0].strip() if ls else "<no output>"


def main(argv):
    t0 = time.time()
    seed = "--seed" in argv
    fails = []
    print(f"SCRATCH {SCRATCH}")
    print("CANONICAL-STEP12 = patches/memmap-heap2-fix.patch.fuzz0.patch (regen); "
          "ANATOMY-TARGET = patches/memmap-heap2-fix.patch (original)")
    if seed:
        print("SEED-ARMED expectation-flip: first malformed fuzz case asserted parse-ok -> FAIL expected")

    L = load_basis()
    PATCHES, SOURCE_PINS, POST_SHA = L.PATCHES, L.SOURCE_PINS, L.POST_SHA
    FORWARD_SEQ, TARGET_RELS = L.FORWARD_SEQ, L.TARGET_RELS
    MM_REL = L.MM_REL
    heap2_path = PATCHDIR / HEAP2_NAME
    regen_path = PATCHDIR / HEAP2_REGEN_NAME
    init_pins = {n: pin_of(PATCHDIR / n) for n in [HEAP2_NAME, HEAP2_REGEN_NAME] + NOTE_FILES}
    for tag, (fname, pin, size, files, hunks) in PATCHES.items():
        if pin_of(PATCHDIR / fname) != (size, pin):
            fails.append(f"{tag}: replay patch pin mismatch {fname}")
        fails += L.scope(tag, PATCHDIR / fname, files, hunks)

    def stage(work):
        work.mkdir(parents=True, exist_ok=True)
        for rel in TARGET_RELS:
            src = L.src_path(rel)
            if src.is_file():
                dst = work / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dst)

    def finals_of(work):
        return {rel: pin_of(work / rel) for rel in TARGET_RELS}

    def stage_stacked11(label):
        """Fresh pristine copy + canonical s1..s11 fuzz0. Returns (work, pdir, beforeMMpin, srcLines)."""
        pdir = SCRATCH / label
        work = pdir / "work"
        stage(work)
        for sno in range(1, 12):
            tag = FORWARD_SEQ[sno - 1]
            rc, out = run_patch_x(work, PATCHDIR / PATCHES[tag][0], f"{label}/s{sno}/{tag}", timeout=2, fuzz="0", label=label)
            if rc != 0:
                fails.append(f"{label}: stacked s{sno} {tag} rc={rc} {first_failed(out)!r}")
                break
        before = pin_of(work / MM_REL)
        src_lines = (work / MM_REL).read_text(errors="replace").splitlines() if (work / MM_REL).is_file() else []
        return work, pdir, before, src_lines

    shutil.rmtree(SCRATCH, ignore_errors=True)
    classifications = []
    try:
        # --- Task 1a: anatomy headers + recount (parser) ---
        heap2_bytes = heap2_path.read_bytes()
        rec = recount(heap2_bytes)
        errors, nhunks = parse_diff(heap2_bytes)
        print(f"HEAP2-ORIG pin={fmt_pin(pin_of(heap2_path))} lines={rec['nlines']} endsNewline={rec['ends_newline']}")
        print("HEAP2-HEADERS-VERBATIM:")
        for h in rec["headers"]:
            print(f"  HDR {h!r}")
        print(f"HEAP2-RECOUNT declared(oldStart,oldN,newStart,newN)={rec['declared']} "
              f"ctx={rec['ctx']} add={rec['add']} del={rec['del']} backslash={rec['backslash']} "
              f"countedOld={rec['old_counted']} countedNew={rec['new_counted']} hunks={nhunks} parserErrors={errors}")
        print(f"HEAP2-CAUSE declaredOld6/new12 vs countedOld5/new11: body context5+add6; "
              f"backslashLines={rec['backslash']} endsNewline={rec['ends_newline']} -> "
              f"missing exactly 1 context line symmetrically (both sides -1), NOT a '\\ No newline' exclusion; "
              f"last body line complete={rec['ctx_texts'][-1] if rec['ctx_texts'] else None!r}")
        exp_headers = [f"--- a/{MM_REL}", f"+++ b/{MM_REL}", "@@ -106,6 +106,12 @@(placeholder)"]
        if rec["declared"] != (106, 6, 106, 12) or rec["ctx"] != 5 or rec["add"] != 6 or rec["del"] != 0 or rec["backslash"] != 0:
            fails.append(f"heap2 recount drift rec={rec}")
        if not rec["ends_newline"]:
            fails.append("heap2 file does not end with newline (cause claim would change)")
        if rec["headers"][:2] != exp_headers[:2] or not rec["headers"] or rec["headers"][-1] != "@@ -106,6 +106,12 @@":
            fails.append(f"heap2 headers drift {rec['headers']}")
        regen_rec = recount(regen_path.read_bytes())
        regen_errors, _rn = parse_diff(regen_path.read_bytes())
        print(f"HEAP2-REGEN pin={fmt_pin(pin_of(regen_path))} headers={regen_rec['headers']} "
              f"declared={regen_rec['declared']} ctx={regen_rec['ctx']} add={regen_rec['add']} counted=({regen_rec['old_counted']},{regen_rec['new_counted']}) errors={regen_errors}")
        if regen_rec["declared"] != (108, 2, 108, 8) or regen_errors:
            fails.append(f"heap2 regen recount drift {regen_rec} errors={regen_errors}")
        if MM_AFTER_S12 != L.MM_POST15:
            fails.append(f"MM_AFTER_S12 {MM_AFTER_S12} != lane10 MM_POST15 {L.MM_POST15}")

        # --- Task 1b/2: stacked probes A (orig fuzz0), B (orig default+reverse), C (regen fuzz0) ---
        # A: original --fuzz=0 dry + apply
        work_a, pdir_a, before_a, src_a = stage_stacked11("stackA-orig-fuzz0")
        print(f"STACKA afterS11 MM={fmt_pin(before_a)} expect={fmt_pin(MM_AFTER_S11)} DSC={fmt_pin(pin_of(work_a / L.DSC_REL))}")
        if before_a != MM_AFTER_S11:
            fails.append(f"stackA after-s11 MM {before_a} != {MM_AFTER_S11}")
        print(f"STACKA-SRC106-112:", [src_a[i] for i in range(105, 112)] if len(src_a) >= 112 else src_a[105:112])
        ctx_match_a = rec["ctx_texts"] == src_a[106:111] if len(src_a) >= 111 else False
        print(f"STACKA-CTX-MATCH bodyCtx==srcLines107-111:{ctx_match_a} bodyCtx={rec['ctx_texts']}")
        if not ctx_match_a:
            fails.append(f"heap2 body context != stacked src107-111 (src106={src_a[105] if len(src_a)>105 else None!r})")
        rc_dry0, out_dry0 = run_patch_x(work_a, heap2_path, "A-orig-dry-fuzz0", dry=True, fuzz="0", label="A-DRY-FUZZ0", show=True)
        rc_a, out_a = run_patch_x(work_a, heap2_path, "A-orig-apply-fuzz0", fuzz="0", label="A-APPLY-FUZZ0", show=True)
        after_a = pin_of(work_a / MM_REL)
        rej_a = sorted(str(p.relative_to(work_a)) for p in work_a.rglob("*.rej"))
        print(f"STACKA-RESULT dryFuzz0=({rc_dry0},{first_failed(out_dry0)!r}) applyFuzz0=({rc_a},{first_failed(out_a)!r}) "
              f"MMafter={fmt_pin(after_a)} unchangedVsBefore={after_a == before_a} eqExpectedS12={after_a == MM_AFTER_S12} rej={rej_a}")
        if not (rc_dry0 == 1 and "Hunk #1 FAILED at 106." in out_dry0 and rc_a == 1 and "Hunk #1 FAILED at 106." in out_a
                and after_a == before_a and after_a != MM_AFTER_S12):
            fails.append(f"stackA orig-fuzz0 outcome drift dry=({rc_dry0},{out_dry0!r}) apply=({rc_a},{out_a!r}) after={after_a}")
        shutil.rmtree(pdir_a, ignore_errors=True)

        # B: original default fuzz dry+apply, then reverse fuzz0 dry FAIL, reverse default rc0 restored
        work_b, pdir_b, before_b, src_b = stage_stacked11("stackB-orig-default")
        if before_b != MM_AFTER_S11:
            fails.append(f"stackB after-s11 MM {before_b} != {MM_AFTER_S11}")
        rc_dryd, out_dryd = run_patch_x(work_b, heap2_path, "B-orig-dry-default", dry=True, fuzz=None, label="B-DRY-DEFAULT", show=True)
        rc_b, out_b = run_patch_x(work_b, heap2_path, "B-orig-apply-default", fuzz=None, label="B-APPLY-DEFAULT", show=True)
        after_b = pin_of(work_b / MM_REL)
        succ_line = "Hunk #1 succeeded at 107 with fuzz 1 (offset 1 line)."
        print(f"STACKB-APPLY dryDefault=({rc_dryd},{first_failed(out_dryd)!r}) applyDefault=({rc_b},{first_failed(out_b)!r}) "
              f"MMafter={fmt_pin(after_b)} eqExpectedS12={after_b == MM_AFTER_S12}")
        if not (rc_dryd == 0 and succ_line in out_dryd and rc_b == 0 and succ_line in out_b and after_b == MM_AFTER_S12):
            fails.append(f"stackB orig-default outcome drift dry=({rc_dryd},{out_dryd!r}) apply=({rc_b},{out_b!r}) after={after_b}")
        rc_rdry0, out_rdry0 = run_patch_x(work_b, heap2_path, "B-orig-revDry-fuzz0", reverse=True, dry=True, fuzz="0", label="B-REVDRY-FUZZ0", show=True)
        rc_rb, out_rb = run_patch_x(work_b, heap2_path, "B-orig-rev-default", reverse=True, fuzz=None, label="B-REV-DEFAULT", show=True)
        restored_b = pin_of(work_b / MM_REL)
        rej_b = sorted(str(p.relative_to(work_b)) for p in work_b.rglob("*.rej"))
        print(f"STACKB-REVERSE revDryFuzz0=({rc_rdry0},{first_failed(out_rdry0)!r}) revDefault=({rc_rb},{first_failed(out_rb)!r}) "
              f"MMrestored={fmt_pin(restored_b)} eqBeforeS11={restored_b == before_b} eqAfterS11Token={restored_b == MM_AFTER_S11} rej={rej_b}")
        if not (rc_rdry0 == 1 and "Hunk #1 FAILED at 106." in out_rdry0 and rc_rb == 0 and succ_line in out_rb
                and restored_b == before_b == MM_AFTER_S11 and not rej_b):
            fails.append(f"stackB reverse outcome drift revDry=({rc_rdry0},{out_rdry0!r}) rev=({rc_rb},{out_rb!r}) restored={restored_b} rej={rej_b}")
        shutil.rmtree(pdir_b, ignore_errors=True)

        # C: regen --fuzz=0 dry+apply+reverse
        work_c, pdir_c, before_c, _src_c = stage_stacked11("stackC-regen-fuzz0")
        if before_c != MM_AFTER_S11:
            fails.append(f"stackC after-s11 MM {before_c} != {MM_AFTER_S11}")
        rc_cdry, out_cdry = run_patch_x(work_c, regen_path, "C-regen-dry-fuzz0", dry=True, fuzz="0", label="C-DRY-FUZZ0", show=True)
        rc_c, out_c = run_patch_x(work_c, regen_path, "C-regen-apply-fuzz0", fuzz="0", label="C-APPLY-FUZZ0", show=True)
        after_c = pin_of(work_c / MM_REL)
        rc_cr, out_cr = run_patch_x(work_c, regen_path, "C-regen-rev-fuzz0", reverse=True, fuzz="0", label="C-REV-FUZZ0", show=True)
        restored_c = pin_of(work_c / MM_REL)
        rej_c = sorted(str(p.relative_to(work_c)) for p in work_c.rglob("*.rej"))
        print(f"STACKC-REGEN dryFuzz0=({rc_cdry},{first_failed(out_cdry)!r}) applyFuzz0=({rc_c},{first_failed(out_c)!r}) MMafterS12={fmt_pin(after_c)} "
              f"eqExpectedS12={after_c == MM_AFTER_S12} revFuzz0=({rc_cr},{first_failed(out_cr)!r}) MMrestored={fmt_pin(restored_c)} eqBefore={restored_c == before_c} rej={rej_c}")
        if not (rc_cdry == 0 and rc_c == 0 and after_c == MM_AFTER_S12 and rc_cr == 0 and restored_c == before_c == MM_AFTER_S11 and not rej_c):
            fails.append(f"stackC regen outcome drift dry={rc_cdry} apply={rc_c} after={after_c} rev={rc_cr} restored={restored_c} rej={rej_c}")
        shutil.rmtree(pdir_c, ignore_errors=True)

        # --- Task 3: negative-note 8 classification ---
        note_rows = []
        for name in NOTE_FILES:
            p = PATCHDIR / name
            text = p.read_text(errors="replace")
            lines = text.splitlines()
            first_ne = next((l for l in lines if l.strip()), "")
            errs, nh = parse_diff(p.read_bytes())
            deliberate = (nh == 0 and any(e.startswith("no-diff-headers") for e in errs)
                          and "NEGATIVE" in text
                          and any(k in text for k in ("comment-only", "zero diff", "0 hunks", "no hunks", "no diff", "Do not apply", "do not apply", "NO CHANGE")))
            cls = "DELIBERATE-NOTE" if deliberate else "BROKEN"
            print(f"NOTE {name} class={cls} hunks={nh} errors={errs} firstNonEmpty={first_ne!r}")
            note_rows.append((name, cls))
            if not deliberate:
                fails.append(f"note {name} not classified DELIBERATE-NOTE first={first_ne!r} errors={errs}")
        print(f"NOTE-SUMMARY {note_rows} deliberate={sum(1 for _n, c in note_rows if c == 'DELIBERATE-NOTE')}/8")

        # --- Task 4: baseline census verbatim + fuzz Random(0xB200) ---
        patch_files = sorted(PATCHDIR.glob("*.patch"))
        census = {}
        print(f"FUZZ-BASELINE-CENSUS-COUNT {len(patch_files)} (baseline>=83; 78@188 -> 79 dsc-uiapp -> 80 hakishim -> 83 +boottimeout/seclog/devbootmgr)")
        for f in patch_files:
            size, sha = pin_of(f)
            census[f.name] = (size, sha)
            print(f"FUZZ-BASELINE {f.name} size={size} sha12={sha[:12]}")
        if len(patch_files) < 83:
            fails.append(f"census count {len(patch_files)} < 83 baseline")
        extra_boot = sorted(n for n in census if n.startswith("boot-"))
        print(f"BOOT-FILES {[(n, census[n][0], census[n][1][:12]) for n in extra_boot]} count={len(extra_boot)} (plain list)")
        rng = random.Random(0xB200)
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
            else:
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
            except Exception as e:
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
        print(f"FUZZ-SUMMARY cases={NCASES} seed=0xB200 classify={dict(cnt)} "
              f"rows={[(c, cl, s, k) for c, cl, s, k, _e in fuzz_rows]}")
        if seed:
            mal_cases = [r for r in fuzz_rows if r[3] == "parse-malformed"]
            if mal_cases:
                c0, _cl0, _s0, _k0, e0 = mal_cases[0]
                fails.append(f"SEED expectation-flip: asserted {c0} malformed ({e0}) parse-ok (actual malformed)")
                print(f"SEED-FLIP asserted {c0} parse-malformed == parse-ok -> FAIL required")
            else:
                fails.append(f"SEED expectation-flip: asserted census count==wrong-token (actual {len(census)})")
                print("SEED-FLIP fallback -> FAIL required")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"SCRATCH-CLEANED present={SCRATCH.exists()}")

    if SCRATCH.exists():
        fails.append("scratch still present after cleanup")
    for n, pin0 in init_pins.items():
        if pin_of(PATCHDIR / n) != pin0:
            fails.append(f"patch file changed by harness: {n}")
    L.sources_intact(fails, "post-cleanup")
    elapsed = time.time() - t0
    print(f"WALL total={elapsed:.1f}s cap=300s")
    if elapsed > 300:
        fails.append(f"wall {elapsed:.1f}s > 300s")
    print("checks: heap2 headers verbatim @@ -106,6 +106,12 @@ recount ctx5/add6/backslash0 counted5/11 cause=missing1-context-symmetric not-backslash; "
          "stacked orig fuzz0 dry+apply FAIL@106 MMunchanged!=S12sha, orig-default apply rc0 fuzz1@107 MM==S12sha(13937/8e35e293), "
          "orig reverse fuzz0dry FAIL@106 + default rc0 restored S11sha(13521/9854437d), regen fuzz0 apply/reverse rc0 S12<->S11; "
          "notes8 all DELIBERATE-NOTE first-lines verbatim; fuzz12 Random(0xB200) parser-no-crash <=2s/case census>=83 verbatim measured-exact (plain growth 77->83); "
          "seed-flip; patches+sources rehash; scratch clean; wall<=300s")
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
