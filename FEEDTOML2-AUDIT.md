# FEEDTOML2 audit — UniXNU fetch device-dependence, static read (lane FEEDTOML2)

FEEDTOML2_VERDICT=DEVICE-INDEPENDENT-FEED
FETCH_ATTEMPT=0

Caps: NO execution, NO fetch, NO builds, NO EMULATION/QEMU, NO running/importing the
unixnu tool. Python reads only (`nice -n 10`, ≤60s; files ≤512KB, all bounded files
below are ≤192080 B). Clone `/home/signalss/a71/UniXNU` read-only. Scratch ONLY
`tmp/phase-feedtoml2/` (deleted at end, verified absent). Deliverables only: this
audit, `scripts/test-feedtoml2.py`, `logs/phase-feedtoml2-*.log`.

Prior audits read: FEEDTOML-AUDIT.md (410 names, a71 ABSENT, sweet SM7150 closest,
HEAD `7b12379` / `7b1237932be1c66c85b39ddb702e1473deb1cc3b`, sweet block §3 there);
FEEDRESTORE2-AUDIT.md (placeholders census: `../UniXNU-device`, `../UniXNU-<device>`,
`"$DEVICE_DIR"`; verdict `STOP-NEGATIVE-NO-A71-DEVICE-TOKEN-FETCH-NOT-ATTEMPTED`);
FEEDWEB2-AUDIT.md (wrapper delegates: `from unixnu.cli import main`, `main()`);
FD12SPEC3-AUDIT.md §2 (MODE-A Gate 3A-GenFds tokens, §6 spec below).

## 1. cli listdir, -D/UNIXNU_DEVICE parsing, device validation

`scripts/unixnu` listdir (names only; `cli*` matches only `cli.py`):
`['__init__.py', 'boot_template.py', 'bootimg.py', 'cli.py', 'components.py', 'config.py', 'devicetree.py', 'feeds.py', 'firmware.py', 'ipsw.py', 'kernel.py', 'package.py', 'patches.py', 'payload.py', 'pipeline.py', 'profiles.py', 'ramdisk.py', 'root_policies.py', 'runtime.py', 'test_boot_template.py', 'test_ipsw.py', 'test_kernel.py', 'test_udif.py', 'test_vendor_boot.py', 'toolchain.py', 'tree.py', 'udif.py', 'userdata.py', 'util.py', 'vendor_boot.py']`
(30 `.py` files; `__pycache__/` dir also present, not read). Root wrapper delegates:
`unixnu:17: from unixnu.cli import main`; `unixnu:19: main()`.

Parsing (verbatim file:line):
```
scripts/unixnu/cli.py:20:     p.add_argument('-D', '--device', metavar='DIR', help='device repository (remembered; or UNIXNU_DEVICE)')
scripts/unixnu/config.py:124:         device = args.device or os.environ.get('UNIXNU_DEVICE') or state.get('device')
```
Validation (verbatim; there is NO devices.toml name lookup and NO unknown-device-name
error in the bounded fetch path — `devices.toml` has 0 hits in `scripts/unixnu/*.py`):
```
scripts/unixnu/config.py:125:         if not device:
scripts/unixnu/config.py:126:             raise Error('no device repository: pass -D DIR (or set UNIXNU_DEVICE); it is remembered afterwards')
scripts/unixnu/config.py:128:         if not (self.device / 'board.toml').is_file():
scripts/unixnu/config.py:129:             raise Error(f'{self.device} has no board.toml')
scripts/unixnu/config.py:132:         if self.schema_version not in (1, 2):
scripts/unixnu/config.py:133:             raise Error(f'unsupported schema_version: {self.schema_version}')
scripts/unixnu/config.py:145:         if not self.name:
scripts/unixnu/config.py:146:             raise Error('board.toml needs [board] name')
```
So `-D` takes a DIR (metavar `DIR`), validated only by `<DIR>/board.toml` presence.
A bare `-D sweet` means DIR `sweet`, i.e. `./sweet/board.toml` must exist; it is not
a devices.toml name lookup (`unknown-device error` = the two verbatim `Error(...)`
lines above).

