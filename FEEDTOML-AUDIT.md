# FEEDTOML audit — devices.toml census in KEPT UniXNU clone (lane FEEDTOML)

FEEDTOML_VERDICT=A71-ABSENT
FETCH_ATTEMPT=0

Caps: NO EMULATION/QEMU, NO builds, NO fetch/clone/exec of the unixnu tool. Python reads
only (`nice -n 10`, ≤60s; single-file ≤1MB else STOP record size). Scratch ONLY
`tmp/phase-feedtoml/` (deleted at end, verified absent). No git ops except read-only
`rev-parse` in the KEPT clone `/home/signalss/a71/UniXNU` (HEAD recorded, §6).
Deliverables only: this audit, `scripts/test-feedtoml.py`, `logs/phase-feedtoml-*.log`.
No fetch run this lane regardless of verdict.

## 0. Prior audits read (quotes)

- FEEDWEB2-AUDIT.md: `devices.toml` + `examples/device` present upstream; `-D`/`UNIXNU_DEVICE`
  absent in fetched pages F1–F4; local quote (its §6, from FEEDRESTORE):
  "pass -D DIR (or set UNIXNU_DEVICE)"
- FEEDRESTORE-AUDIT.md fetch rc1 verbatim:
  "unixnu: no device repository: pass -D DIR (or set UNIXNU_DEVICE); it is remembered afterwards"
- FEEDRESTORE2-AUDIT.md census (its §2):
  "`devices.toml` (5777 lines): 410 extracted `name = "..."` device entries; names containing substring `a71` = [], no `name = "a71"` entry (the only `a71` substrings in the file are inside four `revision =` hashes, e.g. `devices.toml:2201: revision = "65ac5fa6d0c370661187770e2a71dbb4209c2104"`)."
- FEEDRESTORE2 verdict token: `STOP-NEGATIVE-NO-A71-DEVICE-TOKEN-FETCH-NOT-ATTEMPTED` — i.e. no
  a71 token documented; placeholders listed are generic `../UniXNU-device`, `../UniXNU-<device>`,
  `"$DEVICE_DIR"` (FEEDRESTORE2 §2–§3). This lane re-censuses the KEPT clone directly; no claim
  is imported without the fresh reads below (`logs/phase-feedtoml-diag.log`,
  `logs/phase-feedtoml-diag2.log`).

## 1. devices.toml — size, structure, top-level keys

- Path: `/home/signalss/a71/UniXNU/devices.toml`; size=192080 bytes (≤1MB: PASS, read in full); lines=5777.
- Parsed with stdlib `tomllib` OK. Top-level keys verbatim: `schema_version`, `device` (['schema_version', 'device']).
- `schema_version = 2` at L1: verbatim line `schema_version = 2`.
- `device` is a list of 410 dicts (410 `[[device]]` tables; header lines L3…L5763).
- Entry key union (all 410 entries, file order): ['name', 'repository', 'title', 'title_zh', 'format', 'legacy_page', 'soc', 'summary', 'repository_id', 'revision', 'board', 'os_profile', 'components', 'record_state', 'record_error'].
- `soc` field present on all 410 entries, 67 distinct values incl. one empty-string `soc = ""` value.
- No `path` field in the entry-key union; repository coordinates are the `repository` string
  (e.g. `CrackerCat/UniXNU-sweet`, §3), plus `board`, `revision`, `repository_id` where present.

Complete device-name list (file order, 410 names, between markers; harness compares sets):

