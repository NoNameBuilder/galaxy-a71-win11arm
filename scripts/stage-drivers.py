#!/usr/bin/env python3
"""Stage patched Moorea (SM7150) WOA drivers for a future Windows image.

Stdlib only. Host-side prep only -- no image is built here.

Copies the pristine Moorea BSP tree (default tmp/phase-drivers2/moorea-pristine
@3a2f39bc612f648c1e12c6dfa38821229b0e95c7; cloned shallow there if absent)
to an output staging dir, applies the three A71 patches in patches/ plus,
after moorea-pil-pgm.patch, the PIL-ext patch
(patches/moorea-pil-ext-subsys.patch by default; --extra-patch overrides
its path) when that file is present -- if absent the patch is skipped with
a warning and the manifest records pil_ext_patch: PENDING (no crash).
After the PIL-ext slot, the audio SUBSYS patch
(patches/audio-subsys-fix.patch, step 5) is applied the same way --
absent skips with aud_patch: PENDING. After the audio slot, the
mcfg SUBSYS patch (patches/mcfg-subsys-fix.patch, step 6) is applied
the same way -- absent skips with mcfg_patch: PENDING. Staging then
emits a JSON manifest of every .inf (path/size/sha256, UTF-16LE-decoded
Models HWIDs + SUBSYS lines, patched flag, patched_by patch list) plus a
target-device checklist mapping DSDT _HID QCOMxxxx values
(acpi/perfect2/a71-perfect2.dsl if it exists, else
acpi/merged/a71-merged.dsl -- parsed, never hand-listed) to staging INFs
with a bind-ready verdict, and a gap_hid_audit for QCOM1409/QCOM24A5/QCOM2466.

Patch method replicates the prior patch-verification logs
(logs/phase-pil-inf.log, logs/phase-amss-inf.log; scripts/test-pil-regions.py):
INFs are UTF-16LE, so each patch's target INFs are decoded to a temp
UTF-8 copy, patched there with `git apply` (fallback `patch -p1`), then
re-encoded to their original encoding (UTF-16LE+BOM) in the staging tree.

Usage:
  stage-drivers.py [OUT] [--out DIR] [--src DIR] [--manifest PATH]
                   [--dsdt PATH] [--extra-patch PATH ...]
  stage-drivers.py --verify [OUT] [--manifest PATH]
OUT defaults to tmp/phase-drivers2/staging; manifest defaults to
out/driver-manifest.json. --verify re-hashes the staged INFs against the
manifest and exits 1 on any mismatch (seed-corruption check).
--extra-patch PATH (repeatable) replaces the default PIL-ext patch path
(patches/moorea-pil-ext-subsys.patch); extra patches are applied after
moorea-pil-pgm.patch in the order given. A missing extra-patch file is
skipped with a warning and recorded as pil_ext_patch: PENDING.
"""
import argparse
import hashlib
import json
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
EXPECTED_COMMIT = "3a2f39bc612f648c1e12c6dfa38821229b0e95c7"
REPO_URL = "https://github.com/Project-Aloha/windows_silicon_qcom_moorea"
PATCHES = [
    "patches/moorea-a71-subsys.patch",
    "patches/moorea-amss-subsys.patch",
    "patches/moorea-pil-pgm.patch",
]
# Applied after PATCHES[2]; graceful PENDING skip when absent (AQ lane owns
# the patch file -- this lane only integrates its application).
PIL_EXT_PATCH = "patches/moorea-pil-ext-subsys.patch"
# Step 5, applied after the PIL-ext slot; same graceful PENDING skip when
# absent (AUDWIN lane owns the patch file).
AUD_PATCH = "patches/audio-subsys-fix.patch"
# Step 6, applied after the audio slot; same graceful PENDING skip when
# absent (MCFG lane owns the patch file).
MCFG_PATCH = "patches/mcfg-subsys-fix.patch"
DEFAULT_SRC = "tmp/phase-drivers2/moorea-pristine"
DEFAULT_OUT = "tmp/phase-drivers2/staging"
GAP_HIDS = ("QCOM1409", "QCOM24A5", "QCOM2466")
# Sister/inbox evidence strings (lane AR audit, logs/phase-drivers2-gap-audit.log;
# Silicium-ACPI@d95abf4 surya/a52q DSDTs + decoded Moorea@3a2f39b BSP scan).
# BSP INF line counts in the manifest are computed, not taken from here.
GAP_HID_META = {
    "QCOM1409": {
        "sister_dsdt_devices": "surya MMU0+MMU1 QCOM1409; a52q MMU0+MMU1 QCOM0809 (SM7125 analog)",
        "inbox_evidence": "n/a -- BSP INF present (REV-only); no inbox claim",
        "bsp_dt_evidence": "n/a",
    },
    "QCOM24A5": {
        "sister_dsdt_devices": "surya UFS0, a52q UFS0 (both QCOM24A5)",
        "inbox_evidence": "none in BSP text (no inbox/storahci/stornvme/UfsD hits in decoded Moorea@3a2f39b scan)",
        "bsp_dt_evidence": "docs/DTs sdmmagpie-qrd ufshc@1d84000 compatible=qcom,ufshc",
    },
    "QCOM2466": {
        "sister_dsdt_devices": "surya SDC2, a52q SDC2 (both QCOM2466)",
        "inbox_evidence": "none in BSP text (no inbox/sdhci-driver hits in decoded Moorea@3a2f39b scan)",
        "bsp_dt_evidence": "docs/DTs sdmmagpie-qrd sdhci@8804000 compatible=qcom,sdhci-msm-v5",
    },
}
DEFAULT_MANIFEST = "out/driver-manifest.json"
DSDT_CANDIDATES = ["acpi/perfect2/a71-perfect2.dsl", "acpi/merged/a71-merged.dsl", "acpi/merged8/a71-merged8.dsl"]
# Storage controllers ship no Moorea BSP INF; in-box Windows drivers bind
# these HIDs on sisters (scripts/audit-infs.py STORAGE_NOTE).
INBOX_HIDS = {"QCOM24A5", "QCOM2466"}

