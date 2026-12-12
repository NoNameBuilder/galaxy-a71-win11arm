# ASSETS196 audit — disk + out/ assets snapshot #196 (report only)

Lane ASSETS196. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets196/` (removed at end, verified absent).
Logs: `logs/phase-assets196-*.log`. Harness: `scripts/test-assets196.py`.

Sources read: `ASSETS195-AUDIT.md` (DF 7621242880->7624347648, HEAD snapshot 36925baa PUSH248),
`TMPIMAGE202-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE202-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS156-AUDIT.md` sibling snapshot-or-absent (`STATUS156-AUDIT.md` PRESENT at start+end snapshots (60234 B), was ABSENT at ASSETS195 snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets196-snapshot.log`, rc0, scratch `tmp/phase-assets196/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets196-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets196-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T08:21:59.003598+02:00 start, 2026-12-12T08:22:04.713998+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS195: TMPIMAGE202-AUDIT.md ABSENT at start+end snapshots (new sibling slot, not landed at snapshots); STATUS156-AUDIT.md PRESENT at start+end snapshots (60234 B) (was ABSENT at ASSETS195 snapshots); ASSETS195-AUDIT.md PRESENT at start+end snapshots (22370 B) (was ABSENT at ASSETS195 snapshots); PUSH248-AUDIT.md PRESENT at start+end snapshots (4507 B) (was ABSENT at ASSETS195 snapshots); PUSH249-AUDIT.md ABSENT at start+end snapshots; HEAD brief-expected token 36925baa (token form as found 36925baa, short 36925ba, full 36925baae5644921d928475fb7de253ab37776fd) -> start snapshot actual full 36925baae5644921d928475fb7de253ab37776fd (token 36925baa, short 36925ba; parent eb4e9d3e, HEAD still push247 record commit at snapshots, PUSH249 may land note); end snapshot actual same 36925baa unchanged. End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; DF_CMD; RECLAIM remaining_s/h rounding only; all other sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS195/TMPIMAGE201/STATUS156; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets196-snapshot.log`):
DF_FREE 7612538880
DF_CMD start cross-check: /dev/nvme0n1p2 502393774080 469185925120 7612538880 / (matches statvfs record this lane; statvfs token governs as ASSETS195 method).

Arithmetic: 7612538880-7441920000=170618880
Arithmetic: 7611260928-7612538880=-1277952
Arithmetic: 7611260928-7441920000=169340928
Arithmetic: 7612538880-7621242880=-8704000
Arithmetic: 7612538880-7624347648=-11808768
Arithmetic: 7612538880-7628603392=-16064512
Arithmetic: 7612538880-7628087296=-15548416
Arithmetic: 7612538880-7625621504=-13082624
Arithmetic: 7612538880-7627198464=-14659584
Arithmetic: 7612538880-7633108992=-20570112
Arithmetic: 7612538880-7637557248=-25018368
Arithmetic: 7612538880-7637458944=-24920064
Arithmetic: 7612538880-7628812288=-16273408
Arithmetic: 7612538880-7627038720=-14499840
Arithmetic: 7612538880-7632003072=-19464192
Arithmetic: 7612538880-7632617472=-20078592
Arithmetic: 7612538880-7643705344=-31166464
Arithmetic: 7612538880-7624822784=-12283904
Arithmetic: 356787644-356787644=0

| ASSETS196 now (start snapshot) | 7612538880 | — |
| ASSETS196 end snapshot | 7611260928 | -1277952 |
| ASSETS196 vs ASSETS195 start baseline | 7621242880 | -8704000 |
| ASSETS196 vs ASSETS195 end baseline | 7624347648 | -11808768 |
| ASSETS196 vs ASSETS194 start baseline | 7628603392 | -16064512 |
| ASSETS196 vs ASSETS194 end baseline | 7628087296 | -15548416 |
| ASSETS196 vs TMPIMAGE201 probe baseline | 7625621504 | -13082624 |
| ASSETS196 vs ASSETS193 start baseline | 7627198464 | -14659584 |
| ASSETS196 vs TMPIMAGE200 probe baseline | 7628812288 | -16273408 |
| ASSETS196 vs STATUS155 start baseline | 7627038720 | -14499840 |
| ASSETS196 vs STATUS156 start baseline | 7624822784 | -12283904 |
| ASSETS196 vs STATUS154 start baseline | 7643705344 | -31166464 |
| Build gate | 7441920000 | 170618880 margin now |

