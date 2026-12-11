#!/usr/bin/env python3
"""SPECX2 harness (stdlib only).

Asset-name / pending-token consistency v2 across BISECT-PROTOCOL /
OUTCOME-AUDIT / PHOTO-INTAKE / TEST-GUIDE / README vs ASSETS3-AUDIT
sec.2 live catalog (13 present imgs, size+sha256) + proposed
Mu-a71-boot12-fd12.img + absent pending Mu-a71-boot-r09rev.img.

Checks:
- ASSETS3 canon count == 13; ASSETS2 sec.3 embedded-FD map agrees on
  img sha for every ASSETS3 img
- census print per doc x img (13 + boot12-fd12 + r09rev-pending);
  each ASSETS3 img in >=1 doc (incl. ASSETS3 source doc)
- r09rev: Mu-a71-boot-r09rev.img + pending-build on >=1 line in each
  of protocol/OUTCOME/intake; no 64hex and no >=6-digit size token on
  any line naming r09rev img in any of the 5 docs (invented-digit guard)
- wrong-token detection for PRESENT imgs (ASSETS3 values): any 64hex
  on a line naming an img must be that img's sha or its ASSETS2
  embedded-FD sha; abbreviated prefix...suffix must match an img on
  the line; table-line sizes must be canonical or ref tokens
  1533952/3145728; assets rows claiming a sha must carry canonical
  sha+size. TEST-GUIDE token checks run on its assets section only
  (census presence is full-doc); README exempt from unknown-.img
  check (generic boot.img inside AP prose).

Usage: python3 scripts/test-specx2.py [--seed]
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
--seed: flip r09rev token (Mu-a71-boot-r09rev.img -> ...r09revX.img)
in a tmp/phase-specx2/ protocol copy, verify copy -> FAIL rc1
expected; production protocol untouched, seed copy removed.
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-specx2"
PROPOSED = "Mu-a71-boot12-fd12.img"
PENDING = "Mu-a71-boot-r09rev.img"
REF_SIZES = {1533952, 3145728}

fails = []
passes = 0


def check(cond, label):
    global passes
    if cond:
        passes += 1
        print(f"PASS {label}")
    else:
        fails.append(label)
        print(f"FAIL {label}")


def read_rel(rel):
    p = ROOT / rel
    return p.read_text(errors="replace") if p.exists() else None


def parse_assets3(text):
    """ASSETS3 sec.2 table -> {basename: (size, sha)}."""
    m = re.search(r"## 2\..*?\n(.*?)\nNo mismatch", text, re.S)
    sec = m.group(1) if m else ""
    canon = {}
    for line in sec.splitlines():
        im = re.search(r"`out/([A-Za-z0-9._-]+\.img)`", line)
        sm = re.search(r"\|\s*(\d+) B", line)
        hexes = re.findall(r"\b([0-9a-f]{64})\b", line)
        if im and sm and hexes:
            canon[im.group(1)] = (int(sm.group(1)), hexes[0])
    return canon


def parse_assets2_fd(text):
    """ASSETS2 sec.3 table -> {basename: (size, sha, fd_sha|None)}."""
    m = re.search(r"## 3\..*?\n(.*?)\n## 4\.", text, re.S)
    sec = m.group(1) if m else ""
    out = {}
    for line in sec.splitlines():
        im = re.search(r"`out/([A-Za-z0-9._-]+\.img)`", line)
        sm = re.search(r"\|\s*(\d+) B", line)
        hexes = re.findall(r"\b([0-9a-f]{64})\b", line)
        if im and sm and hexes:
            out[im.group(1)] = (int(sm.group(1)), hexes[0],
                                hexes[1] if len(hexes) > 1 else None)
    return out


def verify(protocol_text=None):
    assets3 = read_rel("ASSETS3-AUDIT.md")
    check(assets3 is not None, "present ASSETS3-AUDIT.md")
    if assets3 is None:
        return
    canon = parse_assets3(assets3)
    check(len(canon) == 13, f"ASSETS3 canonical img count == 13 (got {len(canon)})")
    check("Mu-a71-boot-r09rev.img ABSENT" in assets3, "ASSETS3 r09rev ABSENT token")
    check("Mu-a71-boot12-fd12.img ABSENT" in assets3, "ASSETS3 boot12-fd12 ABSENT token")

    assets2 = read_rel("ASSETS2-AUDIT.md")
    fdmap = parse_assets2_fd(assets2) if assets2 else {}
    for name, (size, sha) in canon.items():
        a2 = fdmap.get(name)
        check(a2 is not None and a2[0] == size and a2[1] == sha,
              f"ASSETS3 vs ASSETS2 size/sha agree {name}")

    proto = protocol_text if protocol_text is not None else read_rel("BISECT-PROTOCOL.md")
    tg_full = read_rel("TEST-GUIDE.md")
    tg_assets = None
    if tg_full:
        idx = tg_full.find("## Boot image assets")
        tg_assets = tg_full[idx:] if idx >= 0 else None
    docs_full = {
        "BISECT-PROTOCOL": proto,
        "OUTCOME": read_rel("OUTCOME-AUDIT.md"),
        "PHOTO-INTAKE": read_rel("PHOTO-INTAKE.md"),
        "TEST-GUIDE": tg_full,
        "README": read_rel("README.md"),
    }
    for name, text in docs_full.items():
        if text is None:
            print(f"STATE {name} ABSENT (snapshot-or-absent)")
            check(False, f"present {name}")
    present_docs = {k: v for k, v in docs_full.items() if v is not None}
    # token-check texts: TEST-GUIDE narrowed to assets section
    docs_tok = dict(present_docs)
    if tg_assets is not None:
        docs_tok["TEST-GUIDE"] = tg_assets

    # census: 13 ASSETS3 + proposed + pending-r09rev(pending, not ASSETS3)
    census_names = list(canon) + [PROPOSED, PENDING]
    print("CENSUS img | " + " | ".join(present_docs) + " | ASSETS3")
    for name in census_names:
        present = [d for d, t in present_docs.items() if name in t]
        in_src = name in assets3
        print(f"CENSUS {name} | " + (", ".join(present) if present else "NONE")
              + f" | ASSETS3={'Y' if in_src else 'N'}")
        if name in canon:
            check(bool(present) or in_src, f"census ASSETS3 img {name} in >=1 doc")
    for dname in ("BISECT-PROTOCOL", "OUTCOME", "PHOTO-INTAKE"):
        t = present_docs.get(dname, "")
        print(f"STATE {dname} r09rev-img={'PRESENT' if PENDING in t else 'ABSENT'} "
              f"pending-build={'PRESENT' if 'pending-build' in t else 'ABSENT'}")
    for dname in ("TEST-GUIDE", "README"):
        t = present_docs.get(dname, "")
        print(f"STATE {dname} r09rev-img={'PRESENT' if PENDING in t else 'ABSENT'} (snapshot state)")

    # r09rev token + invented-digit guard (all 5 docs, full text lines)
    for dname in ("BISECT-PROTOCOL", "OUTCOME", "PHOTO-INTAKE"):
        t = present_docs.get(dname, "")
        ok_line = any(PENDING in ln and "pending-build" in ln for ln in t.splitlines())
        check(ok_line, f"r09rev pending-build line present in {dname}")
        check("Mu-a71-boot-r09rev.img" in t, f"r09rev img token present in {dname}")
    n_checked = 0
    for dname, text in present_docs.items():
        for lineno, line in enumerate(text.splitlines(), 1):
            if PENDING not in line:
                continue
            n_checked += 1
            check(not re.findall(r"\b[0-9a-f]{64}\b", line),
                  f"{dname}:{lineno} r09rev line carries no 64hex sha")
            check(not re.findall(r"(?<![0-9A-Za-z])\d{6,}(?![0-9A-Za-z])", line),
                  f"{dname}:{lineno} r09rev line carries no >=6-digit size token")
    print(f"STATE r09rev lines checked (all docs) = {n_checked}")

    # unknown .img basenames (README exempt: generic boot.img in AP prose)
    known = set(canon) | {PROPOSED, PENDING}
    for dname, text in docs_tok.items():
        if dname == "README":
            continue
        unknown = sorted({n for n in re.findall(r"([A-Za-z0-9][A-Za-z0-9._-]*\.img)", text)
                          if n not in known})
        for u in unknown:
            print(f"UNKNOWN_IMG {dname} {u}")
        check(not unknown, f"no unknown .img in {dname}")

    # wrong-token line checks for PRESENT (ASSETS3) imgs
    for dname, text in docs_tok.items():
        for lineno, line in enumerate(text.splitlines(), 1):
            imgs = [n for n in canon if n in line]
            if not imgs:
                continue
            hexes = re.findall(r"\b([0-9a-f]{64})\b", line)
            allowed = set()
            for n in imgs:
                allowed.add(canon[n][1])
                if fdmap.get(n, (None, None, None))[2]:
                    allowed.add(fdmap[n][2])
            for h in hexes:
                check(h in allowed,
                      f"{dname}:{lineno} 64hex on img line is canonical/FD of img on line")
            for pre, suf in re.findall(r"`?([0-9a-f]{8})…([0-9a-f]{6})`?", line):
                ok = any(canon[n][1].startswith(pre) and canon[n][1].endswith(suf)
                         for n in imgs)
                check(ok, f"{dname}:{lineno} abbrev {pre}…{suf} matches img on line")
            if line.lstrip().startswith("|"):
                line_sizes = {int(s) for s in re.findall(r"(?<![0-9A-Za-z])(\d+) B", line)}
                ok_sizes = {canon[n][0] for n in imgs} | REF_SIZES
                check(line_sizes <= ok_sizes,
                      f"{dname}:{lineno} table sizes {sorted(line_sizes)} canonical")
                if "| `out/" in line and hexes:
                    first = re.search(r"`out/([A-Za-z0-9._-]+\.img)`", line).group(1)
                    if first in canon:
                        check(canon[first][1] in hexes,
                              f"{dname}:{lineno} assets row {first} canonical sha present")
                        check(re.search(rf"\b{canon[first][0]}\b", line) is not None,
                              f"{dname}:{lineno} assets row {first} canonical size present")

    proto_bytes = (ROOT / "BISECT-PROTOCOL.md").read_bytes()
    print(f"STATE BISECT-PROTOCOL sha256={hashlib.sha256(proto_bytes).hexdigest()} "
          f"lines={len(proto_bytes.decode(errors='replace').splitlines())}")


def main():
    seed = "--seed" in sys.argv[1:]
    if seed:
        prod = ROOT / "BISECT-PROTOCOL.md"
        if not prod.exists():
            print("BLOCKED protocol absent")
            return 2
        text = prod.read_text(errors="replace")
        before = hashlib.sha256(prod.read_bytes()).hexdigest()
        seeded = text.replace("Mu-a71-boot-r09rev.img", "Mu-a71-boot-r09revX.img", 1)
        if seeded == text:
            print("FAIL seed r09rev token not found")
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "protocol-seed.md"
        seed_path.write_text(seeded)
        print(f"SEED flipped r09rev token in {seed_path.relative_to(ROOT)}")
        verify(protocol_text=seeded)
        now = hashlib.sha256(prod.read_bytes()).hexdigest()
        check(now == before, "seed: production protocol untouched")
        try:
            seed_path.unlink()
            if not any(SCRATCH.iterdir()):
                SCRATCH.rmdir()
        except OSError:
            pass
        print(f"RESULT seed passes={passes} fails={len(fails)}")
        return 1 if fails else 0

    verify()
    print(f"RESULT passes={passes} fails={len(fails)}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
