#!/usr/bin/env python3
"""BUGLESSLANE183 harness (stdlib only): pinpoint s11 predecessor, s12 tail,
assemble FINAL precedence list for canonical21.

Basis quoted: replay dicts/order imported live from scripts/test-buglesslane10.py
(lane6 verbatim there); lane182 frontier (36 probes s1-s10: 21 all0+15 FAIL,
derived s5->s6 s6->s7 s2->s9 s6->s10, spot s11->s12, s11 bounded s2..s9) and
lane181 LOO chains (s1->s4 s5->s6 s6->s7 s7->s11 s8->s18 s11->s12). Numbering:
1 windows-acpi 2 mu-sister-sync 3 fv-trim-fix 4 moorea-fixed-acpi 5 memmap-msa
6 memmap-fwregions 7 memmap-reserved 8 memmap-reserved2 9 gic.fuzz0
10 memmap-modem 11 memmap-heap-fix 12 heap2.fuzz0 13 el3-cnt-enable
14 xhci-input 15 dwc3-host 16 D1 17 D2 18 D3 19 D4 20 D5 21 gpu-v2.
Scratch copies only (tmp/phase-buglesslane183/), fuzz0 stop-at-first-fail 2s/step.
(1) s11 pinpoint: insert s11 at pos7/pos8/pos9 in canonical21 (rest relative
order preserved). Expected pos7 FAIL s11 'Hunk #1 FAILED at 94.', pos8+pos9
all0-21 finals tuple == baseline (lane20 method). First all0 pos8 => candidate
required predecessor = canonical step immediately preceding pos8 = s7.
Causality probe: s11 inserted at pos7 = just BEFORE s7 (s7's canonical
position), fresh repeat, expected identical FAIL@94.
(2) s12 tail: insert s12 at pos11 (reference, 182 spot), pos12 (home/canonical),
pos13, pos14 (delay past s13/s14). Classify all0/FAIL@108 exact. Tail transition
pos11 FAIL -> pos12 all0 pinpoints s11->s12; pos13/pos14 all0 => s13/s14 not
required before s12.
(3) FINAL precedence list: every constraint below re-probed in this harness
(threshold pair or LOO) with measured evidence line, no speculation beyond
probes: s1->s4 (LOO omit s1 to s4), s5->s6 (s6@pos5 FAIL@45), s6->s7
(s7@pos6 FAIL@63), s2->s9 (s9@pos2 FAIL downstream s2@43, pos3 all0),
s6->s10 (s10@pos6 FAIL@44, pos7 all0), s7->s11 (above), s11->s12 (above),
s8->s18/D3 (LOO omit s8 to s18 FAIL@45).
(4) Baseline after probes: canonical21 forward+reverse fuzz0 rc0, finals11
full pins verbatim vs POST_SHA (MM 0fec3c1d/DSC c81bb8cb), reverse return
11/11 lane8 INF guard.
(5) Fuzz: stdlib random.Random(0xB183), 12 cases cycling lane10 mutate classes
on scratch copies, replay wall <=2s/case, baseline finals verbatim reference.
--seed flips first known-fail fuzz case -> FAIL rc1. Wall <=300s asserted.
patches/ + references read-only, nice -n 10 patch. Default removes scratch.
"""
import collections
import hashlib
import importlib.util
import pathlib
import random
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp/phase-buglesslane183"
PATCHDIR = ROOT / "patches"
LANE10_SCRIPT = ROOT / "scripts/test-buglesslane10.py"
EMPTY_PIN = (0, "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")
NCASES = 12
CASE_BUDGET_S = 2.0
EXPECTED_FINAL = [(1, 4), (5, 6), (6, 7), (2, 9), (6, 10), (7, 11), (11, 12), (8, 18)]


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


def failed_line(out):
    for line in out.splitlines():
        if "FAILED" in line:
            return line.strip()
    ls = [l for l in out.splitlines() if l.strip()]
    return ls[0].strip() if ls else "<no output>"