Fetch handler (verbatim):
```
scripts/unixnu/cli.py:61:     f = sub.add_parser('fetch', parents=[c], help='update module submodules, shallow-fetch git sources and write unixnu.lock')
scripts/unixnu/cli.py:62:     f.add_argument('names', nargs='*', help='sources to fetch (default: all)')
scripts/unixnu/cli.py:142: def cmd_fetch(ctx):
scripts/unixnu/cli.py:143:     wanted = set(ctx.args.names) or None
scripts/unixnu/cli.py:145:     if ctx.soc and (wanted is None or ctx.soc.name in wanted):
scripts/unixnu/cli.py:147:         soc_commits = feeds.fetch(ctx, {('soc', ctx.soc.name): ctx.soc}, update=ctx.args.update)
scripts/unixnu/cli.py:151:     feeds.update_submodules(ctx)
scripts/unixnu/cli.py:152:     modules = feeds.resolve(ctx)
scripts/unixnu/cli.py:153:     commits = {**soc_commits, **feeds.fetch(ctx, modules, update=ctx.args.update, only=wanted)}
```

## 2. What fetch does; repo/clone fields; out/feeds naming and pin source

Per run: (a) device-dependent SoC module only (`cli.py:145-150`, from board);
(b) all resolved git modules (`cli.py:153`). Modules come from every `feeds.toml`
(this repo first, then profile roots, then device repo) — later entries overwrite
earlier by `(kind, name)` key:
```
scripts/unixnu/feeds.py:40:     """Entries of every feeds.toml (this repository, then the device repository) and the device local.toml."""
scripts/unixnu/feeds.py:57:             sources[(kind, name)] = entry
scripts/unixnu/feeds.py:60:     bases = [ctx.root] + [roots[key] for key in ('arch', 'soc', 'os') if key in roots] + [ctx.device]
scripts/unixnu/feeds.py:197:     for (kind, name), entry in sources.items():
scripts/unixnu/feeds.py:198:         if entry.get('git') and kind != 'soc':
scripts/unixnu/feeds.py:199:             add(kind, name, None, 'git', entry)
```
Clone mechanics (grouped by clone dir, one clone per directory):
```
scripts/unixnu/feeds.py:308:             groups.setdefault(_clone_dir(ctx, module.source, pinned_revision(ctx, module, locked)), []).append(module)
scripts/unixnu/feeds.py:324:         log(f'fetch {entry["git"]} {target[:12]}' + (f' ({", ".join(paths)})' if sparse else ''))
scripts/unixnu/feeds.py:328:             git(directory, 'remote', 'add', 'origin', entry['git'])
scripts/unixnu/feeds.py:337:         git(directory, 'checkout', '-q', '--detach', 'FETCH_HEAD')
```
Feed dir naming (hash source verbatim):
```
scripts/unixnu/config.py:121:         self.out_root = expand(args.out or os.environ.get('UNIXNU_OUT') or ROOT / 'out')
scripts/unixnu/config.py:134:         self.feeds_dir = self.out_root / 'feeds'
scripts/unixnu/feeds.py:240: def _clone_dir(ctx, entry, revision=None):
scripts/unixnu/feeds.py:241:     # Commit-specific directories allow targets to resolve different source pins.
scripts/unixnu/feeds.py:242:     revision = (revision or entry.get('commit') or entry.get('ref', '')) if ctx.schema_version == 2 else entry.get('ref', '')
scripts/unixnu/feeds.py:243:     key = hashlib.sha1(f'{entry["git"]}\n{revision}'.encode()).hexdigest()[:8]
scripts/unixnu/feeds.py:244:     return ctx.feeds_dir / f'{Path(entry["git"]).stem}-{key}'
```
Pin source: NOT a devices.toml field, NOT a tool constant. For schema_version=2 the
pin is the source entry's `commit` in the applicable `feeds.toml`
(`feeds.py:242` above; `pinned_revision` `feeds.py:251: return entry.get('commit') or recorded`).
For mu_basecore that is the clone-root `feeds.toml` `edk2` entry (§3). Recomputed
here: `sha1("https://github.com/microsoft/mu_basecore.git\ncfb93724a06ff86ff5ba971413368a7809ee42a5")[:8] = 8f10084c`
→ expected dir `mu_basecore-8f10084c` under `out/feeds`.
Caveat (honest limit): a device repo's own `feeds.toml`/`local.toml` entry for
`('refer','edk2')` would overwrite the root entry (`feeds.py:57,60`); that file is in
the sweet device repo, not in this clone, so FEEDRESTORE3 must check it pre-fetch (§6).
The clone-root pin itself is not keyed by device name.

