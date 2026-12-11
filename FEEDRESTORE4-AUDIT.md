# FEEDRESTORE4 audit — clone CrackerCat/UniXNU-sweet + ONE fetch (lane FEEDRESTORE4)

FEEDRESTORE4_VERDICT=PIN-MISMATCH
FETCH_ATTEMPT=1
FETCH_RC=0
CLONE_RC=0

Caps: NO EMULATION/QEMU ever, NO builds, NO config repoint. Shell timeouts
≤1500s, `nice -n 10`. Python verification only (bounded reads, sentinel
≤10MB). `/home/signalss/a71/uefi` COPY-ONLY (sentinel recheck only).
Scratch ONLY `tmp/phase-feedrestore4/` (deleted at end, verified absent).
Coordinator approval scoped: clone outside project repo to
`/home/signalss/a71/UniXNU-sweet`; no project-repo git ops. Both clones
KEPT (never delete). Deliver ONLY: this audit,
`scripts/test-feedrestore4.py`, `logs/phase-feedrestore4-*.log`.

Prior audits read: FEEDWEB4-AUDIT.md (SWEET-REPO-FOUND
`CrackerCat/UniXNU-sweet`, F2 `board.toml` `name = "sweet"` `soc = "SM7150"`
root PRESENT, `feeds.toml` ABSENT main, sweet README `-D .` quotes,
FEEDRESTORE4 spec 4 pre-gates), FEEDRESTORE3-AUDIT.md (examples/device
SM8550 invalid, fetch rc1 `REQUIRED_SOC_COMMIT` remote ref missing git 128;
root pin `cfb93724` token), FEEDTOML2-AUDIT.md (device-independent feed,
pin `feeds.toml:42-44`, `-D ../UniXNU-sweet` form caveat, `_clone_dir`
sha1 key), FD12SPEC3-AUDIT.md (Gate 3A-GenFds).

## Gates G1–G4 (STOP NEGATIVE any fail)

### G1 API size — PASS

Webfetch `https://api.github.com/repos/CrackerCat/UniXNU-sweet` verbatim
tokens: `"full_name":"CrackerCat/UniXNU-sweet"`, `"size":110`,
`"default_branch":"main"`. Size recorded: 110 KB.
`size=110` KB, `default_branch=main`.

### G2 Disk — PASS

Live python `shutil.disk_usage(/home/signalss/a71)`:
`free=9744859136` (`logs/phase-feedrestore4-gates.log`).
Arithmetic: `size_bytes=110*1024=112640`;
need `112640*3+2000000000=2000337920`;
`9744859136 >= 2000337920` PASS.

### G3 Target absent — PASS

Parent `/home/signalss/a71` listdir names only:
`['UniXNU', 'artifacts', 'hakios', 'hakios-devices', 'tmp', 'uefi', 'xnu-12377-hakios', 'xnu-12377-hakios-deps']`.
`UniXNU-sweet` absent before clone. PASS.

### G4 Sentinel before — PASS

In-tree GenFw `/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw`
size 335744 B (≤10MB), sha256 prefix before = `2055ecdee465e3e4`
(full `2055ecdee465e3e4c803c66fb3f0268c38bd0dc1c60c0e1b80e7350f12bb39bd`).
COPY-ONLY recheck only; nothing written under `/home/signalss/a71/uefi`.

## CLONE — rc0

```
git clone --recurse-submodules https://github.com/CrackerCat/UniXNU-sweet /home/signalss/a71/UniXNU-sweet
```
Run with `timeout 1500 nice -n 10`, log
`logs/phase-feedrestore4-clone.log`. `CLONE_RC=0`.
Sweet clone HEAD (`.git/refs/heads/main` python read):
`d3dd6fdf9e889f08b2564d92f7fef5b5c913263e` (matches catalog revision
quoted in FEEDWEB4/FEEDTOML2). Sweet URL token:
`https://github.com/CrackerCat/UniXNU-sweet`.

## Post-clone doc check — exact -D form

Sweet clone quotes verbatim (file+line):
```
README.md:66: python3 ../UniXNU/unixnu defconfig sweet_defconfig -D . --out out/driver
README.md:67: python3 ../UniXNU/unixnu status -D . --out out/driver
board.toml:3: name = "sweet"
board.toml:4: soc = "SM7150"
```
UniXNU clone quotes verbatim (file+line):
```
docs/building.md:196: ./unixnu defconfig <name> -D ../UniXNU-<device>
docs/building.md:229: | `-D DIR` | Device repository. Remembered after the first use. |
docs/porting/migration.md:270: ./unixnu fetch -D "$DEVICE_DIR"
scripts/unixnu/cli.py:20: p.add_argument('-D', '--device', metavar='DIR', help='device repository (remembered; or UNIXNU_DEVICE)')
```
Plausible forms: (a) cwd UniXNU + `-D ../UniXNU-sweet`,
(b) cwd sweet + `-D .`, (c) env `UNIXNU_DEVICE=<dir>`.
Choice: (a) cwd UniXNU + `-D ../UniXNU-sweet`. Source: UniXNU clone docs
(FEEDWEB2/FEEDTOML2 quotes) preferred per spec — building form
`-D ../UniXNU-<device>` instantiated to `../UniXNU-sweet` plus fetch form
`./unixnu fetch -D "$DEVICE_DIR"`. The sweet `-D .` forms above are for
defconfig/status, not fetch, so not chosen. Log:
`logs/phase-feedrestore4-doccheck.log`.