HWID_RE = re.compile(
    r"\b([A-Za-z][A-Za-z0-9_]*)\\((?:VEN_QCOM&DEV_|QCOM)([0-9A-Fa-f]{4})"
    r"(?:&[A-Za-z0-9_]+)*)")


def abspath(p):
    p = pathlib.Path(p)
    return p if p.is_absolute() else ROOT / p


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def decode_inf(raw):
    """(text, encoding-label, re-encode-fn) -- BOM-aware, CRLF preserved."""
    if raw[:2] == b"\xff\xfe":
        try:
            text = raw.decode("utf-16")
        except UnicodeDecodeError as e:
            raise SystemExit(f"FAIL: INF utf-16 decode failed: {e}")
        return (text,
                lambda t: b"\xff\xfe" + t.encode("utf-16-le"))
    if raw[:2] == b"\xfe\xff":
        try:
            text = raw.decode("utf-16")
        except UnicodeDecodeError as e:
            raise SystemExit(f"FAIL: INF utf-16 decode failed: {e}")
        return (text,
                lambda t: b"\xfe\xff" + t.encode("utf-16-be"))
    return (raw.decode("utf-8", "surrogateescape"),
            lambda t: t.encode("utf-8", "surrogateescape"))


def inf_encoding_label(raw):
    if raw[:2] == b"\xff\xfe":
        return "utf-16le-bom"
    if raw[:2] == b"\xfe\xff":
        return "utf-16be-bom"
    return "utf-8"


def scan_infs(tree):
    return sorted((p for p in tree.rglob("*")
                   if p.is_file() and p.suffix.lower() == ".inf"),
                  key=lambda p: p.relative_to(tree).as_posix())


def parse_hwids(text):
    """Sorted unique full HWID strings + their QCOM codes, from INF text."""
    hwids, codes = set(), set()
    for line in text.splitlines():
        if "=" not in line:
            continue
        for m in HWID_RE.finditer(line):
            hwids.add(m.group(0))
            codes.add(m.group(3).upper())
    return sorted(hwids), sorted(codes)


def subsys_lines(text):
    return [ln.strip() for ln in text.splitlines() if "&SUBSYS_" in ln]


def patch_targets(patch_path):
    """Ordered unique `+++ b/<path>` targets of a patch."""
    out = []
    for line in patch_path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("+++ b/"):
            rel = line[6:].strip()
            if rel not in out:
                out.append(rel)
    return out


