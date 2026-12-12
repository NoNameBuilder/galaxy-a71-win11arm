#!/usr/bin/env python3
"""SPECX harness (stdlib only).

Asset-name consistency census across BISECT-PROTOCOL / OUTCOME-AUDIT /
PHOTO-INTAKE (snapshot-or-absent) / TEST-GUIDE assets rows vs the
ASSETS2-AUDIT live catalog (canonical size+sha256/embedded-FD per img).

Checks:
- prompt-supplied 6 img prefix/size values vs ASSETS2 canonical
- census: every ASSETS2 img basename presence per doc; every boot img
  in >=1 non-ASSETS2 doc; no unknown .img basenames in checked docs
- wrong-token detection: any 64-hex on a line naming an img must be
  that img's canonical sha or embedded-FD sha (ASSETS2); abbreviated
  prefix...suffix must match an img on the line; table-line sizes must
  be a canonical size of an img on the line (or ref tokens 1533952
  boot10-class / 3145728 embedded-FD size);
  assets-table rows claiming a sha must carry the canonical sha+size
- protocol r08rev/r11rev/boot12 token state as found (ABSENT)

Usage: python3 scripts/test-specx.py [--seed]
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
--seed: flip first char of bisect sha prefix in a tmp/phase-specx/
protocol copy (c4ff708b->04ff708b), verify copy -> FAIL rc1 expected,
production protocol untouched, seed copy removed.
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-specx"

# prompt-supplied reference values (verify vs ASSETS2, correct if differ)
PROMPT6 = {
    "Mu-a71-boot-r08rev.img": ("7518706f", 1564672),
    "Mu-a71-boot-r11rev.img": ("cacbb7ad", 1564672),
    "Mu-a71-boot-bisect.img": ("c4ff708b", 1517568),
    "Mu-a71-boot-pristine.img": ("d6fb941a", 1488896),
    "Mu-a71-boot-seclog.img": ("75bfa64c", 1542144),
    "Mu-a71-boot-memmaprev.img": ("731d8033", 1564672),
}
# standalone backticked 8-hex prefix tokens in BISECT-PROTOCOL detail text
PROTOCOL_PREFIX_TOKENS = [
    ("Mu-a71-boot-pristine.img", "d6fb941a"),
    ("Mu-a71-boot-memmaprev.img", "731d8033"),
    ("Mu-a71-boot-seclog.img", "75bfa64c"),
]
REF_SIZES = {1533952, 3145728}  # boot10 class token; embedded-FD size token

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


def parse_canonical(assets2):
    """ASSETS2 section 3 table -> {basename: (size, sha, fd_sha|None)}."""
    m = re.search(r"## 3\..*?\n(.*?)\n## 4\.", assets2, re.S)
    sec = m.group(1) if m else ""
    canon = {}
    for line in sec.splitlines():
        im = re.search(r"`out/([A-Za-z0-9._-]+\.img)`", line)
        sm = re.search(r"\|\s*(\d+) B", line)
        hexes = re.findall(r"\b([0-9a-f]{64})\b", line)
        if im and sm and hexes:
            canon[im.group(1)] = (int(sm.group(1)), hexes[0],
                                  hexes[1] if len(hexes) > 1 else None)
    return canon


def testguide_assets(text):
    idx = text.find("## Boot image assets")
    return text[idx:] if idx >= 0 else None


def verify(protocol_text=None):
    assets2 = read_rel("ASSETS2-AUDIT.md")
    check(assets2 is not None, "present ASSETS2-AUDIT.md")
    if assets2 is None:
        return
    canon = parse_canonical(assets2)
    check(len(canon) == 13, f"ASSETS2 canonical img count == 13 (got {len(canon)})")
    for name, (prefix, size) in PROMPT6.items():
        c = canon.get(name)
        check(c is not None and c[1].startswith(prefix) and c[0] == size,
              f"PROMPT6 {name} prefix {prefix}/{size} vs ASSETS2")
    boot_imgs = [n for n in canon if n.startswith("Mu-a71-boot")]

    docs = {}
    docs["BISECT-PROTOCOL"] = protocol_text if protocol_text is not None \
        else read_rel("BISECT-PROTOCOL.md")
    docs["OUTCOME"] = read_rel("OUTCOME-AUDIT.md")
    docs["ASSETS2"] = assets2
    tg = read_rel("TEST-GUIDE.md")
    docs["TESTGUIDE-assets"] = testguide_assets(tg) if tg else None
    photo = read_rel("PHOTO-INTAKE.md")
    docs["PHOTO"] = photo  # snapshot-or-absent; sibling lane may edit
    for name, text in list(docs.items()):
        if text is None:
            print(f"STATE {name} ABSENT (snapshot-or-absent)")
            if name != "PHOTO":  # PHOTO absent is tolerated snapshot state
                check(False, f"present {name}")
            del docs[name]

    # census
    print("CENSUS img | " + " | ".join(docs))
    for name in canon:
        present = [d for d, t in docs.items() if name in t]
        print(f"CENSUS {name} | " + ", ".join(present) if present
              else f"CENSUS {name} | NONE")
        if name.startswith("Mu-a71-boot"):
            non_assets2 = [d for d in present if d != "ASSETS2"]
            check(bool(non_assets2), f"census boot img {name} in >=1 non-ASSETS2 doc")
        else:
            check(bool(present), f"census carrier img {name} in >=1 doc")
    # unknown .img basenames in checked docs (ASSETS2 is the source)
    for dname, text in docs.items():
        if dname == "ASSETS2":
            continue
        unknown = sorted({n for n in re.findall(r"([A-Za-z0-9][A-Za-z0-9._-]*\.img)", text)
                          if n not in canon})
        for u in unknown:
            print(f"UNKNOWN_IMG {dname} {u}")
        check(not unknown, f"no unknown .img in {dname}")

    # wrong-token line checks
    for dname, text in docs.items():
        if dname == "ASSETS2":
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            imgs = [n for n in canon if n in line]
            if not imgs:
                continue
            hexes = re.findall(r"\b([0-9a-f]{64})\b", line)
            allowed = set()
            for n in imgs:
                allowed.add(canon[n][1])
                if canon[n][2]:
                    allowed.add(canon[n][2])
            for h in hexes:
                check(h in allowed,
                      f"{dname}:{lineno} 64hex on img line is canonical/FD of img on line")
            for pre, suf in re.findall(r"`?([0-9a-f]{8})…([0-9a-f]{6})`?", line):
                ok = any(canon[n][1].startswith(pre) and canon[n][1].endswith(suf)
                         for n in imgs)
                check(ok, f"{dname}:{lineno} abbrev {pre}…{suf} matches img on line")
            if line.lstrip().startswith("|"):
                # (?<![0-9A-Za-z]) avoids "FD2 B" class-label false positives
                line_sizes = {int(s) for s in re.findall(r"(?<![0-9A-Za-z])(\d+) B", line)}
                ok_sizes = {canon[n][0] for n in imgs} | REF_SIZES
                check(line_sizes <= ok_sizes,
                      f"{dname}:{lineno} table sizes {sorted(line_sizes)} canonical")
                # assets-table row shape: img in a cell + a 64hex claimed
                if "| `out/" in line and hexes:
                    first = re.search(r"`out/([A-Za-z0-9._-]+\.img)`", line).group(1)
                    check(canon[first][1] in hexes,
                          f"{dname}:{lineno} assets row {first} canonical sha present")
                    # size cell may be bare ("| 1517568 |", OUTCOME §2) or "N B"
                    check(re.search(rf"\b{canon[first][0]}\b", line) is not None,
                          f"{dname}:{lineno} assets row {first} canonical size present")

    proto = docs["BISECT-PROTOCOL"]
    for img, pre in PROTOCOL_PREFIX_TOKENS:
        check(f"`{pre}`" in proto and canon[img][1].startswith(pre),
              f"PROTOCOL prefix token {pre} for {img}")
    # protocol r08rev/r11rev/boot12 token state as found: ABSENT rows
    for img, pre in [("Mu-a71-boot-r08rev.img", "7518706f"),
                     ("Mu-a71-boot-r11rev.img", "cacbb7ad"),
                     ("Mu-a71-boot12.img", "81fbd008")]:
        absent = img not in proto and pre not in proto
        print(f"STATE PROTOCOL {img} {'ABSENT' if absent else 'PRESENT'}")
        check(absent, f"PROTOCOL token state as found: {img} absent")


def main():
    seed = "--seed" in sys.argv[1:]
    if seed:
        prod = ROOT / "BISECT-PROTOCOL.md"
        if not prod.exists():
            print("BLOCKED protocol absent")
            return 2
        text = prod.read_text(errors="replace")
        before = hashlib.sha256(text.encode()).hexdigest()
        seeded = text.replace("c4ff708b7f6a", "04ff708b7f6a", 1)
        if seeded == text:
            print("FAIL seed sha prefix token not found")
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "protocol-seed.md"
        seed_path.write_text(seeded)
        print(f"SEED flipped bisect sha prefix c4ff708b->04ff708b in {seed_path.relative_to(ROOT)}")
        verify(protocol_text=seeded)
        now = hashlib.sha256(prod.read_text(errors="replace").encode()).hexdigest()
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
