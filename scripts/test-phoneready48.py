#!/usr/bin/env python3
"""PHONEREADY48 harness (stdlib only, nice -n 10, <=60s, reads only).
Re-validates PHONE-READY.md: S1 SUPPLY-SOURCE-FOUND + CP/CSC/HOME_CSC
tokens live; S2 `AP-PRESENT: YES` token form as found + meta AP name
+ 5853721210 live; stale wording absent; cap lines <=52 (got 52);
user/gate/photo vs DEVSESS48/PHOTOREC46. Env PHONEREADY48_PHONE=<path>.
--seed: flip SUPPLY-SOURCE-FOUND->SUPPLY-SOURCE-LOST in
tmp/phase-phoneready48/ copy -> FAIL rc1 expected. Exit 0/1/2.
"""
import hashlib, os, pathlib, re, shutil, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-phoneready48"
SUPPLY = "Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)"
CP_TOK = "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
CSC_TOK = "CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
HOME_TOK = "HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
AP_NONMETA = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
AP_META = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
PHONE_SHA = "651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe"
HEAD_SHA = "e28abd0a2b9e58a7cf0b262728c19a219999fe2e"
H47PHONE = "2651c077c5e64a976ab8f81b47167e13b2d0c94b"
H50STOCK = "052739acc5e0033be362b0cd9f55ceedf240a307"
H48SESS = "83b26d76eb5294a1666d985582b7bcd3c1f9f8b2"
H46PHOTO = "1c025a60d27608f4427fccb4072dd4f9fe483401"
H47SESS = "1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5"
H49STOCK = "c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c"
H48STOCK = "90108f5aabf8acbd276bb27956e3c9510a58f085"
H46SESS = "efb36023bb45727d245b83479d39736c3a5250cd"
H47STOCK = "cf409d2e149c0891a872f258aa3ba640863dab27"
H43PHONE = "5052183091236757247c70d546acdd4816f83e7a"
H42PHOTO = "a054e7cbd894af1e6326720647ec171a6dc00c55"
H_PIT42 = "168450908fcc009dd38e9354535186e448ae90c5"
H43PHOTO = "02b8b911b30f575552769d24127ce2cc0b00c618"
H_OUTCERC7 = "093a3aec29c966d0f660da13fcca2df228e27078"
H_BISECT3 = "3e1bd6fa3311565dfdea996cb86f5771c17e11ce"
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
 "RUNBOOK-CURRENT", "RUNBOOK-STALE", "PHONEREADY48", "PHONEREADY47", "STOCKREADY50", "PHOTOREC46", "DEVSESS48", "SUPPLY-SOURCE-FOUND",
 SUPPLY, CP_TOK, CSC_TOK, HOME_TOK, AP_META,
 "AP-PRESENT: YES", "`AP-PRESENT: YES`", "lines <=52 (got 52)", PHONE_SHA,
 HEAD_SHA, "e28abd0", H46PHOTO, "1c025a6", H47PHONE, "2651c07", H50STOCK, "052739a", H48SESS, "83b26d7", H47SESS, "1e2bc1a", H49STOCK, "c4c2eed", H48STOCK, "90108f5", H46SESS, "efb3602", H47STOCK, "cf409d2", H43PHOTO, "02b8b91", H43PHONE, "5052183", H42PHOTO, "a054e7c", H_PIT42, "1684509", H_OUTCERC7, "093a3ae", H_BISECT3, "3e1bd6f",
 "tmp/phase-phoneready48/", "test-phoneready48", "WEBSTOCK2",
 "SPEC-CURRENT", "PHOTO-CURRENT",
 "STALE: 0", "BOOT-SIZE-NOT-FOUND",
 "5853721210", "50958440", "slot readiness 2/4", "size=389", "67108864",
 "measured-dump-governs", "mtime_ns=1797012606081462440", "S1", "S2",
 PHOTO_SHA, PARSER_SHA, BISECT_SHA, "1517568", STOCK_SHA, "42 lines", "48 lines",
 "WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND", "PHOTO-INTAKE.md", "DL_CP_CSC_DXB1_COUNT=0", "DL_CP_CSC_ANY_COUNT=0",
]
SOURCE_TOKENS = [
 ("PHONEREADY47-AUDIT.md", "RUNBOOK-CURRENT"), ("PHONEREADY47-AUDIT.md", PHONE_SHA),
 ("PHONEREADY47-AUDIT.md", H47PHONE), ("PHONEREADY47-AUDIT.md", "2651c07"),
 ("PHONEREADY47-AUDIT.md", "SUPPLY-SOURCE-FOUND"), ("PHONEREADY47-AUDIT.md", "AP-PRESENT: YES"),
 ("PHONEREADY47-AUDIT.md", "SPEC-CURRENT"), ("PHONEREADY47-AUDIT.md", "PHOTO-CURRENT"),
 ("PHONEREADY47-AUDIT.md", "lines <=52 (got 52)"), ("PHONEREADY47-AUDIT.md", STOCK_SHA),
 ("PHONEREADY47-AUDIT.md", "42 lines"), ("PHONEREADY47-AUDIT.md", "48 lines"),
 ("PHONEREADY47-AUDIT.md", "DL_CP_CSC_DXB1_COUNT=0"), ("PHONEREADY47-AUDIT.md", "5853721210"),
 ("PHONEREADY47-AUDIT.md", "STALE: 0"), ("PHONEREADY47-AUDIT.md", H48STOCK),
 ("PHONEREADY47-AUDIT.md", "90108f5"),
 ("STOCKREADY50-AUDIT.md", "RUNBOOK-CURRENT"), ("STOCKREADY50-AUDIT.md", "STALE: 0"),
 ("STOCKREADY50-AUDIT.md", SUPPLY), ("STOCKREADY50-AUDIT.md", STOCK_SHA),
 ("STOCKREADY50-AUDIT.md", "42 lines"), ("STOCKREADY50-AUDIT.md", "BL-PRESENT: YES"),
 ("STOCKREADY50-AUDIT.md", "AP-PRESENT: YES"), ("STOCKREADY50-AUDIT.md", "CP-PRESENT: NO"),
 ("STOCKREADY50-AUDIT.md", "DL_CP_CSC_DXB1_COUNT=0"), ("STOCKREADY50-AUDIT.md", "DL_CP_CSC_ANY_COUNT=0"),
 ("STOCKREADY50-AUDIT.md", "WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKREADY50-AUDIT.md", H50STOCK), ("STOCKREADY50-AUDIT.md", "052739a"),
 ("STOCKREADY50-AUDIT.md", H47PHONE), ("STOCKREADY50-AUDIT.md", "2651c07"),
 ("STOCKREADY50-AUDIT.md", H47SESS), ("STOCKREADY50-AUDIT.md", "1e2bc1a"),
 ("STOCKREADY50-AUDIT.md", H49STOCK), ("STOCKREADY50-AUDIT.md", "c4c2eed"),
 ("STOCKREADY50-AUDIT.md", "PHONEREADY47"), ("STOCKREADY50-AUDIT.md", "SPEC-CURRENT"),
 ("STOCKREADY50-AUDIT.md", "5853721210"), ("STOCKREADY50-AUDIT.md", "50958440"),
 ("PHOTOREC46-AUDIT.md", "PHOTO-CURRENT"), ("PHOTOREC46-AUDIT.md", PHOTO_SHA),
 ("PHOTOREC46-AUDIT.md", "48 lines"), ("PHOTOREC46-AUDIT.md", H46PHOTO),
 ("PHOTOREC46-AUDIT.md", "1c025a6"), ("PHOTOREC46-AUDIT.md", H47PHONE),
 ("PHOTOREC46-AUDIT.md", "2651c07"), ("PHOTOREC46-AUDIT.md", H48SESS),
 ("PHOTOREC46-AUDIT.md", "83b26d7"), ("PHOTOREC46-AUDIT.md", H47SESS),
 ("PHOTOREC46-AUDIT.md", "1e2bc1a"), ("PHOTOREC46-AUDIT.md", "SPEC-CURRENT"),
 ("PHOTOREC46-AUDIT.md", "BOOT-SIZE-NOT-FOUND"), ("PHOTOREC46-AUDIT.md", "MemoryBaseAddress="),
 ("PHOTOREC46-AUDIT.md", "67108864"), ("PHOTOREC46-AUDIT.md", "OUTCOME-CURRENT"),
 ("PHOTOREC46-AUDIT.md", "PRESENT (landed, 48 lines)"),
 ("PHOTOREC46-AUDIT.md", H49STOCK), ("PHOTOREC46-AUDIT.md", "c4c2eed"),
 ("PHOTOREC46-AUDIT.md", H46SESS), ("PHOTOREC46-AUDIT.md", "efb3602"),
 ("PHOTOREC46-AUDIT.md", H_OUTCERC7), ("PHOTOREC46-AUDIT.md", "093a3ae"),
 ("PHOTOREC46-AUDIT.md", H43PHOTO), ("PHOTOREC46-AUDIT.md", "02b8b91"),
 ("DEVSESS48-AUDIT.md", "SPEC-CURRENT"), ("DEVSESS48-AUDIT.md", H48SESS),
 ("DEVSESS48-AUDIT.md", "83b26d7"), ("DEVSESS48-AUDIT.md", H47PHONE),
 ("DEVSESS48-AUDIT.md", "2651c07"), ("DEVSESS48-AUDIT.md", H50STOCK),
 ("DEVSESS48-AUDIT.md", "052739a"), ("DEVSESS48-AUDIT.md", H47SESS),
 ("DEVSESS48-AUDIT.md", "1e2bc1a"), ("DEVSESS48-AUDIT.md", H49STOCK),
 ("DEVSESS48-AUDIT.md", "c4c2eed"), ("DEVSESS48-AUDIT.md", H46SESS),
 ("DEVSESS48-AUDIT.md", "efb3602"), ("DEVSESS48-AUDIT.md", H_BISECT3),
 ("DEVSESS48-AUDIT.md", "3e1bd6f"), ("DEVSESS48-AUDIT.md", H43PHOTO),
 ("DEVSESS48-AUDIT.md", "02b8b91"), ("DEVSESS48-AUDIT.md", "AP-PRESENT: YES"),
 ("DEVSESS48-AUDIT.md", "67108864"), ("DEVSESS48-AUDIT.md", PHOTO_SHA),
 ("DEVSESS48-AUDIT.md", PARSER_SHA), ("DEVSESS48-AUDIT.md", "BOOT-SIZE-NOT-FOUND"),
 ("DEVSESS48-AUDIT.md", "5853721210"), ("DEVSESS48-AUDIT.md", "size=389"),
 ("DEVSESS48-AUDIT.md", "1517568"), ("DEVSESS48-AUDIT.md", "MemoryBaseAddress="),
 ("DEVSESS48-AUDIT.md", "PHOTO-CURRENT"), ("DEVSESS48-AUDIT.md", "present locally yet"),
 ("DEVSESS48-AUDIT.md", "measured-dump-governs"), ("DEVSESS48-AUDIT.md", "mtime_ns=1797012606081462440"),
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
 env = os.environ.get("PHONEREADY48_PHONE")
 phone_path = pathlib.Path(env) if env else ROOT / "PHONE-READY.md"
 if not phone_path.is_absolute(): phone_path = (ROOT / phone_path).resolve()
 audit_path = ROOT / "PHONEREADY48-AUDIT.md"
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
   print("seed: flipped SUPPLY-SOURCE-FOUND -> SUPPLY-SOURCE-LOST in tmp/phase-phoneready48/PHONE-READY.md")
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