def apply_patch(staging, patch_path):
    """Replicate prior verification method: decoded temp copy + git apply."""
    try:
        targets = patch_targets(patch_path)
    except OSError as e:
        raise SystemExit(f"FAIL: cannot read patch {patch_path}: {e}")
    if not targets:
        raise SystemExit(f"FAIL: no targets parsed from {patch_path}")
    for rel in targets:
        rp = pathlib.PurePosixPath(rel)
        if rp.is_absolute() or not rp.parts or ".." in rp.parts:
            raise SystemExit(f"FAIL: patch target escapes staging: {rel}")
        if not (staging / rel).resolve().is_relative_to(staging.resolve()):
            raise SystemExit(f"FAIL: patch target escapes staging: {rel}")
    work = staging.parent / f".decoded-{patch_path.stem}"
    if work.is_symlink() or work.exists():
        try:
            if work.is_dir() and not work.is_symlink():
                shutil.rmtree(work)
            else:
                work.unlink()
        except OSError as e:
            raise SystemExit(f"FAIL: cannot clear decoded work {work}: {e}")
    encoders = {}
    try:
        for rel in targets:
            src = staging / rel
            if not src.is_file():
                raise SystemExit(f"FAIL: patch target missing in staging: {rel}")
            text, encode = decode_inf(src.read_bytes())
            encoders[rel] = encode
            dst = work / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(text, encoding="utf-8", errors="surrogateescape",
                           newline="")
    except (OSError, UnicodeError) as e:
        raise SystemExit(f"FAIL: cannot decode patch target: {e}")
    proc = subprocess.run(
        ["git", "apply", "--whitespace=nowarn", str(patch_path.resolve())],
        cwd=work, capture_output=True, text=True)
    method = "git apply --whitespace=nowarn on decoded temp copy"
    if proc.returncode != 0:
        proc = subprocess.run(
            ["patch", "-p1", "-i", str(patch_path.resolve())],
            cwd=work, capture_output=True, text=True)
        method = "patch -p1 on decoded temp copy (git apply fallback)"
    if proc.returncode != 0:
        raise SystemExit(
            f"FAIL: patch {patch_path.name} exit={proc.returncode} "
            f"(work kept at {work})\n{proc.stdout}{proc.stderr}")
    try:
        for rel in targets:
            text = (work / rel).read_text(encoding="utf-8",
                                          errors="surrogateescape")
            target = staging / rel
            if target.is_symlink() or not target.resolve().is_relative_to(
                    staging.resolve()):
                raise SystemExit(f"FAIL: patch target escapes staging: {rel}")
            if target.exists():
                target.chmod(target.stat().st_mode & 0o7777 | 0o200)
            target.write_bytes(encoders[rel](text))
        shutil.rmtree(work)
    except (OSError, UnicodeError) as e:
        raise SystemExit(f"FAIL: cannot write patched INF: {e}")
    try:
        rel_file = patch_path.resolve().relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        rel_file = str(patch_path)
    return {"file": rel_file,
            "sha256": sha256_file(patch_path),
            "targets": targets, "method": method, "applied": True}


# --- DSDT parsing (mirrors scripts/test-amss-acpi.py comment stripping) ---

def strip_comments(text):
    out, i, in_str = [], 0, False
    while i < len(text):
        c = text[i]
        if in_str:
            out.append(c)
            in_str = c != '"'
        elif c == '"':
            in_str = True
            out.append(c)
        elif text.startswith("/*", i):
            j = text.find("*/", i + 2)
            j = len(text) if j < 0 else j + 2
            out.append("".join("\n" if ch == "\n" else " " for ch in text[i:j]))
            i = j - 1
        elif text.startswith("//", i):
            j = text.find("\n", i)
            j = len(text) if j < 0 else j
            out.append(" " * (j - i))
            i = j - 1
        else:
            out.append(c)
        i += 1
    return "".join(out)


def brace_block(text, start):
    """Text[start:first-{ .. matching }] or ''."""
    brace = text.find("{", start)
    if brace < 0:
        return ""
    depth, end = 0, brace
    while end < len(text):
        depth += text[end] == "{"
        depth -= text[end] == "}"
        end += 1
        if depth == 0:
            break
    return text[brace:end]


def resolve_sub(segment, psub, clean):
    """Effective _SUB in a device/scope segment, or None."""
    if re.search(r"Alias\s*\(\s*\\_SB\.PSUB\s*,\s*_SUB\s*\)", segment):
        return psub
    m = re.search(r'Name\s*\(\s*_SUB\s*,\s*"([^"]+)"\s*\)', segment)
    if m:
        return m.group(1)
    mm = re.search(r"Method\s*\(\s*_SUB\b", segment)
    if mm:
        rets = re.findall(r'Return\s*\(\s*(?:"([^"]+)"|(\\_SB\.PSUB))\s*\)',
                          brace_block(segment, mm.end()))
        if rets:
            return rets[-1][0] or psub
    return None


def _hrv_int(s):
    t = s[2:] if s[:2].lower() == "0x" else s
    if len(t.lstrip("0")) > 20:  # absurd magnitude; also avoids digit-limit int()
        return None
    try:
        v = int(s, 0)
    except ValueError:  # >4300-digit runs hit the int conversion digit limit
        return None
    return v if v.bit_length() <= 64 else None


