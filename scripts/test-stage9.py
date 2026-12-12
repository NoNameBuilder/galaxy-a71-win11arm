#!/usr/bin/env python3
"""STAGE9 harness: re-stage 13-INF subset vs merged8 and merged9 DSDTs in
fresh scratch, assert patched count + verify PASS live, assert per-INF /
checklist / parsed-device equality except named manifest deltas.
Stdlib only, nice -n 10, <=60s/run. Scratch tmp/phase-stage9/ self-cleaned.
Seed: --seed flips count token in tmp copy -> FAIL rc1.
Default: PASS rc0 (also re-runs merged8 for the regression compare)."""
import hashlib
import importlib.util
import json
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "STAGE9-AUDIT.md"
STAGE = ROOT / "scripts/stage-drivers.py"
SCRATCH = ROOT / "tmp/phase-stage9"
PATCHES = ["patches/moorea-a71-subsys.patch", "patches/moorea-amss-subsys.patch",
           "patches/moorea-pil-pgm.patch", "patches/moorea-pil-ext-subsys.patch",
           "patches/audio-subsys-fix.patch", "patches/mcfg-subsys-fix.patch"]
M8 = ROOT / "acpi/merged8/a71-merged8.dsl"
M9 = ROOT / "acpi/merged9/a71-merged9.dsl"
M8_SHA = "4109e684e25d4f231651739b20a1c625d8bd8737fc03b4eb548eb0c7f4aba4d4"
M9_SHA = "c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b"
STAGE_SHA = "9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5"
M9_AML_SHA = "801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc"
TOKENS = ["STAGE9-CLEAR",
          "staged 13 INFs (13 patched)",
          "VERIFY PASS: 13 INFs",
          "patched8=13 patched9=13",
          "verify8_rc=0 verify9_rc=0",
          "manifest_diff_nodes=3",
          "unexplained_deltas=0",
          "devices_equal=True",
          "seed_bytes=66930",
          "checklist_total=59 ready=7 gap=0 no-inf=52",
          "QCOM24A5", "NO-INF-INBOX-STORAGE",
          "STFT556A", "TSC1",
          "QCOM148C", "LLC _HRV=1",
          "QCOM140A", "BAME _HRV=None",
          "LLC IRQ614", "BAME IRQ199", "QWLN window",
          M8_SHA, M9_SHA, M9_AML_SHA, STAGE_SHA]


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def cleanup():
    shutil.rmtree(SCRATCH, ignore_errors=True)


def validate(text):
    fails = [f"missing token: {t}" for t in TOKENS if t not in text]
    if sha(STAGE) != STAGE_SHA:
        fails.append(f"stage sha drift: {sha(STAGE)}")
    elif STAGE_SHA not in text:
        fails.append("missing stage sha token")
    return fails


def build_stage_seed(dst):
    """13 patch-target INFs from patch pre-images (FUZZFIX3/FUZZ3 method)."""
    hunks, targets, cur = {}, [], None
    for prel in PATCHES:
        for line in (ROOT / prel).read_text(errors="replace").splitlines():
            if line.startswith("+++ b/"):
                cur = line[6:].strip()
                if cur not in targets:
                    targets.append(cur)
                hunks.setdefault(cur, [])
            elif line.startswith("@@ ") and cur:
                start = int(line.split("@@")[1].split()[0].lstrip("-").split(",")[0])
                hunks[cur].append([start, []])
            elif cur and hunks[cur] and line[:1] in (" ", "-"):
                hunks[cur][-1][1].append(line[1:])
    for rel in targets:
        lines = []
        for start, pre in hunks[rel]:
            while len(lines) < start - 1:
                lines.append("; filler (stage9 seed)")
            lines.extend(pre)
        lines += ["", "; end stage9 seed"]
        out = dst / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(b"\xff\xfe" + "\r\n".join(lines).encode("utf-16-le") + b"\r\x00\n\x00")
    return targets


def run(args):
    return subprocess.run(["nice", "-n", "10", "python3"] + [str(a) for a in args],
                          capture_output=True, text=True, timeout=50)


