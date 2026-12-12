#!/usr/bin/env python3
"""PHONEREADY55 harness (stdlib only, nice -n 10, <=60s, reads only).
Re-validates PHONE-READY.md: S1 SUPPLY-SOURCE-FOUND + CP/CSC/HOME_CSC
tokens live; S2 `AP-PRESENT: YES` token form as found + meta AP name
+ 5853721210 live; stale wording absent; cap lines <=52 (got 52);
user/gate/PIT STOP/photo vs DEVSESS55/PHOTOREC53.
Env PHONEREADY55_PHONE=<path>.
--seed: flip SUPPLY-SOURCE-FOUND->SUPPLY-SOURCE-LOST in
tmp/phase-phoneready55/ copy -> FAIL rc1 expected. Exit 0/1/2.
"""
import hashlib, os, pathlib, re, shutil, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-phoneready55"
SUPPLY = "Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)"
CP_TOK = "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
CSC_TOK = "CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
HOME_TOK = "HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
AP_NONMETA = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
AP_META = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
PHONE_SHA = "651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe"
HEAD_SHA = "7564aa7ec437ca04f751583c3fcf84a77c224c98"
H_PHONE54 = "62d86e9520239bfe2eca67df3c2bf5b4b7cf298c"
H_STOCK57 = "2dd786ee093cd00cbae83662243f9d1343ab0442"
H_PHOTOREC53 = "451ba728982b6820e2fc14e4eb093ed23d8ac89c"
H_DEVSESS55 = "451ba728982b6820e2fc14e4eb093ed23d8ac89c"
H_DEVSESS54 = "51b5981fc18f32f29436e2dc46e14815040d69a4"
H_PHONE53 = "e3a889c3ea8739e3022764b65fe7e9b6d64bb15f"
H_DEVSESS53 = "7fe8a5e2a3f1c98255cf861d20526f6ed666fa51"
H_PHOTOREC51 = "5a3fd42a9b6881da75b1e794daf1f53ade8be223"
H_STOCK55 = "675777aca4a5e95bbbb20a860ea43317ce3c2fcd"
H_PHONE52 = "084b8602c93b7afb3c05d294901737e15c15b150"
PHOTO_SHA = "3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb"
PARSER_SHA = "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"
BISECT_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"
STOCK_SHA = "4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0"
PHONE_TOKENS = [
 SUPPLY, CP_TOK, CSC_TOK, HOME_TOK, "CP-PRESENT: NO", "CSC-PRESENT: NO",
 "HOME_CSC-PRESENT: NO", "slot readiness 2/4", "user download same-package needed",
 "`AP-PRESENT: YES`", "AP-PRESENT: YES", AP_META,
 "It is present locally now (5853721210 B)",
 "until same-package CP+CSC arrive the phone may not boot Android after a `--BOOT` flash",
 "CSC/OJM-only or BL-only files cannot restore the boot partition.",
 "Do not invent restore steps — ask the agent.",
 "Model must be SM-A715F only. Battery at least 50%.",
 "If the phone still shows the old FD10 assert screen, photograph it now, before rebooting. Do not power-cycle yet.",
 "do not reflash boot10/boot11 just to recreate Stage 0.",
 "Hold Volume Down + Power until the warning screen — the blue Download Mode screen showing model SM-A715F.",
 "Alt entry (agent): from recovery `adb reboot download`",
 "Use a USB data cable (not charge-only), plugged directly into the computer.",
 "`sha256sum out/Mu-a71-boot-bisect.img` = `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` (1517568 B) else STOP, do not flash.",
 "heimdall detect", "heimdall print-pit > tmp/phase-flash-pit.txt",
 "Require print-pit rc 0 and non-empty `tmp/phase-flash-pit.txt` containing `--- Entry #` lines before pit-parse. On rc≠0 or empty file: stop, report exact heimdall output, do not flash.",
 "python3 scripts/pit-parse.py tmp/phase-flash-pit.txt",
 "BOOT raw_token=... parsed_int=...",
 "`BOOT-SIZE-NOT-FOUND` exit 2 is not a stop — eyeball BOOT size in raw `tmp/phase-flash-pit.txt`, no abort.",
 "Gate: img size must be ≤ BOOT size else STOP — do not flash.",
 "img size must be ≤ BOOT size else STOP — do not flash.",
 "heimdall flash --BOOT out/Mu-a71-boot-bisect.img",
 "photograph the FULL screen, top to bottom, all lines, no crop.",
 "After `BOOT upload successful`, run no reboot command: the phone reboots itself.",
 "Fill PHOTO-INTAKE.md (one form per flash + boot)",
 "Agent transcribes all visible lines (hex verbatim, last line first) and records outcome class (A)/(B)/(C).",
 "No positive `heimdall detect`: stop. Do not retry blindly.",
 "hold Volume Down + Power ~10 s (VolDn+Power for 10 seconds) until power-off",
]
PHONE_ABSENT = [AP_NONMETA, "It is not present locally yet"]
AUDIT_TOKENS = [
 "RUNBOOK-CURRENT", "RUNBOOK-STALE", "PHONEREADY55", "PHONEREADY54", "STOCKREADY57", "PHOTOREC53", "DEVSESS55", "SUPPLY-SOURCE-FOUND",
 SUPPLY, CP_TOK, CSC_TOK, HOME_TOK, AP_META,
 "AP-PRESENT: YES", "`AP-PRESENT: YES`", "lines <=52 (got 52)", PHONE_SHA,
 HEAD_SHA, "7564aa7", H_PHONE54, "62d86e9", H_STOCK57, "2dd786e", H_PHOTOREC53, "451ba72", H_DEVSESS55, H_DEVSESS54, "51b5981", H_PHONE53, "e3a889c", H_DEVSESS53, "7fe8a5e", H_PHOTOREC51, "5a3fd42", H_STOCK55, "675777a", H_PHONE52, "084b860",
 "tmp/phase-phoneready55/", "test-phoneready55", "WEBSTOCK2",
 "SPEC-CURRENT", "PHOTO-CURRENT",
 "STALE: 0", "BOOT-SIZE-NOT-FOUND",
 "5853721210", "50958440", "slot readiness 2/4", "size=389", "67108864",
 "measured-dump-governs", "mtime_ns=1797012606081462440", "S1", "S2",
 PHOTO_SHA, PARSER_SHA, BISECT_SHA, "1517568", STOCK_SHA, "42 lines", "48 lines",
 "WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND", "PHOTO-INTAKE.md", "DL_CP_CSC_DXB1_COUNT=0", "DL_CP_CSC_ANY_COUNT=0",
]
SOURCE_TOKENS = [
 ("PHONEREADY54-AUDIT.md", "RUNBOOK-CURRENT"), ("PHONEREADY54-AUDIT.md", PHONE_SHA),
 ("PHONEREADY54-AUDIT.md", H_PHONE54), ("PHONEREADY54-AUDIT.md", "62d86e9"),
 ("PHONEREADY54-AUDIT.md", "SUPPLY-SOURCE-FOUND"), ("PHONEREADY54-AUDIT.md", "AP-PRESENT: YES"),
 ("PHONEREADY54-AUDIT.md", "SPEC-CURRENT"), ("PHONEREADY54-AUDIT.md", "PHOTO-CURRENT"),
 ("PHONEREADY54-AUDIT.md", "lines <=52 (got 52)"), ("PHONEREADY54-AUDIT.md", STOCK_SHA),
 ("PHONEREADY54-AUDIT.md", "42 lines"), ("PHONEREADY54-AUDIT.md", "48 lines"),
 ("PHONEREADY54-AUDIT.md", "DL_CP_CSC_DXB1_COUNT=0"), ("PHONEREADY54-AUDIT.md", "5853721210"),
 ("PHONEREADY54-AUDIT.md", H_DEVSESS54), ("PHONEREADY54-AUDIT.md", "51b5981"),
 ("PHONEREADY54-AUDIT.md", H_PHONE53), ("PHONEREADY54-AUDIT.md", "e3a889c"),
 ("PHONEREADY54-AUDIT.md", H_DEVSESS53), ("PHONEREADY54-AUDIT.md", "7fe8a5e"),
 ("PHONEREADY54-AUDIT.md", H_PHOTOREC51), ("PHONEREADY54-AUDIT.md", "5a3fd42"),
 ("PHONEREADY54-AUDIT.md", H_STOCK55), ("PHONEREADY54-AUDIT.md", "675777a"),
 ("PHONEREADY54-AUDIT.md", H_PHONE52), ("PHONEREADY54-AUDIT.md", "084b860"),
 ("STOCKREADY57-AUDIT.md", "RUNBOOK-CURRENT"), ("STOCKREADY57-AUDIT.md", "STALE: 0"),
 ("STOCKREADY57-AUDIT.md", SUPPLY), ("STOCKREADY57-AUDIT.md", STOCK_SHA),
 ("STOCKREADY57-AUDIT.md", "42 lines"), ("STOCKREADY57-AUDIT.md", "BL-PRESENT: YES"),
 ("STOCKREADY57-AUDIT.md", "AP-PRESENT: YES"), ("STOCKREADY57-AUDIT.md", "CP-PRESENT: NO"),
 ("STOCKREADY57-AUDIT.md", "DL_CP_CSC_DXB1_COUNT=0"), ("STOCKREADY57-AUDIT.md", "DL_CP_CSC_ANY_COUNT=0"),
 ("STOCKREADY57-AUDIT.md", "WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKREADY57-AUDIT.md", H_STOCK57), ("STOCKREADY57-AUDIT.md", "2dd786e"),
 ("STOCKREADY57-AUDIT.md", H_PHONE54), ("STOCKREADY57-AUDIT.md", "62d86e9"),
 ("STOCKREADY57-AUDIT.md", H_PHONE53), ("STOCKREADY57-AUDIT.md", "e3a889c"),
 ("STOCKREADY57-AUDIT.md", "PHONEREADY54"), ("STOCKREADY57-AUDIT.md", "SPEC-CURRENT"),
 ("STOCKREADY57-AUDIT.md", "5853721210"), ("STOCKREADY57-AUDIT.md", "50958440"),
 ("STOCKREADY57-AUDIT.md", "slot readiness 2/4"), ("STOCKREADY57-AUDIT.md", "SLOT-ORDER-PROVEN"),
 ("PHOTOREC53-AUDIT.md", "PHOTO-CURRENT"), ("PHOTOREC53-AUDIT.md", PHOTO_SHA),
 ("PHOTOREC53-AUDIT.md", "48 lines"), ("PHOTOREC53-AUDIT.md", H_DEVSESS55),
 ("PHOTOREC53-AUDIT.md", "451ba72"), ("PHOTOREC53-AUDIT.md", H_DEVSESS54),
 ("PHOTOREC53-AUDIT.md", "51b5981"), ("PHOTOREC53-AUDIT.md", H_PHONE54),
 ("PHOTOREC53-AUDIT.md", "62d86e9"), ("PHOTOREC53-AUDIT.md", "SPEC-CURRENT"),
 ("PHOTOREC53-AUDIT.md", "BOOT-SIZE-NOT-FOUND"), ("PHOTOREC53-AUDIT.md", "MemoryBaseAddress="),
 ("PHOTOREC53-AUDIT.md", "67108864"), ("PHOTOREC53-AUDIT.md", "OUTCOME-CURRENT"),
 ("PHOTOREC53-AUDIT.md", "PRESENT (landed, 48 lines)"),
 ("PHOTOREC53-AUDIT.md", "PHOTOREC52"), ("PHOTOREC53-AUDIT.md", "DEVSESS55"),
 ("DEVSESS55-AUDIT.md", "SPEC-CURRENT"), ("DEVSESS55-AUDIT.md", H_DEVSESS55),
 ("DEVSESS55-AUDIT.md", "451ba72"), ("DEVSESS55-AUDIT.md", H_DEVSESS54),
 ("DEVSESS55-AUDIT.md", "51b5981"), ("DEVSESS55-AUDIT.md", H_DEVSESS53),
 ("DEVSESS55-AUDIT.md", "7fe8a5e"), ("DEVSESS55-AUDIT.md", H_STOCK57),
 ("DEVSESS55-AUDIT.md", "2dd786e"), ("DEVSESS55-AUDIT.md", H_PHONE54),
 ("DEVSESS55-AUDIT.md", "62d86e9"), ("DEVSESS55-AUDIT.md", "AP-PRESENT: YES"),
 ("DEVSESS55-AUDIT.md", "67108864"), ("DEVSESS55-AUDIT.md", PHOTO_SHA),
 ("DEVSESS55-AUDIT.md", PARSER_SHA), ("DEVSESS55-AUDIT.md", "BOOT-SIZE-NOT-FOUND"),
 ("DEVSESS55-AUDIT.md", "5853721210"), ("DEVSESS55-AUDIT.md", "size=389"),
 ("DEVSESS55-AUDIT.md", "1517568"), ("DEVSESS55-AUDIT.md", "MemoryBaseAddress="),
 ("DEVSESS55-AUDIT.md", "PHOTO-CURRENT"), ("DEVSESS55-AUDIT.md", "present locally yet"),
 ("DEVSESS55-AUDIT.md", "measured-dump-governs"), ("DEVSESS55-AUDIT.md", "mtime_ns=1797012606081462440"),
 ("DEVSESS55-AUDIT.md", "PHOTOREC52"),
]
fails = []; passes = 0
def norm(t): return re.sub(r"\s+", " ", t)
def check(cond, label):
  global passes
  if cond: passes += 1; print(f"PASS {label}")
  else: fails.append(label); print(f"FAIL {label}")