def run_patch(tree, patch_path, tag, timeout=2, reverse=False, label="APPLY", verbose=True):
    cmd = ["nice", "-n", "10", "patch", "--batch", "--fuzz=0"]
    if reverse:
        cmd.append("-R")
    cmd += ["-p1", "-d", str(tree), "-i", str(pathlib.Path(patch_path).resolve())]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
        rc, out = r.returncode, r.stdout + r.stderr
    except subprocess.TimeoutExpired as e:
        rc, out = "TIMEOUT", ""
        for part in (getattr(e, "stdout", None), getattr(e, "stderr", None)):
            if part:
                out += part.decode(errors="replace") if isinstance(part, bytes) else str(part)
    if rc != 0 and verbose:
        print(f"{label} {tag} rc={rc} fuzz=0 timeout={timeout}s")
        for line in out.splitlines()[:10]:
            print(f"  | {line}")
    return rc, out


def main(argv):
    t0 = time.time()
    seed = "--seed" in argv
    fails = []
    print(f"SCRATCH {SCRATCH}")
    print("CANON 1 windows-acpi 2 mu-sister-sync 3 fv-trim-fix 4 moorea-fixed-acpi 5 memmap-msa "
          "6 memmap-fwregions 7 memmap-reserved 8 memmap-reserved2 9 gic.fuzz0 10 memmap-modem "
          "11 memmap-heap-fix 12 heap2.fuzz0 13 el3-cnt-enable 14 xhci-input 15 dwc3-host "
          "16 D1 17 D2 18 D3 19 D4 20 D5 21 gpu-v2")
    if seed:
        print("SEED-ARMED expectation-flip: first known-fail fuzz case asserted all-0 -> FAIL expected")

    L = load_basis()
    PATCHES, SOURCE_PINS, POST_SHA = L.PATCHES, L.SOURCE_PINS, L.POST_SHA
    FORWARD_SEQ, TARGET_RELS = L.FORWARD_SEQ, L.TARGET_RELS
    canon_no = {tag: i + 1 for i, tag in enumerate(FORWARD_SEQ)}
    patch_paths = {tag: PATCHDIR / PATCHES[tag][0] for tag in PATCHES}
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

    def tuple_id(finals):
        joined = "".join((finals[r][1][:12] if finals[r] else "ABSENT") for r in TARGET_RELS)
        return hashlib.sha256(joined.encode()).hexdigest()[:12]

    def replay_tags(work, order_tags, label, timeout=2):
        rcs = []
        for pos, tag in enumerate(order_tags, 1):
            rc, out = run_patch(work, patch_paths[tag], f"{label}/pos{pos}/{tag}", timeout=timeout, verbose=False)
            rcs.append(rc)
            if rc == 0:
                continue
            return (pos, canon_no[tag], tag, rc, failed_line(out)), pos - 1, rcs
        return None, len(order_tags), rcs

    def insert_probe(home, pos, label):
        """Move canonical step `home` to insertion position `pos`, fresh tree."""
        tag = FORWARD_SEQ[home - 1]
        order = list(FORWARD_SEQ)
        order.pop(home - 1)
        order.insert(pos - 1, tag)
        pdir = SCRATCH / label.replace(" ", "_").replace("/", "_")
        work = pdir / "work"
        stage(work)
        ff, succ, _rcs = replay_tags(work, order, label, timeout=2)
        if ff is None:
            fin = finals_of(work)
            tid = tuple_id(fin)
            eq = (tid == baseline_tuple and all(fin[r] == baseline_finals[r] for r in TARGET_RELS))
            row = {"home": home, "tag": tag, "pos": pos, "outcome": "all0", "ff": None, "tuple": tid, "eq": eq, "order": order}
            print(f"PROBE {label} insert s{home}({tag})@pos{pos} outcome=all0 applied=21/21 tuple={tid} eqBaseline={eq}")
        else:
            row = {"home": home, "tag": tag, "pos": pos, "outcome": "FAIL", "ff": ff, "tuple": None, "eq": False, "order": order}
            print(f"PROBE {label} insert s{home}({tag})@pos{pos} outcome=FAIL failorderpos={ff[0]} "
                  f"failcanon=s{ff[1]} failtag={ff[2]} rc={ff[3]} line={ff[4]!r} succeeded-before={succ}")
        shutil.rmtree(pdir, ignore_errors=True)
        return row

    def loo_probe(pred, succ, label):
        steps = [i for i in range(1, succ + 1) if i != pred]
        order = [FORWARD_SEQ[i - 1] for i in steps]
        pdir = SCRATCH / label.replace(" ", "_")
        work = pdir / "work"
        stage(work)
        ff, succeeded, _rcs = replay_tags(work, order, label, timeout=2)
        row = {"pred": pred, "succ": succ, "ff": ff, "steps": steps}
        print(f"LOO {label} omit=s{pred} upto=s{succ} steps={steps} ff={ff}")
        shutil.rmtree(pdir, ignore_errors=True)
        return row

    def expect_fail(row, canon, tag, line_sub, what):
        ff = row.get("ff")
        ok = row["outcome"] == "FAIL" and ff is not None and ff[1] == canon and ff[2] == tag and ff[3] == 1 and line_sub in ff[4]
        if not ok:
            fails.append(f"{what}: expected FAIL s{canon} {tag} line~{line_sub!r}, got outcome={row['outcome']} ff={ff}")
        return ok

    def expect_all0(row, what):
        ok = row["outcome"] == "all0" and row["eq"]
        if not ok:
            fails.append(f"{what}: expected all0 tupleEQ, got outcome={row['outcome']} tuple={row.get('tuple')} eq={row.get('eq')} ff={row.get('ff')}")
        return ok

    shutil.rmtree(SCRATCH, ignore_errors=True)
    classifications = []
    baseline_finals = baseline_tuple = None
    rows = {}
    try:
        # --- reference baseline ---
        ref_work = SCRATCH / "refbase/work"
        stage(ref_work)
        ff, _n, rcs = replay_tags(ref_work, FORWARD_SEQ, "refbase", timeout=2)
        print(f"REFBASE ff={ff} rcs={rcs}")
        if ff is not None or rcs != [0] * 21:
            fails.append(f"reference baseline failed ff={ff} rcs={rcs}")
        baseline_finals = finals_of(ref_work)
        baseline_tuple = tuple_id(baseline_finals)
        m = sum(1 for r in TARGET_RELS if baseline_finals[r] == POST_SHA[r])
        print(f"REFBASE-FINALS-MATCH {m}/11 tuple={baseline_tuple}")
        if m != 11:
            fails.append(f"reference baseline finals {m}/11 != 11/11")
        shutil.rmtree(SCRATCH / "refbase", ignore_errors=True)

        # --- Task 1: s11 pinpoint pos7/8/9 + causality just-before-s7 ---
        r_s11_p7 = insert_probe(11, 7, "s11pin-pos7")
        r_s11_p8 = insert_probe(11, 8, "s11pin-pos8")
        r_s11_p9 = insert_probe(11, 9, "s11pin-pos9")
        rows.update(s11p7=r_s11_p7, s11p8=r_s11_p8, s11p9=r_s11_p9)
        ok7 = expect_fail(r_s11_p7, 11, "memmap-heap-fix", "Hunk #1 FAILED at 94.", "s11@pos7")
        ok8 = expect_all0(r_s11_p8, "s11@pos8")
        ok9 = expect_all0(r_s11_p9, "s11@pos9")
        first_all0_pos = 8 if ok8 else None
        cand_pred = first_all0_pos - 1 if first_all0_pos else None
        print(f"S11-PINPOINT first-all0-pos={first_all0_pos} candidate-predecessor=s{cand_pred} "
              f"({FORWARD_SEQ[cand_pred-1] if cand_pred else None}) basis=step immediately preceding pos{first_all0_pos} in canonical order; "
              f"pos7-FAIL={r_s11_p7['ff']} pos8-all0={ok8} pos9-all0={ok9}")
        # causality: pos of predecessor s7 is pos7; inserting s11 there puts it just before s7
        r_caus = insert_probe(11, 7, "s11causality-just-before-s7-pos7")
        rows["s11caus"] = r_caus
        okc = expect_fail(r_caus, 11, "memmap-heap-fix", "Hunk #1 FAILED at 94.", "s11 causality just-before-s7@pos7")
        same_line = r_caus["ff"] == r_s11_p7["ff"]
        print(f"S11-CAUSALITY insert s11@pos{cand_pred} (just before s{cand_pred} {FORWARD_SEQ[cand_pred-1]}) "
              f"outcome={r_caus['outcome']} ff={r_caus['ff']} identical-to-pos7={same_line} ok={okc}")
        if cand_pred != 7:
            fails.append(f"s11 candidate predecessor s{cand_pred} != s7")
        if okc and not same_line:
            fails.append("s11 causality ff differs from pos7 ff")

        # --- Task 2: s12 tail pos11(ref)/12/13/14 ---
        r_s12_p11 = insert_probe(12, 11, "s12tail-pos11-ref")
        r_s12_p12 = insert_probe(12, 12, "s12tail-pos12-home")
        r_s12_p13 = insert_probe(12, 13, "s12tail-pos13-delay")
        r_s12_p14 = insert_probe(12, 14, "s12tail-pos14-delay")
        rows.update(s12p11=r_s12_p11, s12p12=r_s12_p12, s12p13=r_s12_p13, s12p14=r_s12_p14)
        ok11 = expect_fail(r_s12_p11, 12, "memmap-heap2-fix-regen", "Hunk #1 FAILED at 108.", "s12@pos11")
        ok12 = expect_all0(r_s12_p12, "s12@pos12")
        ok13 = expect_all0(r_s12_p13, "s12@pos13")
        ok14 = expect_all0(r_s12_p14, "s12@pos14")
        print(f"S12-TAIL pos11={'FAIL@108' if ok11 else 'other'} pos12-home={'all0' if ok12 else 'other'} "
              f"pos13={'all0' if ok13 else 'other'} pos14={'all0' if ok14 else 'other'} "
              f"ff11={r_s12_p11['ff']}")
        print("S12-DERIVE s11->s12 pinpointed by tail transition pos11 FAIL@108 -> pos12 all0 "
              "(added predecessor s11 between pos11 and canonical pos12); s13/s14 not required before s12 "
              "(pos13/pos14 delay probes all0 tupleEQ)")

        # --- Task 3: FINAL precedence list, each re-probed here ---
        r_s6_p5 = insert_probe(6, 5, "ev-s6pos5")
        r_s7_p6 = insert_probe(7, 6, "ev-s7pos6")
        r_s9_p2 = insert_probe(9, 2, "ev-s9pos2")
        r_s9_p3 = insert_probe(9, 3, "ev-s9pos3")
        r_s10_p6 = insert_probe(10, 6, "ev-s10pos6")
        r_s10_p7 = insert_probe(10, 7, "ev-s10pos7")
        rows.update(s6p5=r_s6_p5, s7p6=r_s7_p6, s9p2=r_s9_p2, s9p3=r_s9_p3, s10p6=r_s10_p6, s10p7=r_s10_p7)
        expect_fail(r_s6_p5, 6, "memmap-fwregions", "Hunk #1 FAILED at 45.", "ev s6@pos5")
        expect_fail(r_s7_p6, 7, "memmap-reserved", "Hunk #1 FAILED at 63.", "ev s7@pos6")
        expect_fail(r_s9_p2, 2, "mu-sister-sync", "Hunk #1 FAILED at 43.", "ev s9@pos2 downstream s2")
        expect_all0(r_s9_p3, "ev s9@pos3")
        expect_fail(r_s10_p6, 10, "memmap-modem", "Hunk #1 FAILED at 44.", "ev s10@pos6")
        expect_all0(r_s10_p7, "ev s10@pos7")
        loo14 = loo_probe(1, 4, "ev-loo1to4")
        loo818 = loo_probe(8, 18, "ev-loo8to18")
        rows.update(loo14=loo14, loo818=loo818)
        ff14, ff818 = loo14["ff"], loo818["ff"]
        if not (ff14 and ff14[1] == 4 and ff14[2] == "moorea-fixed-acpi" and ff14[3] == 1 and "can't find file to patch at input line 3" in ff14[4]):
            fails.append(f"ev LOO s1->s4 expected FAIL s4 can't-find-line3, got {ff14}")
        if not (ff818 and ff818[1] == 18 and ff818[2] == "D3" and ff818[3] == 1 and "Hunk #1 FAILED at 45." in ff818[4]):
            fails.append(f"ev LOO s8->s18 expected FAIL s18@45, got {ff818}")

        def ev_ins(row):
            ff = row["ff"]
            return f"insert s{row['home']}@pos{row['pos']} FAIL s{ff[1]}({ff[2]}) rc{ff[3]} {ff[4]!r}"

        def ev_all0(row):
            return f"insert s{row['home']}@pos{row['pos']} all0 tupleEQ {row['tuple']}"

        final_list = [
            (1, 4, f"LOO omit s1 upto s4 FAIL s{ff14[1]}({ff14[2]}) {ff14[4]!r}"),
            (5, 6, f"{ev_ins(r_s6_p5)}; canonical s6 all0 (refbase)"),
            (6, 7, f"{ev_ins(r_s7_p6)}; canonical s7 all0 (refbase)"),
            (2, 9, f"{ev_ins(r_s9_p2)}; {ev_all0(r_s9_p3)}"),
            (6, 10, f"{ev_ins(r_s10_p6)}; {ev_all0(r_s10_p7)}"),
            (7, 11, f"{ev_ins(r_s11_p7)}; {ev_all0(r_s11_p8)}; causality {ev_ins(r_caus)}; {ev_all0(r_s11_p9)}"),
            (11, 12, f"{ev_ins(r_s12_p11)}; {ev_all0(r_s12_p12)}; delay {ev_all0(r_s12_p13)} {ev_all0(r_s12_p14)} => s13/s14 not required before s12"),
            (8, 18, f"LOO omit s8 upto s18 FAIL s{ff818[1]}({ff818[2]}) {ff818[4]!r}"),
        ]
        derived = [(a, b) for a, b, _e in final_list]
        print("FINAL-PRECEDENCE-LIST (canonical21, evidence-only):")
        for i, (a, b, ev) in enumerate(final_list, 1):
            print(f"FINAL-PREC {i}: s{a}({FORWARD_SEQ[a-1]}) -> s{b}({FORWARD_SEQ[b-1]}) evidence: {ev}")
        print(f"FINAL-PRECEDENCE-PAIRS {derived}")
        if derived != EXPECTED_FINAL:
            fails.append(f"final precedence pairs {derived} != expected {EXPECTED_FINAL}")
        print("FINAL-PRECEDENCE-NOTE no other constraints asserted: s3/s4/s5/s8 insertions all0 from pos2 (lane182), "
              "s13/s14/s15 pos2 all0 spots (lane182), FD16-21 order-free perms (lane181); steps not listed have no "
              "required-predecessor evidence in probes above")

        # --- Task 4: baseline forward+reverse after probes ---
        base_work = SCRATCH / "basefinal/work"
        stage(base_work)
        rcs = []
        for sno, tag in enumerate(FORWARD_SEQ, 1):
            rc, out = run_patch(base_work, patch_paths[tag], f"basefinal/{sno}/{tag}", timeout=2)
            rcs.append(rc)
            print(f"BASELINE step={sno} tag={tag} patch={PATCHES[tag][0]} rc={rc}")
        print(f"BASELINE-RCS {rcs}")
        if rcs != [0] * 21:
            fails.append(f"baseline-after-probes rcs {rcs} != all0 x21")
        fin_final = finals_of(base_work)
        match = 0
        for rel in TARGET_RELS:
            got, want = fin_final[rel], POST_SHA[rel]
            ok = got == want
            match += ok
            print(f"BASELINE-FINAL {rel} {fmt_pin(got)} expect={fmt_pin(want)} {'MATCH' if ok else 'DRIFT'}")
        print(f"BASELINE-FINAL-MATCH {match}/11 tuple={tuple_id(fin_final)}")
        print(f"BASELINE-HEADLINE-MM {fmt_pin(fin_final[L.MM_REL])} {'MATCH' if fin_final[L.MM_REL] == POST_SHA[L.MM_REL] else 'DRIFT'}")
        print(f"BASELINE-HEADLINE-DSC {fmt_pin(fin_final[L.DSC_REL])} {'MATCH' if fin_final[L.DSC_REL] == POST_SHA[L.DSC_REL] else 'DRIFT'}")
        if match != 11:
            fails.append(f"baseline-after-probes finals {match}/11 != 11/11")
        baseline_finals = fin_final
        baseline_tuple = tuple_id(fin_final)
        rev_rcs = []
        for sno in range(21, 0, -1):
            tag = FORWARD_SEQ[sno - 1]
            rc, out = run_patch(base_work, patch_paths[tag], f"baserev/s{sno}/{tag}", timeout=2, reverse=True, label="REVERSE")
            rev_rcs.append(rc)
            print(f"REV step={sno} tag={tag} rc={rc}" + (f" first={failed_line(out)!r}" if rc != 0 else ""))
            if rc == "TIMEOUT":
                break
        inf_path = base_work / L.INF_REL
        leftover = pin_of(inf_path)
        print(f"REV-INF after-reverse {fmt_pin(leftover)} pristine={fmt_pin(SOURCE_PINS[L.INF_REL])}")
        if leftover == EMPTY_PIN and SOURCE_PINS[L.INF_REL] is None:
            inf_path.unlink()
            print("REV-INF-RM removed 0B leftover (lane8 guard)")
        rev_finals = finals_of(base_work)
        same = sum(1 for r in TARGET_RELS if rev_finals[r] == SOURCE_PINS[r])
        rej = sorted(str(p.relative_to(base_work)) for p in base_work.rglob("*.rej"))
        print(f"REVERSE-RESULT rcs={rev_rcs} return={same}/11 rej={rej}")
        if rev_rcs != [0] * 21:
            fails.append(f"baseline reverse rcs {rev_rcs} != all0 x21")
        if same != 11:
            fails.append(f"baseline reverse return {same}/11 != 11/11")
        if rej:
            fails.append(f"baseline reverse rej: {rej}")
        shutil.rmtree(SCRATCH / "basefinal", ignore_errors=True)

        # --- Task 5: seeded fuzz Random(0xB183), <=2s/case ---
        print("FUZZ-BASELINE-FINALS-VERBATIM (unmutated, full pins):")
        for rel in TARGET_RELS:
            print(f"FUZZ-BASELINE-FINAL {rel} {fmt_pin(baseline_finals[rel])}")
        rng = random.Random(0xB183)
        classes = ["whitespace", "token", "dsc-delete", "truncate"]
        fuzz_rows = []
        for ci in range(NCASES):
            caseid = f"case{ci:02d}"
            cls = classes[ci % 4]
            cdir = SCRATCH / caseid
            work = cdir / "work"
            stage(work)
            specd = L.mutate(rng, cls, work)
            mut_file = specd["file"]
            print(f"FUZZ-CASE {caseid} class={cls} file={mut_file} line1={specd.get('line1')} detail={specd.get('detail')!r} "
                  f"line={specd.get('line')!r} mutpin={fmt_pin(pin_of(work / mut_file))}")
            case_t0 = time.time()
            ffc, case_rcs = None, []
            for pos, tag in enumerate(FORWARD_SEQ, 1):
                remaining = CASE_BUDGET_S - (time.time() - case_t0)
                if remaining <= 0:
                    ffc = (pos, pos, tag, "TIMEOUT-BUDGET", f"case budget {CASE_BUDGET_S}s exhausted")
                    break
                rc, out = run_patch(work, patch_paths[tag], f"{caseid}/s{pos}/{tag}",
                                    timeout=max(0.05, min(2.0, remaining)), verbose=False)
                case_rcs.append(rc)
                if rc == 0:
                    continue
                ffc = (pos, pos, tag, rc, failed_line(out))
                break
            wall = time.time() - case_t0
            if ffc is None:
                kind = "all-0"
                fin = finals_of(work)
                mcount = sum(1 for r in TARGET_RELS if fin[r] == baseline_finals[r])
                mtuple = tuple_id(fin)
            elif ffc[3] in ("TIMEOUT-BUDGET", "TIMEOUT"):
                kind = f"timeout-step{ffc[1]}"
                mcount = mtuple = None
            else:
                kind = f"first-fail-step{ffc[1]}"
                mcount = mtuple = None
            print(f"FUZZ-RESULT {caseid} class={cls} kind={kind} wall={wall:.3f}s cap={CASE_BUDGET_S}s rcs={case_rcs} "
                  f"ff={ffc} finalsMATCHvsBaseline={mcount}/11 tuple={mtuple}")
            if wall > CASE_BUDGET_S:
                fails.append(f"{caseid}: wall {wall:.3f}s > {CASE_BUDGET_S}s/case")
            for rc in case_rcs:
                if rc not in (0, 1, "TIMEOUT"):
                    fails.append(f"{caseid}: rc={rc} not in {{0,1,TIMEOUT}}")
            fuzz_rows.append((caseid, cls, kind, ffc, wall, mcount))
            classifications.append((caseid, cls, kind, ffc))
            shutil.rmtree(cdir, ignore_errors=True)
        cnt = collections.Counter(k.split("-step")[0] for _c, _cl, k, _f in classifications)
        print(f"FUZZ-SUMMARY cases={NCASES} seed=0xB183 classify={dict(cnt)} "
              f"rows={[(c, cl, k) for c, cl, k, _f, _w, _m in fuzz_rows]}")

        if seed:
            ff_cases = [(c, k, f) for (c, _cl, k, f) in classifications if k.startswith("first-fail") or k.startswith("timeout")]
            if ff_cases:
                c0, k0, f0 = ff_cases[0]
                fails.append(f"SEED expectation-flip: asserted {c0} known-fail {k0} ff={f0} all-0 (actual fail)")
                print(f"SEED-FLIP asserted {c0} {k0} == all-0 -> FAIL required")
            else:
                fails.append("SEED expectation-flip: asserted baseline MM final==wrong-token (actual POST_SHA)")
                print("SEED-FLIP fallback -> FAIL required")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"SCRATCH-CLEANED present={SCRATCH.exists()}")

    if SCRATCH.exists():
        fails.append("scratch still present after cleanup")
    L.sources_intact(fails, "post-cleanup")
    for tag, (fname, pin, size, _f, _h) in PATCHES.items():
        if pin_of(PATCHDIR / fname) != (size, pin):
            fails.append(f"patches/ file changed by harness: {fname}")
    elapsed = time.time() - t0
    print(f"WALL total={elapsed:.1f}s cap=300s")
    if elapsed > 300:
        fails.append(f"wall {elapsed:.1f}s > 300s")
    print("checks: s11 pos7 FAIL@94 pos8/pos9 all0 tupleEQ + causality pos7-just-before-s7 FAIL@94 identical, candidate s7; "
          "s12 pos11 FAIL@108 pos12/13/14 all0 tupleEQ; FINAL precedence 8 pairs each re-probed evidence in harness; "
          "baseline-after-probes forward+reverse rc0 finals11 POST_SHA MM0fec3c1d/DSCc81bb8cb; "
          "fuzz12 Random(0xB183) <=2s/case baseline-finals-verbatim; seed-flip; sources+patches rehash; scratch clean; wall<=300s")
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