def resolve_hrv(segment, clean):
    m = re.search(r"\bName\s*\(\s*_HRV\s*,\s*(0x[0-9A-Fa-f]+|\d+)\s*\)", segment)
    if m:
        return _hrv_int(m.group(1))
    m = re.search(r"Alias\s*\(\s*\\_SB\.([A-Za-z0-9_]+)\s*,\s*_HRV\s*\)", segment)
    if m:
        g = re.search(rf"\bName\s*\(\s*{m.group(1)}\s*,\s*(0x[0-9A-Fa-f]+|\d+)\s*\)",
                      clean)
        if g:
            return _hrv_int(g.group(1))
    return None


def parse_dsdt(path):
    if not path.is_file():
        raise SystemExit(f"FAIL: cannot read DSDT {path}: not a regular file")
    try:
        raw = path.read_text(encoding="utf-8", errors="replace")
    except OSError as e:
        raise SystemExit(f"FAIL: cannot read DSDT {path}: {e}")
    clean = strip_comments(raw)
    m = re.search(r'Name\s*\(\s*PSUB\s*,\s*"([^"]+)"\s*\)', clean)
    psub = m.group(1) if m else None
    # Scope(\_SB.<DEV>) _SUB overrides/additions (sister PILC pattern).
    scope_sub = {}
    for sm in re.finditer(r"Scope\s*\(\s*\\_SB\.([A-Za-z0-9_]+)\s*\)", clean):
        sub = resolve_sub(brace_block(clean, sm.end()), psub, clean)
        if sub:
            scope_sub[sm.group(1)] = sub
    devices = []
    for dm in re.finditer(r"\bDevice\s*\(\s*([A-Za-z0-9_]+)\s*\)", clean):
        block = brace_block(clean, dm.end())
        # Direct segment only: stop at first nested Device (child HID/Sub).
        nested = re.search(r"\bDevice\s*\(", block[1:])
        seg = block[:1 + nested.start()] if nested else block
        hm = re.search(r'Name\s*\(\s*_HID\s*,\s*"([^"]+)"\s*\)', seg)
        if not hm:
            continue
        cid_m = re.search(r"_CID\s*,\s*Package\s*\([^)]*\)\s*\{([^}]*)\}", seg, re.S)
        if cid_m:
            cids = re.findall(r'"([^"]+)"', cid_m.group(1))
        else:
            cm = re.search(r'Name\s*\(\s*_CID\s*,\s*"([^"]+)"\s*\)', seg)
            cids = [cm.group(1)] if cm else []
        devices.append({
            "name": dm.group(1), "hid": hm.group(1), "cid": cids,
            "subsys": resolve_sub(seg, psub, clean) or scope_sub.get(dm.group(1)),
            "hrv": resolve_hrv(seg, clean),
        })
    return {"psub": psub, "devices": devices}


def build_checklist(inf_entries, dsdt):
    by_code = {}
    for e in inf_entries:
        for code in e["hid_codes"]:
            by_code.setdefault(code, []).append(e)
    by_hid = {}
    for d in dsdt["devices"]:
        if d["hid"].upper().startswith("QCOM"):
            by_hid.setdefault(d["hid"].upper(), []).append(d)
    rows = []
    for hid in sorted(by_hid):
        devs = by_hid[hid]
        code = hid[4:]
        matching = by_code.get(code, [])
        subs = sorted({d["subsys"] for d in devs if d["subsys"]})
        hwids = sorted({h for e in matching for h in e["hid_models"]
                        if re.search(rf"(?:DEV_|QCOM){re.escape(code)}\b", h, re.I)})
        sec = [h for h in hwids if "&SUBSYS_SEC07150" in h]
        # plain = HWID ends at the code (allow URS &HOST/&FUNCTION role suffix)
        plain = [h for h in hwids
                 if re.search(rf"(?:DEV_|QCOM){re.escape(code)}(?:&(?:HOST|FUNCTION))?$",
                              h, re.I)]
        revs = sorted({m.group(1) for h in hwids
                       for m in [re.search(r"&REV_([0-9A-Fa-f]+)", h)] if m})
        inf_subs = sorted({m.group(1) for h in hwids
                           for m in [re.search(r"&SUBSYS_(\w+)", h)] if m})
        if not matching:
            if hid in INBOX_HIDS:
                verdict = "NO-INF-INBOX-STORAGE"
                detail = ("no Moorea BSP INF; in-box Windows driver binds "
                          "this HID on sisters (audit-infs.py STORAGE_NOTE)")
            else:
                verdict = "NO-INF-GAP"
                detail = "no staged INF targets this HID"
        elif sec and "SEC07150" in subs:
            verdict = "READY-SEC07150-PATCHED"
            detail = (f"INF has SUBSYS_SEC07150 ({len(sec)} HWID(s)); "
                      f"DSDT _SUB resolves {subs}")
        elif plain:
            verdict = "READY-PLAIN-HID"
            detail = f"plain-HID INF line(s): {plain[:4]}"
        elif inf_subs:
            verdict = "GAP-SUBSYS-NOT-IN-INF"
            detail = (f"INF SUBSYS={inf_subs} but no SEC07150 line; "
                      f"DSDT _SUB={subs or 'none'}")
        elif revs:
            verdict = "GAP-REV-ONLY"
            detail = (f"INF HWIDs are REV-qualified only (REV={revs}); DSDT "
                      f"_HRV={[d['hrv'] for d in devs]} -- REV match unproven")
        else:
            verdict = "GAP-QUALIFIED-ONLY"
            detail = f"INF HWIDs carry qualifiers only: {hwids[:4]}"
        rows.append({
            "hid": hid, "code": code,
            "devices": [{"name": d["name"], "cid": d["cid"],
                         "subsys": d["subsys"], "hrv": d["hrv"]} for d in devs],
            "dsdt_subsys": subs,
            "inf_present": bool(matching),
            "infs": [e["path"] for e in matching],
            "inf_hwids": hwids,
            "inf_subsys": inf_subs,
            "patched": any(e["patched"] for e in matching),
            "patched_by": sorted({p for e in matching for p in e.get("patched_by", [])}),
            "verdict": verdict, "detail": detail,
        })
    return rows