DEVICE-NAMES-BEGIN
sheng, a04br3, ace6, alioth, alioth-bangbang0822, alioth-fjcx555, alioth-songchiyu, alioth-taishang1024,
alioth-yang232138, alphaplus, amethyst, amethyst-bluedmc-amethyst, andromeda, andromeda-giannoccarol, apollo, apollo-ehgemus,
asteroids, asteroids-filipnavara, aston, babylon, bbk-a2, bluejay, braveark, caihong,
caihong-huohua135, caihong-tenku-png, camellia, cas, cas-pxl777806, cepheus, cepheus-c0der88, cepheus-didazhiqian,
cepheus-yangqi0408, cheeseburger, cheeseburger-lss717, cheeseburger-maozedongae, chiron, chiron-sbccc1888, clover, clover-doufujun,
cmi, cupid, cupid-lengcece, d1x, d2xq, dada, dada2, dada2-moeshin,
dagu, dali, dali-emptinens, dandelion, dby-w09, dipper, diting, diting-dddqmmx,
diting-hh233z, dizi, dodge, dodge-biaogo, droidvm, droidvm-lateautumn233, droidvm-neko17awa, dumpling,
e5, elden, elden-tay0123, elden-zenkernelsam, elish, enchilada, enchilada-dragon120820, enchilada-keyfan,
enchilada-rou2ter, enchilada-wangshaofan82-png, enuma, enuma-alghiffaryfa19, enuma-tlrenhb, erhai, erhai-xingxing19035, erhai-zczyh0922,
evb10, fairlady, fajita, fajita-stesen, flashlm, fuxi, fuxi-0721gpt, fuxi-chipppppppps,
fuxi-hannana-26, fuxi-hanzi123-bilp, fuxi-kashewaro, fuxi-kerfand, fuxi-kkkpc, fuxi-ljhhkx529, fuxi-minecraftvm, fuxi-mouse233,
fuxi-oddlylabs, fuxi-sadnutwall, fuxi-sohytrs, fuxi-star-mailaz, fuxi-unixnu-fuxi, fuxi-xrc111, fuxi-xyvern08371, fuxi-yigezhong011-ops,
g0245d, g0245d-midopix, g0345d, garnet, gauguin, giulia, giulia-349942669lh-art, grus,
gta4l, gta4l-gta4lunix, gta4l-ilovemykedi, gtaxllte, gts7xlwifi, gts9u, gts9uwifi, guacamole,
guamp, hawaii, haydn, haydn-iamojz, haydn-xiaomi-haydn-dev, hero2lte, hotdog, houji,
houji-hannana-26, houji-kizashi3, houji-sakayorilroha, hummer, hummer-lengxi233, instantnoodlep, instantnoodlep-ye3912, instantnoodlep-zhangp996,
ishtar, ishtar-markakash, ishtar-peter8889, j716f, j716f-emptyghost, judyp, kebab, kebab-stevedang67889,
kebab-yecw, kenzo, komodo, lafa, lavender, lemonades, liuqin, liuqin-document97,
liuqin-hhyygg2009, lmipro, lmipro-yang232138, lumia950, lumia950-dankpeng420, lumia950-shrimpapplepro, lumia950-twisstedtoast, luming,
luming-infinityex-rsxq, m2381, m2381-riverkawa271828, malachite, marble, marble-foxlinne, marble-iltanaka, marble-milacy,
meizu15, meizu21, meizu21-xiaochen8371, merlinx, merlinx-gytis283123, mh2lm, miatoll, miro,
mondrian, mondrian-mzyxsl, mondrian-rsarigul15-commits, mondrian-wohusaixing, mondrian-xtom0706, mondrian-zxbmsl160918, munch, munch-erodenine,
munch-upcry, muyu, muyu-bozibz, muyu-is-qian, myron, myron-typeun, nabu, nabu-3214791900-del,
nabu-4545189wj, nabu-hanqioopp-lab, nabu-lee-kenneth, nabu-mytiantian001, nabu-xingjiaostudio, nabu-zzc775, nabu-zzweiqing, nash,
negroni, nio, nuwa, nuwa-alex-enix, nuwa-pubglite55, nuwa-wuuuweiii, nx721j, nx729j,
nx769j, nx769j-xwsjjctz, odin, odin-3364789753, odin-chenmingjie1, odin3, onclite, oneplus13t,
oneplus13t-shad0w23333, onyx, opd2515, opi5plus, orangepi5, pandora, panther, pclm10,
pd1936, pd2049, pdx203, pdx203-shinyquagsire23, peridot, peridot-hoshikv, peridot-walymt, peridot-wzy114514sb,
phy120, piano, piano-code002-2, piano-donyanchen, piano-lenzhang, piano-xiaomi-pad-8-pro-development, picasso, picasso-18629006835,
picasso-ahu865, picasso-huydre, picasso-minhtritt1996, picasso-silenzio111, picasso-suzukir1n, picasso-tangpeiyao123, picasso-tselongson, pipa,
pipa-bxiidn, pipa-esaijj, pipa-fft-infra, pipa-xvanturing, pje110, pma120, polaris, polaris-lxsc-zk,
polaris-puszekreksio, polaris-sprmd, pong, pong-agxmx666, pong-hxzbaka, pong-kmu1757, pong-xz1c, pong-y3d4,
pudding, pyxis, q2q, qemu, r11, r11-appleipodtouch4, r8q, raphael,
raphael-aruvelut-123, raphael-gsjsjzhznsz, raphael-guowenye, raphael-jackyhowh, raphael-johnleeeeeee678, rmx1971, rmx3551, rmx3823,
rodin, rodin-nvhv460-sketch, rothko, ruby, ruyi, ruyi-arnodorian123, ruyi-ehunshuaige, sagit,
sagit-ilertnost, sagit-xiahaor, sheng-111027866, sheng-16crow, sheng-3364789753, sheng-4545189wj, sheng-abdulfarizi, sheng-ad1095445,
sheng-airalex002, sheng-alghiffaryfa19, sheng-arlong8823, sheng-ason-74, sheng-bai805, sheng-chenjin1494, sheng-chrndianjidakai-collab, sheng-daniel-lili,
sheng-dlc16, sheng-dnuyasha, sheng-dong666-yantong, sheng-donglc16, sheng-doubleloves, sheng-enlixk, sheng-fan-ziqi, sheng-fft-infra,
sheng-ghjkjgddf, sheng-gkxqh, sheng-gnimaijil11, sheng-ht94911, sheng-hxzbaka, sheng-hyl0924, sheng-jn7163, sheng-jsongmax,
sheng-kkkpc, sheng-ks114514, sheng-kuriyamamirai08, sheng-liangkam, sheng-lilinnan, sheng-lithosss, sheng-liushuaifeng, sheng-loadinghtml,
sheng-macos, sheng-mataht, sheng-murderd1, sheng-qianfengmax, sheng-ramstorageai, sheng-shanggeshijidefeng, sheng-soneoylys, sheng-sunnyhui47,
sheng-thearchitectengineer, sheng-tkings4chan, sheng-v1-727, sheng-vanzhang13, sheng-vanzhang329, sheng-wzc35418, sheng-yeyingjun-codes, sheng-yuchengl326-ship-it,
sheng-yuyaukong, sheng-yuyu12138-117, sheng-zy-xyz, shennong, shennong-baihem, shennong-fearless743, shennong-sleep1234, sirius,
sirius-dddqmmx, sirius-huajifruit, sirius-yooglery, sm-t733, sm-t970, songyuan, songyuan-aogg2023, songyuan-niandenian,
songyuan-wukawl, starlte, sweet, sweet-zeroninevibedslop, t610yp, tb128fu, tb128fu-riceneeder, tb365fc,
tb371fc, tb375fc, tb710fu, tb710fu-limingerf, thor, thyme, thyme-coryyi, tundra,
udon, uke, uke-imposterissus13, uke-iosnjbrepo, uke-lining520ni, uke-nsr-xine, uke-tonghuaqwq, uke-wuhaoran956-cyber,
umi, umi-agxmx666, umi-jopangjovan, umi-mouya-q, umi-neowiseq, unicorn, unicorn-luorogers, unisoc,
unixnu-build, venus, vermeer, vermeer-ahzcpp, vermeer-qusno1, vermeer-xyyyds0106, vermeer-yyx2025, vili,
vince, wayne, whyred, x9, xun, yunluo, zeta, zeus,
zizhan, zorn
DEVICE-NAMES-END