## 3. mu_basecore token census (bounded set: scripts/unixnu/*.py + root unixnu)

Case-insensitive `mu_basecore` hits — ALL of them (5 lines; 0 in cli fetch handler,
feeds.py `fetch`/`_clone_dir`, or config.py):
```
scripts/unixnu/cli.py:30:     p.add_argument('--edk2', metavar='DIR', help='Mu_Basecore checkout; or UNIXNU_EDK2')
scripts/unixnu/firmware.py:36:         # Upstream Mu-Silicium submodules the board needs (Mu_Basecore is provided separately).
scripts/unixnu/package.py:22:         raise Error('no edk2 tree: pass --edk2 DIR (a Mu_Basecore checkout) or run "unixnu fetch" for the edk2 source')
scripts/unixnu/package.py:24:         raise Error(f'{path} is not an edk2 or Mu_Basecore tree')
scripts/unixnu/ramdisk.py:23:         candidates += sorted(root.glob('out/feeds/mu_basecore-*/BaseTools/Source/C/bin/TianoCompress'))
```
Literal lowercase `mu_basecore` hit: only `ramdisk.py:23` above.
The fetched source is named `edk2` in clone-root `feeds.toml` (verbatim):
```
feeds.toml:40: name = "edk2"
feeds.toml:42: git = "https://github.com/microsoft/mu_basecore.git"
feeds.toml:43: ref = "release/202608"
feeds.toml:44: commit = "cfb93724a06ff86ff5ba971413368a7809ee42a5"
```
Fetched once per (git, revision) clone dir (`feeds.py:308` grouping, `:243-244` key =
git+revision only, NO device-name component), regardless of which `-D` DIR is given —
subject only to the device-repo `feeds.toml` override caveat in §2.

## 4. sweet entry in devices.toml (410 entries; full block + parse)

Recomputed this lane: 410 `[[device]]` entries, `a71` absent from names, SM7150 names
= `['sweet', 'sweet-zeroninevibedslop']`. Raw block verbatim:
```toml
[[device]]
name = "sweet"
repository = "CrackerCat/UniXNU-sweet"
title = "Redmi Note 10 Pro (sweet)"
title_zh = "Redmi Note 10 Pro（sweet）"
format = 1
legacy_page = "preserve"
soc = "SM7150"
summary = "Independent iOS 16 UFS/userland/display results; GPU acceleration pending"
repository_id = 1427736295
revision = "d3dd6fdf9e889f08b2564d92f7fef5b5c913263e"
board = "sweet"
```
(`devices.toml:5113-5124`.) Python parse: `{'name': 'sweet', 'repository': 'CrackerCat/UniXNU-sweet', 'title': 'Redmi Note 10 Pro (sweet)', 'title_zh': 'Redmi Note 10 Pro（sweet）', 'format': 1, 'legacy_page': 'preserve', 'soc': 'SM7150', 'summary': 'Independent iOS 16 UFS/userland/display results; GPU acceleration pending', 'repository_id': 1427736295, 'revision': 'd3dd6fdf9e889f08b2564d92f7fef5b5c913263e', 'board': 'sweet'}`.
It does NOT reference mu_basecore: no `git`/`commit`/source fields; `repository` and
`revision` are catalog coordinates of the sweet device repo itself, and that
`repository` field is not consumed by the cli/feeds/config fetch path (§1: 0
`devices.toml` hits in `scripts/unixnu/*.py`).

## 5. Verdict

FEEDTOML2_VERDICT=DEVICE-INDEPENDENT-FEED

Evidence: mu_basecore fetch is keyed by source name `edk2` in clone-root
`feeds.toml:40-44` (git `https://github.com/microsoft/mu_basecore.git`, commit pin
`cfb93724a06ff86ff5ba971413368a7809ee42a5`), and the clone-dir key is
`sha1(git + revision)[:8]` (`feeds.py:243-244`) with no device-name input; grouping
is by that dir (`feeds.py:308`). `-D` selects a device repository DIR for board/SoC/
defconfig (`config.py:124-129`), it does not select a mu_basecore pin. Qualifier:
a sweet-repo `feeds.toml`/`local.toml` `edk2` override would change the source
(`feeds.py:57,60`); §6 pre-gate checks that file before any fetch. Clone HEAD
(`.git/refs/heads/main` python read): `7b1237932be1c66c85b39ddb702e1473deb1cc3b`.