def build_gap_audit(infs, checklist, gap_line_counts):
    """Gap-HID rows: computed BSP INF evidence + audited sister/inbox meta."""
    by_hid = {r["hid"]: r for r in checklist}
    rows = []
    for hid in GAP_HIDS:
        code = hid[4:]
        row = by_hid.get(hid)
        meta = GAP_HID_META[hid]
        if row is None:
            verdict = "UNKNOWN-needs-device-test"
        elif not row["inf_present"]:
            verdict = "BSP-INF-missing-proven"
        elif row["verdict"] == "GAP-REV-ONLY":
            verdict = "UNKNOWN-needs-device-test"
        else:
            verdict = "UNKNOWN-needs-device-test"
        rows.append({
            "hid": hid, "code": code,
            "dsdt_devices": [d["name"] for d in row["devices"]] if row else [],
            "dsdt_subsys": row["dsdt_subsys"] if row else [],
            "checklist_verdict": row["verdict"] if row else None,
            "bsp_inf_present": bool(row and row["inf_present"]),
            "bsp_infs": row["infs"] if row else [],
            "bsp_inf_unique_hwids": row["inf_hwids"] if row else [],
            "bsp_inf_decoded_lines": gap_line_counts.get(code, 0),
            "sister_dsdt_devices": meta["sister_dsdt_devices"],
            "inbox_evidence": meta["inbox_evidence"],
            "bsp_dt_evidence": meta["bsp_dt_evidence"],
            "verdict": verdict,
        })
    return rows


def ensure_pristine(src):
    if src.is_dir() and scan_infs(src):
        if (src / ".git").exists():
            head = subprocess.run(["git", "-C", str(src), "rev-parse", "HEAD"],
                                  capture_output=True, text=True)
            commit = head.stdout.strip() if head.returncode == 0 else None
            if commit != EXPECTED_COMMIT:
                raise SystemExit(
                    f"FAIL: pristine src {src} HEAD={commit} != {EXPECTED_COMMIT}")
            return commit
        return None  # plain tree copy, no .git to verify against
    if src.exists():
        raise SystemExit(f"FAIL: src {src} exists but holds no .inf files")
    try:
        src.parent.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        raise SystemExit(f"FAIL: cannot create src parent {src.parent}: {e}")
    print(f"cloning {REPO_URL} -> {src} @{EXPECTED_COMMIT[:7]} (shallow)")
    for cmd in (["git", "clone", "--depth", "1", "--no-checkout", REPO_URL, str(src)],
                ["git", "-C", str(src), "fetch", "--depth", "1", "origin",
                 EXPECTED_COMMIT],
                ["git", "-C", str(src), "checkout", "--detach", EXPECTED_COMMIT]):
        proc = subprocess.run(cmd, capture_output=True, text=True)
        if proc.returncode != 0:
            raise SystemExit(f"FAIL: {' '.join(cmd)} exit={proc.returncode}\n"
                             f"{proc.stdout}{proc.stderr}")
    head = subprocess.run(["git", "-C", str(src), "rev-parse", "HEAD"],
                          capture_output=True, text=True).stdout.strip()
    if head != EXPECTED_COMMIT:
        raise SystemExit(f"FAIL: cloned HEAD={head} != {EXPECTED_COMMIT}")
    return head