## 2. Token census (case-insensitive substring, per token)

File-line hits = raw `devices.toml` lines containing the token (ci). Name hits = parsed
`name` values containing the token (ci). Field hits = parsed string/list-field values (ci).

| token | file_line_hits | name_hits | any_field_hits |
|---|---|---|---|
| `a71` | 4 | [] | 4 |
| `SM-A715` | 0 | [] | 0 |
| `A715` | 0 | [] | 0 |
| `galaxy` | 32 | [] | 32 |
| `davinci` | 0 | [] | 0 |
| `surya` | 0 | [] | 0 |
| `sm7150` | 2 | [] | 2 |

### token `a71` — file_line_hits=4 name_hits=[] any_field_hits=4

Verbatim lines:
```
L262: revision = "9f07af3b0bb431a01de12ab92f531619a7104083"
L1526: revision = "86e64537fa71951f420b0b3ef442455b936e6c71"
L2201: revision = "65ac5fa6d0c370661187770e2a71dbb4209c2104"
L3501: revision = "c4c1a3a26cd45f75a718267f5ba77b2bc8ff4415"
```

All four `a71` file hits are `revision =` hash substrings (entries
`asteroids-filipnavara`, `garnet`, `lumia950-dankpeng420`, `pipa-esaijj`); none is a
`name =` key line. No `name = "a71"` entry exists.

