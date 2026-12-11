# READBACK audit — heimdall BOOT-partition readback verify (lane READBACK)

Host-only. Ran ONLY `heimdall version`/`--help`/`help`/`info` text
captures + `fastboot --help`/`help` text + docs/audit tokens. NO
`detect`/`flash`/`download-pit`/`print-pit` device commands, no device
ops, no git ops. Phone state user-controlled; main agent executes any
spec below later, only if user ready. Sources read: `FD10-REPORT.md`,
`BISECT-PROTOCOL.md`, `FLASHREADY-AUDIT.md` (heimdall v2.2.2
`/usr/bin`), `acpi/GAP529-AUDIT.md` residual (§Verdict/§4),
`PIT-AUDIT.md`, `RECOVERYALT-AUDIT.md`, `STOCKHUNT-AUDIT.md`.

Why readback would matter: GAP529 residual is exactly two evidenced
holes — binary-only EnvDxe (§4: strings scan found no GCD text, "sole
residual hole") and arbitrary live corruption — "neither with any
positive evidence on FD10" (§Verdict). A third unmodelled possibility
sits outside that audit: flashed bytes on device ≠ packed image
(truncated write / partition offset) makes every model fail silently.
FD10 was flashed `heimdall flash --BOOT out/Mu-a71-boot10.img` rc=0,
`BOOT upload successful` (`FD10-REPORT.md` Device section). Compare
target (re-verified live this lane, `logs/phase-readback-inventory.log`):
`out/Mu-a71-boot10.img`, 1533952 B, sha256
`ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032`
(== `FD10-REPORT.md` Artifacts; 1533952 = 2996×512 = 749×2048 exactly,
so no padding tail in the packed file).

## 1. heimdall v2.2.2 capability (help text only)

Binary `/usr/bin/heimdall`; `heimdall version` rc0 → `v2.2.2`;
`heimdall info` rc0 → `Heimdall v2.2.2` (`logs/phase-readback-help.log`,
`-subhelp.log`). `heimdall --help`, `heimdall -h`, `heimdall help`, and
`heimdall help <action>` (every action + `download`/`upload`/`dump`/
`read` probes) all print the identical global dialogue rc0 — there are
no per-action help pages. Exact `Action:` token set, in order:

```
close-pc-screen, detect, download-pit, flash, help, info, print-pit, version
```

Relevant descriptions, quoted verbatim from that help text:

- `download-pit`: "Downloads the connected device's PIT file to the
  specified output file." Args: `--output <filename> [--verbose]
  [--no-reboot] [--stdout-errors] [--wait]
  [--usb-log-level <none/error/warning/debug>]` — PIT file only.
- `print-pit`: "Prints the contents of a PIT file in a human readable
  format. If a filename is not provided then Heimdall retrieves the PIT
  file from the connected device." Args include `[--file <filename>]`
  (print a saved PIT) — partition table, not partition content.
- `flash`: "Flashes one or more firmware files to your phone. Partition
  names (or identifiers) can be obtained by executing the print-pit
  action." — write-only toward partitions (`[--<partition name>
  <filename> ...]`, `--skip-size-check` noted).

No `Action: download`, `upload`, `dump`, or `read` token exists (exact
token match; `download-pit` is the only `download*` action and it is
PIT-only per quote above).

**Verdict: readback of BOOT partition content via heimdall v2.2.2 is
IMPOSSIBLE per its help text.** Heimdall can write partitions (`flash`)
and read the PIT table (`print-pit`/`download-pit` give names/sizes,
never bytes). BOOT bytes cannot be compared against
`ccc3478c…abc032` with heimdall alone. (Verdict scoped to installed
binary help text only, per lane tasking; no device probing done.)

## 2. Ranked alternatives (help + docs tokens only, spec only)

Each flagged proven/unproven on this device. Nothing here was run
against the phone.

| Rank | Method | Exact token (source) | Status on A715F |
|---|---|---|---|
| 1 | `fastboot fetch` | host help: `fetch PARTITION OUT_FILE   Fetch a partition image from the device.` (`/usr/bin/fastboot` 37.0.0p1, `logs/phase-readback-fastboot-help.log`); `getvar NAME  Display given bootloader variable.` same help | **UNPROVEN.** Host tool + verb exist; no doc token shows this Samsung bootloader implements `fetch`, nor the partition name/case it expects. `TEST-GUIDE.md` has a fastboot-mode entry token (VolDn+Power for `fastboot boot`), but `BISECT-PROTOCOL.md` Stage 1 step 3 says landing in fastboot instead of the blue Download screen = stop (that is the heimdall flow). Try only as its own session; `getvar` output decides the partition token — do not assume `boot` vs `BOOT`. |
| 2 | Rooted custom-recovery `dd` + `adb pull` | `STOCKHUNT-AUDIT.md`: stock recovery "does not expose a usable `/dev/block` boot-partition pull: no root"; spec token `dd if=/dev/block/by-name/boot of=/sdcard/…` under "rooted custom recovery"; `RECOVERYALT-AUDIT.md` (c) rules the NOW variant out (FD10 in BOOT, pull would read current non-stock boot; stock shell restricted/unrooted) | **UNPROVEN / blocked.** Needs a rooted custom recovery; no doc token shows one present for this phone. Recovery partition itself is untouched by `--BOOT` flashes (`BISECT-PROTOCOL.md` Safety), so entry stays possible — the reader software is the gap. |
| 3 | Mu UEFI shell copy-out over USB | No token found: project docs have no `Shell.efi`/`dd.efi`/shell copy-out spec (only an incidental "UEFI shell `Touch.c`" in `acpi/TOUCHHUNT-AUDIT.md`); FD10 hangs after the DXE Heap line pre-OS, so an interactive shell is itself doubtful on this image | **UNKNOWN.** No evidence any shell, block-device reader, or USB exfil path exists in the flashed FD10 boot. Do not invent commands. |
| 4 | TFTP exfil | Project TFTP tokens are all modem firmware transport: ACPI `TFTP`/`QCOM148B`, `QcTftpKmdf` in-driver TFTP server for PIL (`acpi/PILFW-AUDIT.md`, `acpi/PILWIN-AUDIT.md`) — not a host-network readback channel | **UNKNOWN / lowest.** No TmFTP client, network stack token, or host TFTP server spec exists for the Mu boot path. Not a credible near-term lane. |

Conditional spec for rank 1 (main agent only, NOT run here; partition
token filled from observed `getvar` output, never assumed):

```bash
# phone in fastboot mode (TEST-GUIDE entry), USB data cable
fastboot devices
fastboot getvar all          # capture only; decide <PARTITION> from this
fastboot fetch <PARTITION> tmp/phase-readback/boot-readback.img
```

Conditional spec for rank 2 (main agent only, NOT run here; only inside
a rooted custom recovery, token verbatim from STOCKHUNT):

```bash
dd if=/dev/block/by-name/boot of=/sdcard/<name>
adb pull /sdcard/<name> tmp/phase-readback/boot-readback.img
```

## 3. Compare spec (any obtained readback file; main agent only)

Readback may return the whole partition (size UNKNOWN until §4 PIT
lands), so compare the first 1533952 B prefix — the packed image has
no padding tail (size is an exact 2048-multiple, above). Shorter file
= truncated → MISMATCH by the length check. Stdlib one-liner:

```bash
python3 -c "import hashlib,sys; p=open('out/Mu-a71-boot10.img','rb').read(); r=open(sys.argv[1],'rb').read()[:len(p)]; print(hashlib.sha256(p).hexdigest()); print(hashlib.sha256(r).hexdigest()); print('MATCH' if r==p else 'MISMATCH len_ok='+str(len(r)==len(p)))" tmp/phase-readback/boot-readback.img
```

Expected packed line: `1533952` B implied, sha256
`ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032`.

| Result | Verdict |
|---|---|
| `MATCH` (prefix sha == packed sha) | Flashed bytes == packed image. Truncated-write/offset hypothesis **disproved**; GAP529 residual (EnvDxe binary-only / live corruption / non-assert deadloop) remains the live surface. |
| `MISMATCH len_ok=True` | Same length, different bytes: write offset/corruption proven. Record first-diff offset (`cmp out/Mu-a71-boot10.img <prefix-file>`) before any reflash; do not reflash blindly (`BISECT-PROTOCOL.md` stop rules). |
| `MISMATCH len_ok=False` | Readback shorter than 1533952 B: truncated read or truncated write proven; distinguish via §4 PIT BOOT size. |

## 4. PIT bonus step (same Download-Mode session; spec only)

`print-pit` in the same session gives the BOOT partition size —
currently UNKNOWN (`PIT-AUDIT.md`: BOOT row "UNKNOWN … absent (0
entries parsed)", margin uncomputable; `RECOVERYALT-AUDIT.md` §2 step
4: size "Not derivable from … PIT records"). Exact capture spec per
`PIT-AUDIT.md` (phone in Samsung Download mode, USB, project root;
detect first, continue only on positive detect):

```bash
heimdall detect
heimdall print-pit > tmp/phase-flash-pit.txt
```

Then `python3 scripts/test-pit.py` switches to LIVE asserts
(BOOT ≥ 1533952 B) and margin = BOOT_bytes − 1533952 becomes
computable (`PIT-AUDIT.md`). Help-note caveat if chaining actions in
one Download session: `--no-reboot` keeps the device in Download mode
and "the following action must specify the --resume flag" (help text,
`print-pit`/`download-pit` blocks). Note the PIT session is
heimdall/Download-mode; a rank-1 fastboot fetch is a separate
fastboot-mode entry — sequence them, do not interleave.

## 5. Harness / seed / logs

- `scripts/test-readback.py` — stdlib only. Subprocess host-text only
  (`version`, `--help`, `help`, `help download-pit`, `info`); parses
  `Action:` tokens, asserts exact action set, asserts no
  `download`/`upload`/`dump`/`read` action, asserts PIT-only tokens,
  asserts `out/Mu-a71-boot10.img` sha/size == FD10 target. PASS rc0,
  19/19 (`logs/phase-readback-test.log`).
- Seed `--seed` (in-harness expected-token flip `download-pit` →
  `download`, no files touched): FAIL rc1 expected, detected=True
  (`logs/phase-readback-test-seed.log`).
- Cleanup: `tmp/phase-readback/` removed, verified absent; harness
  re-run PASS post-cleanup (`logs/phase-readback-test-postclean.log`,
  `logs/phase-readback-cleanup.log`).
- Logs: `logs/phase-readback-{help,subhelp,fastboot-help,inventory,
  compare,test,test-seed,test-postclean,cleanup}.log` (compare =
  §3 one-liner self-test vs packed image, MATCH branch).

## Verdict

**READBACK IMPOSSIBLE via heimdall v2.2.2** (help-text proof: no
partition-content read action; `download-pit`/`print-pit` are PIT-table
only). Spec ready for: ranked alternatives (§2, all UNPROVEN/UNKNOWN on
device — rank 1 `fastboot fetch` first), prefix compare vs
`ccc3478c…abc032` (§3), and the `print-pit` BOOT-size bonus in the same
Download session (§4). Nothing ran against the phone in this lane.