Gate verdict: live free 7612538880 B ≥ 7441920000 B build gate — PASS, margin +170618880 B. Vs ASSETS195 start 7621242880: -8704000 B (margin +179322880); vs ASSETS195 end 7624347648: -11808768 B (margin +182427648); vs ASSETS194 start 7628603392: -16064512 B (margin +186683392); vs TMPIMAGE201 probe 7625621504: -13082624 B (margin +183701504); vs STATUS156 start 7624822784: -12283904 B (margin +182902784). STATUS156 `STATUS156-AUDIT.md` PRESENT at start+end snapshots (60234 B); TMPIMAGE202 `TMPIMAGE202-AUDIT.md` ABSENT at start+end snapshots; ASSETS195 `ASSETS195-AUDIT.md` PRESENT at start+end snapshots (22370 B).

All baselines margins: ASSETS195 start baseline +179322880, ASSETS195 end baseline +182427648, ASSETS194 start baseline +186683392, ASSETS194 end baseline +186167296, ASSETS193 start baseline +185278464, TMPIMAGE201 probe baseline +183701504, STATUS156 start baseline +182902784, STATUS154 start baseline +201785344; this lane start +170618880; this lane end +169340928 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7612538880 -> 7611260928 -1277952 B, still PASS margin +169340928 B end. DF volatile, re-measure live before any build.