### token `SM-A715` — file_line_hits=0 name_hits=[] any_field_hits=0

Verbatim lines: ABSENT — `SM-A715`: file_line_hits=0, no verbatim key line exists.

### token `A715` — file_line_hits=0 name_hits=[] any_field_hits=0

Verbatim lines: ABSENT — `A715`: file_line_hits=0, no verbatim key line exists.

### token `galaxy` — file_line_hits=32 name_hits=[] any_field_hits=32

Verbatim lines:
```
L616: title = "Samsung Galaxy Note10 5G (SM-N971N, d1x, Exynos 9825), 12 GB / 256 GB"
L617: title_zh = "Samsung Galaxy Note10 5G (SM-N971N, d1x, Exynos 9825), 12 GB / 256 GB"
L631: title = "Samsung Galaxy Note10+ 5G (SM-N9760)"
L632: title_zh = "Samsung Galaxy Note10+ 5G (SM-N9760)"
L1590: title = "Samsung Galaxy Tab A7 10.4 (gta4l)"
L1591: title_zh = "三星 Galaxy Tab A7 10.4（gta4l）"
L1603: title = "Samsung Galaxy Tab A7 10.4 (2020) (gta4lunix)"
L1604: title_zh = "Samsung Galaxy Tab A7 10.4 (2020) (gta4lunix)"
L1618: title = "Samsung Galaxy Tab A7 10.4 (2020) (ilovemykedi)"
L1619: title_zh = "Samsung Galaxy Tab A7 10.4 (2020) (ilovemykedi)"
L1630: title = "Samsung Galaxy Tab A 10.1 (2016) LTE (SM-T585)"
L1631: title_zh = "Samsung Galaxy Tab A 10.1 (2016) LTE (SM-T585)"
L1645: title = "Samsung Galaxy Tab S7+ Wi-Fi (SM-T970, gts7xlwifi): iPadOS desktop, 8 cores, GPU, touch, USB console, battery"
L1646: title_zh = "Samsung Galaxy Tab S7+ Wi-Fi (SM-T970, gts7xlwifi): iPadOS desktop, 8 cores, GPU, touch, USB console, battery"
L1660: title = "Samsung Galaxy Tab S9 Ultra 5G"
L1661: title_zh = "Samsung Galaxy Tab S9 Ultra 5G"
L1672: title = "Samsung Galaxy Tab S9 Ultra Wi-Fi (gts9uwifi)"
L1673: title_zh = "三星 Galaxy Tab S9 Ultra Wi-Fi（gts9uwifi）"
L1772: title = "Samsung Galaxy S7 Edge (hero2lte)"
L1773: title_zh = "三星 Galaxy S7 Edge（hero2lte）"
L3654: title = "Galaxy Tab S7+ (SM-T970) / S20+ (SM-G986N) SM8250 bring-up (kmu1757)"
L3655: title_zh = "Galaxy Tab S7+ (SM-T970) / S20+ (SM-G986N) SM8250 bring-up (kmu1757)"
L3727: title = "Galaxy Z Fold3 (q2q)"
L3728: title_zh = "Galaxy Z Fold3（q2q）"
L3780: title = "Samsung Galaxy S20 FE"
L3781: title_zh = "Samsung Galaxy S20 FE"
L5020: title = "Samsung Galaxy Tab S7 FE Wi-Fi (SM-T733)"
L5021: title_zh = "三星 Galaxy Tab S7 FE Wi-Fi（SM-T733）"
L5037: title = "Samsung Galaxy Tab S7+ Wi-Fi (SM-T970, gts7xlwifi), single-core platform bootstrap"
L5038: title_zh = "Samsung Galaxy Tab S7+ Wi-Fi (SM-T970, gts7xlwifi), single-core platform bootstrap"
L5101: title = "Samsung Galaxy S9 (starlte, SM-G960F, Exynos 9810): HakiOS, iOS 16.5 on XNU; not built on the UniXNU tree"
L5102: title_zh = "Samsung Galaxy S9 (starlte, SM-G960F, Exynos 9810): HakiOS, iOS 16.5 on XNU; not built on the UniXNU tree"
```