def fresh_tree(out):
    """Remove+recreate out; only inside ROOT/tmp (scratch) may we delete."""
    if out.is_symlink() and not out.exists():  # broken link: unlink, never follow
        try:
            out.unlink()
        except OSError as e:
            raise SystemExit(f"FAIL: cannot clear out {out}: {e}")
    resolved = out.resolve()
    if not resolved.is_relative_to((ROOT / "tmp").resolve()):
        if out.exists():
            raise SystemExit(f"FAIL: out {out} exists outside tmp/ and is not "
                             "scratch -- remove it manually, then re-run")
    elif out.exists():
        # File/symlink in scratch: unlink it (rmtree would NotADirectoryError);
        # only reached inside tmp/, the guard above covers outside paths.
        try:
            if out.is_dir() and not out.is_symlink():
                shutil.rmtree(out)
            else:
                out.unlink()
        except OSError as e:
            raise SystemExit(f"FAIL: cannot clear out {out}: {e}")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        raise SystemExit(f"FAIL: cannot create out {out}: {e}")


def cmd_stage(src, out, manifest_path, dsdt_path, extra_patches=None):
    src_res, out_res = src.resolve(), out.resolve()
    if src_res == out_res or out_res.is_relative_to(src_res) \
            or src_res.is_relative_to(out_res):
        raise SystemExit(f"FAIL: out {out} overlaps src {src}; "
                         "staging would delete or write into the source tree")
    if manifest_path.is_symlink():
        raise SystemExit(f"FAIL: manifest path is a symlink: {manifest_path}")
    commit = ensure_pristine(src)
    if dsdt_path is None:
        for cand in DSDT_CANDIDATES:
            if (ROOT / cand).exists():
                dsdt_path = ROOT / cand
                break
    if dsdt_path is None or not dsdt_path.exists():
        raise SystemExit(f"FAIL: no DSDT at {DSDT_CANDIDATES} (or --dsdt)")
    before = {}
    try:
        for p in scan_infs(src):
            rel = p.relative_to(src).as_posix()
            before[rel] = (sha256_file(p), p.stat().st_size)
    except OSError as e:
        raise SystemExit(f"FAIL: cannot read src INF {p}: {e}")
    fresh_tree(out)
    try:
        shutil.copytree(src, out, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns(".git"))
    except (OSError, shutil.Error) as e:
        raise SystemExit(f"FAIL: cannot copy src {src} to {out}: {e}")
    patches_done, patched_paths = [], set()
    patched_by = {}

    def record(done):
        patches_done.append(done)
        patched_paths.update(done["targets"])
        for t in done["targets"]:
            patched_by.setdefault(t, []).append(done["file"])
        print(f"applied {done['file']}: {len(done['targets'])} INF(s) "
              f"[{done['method']}]")

    for rel in PATCHES:
        record(apply_patch(out, ROOT / rel))
    # PIL-ext slot: --extra-patch replaces the default path(s); a missing
    # file here is a graceful PENDING skip, not a crash (base patches above
    # are still mandatory and fail hard when missing/broken).
    pil_ext_patch = "PENDING"
    extra_candidates = extra_patches if extra_patches is not None else [PIL_EXT_PATCH]
    for cand in extra_candidates:
        cand_path = pathlib.Path(cand) if pathlib.Path(cand).is_absolute() else ROOT / cand
        if not cand_path.is_file():
            print(f"WARNING: extra patch missing, skipping (pil_ext_patch: PENDING): {cand}")
            continue
        record(apply_patch(out, cand_path))
        pil_ext_patch = "APPLIED"
    # Step 5: audio SUBSYS patch after pil-ext; graceful PENDING skip
    # like the pil-ext slot above (preceding PATCHES stay mandatory).
    aud_patch = "PENDING"
    aud_path = ROOT / AUD_PATCH
    if not aud_path.is_file():
        print(f"WARNING: audio patch missing, skipping (aud_patch: PENDING): {AUD_PATCH}")
    else:
        record(apply_patch(out, aud_path))
        aud_patch = "APPLIED"
    # Step 6: mcfg SUBSYS patch after audio; graceful PENDING skip
    # like the pil-ext/audio slots above (preceding PATCHES stay mandatory).
    mcfg_patch = "PENDING"
    mcfg_path = ROOT / MCFG_PATCH
    if not mcfg_path.is_file():
        print(f"WARNING: mcfg patch missing, skipping (mcfg_patch: PENDING): {MCFG_PATCH}")
    else:
        record(apply_patch(out, mcfg_path))
        mcfg_patch = "APPLIED"
    infs = []
    gap_line_counts = {hid[4:]: 0 for hid in GAP_HIDS}
    for p in scan_infs(out):
        rel = p.relative_to(out).as_posix()
        try:
            raw = p.read_bytes()
        except OSError as e:
            raise SystemExit(f"FAIL: cannot read staged INF {rel}: {e}")
        text, _ = decode_inf(raw)
        for code in gap_line_counts:
            gap_line_counts[code] += sum(
                1 for ln in text.splitlines()
                if re.search(rf"(?:DEV_|QCOM){code}\b", ln, re.I))
        hwids, codes = parse_hwids(text)
        sha_after = hashlib.sha256(raw).hexdigest()
        is_patched = rel in patched_paths and before.get(rel, (None,))[0] != sha_after
        if rel in patched_paths and not is_patched:
            raise SystemExit(f"FAIL: {rel} is a patch target but unchanged")
        if rel not in before:
            raise SystemExit(f"FAIL: staged INF not in src: {rel}")
        infs.append({
            "path": rel,
            "size": len(raw), "size_before": before[rel][1],
            "sha256_before": before[rel][0], "sha256_after": sha_after,
            "encoding": inf_encoding_label(raw),
            "hid_models": hwids, "hid_codes": codes,
            "subsys_lines": subsys_lines(text),
            "patched": is_patched,
            "patched_by": list(patched_by.get(rel, [])) if is_patched else [],
        })
    dsdt = parse_dsdt(dsdt_path)
    checklist = build_checklist(infs, dsdt)
    dsdt_codes = {d["hid"][4:].upper() for d in dsdt["devices"]
                  if d["hid"].upper().startswith("QCOM")}
    dsdt_cids = {c[4:].upper() for d in dsdt["devices"] for c in d["cid"]
                 if c.upper().startswith("QCOM")}
    inf_codes = {c for e in infs for c in e["hid_codes"]}
    summary = {
        "inf_total": len(infs),
        "pil_ext_patch": pil_ext_patch,
        "aud_patch": aud_patch,
        "mcfg_patch": mcfg_patch,
        "patched_inf_count": sum(e["patched"] for e in infs),
        "sec07150_subsys_lines": sum(
            1 for e in infs for ln in e["subsys_lines"] if "SEC07150" in ln),
        "checklist_total": len(checklist),
        "ready_count": sum(r["verdict"].startswith("READY") for r in checklist),
        "gap_count": sum(r["verdict"].startswith("GAP") for r in checklist),
        "no_inf_count": sum(r["verdict"].startswith("NO-INF") for r in checklist),
    }
    manifest = {
        "schema": 1, "generated_by": "scripts/stage-drivers.py",
        "source": {"repo": REPO_URL, "commit_expected": EXPECTED_COMMIT,
                   "commit": commit, "src": src.relative_to(ROOT).as_posix()
                   if is_relative(src, ROOT) else str(src)},
        "staging": {"out": out.relative_to(ROOT).as_posix()
                    if is_relative(out, ROOT) else str(out)},
        "dsdt": {"path": dsdt_path.relative_to(ROOT).as_posix()
                 if is_relative(dsdt_path, ROOT) else str(dsdt_path),
                 "sha256": sha256_file(dsdt_path), "psub": dsdt["psub"],
                 "rule": "perfect2 if exists else merged (or --dsdt)"},
        "patches": patches_done,
        "pil_ext_patch": pil_ext_patch,
        "aud_patch": aud_patch,
        "mcfg_patch": mcfg_patch,
        "summary": summary,
        "infs": infs,
        "patched_by_note": "per-INF patched_by lists patch files that changed it",
        "checklist": checklist,
        "gap_hid_audit": build_gap_audit(infs, checklist, gap_line_counts),
        "gaps": {
            "hids_without_inf": [r["hid"] for r in checklist if not r["inf_present"]],
            "inf_hid_codes_without_dsdt_hid_or_cid":
                sorted(inf_codes - dsdt_codes - dsdt_cids),
        },
    }
    try:
        manifest_path.parent.mkdir(parents=True, exist_ok=True)
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    except (OSError, ValueError) as e:
        raise SystemExit(f"FAIL: cannot write manifest {manifest_path}: {e}")
    print(f"staged {summary['inf_total']} INFs ({summary['patched_inf_count']} patched) "
          f"-> {out} (pil_ext_patch: {pil_ext_patch})")
    print(f"checklist: {summary['checklist_total']} HIDs "
          f"ready={summary['ready_count']} gap={summary['gap_count']} "
          f"no-inf={summary['no_inf_count']}")
    print(f"manifest: {manifest_path}")
    return 0


