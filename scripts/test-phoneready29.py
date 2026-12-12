#!/usr/bin/env python3
"""PHONEREADY29 harness (stdlib only, nice -n 10, <=60s, reads only).
Re-validates PHONE-READY.md: S1 SUPPLY-SOURCE-FOUND + CP/CSC/HOME_CSC
tokens live; S2 `AP-PRESENT: YES` token form as found + meta AP name
+ 5853721210 live; stale wording absent; cap lines <=52 (got 52);
user/gate/photo vs DEVSESS29/PHOTOREC27. Env PHONEREADY29_PHONE=<path>.
--seed: flip SUPPLY-SOURCE-FOUND->SUPPLY-SOURCE-LOST in
tmp/phase-phoneready29/ copy -> FAIL rc1 expected. Exit 0/1/2.
"""
import hashlib, os, pathlib, re, shutil, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-phoneready29"
SUPPLY = "Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)"
CP_TOK = "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
CSC_TOK = "CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
HOME_TOK = "HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
AP_NONMETA = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
AP_META = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
PHONE_SHA = "651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe"
HEAD_SHA = "9a483dfe1cec786fc26dc355e25907ff7e03d99b"
H28 = "b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f"
H31 = "ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8"
H29SPEC = "74dc6b17baab25dfb168ef098eaaa00c2b8c5807"
H28DEV = "e4a84422b318396791844ca5145c050a64f6d06d"
HEF = "ef72667ca6c1926331402b69b3ece30be2c56a0f"
H27PH = "2a64f82874cc876a5285328833c4f2f6d7e3f73a"
H159 = "15978e1ad645d28ea456b66d77dfd1746214739e"
H26 = "48d610439d81755b8c3f5e5fc09e04e59b72aecb"
PHOTO_SHA = "3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb"
PARSER_SHA = "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"
BISECT_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"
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
 "RUNBOOK-CURRENT", "RUNBOOK-STALE", "PHONEREADY29", "PHONEREADY28", "SUPPLY-SOURCE-FOUND",
 SUPPLY, "AP-PRESENT: YES", "`AP-PRESENT: YES`", "lines <=52 (got 52)", PHONE_SHA,
 HEAD_SHA, "9a483df", H28, "b0ba53a", H31, "ec580bf", H29SPEC, "74dc6b1",
 H28DEV, "e4a8442", HEF, "ef72667", H27PH, "2a64f82", H159, "15978e1", H26, "48d6104",
 "tmp/phase-phoneready29/", "test-phoneready29", "GUIDE44", "WEBSTOCK2",
 "STOCKZIP1", "DEVSESS29", "SPEC-CURRENT", "PHOTOREC27", "PHOTO-CURRENT",
 "STOCKREADY31", "STALE: 0", "BOOT-SIZE-NOT-FOUND",
 "5853721210", "slot readiness 2/4", "size=389", "67108864",
 "measured-dump-governs", "mtime_ns=1797012606081462440", "S1", "S2",
 PHOTO_SHA, PARSER_SHA, BISECT_SHA, "1517568",
]
SOURCE_TOKENS = [
 ("PHONEREADY28-AUDIT.md", "RUNBOOK-CURRENT"), ("PHONEREADY28-AUDIT.md", PHONE_SHA),
 ("PHONEREADY28-AUDIT.md", "lines <=52 (got 52)"), ("PHONEREADY28-AUDIT.md", H28),
 ("PHONEREADY28-AUDIT.md", "b0ba53a"), ("PHONEREADY28-AUDIT.md", "SUPPLY-SOURCE-FOUND"),
 ("PHONEREADY28-AUDIT.md", "AP-PRESENT: YES"),
 ("STOCKREADY31-AUDIT.md", "RUNBOOK-CURRENT"), ("STOCKREADY31-AUDIT.md", "STALE: 0"),
 ("STOCKREADY31-AUDIT.md", SUPPLY), ("STOCKREADY31-AUDIT.md", H31),
 ("STOCKREADY31-AUDIT.md", "ec580bf"), ("STOCKREADY31-AUDIT.md", H28),
 ("STOCKREADY31-AUDIT.md", "b0ba53a"), ("STOCKREADY31-AUDIT.md", "CP-PRESENT: NO"),
 ("STOCKREADY31-AUDIT.md", "slot readiness 2/4"),
 ("STOCKREADY31-AUDIT.md", "WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKREADY31-AUDIT.md", "5853721210"),
 ("PHOTOREC27-AUDIT.md", "PHOTO-CURRENT"), ("PHOTOREC27-AUDIT.md", PHOTO_SHA),
 ("PHOTOREC27-AUDIT.md", HEAD_SHA), ("PHOTOREC27-AUDIT.md", "9a483df"),
 ("PHOTOREC27-AUDIT.md", H29SPEC), ("PHOTOREC27-AUDIT.md", "74dc6b1"),
 ("PHOTOREC27-AUDIT.md", "BOOT-SIZE-NOT-FOUND"), ("PHOTOREC27-AUDIT.md", "MemoryBaseAddress="),
 ("DEVSESS29-AUDIT.md", "SPEC-CURRENT"), ("DEVSESS29-AUDIT.md", H29SPEC),
 ("DEVSESS29-AUDIT.md", "74dc6b1"), ("DEVSESS29-AUDIT.md", "AP-PRESENT: YES"),
 ("DEVSESS29-AUDIT.md", "67108864"), ("DEVSESS29-AUDIT.md", PHOTO_SHA),
 ("DEVSESS29-AUDIT.md", PARSER_SHA), ("DEVSESS29-AUDIT.md", "BOOT-SIZE-NOT-FOUND"),
 ("DEVSESS29-AUDIT.md", "5853721210"), ("DEVSESS29-AUDIT.md", "size=389"),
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
 check(text.count("`AP-PRESENT: YES`") >= 1, f"{prefix}PHONE `AP-PRESENT: YES` count >=1 (got {text.count('`AP-PRESENT: YES`')})")
 for tok in PHONE_TOKENS: check(tok in n, f"{prefix}PHONE token: {tok[:70]}")
 for tok in PHONE_ABSENT: check(tok not in n, f"{prefix}PHONE stale absent: {tok[:70]}")
 nl = len(text.splitlines())
 check(nl <= 52, f"{prefix}lines <=52 (got {nl})"); check(nl == 52, f"{prefix}lines ==52 unchanged (got {nl})")
def main():
 seed = "--seed" in sys.argv[1:]
 env = os.environ.get("PHONEREADY29_PHONE")
 phone_path = pathlib.Path(env) if env else ROOT / "PHONE-READY.md"
 if not phone_path.is_absolute(): phone_path = (ROOT / phone_path).resolve()
 audit_path = ROOT / "PHONEREADY29-AUDIT.md"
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
   print(f"seed: flipped SUPPLY-SOURCE-FOUND -> SUPPLY-SOURCE-LOST in tmp/phase-phoneready29/PHONE-READY.md")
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