## 6. FEEDRESTORE3 fetch spec (coordinator approves separately; DO NOT fetch this lane)

Documented forms AS IN CLONE (verbatim):
```
docs/porting/migration.md:270: ./unixnu fetch -D "$DEVICE_DIR"
docs/building.md:196: ./unixnu defconfig <name> -D ../UniXNU-<device>
docs/building.md:197: ./unixnu fetch
docs/building.md:229: | `-D DIR` | Device repository. Remembered after the first use. |
```
Correction to bare `-D sweet`: `-D` takes DIR (`cli.py:20` metavar `DIR`;
`config.py:128-129` requires `<DIR>/board.toml`), so the documented placeholder
substitution (`../UniXNU-<device>` → `../UniXNU-sweet`, matching devices.toml
`repository = "CrackerCat/UniXNU-sweet"`) gives the instantiated command.
Prerequisites (separate approved lane): sweet device repo cloned at
`/home/signalss/a71/UniXNU-sweet` containing `board.toml`; pre-fetch python-read
check that its `feeds.toml`/`local.toml` has NO `('refer', 'edk2')` override
(`feeds.py:57,60`) — if an override entry exists with different git/commit, STOP
and reassess (verdict qualifier §5). Then, from the clone root:
```
cd /home/signalss/a71/UniXNU
./unixnu fetch -D ../UniXNU-sweet
```
Expected log token (`feeds.py:324` format): `fetch https://github.com/microsoft/mu_basecore.git cfb93724a06f`
Expected feed dir: `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`
MODE-A verify steps (FD12SPEC3 §2 tokens; presence-only, text reads, never run feed tools):
```
test -f /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/Python/GenFds/FfsInfStatement.py && echo FEED_GENFDS_FFS_OK || echo FEED_GENFDS_FFS_FAIL
test -f /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/Python/GenFds/Section.py && echo FEED_GENFDS_SECTION_OK || echo FEED_GENFDS_SECTION_FAIL
grep -n "Trying to apply common rule" /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/Python/GenFds/FfsInfStatement.py || echo FEED_GENFDS_FFS_RULE_NOT_FOUND
grep -n "Packing binaries from inf file" /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/Python/GenFds/FfsInfStatement.py || echo FEED_GENFDS_FFS_PACK_NOT_FOUND
grep -n "is not same with file type" /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools/Source/Python/GenFds/Section.py || echo FEED_GENFDS_SECTION_TOKEN_NOT_FOUND
```
Pass = both files present AND all three emitter strings found; record observed line
numbers, do not pin in-tree `FfsInfStatement.py:519` / `:620` / `Section.py:134`.

## 7. Harness

`scripts/test-feedtoml2.py` (stdlib, bounded python reads only): recomputes 410-name
census + sweet entry from `devices.toml`; asserts verdict token
`DEVICE-INDEPENDENT-FEED`, hash token `8f10084c`, pin `cfb93724a06ff86ff5ba971413368a7809ee42a5`,
edk2 git URL, cli/config/feeds quoted lines, mu_basecore census (exact 5-line set),
HEAD full, documented fetch forms, FEEDRESTORE3 spec + FD12SPEC3 MODE-A tokens; live
checks `_clone_dir` sha1 == `8f10084c`. `--seed`: flips verdict word
`DEVICE-INDEPENDENT-FEED` (append `X`) in a tmp audit copy under
`tmp/phase-feedtoml2/`; seeded verify must FAIL rc1, production audit untouched
(sha before/after), seed copy removed by the harness.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-feedtoml2.py` | PASS rc0 | `logs/phase-feedtoml2-harness.log` |
| `nice -n 10 python3 scripts/test-feedtoml2.py --seed` | FAIL rc1 expected | `logs/phase-feedtoml2-seed.log` |
| post-cleanup harness | PASS rc0 | `logs/phase-feedtoml2-harness-postclean.log` |
| post-cleanup `--seed` | FAIL rc1 expected | `logs/phase-feedtoml2-seed-postclean.log` |

Cleanup: `tmp/phase-feedtoml2/` deleted, verified absent (`logs/phase-feedtoml2-cleanup.log`).
Clone KEPT untouched. No fetch, no build, no QEMU, no exec of the unixnu tool.