Galaxy entries (parsed `name` values, title/title_zh only, 16 entries ×2 lines = 32): ['d1x', 'd2xq', 'gta4l', 'gta4l-gta4lunix', 'gta4l-ilovemykedi', 'gtaxllte', 'gts7xlwifi', 'gts9u', 'gts9uwifi', 'hero2lte', 'pong-kmu1757', 'q2q', 'r8q', 'sm-t733', 'sm-t970', 'starlte'].
No Galaxy title is an A71/A715 title; no `name` value contains `galaxy`.

### token `davinci` — file_line_hits=0 name_hits=[] any_field_hits=0

Verbatim lines: ABSENT — `davinci`: file_line_hits=0, no verbatim key line exists.

### token `surya` — file_line_hits=0 name_hits=[] any_field_hits=0

Verbatim lines: ABSENT — `surya`: file_line_hits=0, no verbatim key line exists.

### token `sm7150` — file_line_hits=2 name_hits=[] any_field_hits=2

Verbatim lines:
```
L5120: soc = "SM7150"
L5136: soc = "SM7150"
```

Both `sm7150` hits are `soc = "SM7150"` key lines (entries `sweet`,
`sweet-zeroninevibedslop`; full blocks in §3). No other `soc` value contains `7150`.

## 3. Closest SM7150-family entries (full verbatim blocks)

No a71-family key exists, so no a71 entry block can be quoted. The only `soc = "SM7150"`
entries — the closest family by SoC — are quoted in full (raw file lines):

Block `sweet` (devices.toml L5113–L5124):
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