def is_relative(p, base):
    try:
        p.resolve().relative_to(base.resolve())
        return True
    except ValueError:
        return False


def _reject_dup_keys(pairs):
    obj = {}
    for k, v in pairs:
        if k in obj:
            raise ValueError(f"duplicate key {k!r}")
        obj[k] = v
    return obj


def cmd_verify(out, manifest_path):
    if not manifest_path.is_file():
        print(f"FAIL: manifest missing: {manifest_path}")
        return 1
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"),
                              object_pairs_hook=_reject_dup_keys)
    except (OSError, UnicodeDecodeError, ValueError) as e:
        print(f"VERIFY FAIL: manifest unparseable {manifest_path}: {e}")
        return 1
    infs = manifest.get("infs", []) if isinstance(manifest, dict) else None
    if not isinstance(infs, list) or not all(
            isinstance(e, dict) and isinstance(e.get("path"), str) for e in infs):
        print(f"VERIFY FAIL: manifest bad shape {manifest_path}")
        return 1
    entries = {e["path"]: e for e in infs}
    if len(entries) != len(infs):
        print(f"VERIFY FAIL: manifest bad shape {manifest_path} (duplicate paths)")
        return 1
    scanned = {p.relative_to(out).as_posix(): p for p in scan_infs(out)} \
        if out.is_dir() else {}
    bad, ignored = [], []
    for rel in sorted(set(entries) | set(scanned)):
        if rel not in scanned:
            bad.append(f"MISSING {rel}")
        elif rel not in entries:
            # ponytail: allowlist exact third-party package path only
            # (TASSTAGE sec3b): tas256X_win INF has no QCOM HWID, so a
            # Moorea-only manifest can never list it. Upgrade path: if a
            # second parser-invisible package is staged, list its exact
            # path here too -- do not generalize to "ignore non-QCOM".
            # UKESTAGE: uke_ufs/uke_ufs.inf (ACPI\QCOM24A5) staged
            # outside Moorea tree, Moorea manifest never lists it.
            if rel in ("tas256X_win/tas256X_win.inf", "fingertips556a/FingerTipS556A.inf", "uke_ufs/uke_ufs.inf"):
                ignored.append(rel)
            else:
                bad.append(f"EXTRA {rel}")
        else:
            p = scanned[rel]
            try:
                ok = sha256_file(p) == entries[rel].get("sha256_after") \
                    and p.stat().st_size == entries[rel].get("size")
            except OSError:
                ok = False
            if not ok:
                bad.append(f"HASH-MISMATCH {rel}")
    for rel in ignored:
        print(f"  EXTRA-IGNORED {rel} (allowlisted tas256X_win/fingertips556a/uke_ufs)")
    if bad:
        print(f"VERIFY FAIL: {len(bad)} mismatch(es) in {out} vs {manifest_path}")
        for b in bad[:50]:
            print(" ", b)
        return 1
    print(f"VERIFY PASS: {len(entries)} INFs match {manifest_path} hashes")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("out_pos", nargs="?", help=f"staging dir (default {DEFAULT_OUT})")
    ap.add_argument("--out", dest="out_opt", help="staging dir (overrides positional)")
    ap.add_argument("--src", "--source", dest="src", default=DEFAULT_SRC)
    ap.add_argument("--manifest", default=DEFAULT_MANIFEST)
    ap.add_argument("--dsdt", help="DSDT .dsl override")
    ap.add_argument("--extra-patch", action="append", default=None, metavar="PATH",
                    help=f"extra patch applied after {PATCHES[2]}; repeatable. "
                         f"Replaces the default PIL-ext path {PIL_EXT_PATCH}; a "
                         "missing file is skipped with pil_ext_patch: PENDING")
    ap.add_argument("--verify", action="store_true",
                    help="re-hash a staged tree against the manifest; exit 1 on mismatch")
    args = ap.parse_args()
    if args.out_pos and args.out_opt:
        ap.error("give staging dir positionally OR via --out, not both")
    out = abspath(args.out_opt or args.out_pos or DEFAULT_OUT)
    manifest_path = abspath(args.manifest)
    if args.verify:
        return cmd_verify(out, manifest_path)
    return cmd_stage(abspath(args.src), out, manifest_path,
                     abspath(args.dsdt) if args.dsdt else None,
                     args.extra_patch)


if __name__ == "__main__":
    sys.exit(main())