Margin watch: margin ~170MB declining series — watch gate; briefed margin ~182MB declining series — watch gate (ASSETS195 start +179322880 / end +182427648, now down ~8.7 MB vs ASSETS195 start at start point); margin ~179MB declining series — watch gate; margin ~186MB declining series — watch gate; margin ~191MB declining series — watch gate (ASSETS193 end +191188992); this lane 7612538880 B start / 7611260928 B end, watch gate. Note start point 7612538880 comparisons: vs 195 start -8704000 B, vs 195 end -11808768 B, vs TMPIMAGE201 probe -13082624 B, vs STATUS156 start -12283904 B; within-lane delta -1277952 B, volatility dominates single points — watch gate. Margin still PASS but declining series vs 195/194/193-end/192 continues — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets196-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS195 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE202/STATUS156/ASSETS195 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE201. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets196-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS195 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS195 start 12.095/13.600/12.099 (43543.789/48958.789/43557.789s); ASSETS195 end 12.094/13.598/12.098 (43538.748/48953.748/43552.748s);
at this lane start 12.077/13.581/12.081h remaining (43477.996/48892.996/43491.996s);
at this lane end 12.076/13.580/12.080h remaining (43472.286/48887.286/43486.286s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE202 sibling (this lane — `TMPIMAGE202-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE202-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS156-AUDIT.md` sibling `STATUS156-AUDIT.md` PRESENT at start+end snapshots (60234 B).
`ASSETS195-AUDIT.md` sibling `ASSETS195-AUDIT.md` PRESENT at start+end snapshots (22370 B).

`TMPIMAGE202-AUDIT.md` ABSENT at start+end snapshots
`TMPIMAGE201-AUDIT.md` PRESENT at start+end snapshots (23100 B)
`TMPIMAGE200-AUDIT.md` PRESENT at start+end snapshots (23003 B)
`TMPIMAGE199-AUDIT.md` PRESENT at start+end snapshots (22768 B)
`TMPIMAGE198-AUDIT.md` PRESENT at start+end snapshots (22487 B)
`STATUS156-AUDIT.md` PRESENT at start+end snapshots (60234 B)
`STATUS155-AUDIT.md` PRESENT at start+end snapshots (53863 B)
`STATUS154-AUDIT.md` PRESENT at start+end snapshots (54695 B)
`STATUS153-AUDIT.md` PRESENT at start+end snapshots (51324 B)
`ASSETS195-AUDIT.md` PRESENT at start+end snapshots (22370 B)
`ASSETS194-AUDIT.md` PRESENT at start+end snapshots (21055 B)
`ASSETS193-AUDIT.md` PRESENT at start+end snapshots (23221 B)
`ASSETS192-AUDIT.md` PRESENT at start+end snapshots (21850 B)
`ASSETS191-AUDIT.md` PRESENT at start+end snapshots (20374 B)
`PUSH249-AUDIT.md` ABSENT at start+end snapshots
`PUSH248-AUDIT.md` PRESENT at start+end snapshots (4507 B)
`PUSH247-AUDIT.md` PRESENT at start+end snapshots (4495 B)
`PUSH246-AUDIT.md` PRESENT at start+end snapshots (4323 B)
`PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B)
`PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B)
`PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B)
`ASSETS196-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD 36925baa per brief/ASSETS195 (token form as found `36925baa`) (PUSH249 may land) — start snapshot HEAD 36925baae5644921d928475fb7de253ab37776fd confirmed briefed token; live HEAD at start snapshot 36925baae5644921d928475fb7de253ab37776fd (token 36925baa, short 36925ba, parent eb4e9d3e; HEAD still push247 record commit at snapshots, PUSH248 audit now PRESENT but its record commit not HEAD), unchanged at end snapshot 36925baa:
  briefed token 36925baa confirmed as HEAD at start and end snapshots; actual HEAD eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef token eb4e9d3e is HEAD parent, actual start/end HEAD 36925baae5644921d928475fb7de253ab37776fd token 36925baa, short 36925ba, parent eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef token eb4e9d3e, grandparent 80fde4b4462bc844b062c417a60634980ff70c55 token 80fde4b4.
  PUSH249 audit ABSENT at start+end snapshots and HEAD is push247 record commit; PUSH248 audit PRESENT at start+end snapshots (4507 B); PUSH247 audit PRESENT at start+end snapshots (4495 B); PUSH246 audit PRESENT at start+end snapshots (4323 B); PUSH245 audit PRESENT at start+end snapshots (4506 B); PUSH244 audit PRESENT at start+end snapshots; PUSH243 audit PRESENT at start+end snapshots; PUSH249 may land (record commit may land after push249 record audit).
  `PUSH249-AUDIT.md` `PUSH249-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH248-AUDIT.md` `PUSH248-AUDIT.md` PRESENT at start+end snapshots (4507 B).
  `PUSH247-AUDIT.md` `PUSH247-AUDIT.md` PRESENT at start+end snapshots (4495 B).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets196-snapshot.log`): HEAD_SHORT 36925ba, token 36925baa, token 36925ba, token eb4e9d3e, token eb4e9d3, token 80fde4b4, token 80fde4b, token ceb62d36, token ceb62d3, token 49b2ba07, token 49b2ba0, token 43511cb6, token 43511cb, token d7cae828, token d7cae82, token 1697f04e, token 1697f04, HEAD_FULL `36925baae5644921d928475fb7de253ab37776fd`, parent `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` (token eb4e9d3e, short eb4e9d3), grandparent `80fde4b4462bc844b062c417a60634980ff70c55` (token 80fde4b4, short 80fde4b), subject `work: push247 record, status154, release148, health174, assets161, tmpimage149`.

- Recorded end snapshot (`logs/phase-assets196-snapshot-end.log`): HEAD_SHORT 36925ba, token 36925baa, token 36925ba, token eb4e9d3e, token eb4e9d3, token 80fde4b4, token 80fde4b, token ceb62d36, token ceb62d3, token 49b2ba07, token 49b2ba0, HEAD_FULL `36925baae5644921d928475fb7de253ab37776fd`, parent `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` (token eb4e9d3e), grandparent `80fde4b4462bc844b062c417a60634980ff70c55` (token 80fde4b4), subject `work: push247 record, status154, release148, health174, assets161, tmpimage149`. HEAD UNCHANGED between formal start and end snapshots (36925baa at start and end; PUSH249 may land):

ANC0 36925baae5644921d928475fb7de253ab37776fd eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef work: push247 record, status154, release148, health174, assets161, tmpimage149
ANC1 eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef 80fde4b4462bc844b062c417a60634980ff70c55 work: push246 record, status153, release147, health173, assets160, tmpimage148
ANC2 80fde4b4462bc844b062c417a60634980ff70c55 ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 work: push245 record, status152, release146, health172, assets159, tmpimage147
ANC3 ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 49b2ba07352a89f295970abaac9808fe93c69c1d work: push244 record, status151, release145, health171, assets158, tmpimage146
ANC4 49b2ba07352a89f295970abaac9808fe93c69c1d 43511cb63f493157bea60e95539d6c957073e8ad work: push243 record, status150, release144, health170, assets157, tmpimage145
ANC5 43511cb63f493157bea60e95539d6c957073e8ad d7cae828732e1e0595b637fa171eeadd80a7375a work: push242 record, status149, release143, health169, assets156, tmpimage144

- HEAD actual: 36925baa at start snapshot and 36925baa at end snapshot — start full 36925baae5644921d928475fb7de253ab37776fd verified above; end full 36925baae5644921d928475fb7de253ab37776fd verified above; tokens 36925baae5644921d928475fb7de253ab37776fd, 36925baa, 36925ba, eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef, eb4e9d3e, eb4e9d3, 80fde4b4462bc844b062c417a60634980ff70c55, 80fde4b4, 80fde4b, ceb62d36a35f3e13f57d17ab534cae2bcde97ac4, ceb62d36, ceb62d3, 49b2ba07352a89f295970abaac9808fe93c69c1d, 49b2ba07, 49b2ba0, 43511cb63f493157bea60e95539d6c957073e8ad, 43511cb6, 43511cb, d7cae828732e1e0595b637fa171eeadd80a7375a, d7cae828, d7cae82, 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1, 1697f04e, 1697f04, d9d4d043dd335c2238209c6cd0811a5a7e02c3ca, d9d4d043, d9d4d04, 922e45fc carried; briefed token 36925baae5644921d928475fb7de253ab37776fd found as HEAD at start+end snapshots.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH249 record bundle lands after end snapshot it will show there.

PUSH249 may land note: `PUSH249-AUDIT.md` ABSENT at start+end snapshots and HEAD is push247 record commit; `PUSH248-AUDIT.md` PRESENT at start+end snapshots (4507 B); `PUSH247-AUDIT.md` PRESENT at start+end snapshots (4495 B); `PUSH246-AUDIT.md` PRESENT at start+end snapshots (4323 B); `PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B); `PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B); PUSH249 record commit not yet HEAD at end snapshot (HEAD now 36925baae5644921d928475fb7de253ab37776fd full as found, briefed 36925baae5644921d928475fb7de253ab37776fd token form as found 36925baa is HEAD). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (36925baa token form as found briefed, 36925baa actual HEAD start/end, eb4e9d3e actual HEAD parent, parent and ancestor chain + full forms).

PUSH249 may land note carried for continuity.
PUSH248 may land note carried for continuity.
PUSH247 may land note carried for continuity.
PUSH246 may land note carried for continuity.
PUSH245 may land note carried for continuity.
PUSH244 may land note carried for continuity.
PUSH243 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets196.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7612538880`, gate 7441920000 + margin 170618880 + arithmetic 7612538880-7441920000=170618880 + PASS, end DF 7611260928 delta -1277952 + arithmetic 7611260928-7612538880=-1277952 + end margin 169340928, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 36925baae5644921d928475fb7de253ab37776fd actual HEAD token + 36925baa token + 36925ba token + eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef briefed-parent token + eb4e9d3e token + eb4e9d3 token + 80fde4b4462bc844b062c417a60634980ff70c55 token + 80fde4b4 token + 80fde4b token + ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 token + ceb62d36 token + ceb62d3 token + 49b2ba07352a89f295970abaac9808fe93c69c1d token + 49b2ba07 token + 49b2ba0 token + 43511cb63f493157bea60e95539d6c957073e8ad token + 43511cb6 token + 43511cb token + d7cae828732e1e0595b637fa171eeadd80a7375a token + d7cae828 token + d7cae82 token + 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 token + 1697f04e token + d9d4d043dd335c2238209c6cd0811a5a7e02c3ca token + 922e45fc token, PUSH249 may land + PUSH248 may land + PUSH247 may land + PUSH246 may land + PUSH245 may land + PUSH244 may land + PUSH243 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets196-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets196/seed-audit.md`, df token flipped DF_FREE 7612538880 to DF_FREE 7612538881, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets196-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets196-harness-postclean.log`), seed FAIL (`logs/phase-assets196-seed-postclean.log`), scratch absent verified (`logs/phase-assets196-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets196-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets196.py`, `logs/phase-assets196-*.log`.