Block `sweet-zeroninevibedslop` (devices.toml L5126–L5139):
```toml
[[device]]
name = "sweet-zeroninevibedslop"
repository = "zeroninevibedslop/UniXNU-sweet"
title = "Xiaomi Redmi Note 10 Pro (zeroninevibedslop)"
title_zh = "Xiaomi Redmi Note 10 Pro (zeroninevibedslop)"
format = 2
legacy_page = "link"
repository_id = 1433504249
revision = "be71cd34c9c1c5ddfd782eb8a46fe131d9642c79"
board = "sweet"
soc = "SM7150"
os_profile = "ios-16.7.16-20H392"
components = ["ArmDTPlatform", "ArmCpu", "SoftwareAES", "NativeUfs", "VirtioMmioBlock", "RamBlock", "NativeMobileDisplay", "NativeHidInput", "AppleKeyStoreState", "XnuPrelink", "DarwinBoot", "VerifiedRoot"]
record_state = "missing"
```

Both titles are Redmi Note 10 Pro; both `repository` values are GitHub owner/repo strings,
not an a71 device directory. There are two such entries (ambiguous), neither a71-specific.

## 4. examples/device (depth-1 listdir, names only)

`/home/signalss/a71/UniXNU/examples/device` exists; depth-1 names (14):

```
.github
.gitignore
AGENTS.md
README.md
board.toml
configs
dts
feeds.toml
local.toml.example
package
patches
porting.toml
proprietary-files.txt
scripts
```

README names at depth 1: ['README.md']. No `a71` name at depth 1.

## 5. unixnu/cli + docs placeholders (FEEDRESTORE2-cited lines only, cross-check)

`scripts/unixnu/*.py` sorted by name; first 3 files by name from listdir (bounded grep
for substrings `UNIXNU_DEVICE` and `-D`, verbatim hits or ABSENT per file):

Full sorted `*.py` list (30 files): ['__init__.py', 'boot_template.py', 'bootimg.py', 'cli.py', 'components.py', 'config.py', 'devicetree.py', 'feeds.py', 'firmware.py', 'ipsw.py', 'kernel.py', 'package.py', 'patches.py', 'payload.py', 'pipeline.py', 'profiles.py', 'ramdisk.py', 'root_policies.py', 'runtime.py', 'test_boot_template.py', 'test_ipsw.py', 'test_kernel.py', 'test_udif.py', 'test_vendor_boot.py', 'toolchain.py', 'tree.py', 'udif.py', 'userdata.py', 'util.py', 'vendor_boot.py']

- `__init__.py` (size=90, lines=1): UNIXNU_DEVICE ABSENT, -D ABSENT.

- `boot_template.py` (size=12634, lines=263): UNIXNU_DEVICE ABSENT, -D ABSENT.

- `bootimg.py` (size=11745, lines=201): UNIXNU_DEVICE ABSENT, -D 2 hit(s).
  `-D` hits are compiler macro flags, not the device-repo argument:
  ```
  L32: run([clang, '--target=aarch64-none-elf', '-c', f'-DFD_BASE={base}', f'-DFD_SIZE={size}',
  L33: f'-DREQUIRES_KERNEL_HEADER={int(requires_header)}', source, '-o', obj], capture=True)
  ```

Cross-check — FEEDRESTORE2-cited `scripts/unixnu/cli.py` lines (the delegated CLI unit,
4th by name, checked only at its cited lines; fresh read):
```
scripts/unixnu/cli.py:20: p.add_argument('-D', '--device', metavar='DIR', help='device repository (remembered; or UNIXNU_DEVICE)')
scripts/unixnu/cli.py:61: f = sub.add_parser('fetch', parents=[c], help='update module submodules, shallow-fetch git sources and write unixnu.lock')
scripts/unixnu/cli.py:62: f.add_argument('names', nargs='*', help='sources to fetch (default: all)')
```