def validate_phone(text, prefix=""):
 n = norm(text)
 check(text.count("SUPPLY-SOURCE-FOUND") >= 1, f"{prefix}PHONE SUPPLY-SOURCE-FOUND count >=1 (got {text.count('SUPPLY-SOURCE-FOUND')})")
 check(text.count("`AP-PRESENT: YES`") >= 1, f"{prefix}PHONE `AP-PRESENT: YES` count >=1 (got {text.count(chr(96)+'AP-PRESENT: YES'+chr(96))})")
 for tok in PHONE_TOKENS: check(tok in n, f"{prefix}PHONE token: {tok[:70]}")
 for tok in PHONE_ABSENT: check(tok not in n, f"{prefix}PHONE stale absent: {tok[:70]}")
 nl = len(text.splitlines())
 check(nl <= 52, f"{prefix}lines <=52 (got {nl})"); check(nl == 52, f"{prefix}lines ==52 unchanged (got {nl})")
def main():
 seed = "--seed" in sys.argv[1:]
 env = os.environ.get("PHONEREADY55_PHONE")
 phone_path = pathlib.Path(env) if env else ROOT / "PHONE-READY.md"
 if not phone_path.is_absolute(): phone_path = (ROOT / phone_path).resolve()
 audit_path = ROOT / "PHONEREADY55-AUDIT.md"
 if not phone_path.exists() or not audit_path.exists():
  print(f"BLOCKED phone/audit absent: phone={phone_path} audit={audit_path}"); return 2
 try:
  text = phone_path.read_text(errors="replace")
  print(f"INFO phone_lines={len(text.splitlines())} phone_bytes={phone_path.stat().st_size} phone_sha256={hashlib.sha256(phone_path.read_bytes()).hexdigest()}")
  if seed:
   if "SUPPLY-SOURCE-FOUND" not in norm(text): print("FAIL seed token absent"); return 1
   before = hashlib.sha256(phone_path.read_bytes()).hexdigest()
   SCRATCH.mkdir(parents=True, exist_ok=True)
   flipped = text.replace("SUPPLY-SOURCE-FOUND", "SUPPLY-SOURCE-LOST")
   (SCRATCH / "PHONE-READY.md").write_text(flipped)
   print("seed: flipped SUPPLY-SOURCE-FOUND -> SUPPLY-SOURCE-LOST in tmp/phase-phoneready55/PHONE-READY.md")
   validate_phone(flipped, prefix="seed ")
   check(hashlib.sha256(phone_path.read_bytes()).hexdigest() == before, "seed production PHONE-READY untouched")
  else:
   validate_phone(text)
   check(hashlib.sha256(phone_path.read_bytes()).hexdigest() == PHONE_SHA, "PHONE sha256 == live sha")
   audit = norm(audit_path.read_text(errors="replace"))
   for tok in AUDIT_TOKENS: check(tok in audit, f"audit token: {tok[:70]}")
   for rel, tok in SOURCE_TOKENS:
    p = ROOT / rel; src = p.read_text(errors="replace") if p.exists() else None
    check(src is not None and tok in norm(src), f"source {rel}: {tok[:60]}")
 finally:
  if SCRATCH.exists(): shutil.rmtree(SCRATCH)
 print(f"RESULT passes={passes} fails={len(fails)} scratch_absent={not SCRATCH.exists()}")
 if fails: print("OVERALL FAIL"); return 1
 print("OVERALL PASS"); return 0
if __name__ == "__main__": sys.exit(main())