def diff_paths(a, b, path="manifest"):
    out = []
    if type(a) != type(b):
        return [path]
    if isinstance(a, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                out.append(f"{path}.{k}")
            else:
                out += diff_paths(a[k], b[k], f"{path}.{k}")
    elif isinstance(a, list):
        if len(a) != len(b):
            out.append(path)
        for i, (x, y) in enumerate(zip(a, b)):
            out += diff_paths(x, y, f"{path}[{i}]")
    elif a != b:
        out.append(path)
    return out


def stage_and_verify(tag, dsdt, outname, manname):
    out, man = SCRATCH / outname, SCRATCH / manname
    r = run([STAGE, "--src", SCRATCH / "src", "--out", out,
             "--manifest", man, "--dsdt", dsdt])
    print(f"{tag} stage rc={r.returncode}: {(r.stdout + r.stderr).strip().splitlines()[-3:]}")
    if r.returncode != 0 or "staged 13 INFs (13 patched)" not in r.stdout \
            or "Traceback" in r.stderr:
        return None
    v = run([STAGE, "--verify", "--out", out, "--manifest", man])
    print(f"{tag} verify rc={v.returncode}: {v.stdout.strip()}")
    if v.returncode != 0 or "VERIFY PASS: 13 INFs" not in v.stdout:
        return None
    return json.loads(man.read_text())


def main():
    if "--seed" in sys.argv[1:]:
        audit = AUDIT.read_text(errors="replace")
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "audit-seed.md"
        try:
            seed.write_text(audit.replace("staged 13 INFs (13 patched)",
                                          "staged 99 INFs (99 patched)"))
            fails = validate(seed.read_text(errors="replace"))
            print(f"seed: flipped staged 13->99 in {seed}: rejects={len(fails)}")
            for f in fails:
                print(f"  {f}")
            if not fails:
                print("FAIL seed unexpectedly passed")
                return 0
            print("SEED_FAIL_OK expected rc1")
            return 1
        finally:
            cleanup()
    cleanup()  # fresh scratch
    audit = AUDIT.read_text(errors="replace")
    fails = validate(audit)
    if fails:
        for f in fails:
            print(f"FAIL {f}")
        print("FAIL")
        return 1
    print(f"PASS tokens STAGE9-AUDIT.md ({len(TOKENS)}) stage_sha={STAGE_SHA[:16]}")
    if sha(M8) != M8_SHA or sha(M9) != M9_SHA:
        print("FAIL dsdt sha drift")
        cleanup()
        print("FAIL")
        return 1
    try:
        targets = build_stage_seed(SCRATCH / "src")
        seed_bytes = sum((SCRATCH / "src" / r).stat().st_size for r in targets)
        print(f"seed targets={len(targets)} seed_bytes={seed_bytes}")
        if len(targets) != 13 or seed_bytes != 66930:
            print("FAIL seed size/count")
            return 1
        m8 = stage_and_verify("merged8", M8, "out8", "manifest8.json")
        m9 = stage_and_verify("merged9", M9, "out9", "manifest9.json")
        if m8 is None or m9 is None:
            print("FAIL stage/verify live")
            return 1
        if m8["summary"] != m9["summary"] or m9["summary"]["patched_inf_count"] != 13:
            print(f"FAIL summary mismatch 8={m8['summary']} 9={m9['summary']}")
            return 1
        print(f"PASS patched8=13 patched9=13 summary={m9['summary']}")
        if m8["infs"] != m9["infs"] or m8["checklist"] != m9["checklist"] \
                or m8["gap_hid_audit"] != m9["gap_hid_audit"] or m8["gaps"] != m9["gaps"]:
            print("FAIL per-INF/checklist/gap delta merged8 vs merged9")
            return 1
        print("PASS per-INF entries + checklist + gap audit identical")
        for e in m8["infs"]:
            rel = e["path"]
            if (SCRATCH / "out8" / rel).read_bytes() != (SCRATCH / "out9" / rel).read_bytes():
                print(f"FAIL staged bytes differ: {rel}")
                return 1
        print("PASS staged INF bytes identical (13/13)")
        dp = diff_paths(m8, m9)
        print(f"manifest_diff_nodes={len(dp)} paths={dp}")
        if sorted(dp) != ["manifest.dsdt.path", "manifest.dsdt.sha256",
                          "manifest.staging.out"]:
            print("FAIL manifest diff != named dsdt.path/sha + staging.out")
            return 1
        print("PASS manifest diff only dsdt.path, dsdt.sha256, staging.out; unexplained_deltas=0")
        spec = importlib.util.spec_from_file_location("stage", STAGE)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        d8, d9 = mod.parse_dsdt(M8), mod.parse_dsdt(M9)
        print(f"parse devices8={len(d8['devices'])} devices9={len(d9['devices'])} "
              f"psub8={d8['psub']} psub9={d9['psub']}")
        if d8["devices"] != d9["devices"] or d8["psub"] != d9["psub"]:
            print("FAIL parsed devices differ")
            return 1
        byname = {d["name"]: d for d in d9["devices"]}
        checks = [byname["LLC"]["hid"] == "QCOM148C" and byname["LLC"]["hrv"] == 1,
                  byname["BAME"]["hid"] == "QCOM140A" and byname["BAME"]["hrv"] is None,
                  byname["TSC1"]["hid"] == "STFT556A",
                  byname["UFS0"]["hid"] == "QCOM24A5",
                  "QWLN" not in byname]
        print(f"device checks LLC/BAME/TSC1/UFS0/QWLN-absent={checks}")
        if not all(checks):
            print("FAIL parsed device spot checks")
            return 1
        row24 = [r for r in m9["checklist"] if r["hid"] == "QCOM24A5"][0]
        print(f"QCOM24A5 verdict={row24['verdict']} devices={row24['devices']}")
        if row24["verdict"] != "NO-INF-INBOX-STORAGE":
            print("FAIL QCOM24A5 verdict")
            return 1
        print("PASS parsed devices identical; TSC1/STFT556A + UFS0/QCOM24A5 unchanged")
        return 0
    finally:
        cleanup()
    return 1


if __name__ == "__main__":
    rc = main()
    if rc == 0 and SCRATCH.exists():
        print("FAIL scratch present after cleanup")
        rc = 1
    if rc == 0:
        print("PASS")
    sys.exit(rc)