Cross-check — FEEDRESTORE2-cited docs placeholder lines (fresh single-line reads, placeholders only):
```
docs/building.md:21: git clone --recurse-submodules "$DEVICE_REPOSITORY" UniXNU-device
docs/building.md:24: ./unixnu defconfig "$DEFCONFIG" -D ../UniXNU-device
docs/building.md:25: ./unixnu fetch
docs/building.md:196: ./unixnu defconfig <name> -D ../UniXNU-<device>
docs/building.md:229: | `-D DIR` | Device repository. Remembered after the first use. |
docs/building.md:249: The environment variables `UNIXNU_DEVICE`, `UNIXNU_OUT`, `UNIXNU_UEFI`, `UNIXNU_EDK2`, `UNIXNU_KERNELCACHE`, `UNIXNU_DTB`, `UNIXNU_IPSW`, `UNIXNU_UNIQUE_CHIP_ID` and `JOBS` supply the same values.
docs/porting/migration.md:270: ./unixnu fetch -D "$DEVICE_DIR"
```

These document the generic form `-D DIR` / `UNIXNU_DEVICE=DIR` and placeholders
(`../UniXNU-device`, `../UniXNU-<device>`, `"$DEVICE_DIR"`); no a71 value is documented
in any line above. Fetch spec from clone files: none for a71.

## 6. Clone HEAD (read-only rev-parse)

- Short: `7b12379`; full: `7b1237932be1c66c85b39ddb702e1473deb1cc3b` (`logs/phase-feedtoml-head.log`).
- Matches FEEDRESTORE/FEEDRESTORE2 recorded HEAD `7b1237932be1c66c85b39ddb702e1473deb1cc3b`.

## 7. Verdict

FEEDTOML_VERDICT=A71-ABSENT

Rationale: `devices.toml` (192080 B, 5777 lines) top-level keys are only `schema_version` + `device`
(410 entries, §1 complete list). Token census (§2): `a71` name_hits=[] (4 file hits, all
`revision =` hashes), `SM-A715`/`A715`/`davinci`/`surya` file_line_hits=0, `galaxy` name_hits=[]
(16 title-only entries), `sm7150` = 2 `soc` lines (`sweet`, `sweet-zeroninevibedslop`, §3).
No exact a71 key and no a71 entry block exist; therefore no `-D <key>` / `UNIXNU_DEVICE=<key>`
fetch spec for a71 can be quoted from clone files (§5 gives generic form only).
FEEDRESTORE3 fetch spec: NONE from this census — a future fetch lane needs a
coordinator-supplied concrete a71 device repository DIR; the two SM7150 `sweet` repositories
are Redmi entries and must not be substituted for a71.

## 8. Harness

`scripts/test-feedtoml.py` (stdlib, bounded reads): recomputes the 410-name list from
`devices.toml` via `tomllib`, extracts the DEVICE-NAMES block from this audit, compares
name sets (and file order); asserts verdict word `A71-ABSENT`, size/count/top-key tokens,
per-token census lines, SM7150 blocks, examples/device names, cli first-3 ABSENT/hit lines,
FEEDRESTORE2-cited cli/docs placeholder lines, HEAD short/full, prior fetch rc1 quote.
`--seed`: flips one key name (`name = "sheng"` → `name = "shengseedflip"`) in a tmp copy of
`devices.toml` under `tmp/phase-feedtoml/`; seeded verify must FAIL rc1, production audit and
clone toml untouched (sha256 before/after), seed copy removed by the harness.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-feedtoml.py` | PASS rc0 | `logs/phase-feedtoml-harness.log` |
| `nice -n 10 python3 scripts/test-feedtoml.py --seed` | FAIL rc1 expected | `logs/phase-feedtoml-seed.log` |
| post-cleanup harness | PASS rc0 | `logs/phase-feedtoml-harness-postclean.log` |
| post-cleanup `--seed` | FAIL rc1 expected | `logs/phase-feedtoml-seed-postclean.log` |

Cleanup: `tmp/phase-feedtoml/` deleted, verified absent (`logs/phase-feedtoml-cleanup.log`).
Clone KEPT untouched. No fetch, no build, no QEMU, no exec of the unixnu tool.