## Pin check — PASS (no override)

Sweet clone root listdir names only (python):
`['.git', '.github', '.gitignore', 'AGENTS.md', 'LICENSE', 'NEXT_AGENT.md', 'NOTES.md', 'README.md', 'board.toml', 'configs', 'docs', 'drivers', 'firmware', 'kernel-overrides', 'kits', 'scripts', 'tests', 'upstream.json']`.
`sweet feeds.toml absent`: True. `local.toml` also absent.
Kept UniXNU root pin verbatim:
```
feeds.toml:42: git = "https://github.com/microsoft/mu_basecore.git"
feeds.toml:43: ref = "release/202608"
feeds.toml:44: commit = "cfb93724a06ff86ff5ba971413368a7809ee42a5"
```
No `('refer', 'edk2')` override in sweet → pin == root pin
`cfb93724a06ff86ff5ba971413368a7809ee42a5`. No STOP PIN-OVERRIDE.

## FETCH — ONE attempt, rc0

Exact form, cwd `/home/signalss/a71/UniXNU`, `timeout 1500 nice -n 10`:
```
cd /home/signalss/a71/UniXNU && nice -n 10 ./unixnu fetch -D ../UniXNU-sweet
```
`FETCH_RC=0`. Full log: `logs/phase-feedrestore4-fetch.log`.
Tail-30 verbatim:
```
Submodule 'MdePkg/Library/MipiSysTLib/mipisyst' (https://github.com/MIPI-Alliance/public-mipi-sys-t.git) registered for path 'MdePkg/Library/MipiSysTLib/mipisyst'
Submodule 'SecurityPkg/DeviceSecurity/SpdmLib/libspdm' (https://github.com/DMTF/libspdm.git) registered for path 'SecurityPkg/DeviceSecurity/SpdmLib/libspdm'
Cloning into '/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/BaseTools/Source/C/BrotliCompress/brotli'...
Cloning into '/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/MdeModulePkg/Library/BrotliCustomDecompressLib/brotli'...
Cloning into '/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/MdePkg/Library/BaseFdtLib/libfdt'...
Cloning into '/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/MdePkg/Library/MipiSysTLib/mipisyst'...
Cloning into '/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/SecurityPkg/DeviceSecurity/SpdmLib/libspdm'...
From https://github.com/google/brotli
 * branch            e230f474b87134e8c6c85b630084c612057f253e -> FETCH_HEAD
Submodule path 'BaseTools/Source/C/BrotliCompress/brotli': checked out 'e230f474b87134e8c6c85b630084c612057f253e'
From https://github.com/google/brotli
 * branch            e230f474b87134e8c6c85b630084c612057f253e -> FETCH_HEAD
Submodule path 'MdeModulePkg/Library/BrotliCustomDecompressLib/brotli': checked out 'e230f474b87134e8c6c85b630084c612057f253e'
From https://github.com/devicetree-org/pylibfdt
 * branch            cfff805481bdea27f900c32698171286542b8d3c -> FETCH_HEAD
Submodule path 'MdePkg/Library/BaseFdtLib/libfdt': checked out 'cfff805481bdea27f900c32698171286542b8d3c'
From https://github.com/MIPI-Alliance/public-mipi-sys-t
 * branch            370b5944c046bab043dd8b133727b2135af7747a -> FETCH_HEAD
Submodule path 'MdePkg/Library/MipiSysTLib/mipisyst': checked out '370b5944c046bab043dd8b133727b2135af7747a'
From https://github.com/DMTF/libspdm
 * branch            f55cf6d48ec69b4ac60a63903e9c6a2cb0fd155d -> FETCH_HEAD
Submodule path 'SecurityPkg/DeviceSecurity/SpdmLib/libspdm': checked out 'f55cf6d48ec69b4ac60a63903e9c6a2cb0fd155d'
== fetch https://github.com/apple-oss-distributions/libpthread.git c0e60fb5ecfc
+ git -C /home/signalss/a71/UniXNU/out/feeds/libpthread-67dc7894 fetch -q --depth 1 origin c0e60fb5ecfc54cf379c261d3f9572cc22ded891
== fetch https://github.com/ONLYA/corecrypto-2023.git 11fba65b12d8
+ git -C /home/signalss/a71/UniXNU/out/feeds/corecrypto-2023-5ef10490 fetch -q --depth 1 origin 11fba65b12d8830630e248dfa8344caf8b065f26
== fetch https://github.com/apple-oss-distributions/IOStorageFamily.git e45fbe30a787
+ git -C /home/signalss/a71/UniXNU/out/feeds/IOStorageFamily-ad2e13e0 fetch -q --depth 1 origin e45fbe30a7879e0b16e26dddb78538f1b00e0bff
== wrote /home/signalss/a71/UniXNU-sweet/unixnu.lock
FETCH_RC=0
```
Note: one shell call before this from wrong cwd `/home/signalss` never ran
unixnu (`nice: ‘./unixnu’: No such file or directory`, no such file there);
its stray output file was removed before the single real fetch above.

## VERIFY (rc0 only) — PIN-MISMATCH headline

Feed dir token as found: `mu_basecore-89034cbb` PRESENT in
`/home/signalss/a71/UniXNU/out/feeds`; expected exact
`mu_basecore-8f10084c` ABSENT. Per spec that is PIN-MISMATCH (no config
repoint performed). Live `out/feeds` after:
`['AvailabilityVersions-1c8ff76f', 'IOStorageFamily-ad2e13e0', 'UniXNU-sm8550-common-3394c251', 'corecrypto-2023-5ef10490', 'libdispatch-50d3508d', 'libplatform-08d11127', 'libpthread-67dc7894', 'mu_basecore-89034cbb', 'xnu-0b4b910d']`
(`logs/phase-feedrestore4-verify.log`).

Cause recorded (python recompute + live lines): sweet `board.toml` has NO
`schema_version` field (schema-1 path), and
`scripts/unixnu/feeds.py:242: revision = (revision or entry.get('commit') or entry.get('ref', '')) if ctx.schema_version == 2 else entry.get('ref', '')`
so revision = ref `release/202608`, not commit. Hashes recomputed:
`sha1("https://github.com/microsoft/mu_basecore.git\ncfb93724a06ff86ff5ba971413368a7809ee42a5")[:8]=8f10084c`;
`sha1("https://github.com/microsoft/mu_basecore.git\nrelease/202608")[:8]=89034cbb`.
Fetched commit itself is correct: mu dir HEAD
`cfb93724a06ff86ff5ba971413368a7809ee42a5`, fetch log line
`== fetch https://github.com/microsoft/mu_basecore.git cfb93724a06f`, and
sweet `unixnu.lock` `[source."edk2"] commit = "cfb93724a06ff86ff5ba971413368a7809ee42a5"`.
Mismatch is dir-name/pin-key, not fetched commit. Still PIN-MISMATCH
headline per spec; no repoint.

GenFw exec (found dir): `BaseTools/BinWrappers/PosixLike/GenFw` exists,
size 43 B, exec True, mode 755. `BaseTools/Source/C/bin/GenFw` absent in
found dir (no `bin/` dir) and absent at expected dir (expected dir absent).

Gate 3A-GenFds (FD12SPEC3): at EXPECTED `mu_basecore-8f10084c` NOT
satisfied (dir absent). In FOUND `mu_basecore-89034cbb`:
`BaseTools/Source/Python/GenFds/FfsInfStatement.py` present (56034 B) with
`Trying to apply common rule` at line 620 and
`Packing binaries from inf file` at line 519;
`BaseTools/Source/Python/GenFds/Section.py` present (6664 B) with
`is not same with file type` at line 134. Presence/emitter tokens pass in
found dir only; do not claim Gate 3A pass at expected path.

Sentinel after: sha256 prefix `2055ecdee465e3e4` == before. PASS
(full `2055ecdee465e3e4c803c66fb3f0268c38bd0dc1c60c0e1b80e7350f12bb39bd`).

## STATE

Feed restored ≠ builds approved. Expected feed
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` remains ABSENT;
found feed is `mu_basecore-89034cbb` at correct commit `cfb93724…`.
No config repoint performed. Both clones KEPT
(`/home/signalss/a71/UniXNU`, `/home/signalss/a71/UniXNU-sweet`).

## Harness

`scripts/test-feedrestore4.py` (stdlib, bounded python reads only): tokens
(sweet URL `https://github.com/CrackerCat/UniXNU-sweet`, board
`name = "sweet"` token, feed dir token as found `mu_basecore-89034cbb`,
expected `mu_basecore-8f10084c` ABSENT, PIN-MISMATCH verdict, G1 size 110 /
default_branch main, G2 arithmetic, sentinel prefix `2055ecdee465e3e4`,
fetch/clone rc0, fetched commit `cfb93724…`, GenFw wrapper exec, GenFds
tokens/lines, `-D` form + source). `--seed`: flips verdict token
`PIN-MISMATCH` → `PIN-MISMATCHX` in a tmp audit copy under
`tmp/phase-feedrestore4/`; seeded verify must FAIL rc1, production audit
untouched (sha before/after), seed copy removed by the harness.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-feedrestore4.py` | PASS rc0 | `logs/phase-feedrestore4-harness.log` |
| `nice -n 10 python3 scripts/test-feedrestore4.py --seed` | FAIL rc1 expected | `logs/phase-feedrestore4-seed.log` |
| post-cleanup harness | PASS rc0 | `logs/phase-feedrestore4-harness-postclean.log` |
| post-cleanup `--seed` | FAIL rc1 expected | `logs/phase-feedrestore4-seed-postclean.log` |

Cleanup: `tmp/phase-feedrestore4/` deleted, verified absent
(`logs/phase-feedrestore4-cleanup.log`). Both clones KEPT.
