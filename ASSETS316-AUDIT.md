# ASSETS316 audit — disk + out/ assets snapshot #316 (report only)
Lane ASSETS316. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets316/` (removed at end, verified absent).
Logs: `logs/phase-assets316-*.log`. Harness: `scripts/test-assets316.py`.
**GATE ≥7441920000: PASS (start), PASS (end), PASS (endprobe) — re-measured live this lane. Start margin 41086709760 B, end margin 41095135232 B, endprobe margin 41095065600 B. DF volatile; re-measure live before any build.**
Sources read: `ASSETS315-AUDIT.md` (DF 48688312320->48687099904 gate PASS margin ~+41.25GB, HEAD 5cde681d6c1c01f8625ed87e625ce0d644ead12a token 5cde681d, trio ABSENT); `TMPIMAGE336-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE336-AUDIT.md` PRESENT at start+end+endprobe snapshots (12705 B), was ABSENT at ASSETS315 snapshots); `STATUS232-AUDIT.md` sibling snapshot-or-absent (`STATUS232-AUDIT.md` PRESENT at start+end+endprobe snapshots (53336 B), was ABSENT at ASSETS315 snapshots).
USER-ORDERED EXTREME CLEANUP (main agent, after ASSETS297, carried from ASSETS312/ASSETS313/ASSETS314/ASSETS315, not re-measured as a deletion this lane): deleted tmp/phase-fd10+phase-drivers2+phase-pack10+phase-ipa+phase-muperfect+empty phase-* dirs, freed 1367084995B file bytes (briefed/carried), DF probe after = 7903002624 (briefed/carried, gate PASS at probe). Trio ABSENT now — DELETED-BY-USER-ORDER, reclaim conditional 0B, do NOT claim post-crossing frees. No post-crossing free claimed this lane. stockxbl/xbl.elf keeper PRESENT (4194304 B), phase-flash-pit.txt 389B PRESENT.
Method order: (1) python `os.listdir`+`statvfs` snapshot at lane start (`logs/phase-assets316-snapshot.log`, rc0, scratch `tmp/phase-assets316/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets316-du.log`, rc0, timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets316-snapshot-end.log`, rc0), (4) endprobe df (`logs/phase-assets316-endprobe.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only.
Snapshot time: 2026-12-12T14:39:40.194076+02:00 start, 2026-12-12T14:39:43.291979+02:00 end, 2026-12-12T14:39:43.436365+02:00 endprobe (snapshot logs).
Sibling churn note: vs ASSETS315 start snapshot sibling diff: `ASSETS315-AUDIT.md` ABSENT -> 32240 B; `ASSETS317-AUDIT.md` not-in-315-list -> ABSENT; `STATUS232-AUDIT.md` ABSENT -> 53336 B; `STATUS240-AUDIT.md` not-in-315-list -> ABSENT; `TMPIMAGE336-AUDIT.md` ABSENT -> 12705 B; `TMPIMAGE337-AUDIT.md` not-in-315-list -> ABSENT; `TMPIMAGE336-AUDIT.md` PRESENT at start+end+endprobe snapshots (12705 B), was ABSENT at ASSETS315 snapshots; `STATUS232-AUDIT.md` PRESENT at start+end+endprobe snapshots (53336 B), was ABSENT at ASSETS315 snapshots; `ASSETS315-AUDIT.md` PRESENT at start+end+endprobe snapshots (32240 B), was ABSENT at ASSETS315 snapshots; `PUSH333-AUDIT.md` ABSENT at start+end+endprobe snapshots, was ABSENT at ASSETS315 snapshots. HEAD brief-expected 5cde681d6c1c01f8625ed87e625ce0d644ead12a per ASSETS315 snapshot / actual HEAD at start+end+endprobe 5cde681d6c1c01f8625ed87e625ce0d644ead12a (token form as found 5cde681d, short 5cde681) — HEAD unchanged since ASSETS315 (push331 record still HEAD at snapshots, parent 026ef168f671ea580af0f823b48f5d2f673b2926); PUSH333 may land note. End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE 48528629760->48537055232; HEAD unchanged 5cde681d6c1c01f8625ed87e625ce0d644ead12a; sibling diff: none, all sibling presence/sizes identical start vs end. Endprobe-vs-end diff: DF_FREE 48537055232->48536985600; HEAD unchanged 5cde681d6c1c01f8625ed87e625ce0d644ead12a end and endprobe; sibling diff: none, all sibling presence/sizes identical end vs endprobe.
## 1. Disk free — now vs ASSETS315; build gate
**FLAG: gate ≥7441920000 PASS start, PASS end, PASS endprobe. Start margin 41086709760 B, end margin 41095135232 B, endprobe margin 41095065600 B. Re-measure live before any build.**
Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets316-snapshot.log`):
DF_FREE 48528629760
DF_FREE_END 48537055232
DF_FREE_ENDPROBE 48536985600
Arithmetic: 48528629760-7441920000=41086709760
Arithmetic: 48537055232-7441920000=41095135232
Arithmetic: 48536985600-7441920000=41095065600
Arithmetic: 48537055232-48528629760=8425472
Arithmetic: 48536985600-48537055232=-69632
Arithmetic: 48536985600-48528629760=8355840
Arithmetic: 48528629760-48688312320=-159682560
Arithmetic: 48528629760-48687099904=-158470144
Arithmetic: 48528629760-48687083520=-158453760
Arithmetic: 48528629760-7903002624=40625627136
Arithmetic: 48528629760-48528629760=0
Arithmetic: 356787644-356787644=0
| ASSETS316 start snapshot | 48528629760 | — |
| ASSETS316 end snapshot | 48537055232 | 8425472 |
| ASSETS316 endprobe snapshot | 48536985600 | 8355840 |
| ASSETS315 start baseline | 48688312320 | -159682560 |
| ASSETS315 end baseline | 48687099904 | -158470144 |
| ASSETS315 endprobe baseline | 48687083520 | -158453760 |
| Post-cleanup probe briefed baseline | 7903002624 | 40625627136 |
Gate verdict: **PASS** — live free 48528629760 B >= 7441920000 B build gate — PASS, margin 41086709760 B start, margin 41095135232 B end, margin 41095065600 B endprobe. DF volatile, re-measure live before any build. vs ASSETS315 start 48688312320: -159682560 B. vs briefed post-cleanup probe 7903002624: 40625627136 B. Single snapshots not growth evidence, no per-lane attribution beyond recorded snapshots.
DF_CMD start cross-check: DF_CMD in `logs/phase-assets316-snapshot.log` rc=0 (Available 48528629760); start DF_CMD diff statvfs-minus-DF_CMD 48528629760-48528629760=0. End snapshot statvfs 48537055232, DF_CMD-line end Available 48537055232 in `logs/phase-assets316-snapshot-end.log`. Endprobe statvfs 48536985600 (`logs/phase-assets316-endprobe.log`), DF_CMD-line endprobe Available 48536985600.
Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence
Start→end within lane: 48528629760 -> 48537055232 8425472 B, gate PASS margin 41095135232 B end. Endprobe 48536985600 margin 41095065600 B, gate PASS. DF volatile, re-measure live before any build.
## 2. Img census — `out/*.img` names+stat (start+end+endprobe listdir)
Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets316-snapshot.log`: `IMG_COUNT 15`).
Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): ['Mu-a71-boot-bisect.img', 'Mu-a71-boot-memmaprev.img', 'Mu-a71-boot-pristine.img', 'Mu-a71-boot-r08rev.img', 'Mu-a71-boot-r09rev.img', 'Mu-a71-boot-r11rev.img', 'Mu-a71-boot-seclog.img', 'Mu-a71-boot.img', 'Mu-a71-boot10.img', 'Mu-a71-boot11.img', 'Mu-a71-boot12-fd12.img', 'Mu-a71-boot12.img', 'Mu-a71-boot9.img', 'a71-esp-rehearsal.img', 'a71-winpe.img'].
- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end+endprobe snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end+endprobe snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end+endprobe snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).
- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.
- End+endprobe snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.
Census verdict: 15 img names at start, end and endprobe, unchanged vs ASSETS315 15, as expected (15).
## 3. Feeds live + trio ABSENT (DELETED-BY-USER-ORDER) + keepers
Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).
Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.
- mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE201. End+endprobe snapshot feeds identical (FEEDS_COUNT 2, same readlink).
mu du (ONE run only, `logs/phase-assets316-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS315 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.
Trio (DELETED-BY-USER-ORDER, verified ABSENT at start+end+endprobe snapshots by listdir/stat-exists check this lane, no walk):
- `tmp/phase-fd10` ABSENT at start+end+endprobe snapshots — DELETED-BY-USER-ORDER
- `tmp/phase-drivers2` ABSENT at start+end+endprobe snapshots — DELETED-BY-USER-ORDER
- `tmp/phase-pack10` ABSENT at start+end+endprobe snapshots — DELETED-BY-USER-ORDER
- `tmp/phase-ipa` ABSENT at start+end+endprobe snapshots — DELETED-BY-USER-ORDER
- `tmp/phase-muperfect` ABSENT at start+end+endprobe snapshots — DELETED-BY-USER-ORDER
Verdict: trio absent, reclaim conditional 0B. No deletion this lane. Do NOT claim post-crossing frees: pre-cleanup conditional 1366644356B (ASSETS297, HOLD then) is superseded by user-ordered deletion (briefed freed 1367084995B file bytes across fd10+drivers2+pack10+ipa+muperfect+empty phase-* dirs); reclaim conditional now 0B because trio already absent. 1367084995B briefed freed bytes not re-measured this lane; DF probe after cleanup briefed 7903002624, live re-measure this lane in section 1.
Keepers verified PRESENT at start+end+endprobe snapshots:
- `tmp/stockxbl/xbl.elf` PRESENT at start+end+endprobe snapshots (4194304 B) — keeper PRESENT
- `tmp/phase-flash-pit.txt` PRESENT at start+end+endprobe snapshots (389 B) — 389B PRESENT
Siblings (this lane):
`TMPIMAGE271-AUDIT.md` PRESENT at start+end+endprobe snapshots (20648 B)
`TMPIMAGE272-AUDIT.md` PRESENT at start+end+endprobe snapshots (20284 B)
`TMPIMAGE273-AUDIT.md` PRESENT at start+end+endprobe snapshots (20700 B)
`TMPIMAGE274-AUDIT.md` PRESENT at start+end+endprobe snapshots (20710 B)
`TMPIMAGE275-AUDIT.md` PRESENT at start+end+endprobe snapshots (21184 B)
`TMPIMAGE276-AUDIT.md` PRESENT at start+end+endprobe snapshots (21058 B)
`TMPIMAGE277-AUDIT.md` PRESENT at start+end+endprobe snapshots (21281 B)
`TMPIMAGE278-AUDIT.md` PRESENT at start+end+endprobe snapshots (21319 B)
`TMPIMAGE279-AUDIT.md` PRESENT at start+end+endprobe snapshots (21601 B)
`TMPIMAGE280-AUDIT.md` PRESENT at start+end+endprobe snapshots (21241 B)
`TMPIMAGE281-AUDIT.md` PRESENT at start+end+endprobe snapshots (21217 B)
`TMPIMAGE282-AUDIT.md` PRESENT at start+end+endprobe snapshots (20580 B)
`TMPIMAGE283-AUDIT.md` PRESENT at start+end+endprobe snapshots (21413 B)
`TMPIMAGE284-AUDIT.md` PRESENT at start+end+endprobe snapshots (21384 B)
`TMPIMAGE285-AUDIT.md` PRESENT at start+end+endprobe snapshots (21075 B)
`TMPIMAGE286-AUDIT.md` PRESENT at start+end+endprobe snapshots (20586 B)
`TMPIMAGE287-AUDIT.md` PRESENT at start+end+endprobe snapshots (21012 B)
`TMPIMAGE288-AUDIT.md` PRESENT at start+end+endprobe snapshots (20969 B)
`TMPIMAGE289-AUDIT.md` PRESENT at start+end+endprobe snapshots (20697 B)
`TMPIMAGE290-AUDIT.md` PRESENT at start+end+endprobe snapshots (20885 B)
`TMPIMAGE291-AUDIT.md` PRESENT at start+end+endprobe snapshots (21190 B)
`TMPIMAGE292-AUDIT.md` PRESENT at start+end+endprobe snapshots (22176 B)
`TMPIMAGE293-AUDIT.md` PRESENT at start+end+endprobe snapshots (22226 B)
`TMPIMAGE294-AUDIT.md` PRESENT at start+end+endprobe snapshots (22198 B)
`TMPIMAGE295-AUDIT.md` PRESENT at start+end+endprobe snapshots (21965 B)
`TMPIMAGE296-AUDIT.md` PRESENT at start+end+endprobe snapshots (22194 B)
`TMPIMAGE297-AUDIT.md` PRESENT at start+end+endprobe snapshots (22329 B)
`TMPIMAGE298-AUDIT.md` PRESENT at start+end+endprobe snapshots (22242 B)
`TMPIMAGE299-AUDIT.md` PRESENT at start+end+endprobe snapshots (21698 B)
`TMPIMAGE300-AUDIT.md` PRESENT at start+end+endprobe snapshots (21879 B)
`TMPIMAGE301-AUDIT.md` PRESENT at start+end+endprobe snapshots (21501 B)
`TMPIMAGE302-AUDIT.md` PRESENT at start+end+endprobe snapshots (22458 B)
`TMPIMAGE303-AUDIT.md` PRESENT at start+end+endprobe snapshots (22215 B)
`TMPIMAGE304-AUDIT.md` PRESENT at start+end+endprobe snapshots (22061 B)
`TMPIMAGE305-AUDIT.md` PRESENT at start+end+endprobe snapshots (21894 B)
`TMPIMAGE306-AUDIT.md` PRESENT at start+end+endprobe snapshots (22095 B)
`TMPIMAGE307-AUDIT.md` PRESENT at start+end+endprobe snapshots (21395 B)
`TMPIMAGE308-AUDIT.md` PRESENT at start+end+endprobe snapshots (21520 B)
`TMPIMAGE309-AUDIT.md` PRESENT at start+end+endprobe snapshots (21863 B)
`TMPIMAGE310-AUDIT.md` PRESENT at start+end+endprobe snapshots (22021 B)
`TMPIMAGE311-AUDIT.md` PRESENT at start+end+endprobe snapshots (21916 B)
`TMPIMAGE312-AUDIT.md` PRESENT at start+end+endprobe snapshots (21539 B)
`TMPIMAGE313-AUDIT.md` PRESENT at start+end+endprobe snapshots (21928 B)
`TMPIMAGE314-AUDIT.md` PRESENT at start+end+endprobe snapshots (21671 B)
`TMPIMAGE315-AUDIT.md` PRESENT at start+end+endprobe snapshots (12590 B)
`TMPIMAGE316-AUDIT.md` PRESENT at start+end+endprobe snapshots (11738 B)
`TMPIMAGE317-AUDIT.md` PRESENT at start+end+endprobe snapshots (11633 B)
`TMPIMAGE318-AUDIT.md` PRESENT at start+end+endprobe snapshots (11586 B)
`TMPIMAGE319-AUDIT.md` PRESENT at start+end+endprobe snapshots (11881 B)
`TMPIMAGE320-AUDIT.md` PRESENT at start+end+endprobe snapshots (11766 B)
`TMPIMAGE321-AUDIT.md` PRESENT at start+end+endprobe snapshots (11483 B)
`TMPIMAGE322-AUDIT.md` PRESENT at start+end+endprobe snapshots (11724 B)
`TMPIMAGE323-AUDIT.md` PRESENT at start+end+endprobe snapshots (12195 B)
`TMPIMAGE324-AUDIT.md` PRESENT at start+end+endprobe snapshots (12806 B)
`TMPIMAGE325-AUDIT.md` PRESENT at start+end+endprobe snapshots (12175 B)
`TMPIMAGE326-AUDIT.md` PRESENT at start+end+endprobe snapshots (13211 B)
`TMPIMAGE327-AUDIT.md` PRESENT at start+end+endprobe snapshots (12440 B)
`TMPIMAGE328-AUDIT.md` PRESENT at start+end+endprobe snapshots (12846 B)
`TMPIMAGE329-AUDIT.md` PRESENT at start+end+endprobe snapshots (12665 B)
`TMPIMAGE330-AUDIT.md` PRESENT at start+end+endprobe snapshots (12849 B)
`TMPIMAGE331-AUDIT.md` PRESENT at start+end+endprobe snapshots (12778 B)
`TMPIMAGE332-AUDIT.md` PRESENT at start+end+endprobe snapshots (12698 B)
`TMPIMAGE333-AUDIT.md` PRESENT at start+end+endprobe snapshots (12600 B)
`TMPIMAGE334-AUDIT.md` PRESENT at start+end+endprobe snapshots (12760 B)
`TMPIMAGE335-AUDIT.md` PRESENT at start+end+endprobe snapshots (12607 B)
`TMPIMAGE336-AUDIT.md` PRESENT at start+end+endprobe snapshots (12705 B)
`TMPIMAGE337-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS199-AUDIT.md` PRESENT at start+end+endprobe snapshots (65332 B)
`STATUS200-AUDIT.md` PRESENT at start+end+endprobe snapshots (71491 B)
`STATUS201-AUDIT.md` PRESENT at start+end+endprobe snapshots (60023 B)
`STATUS202-AUDIT.md` PRESENT at start+end+endprobe snapshots (61162 B)
`STATUS203-AUDIT.md` PRESENT at start+end+endprobe snapshots (54409 B)
`STATUS204-AUDIT.md` PRESENT at start+end+endprobe snapshots (54330 B)
`STATUS205-AUDIT.md` PRESENT at start+end+endprobe snapshots (58186 B)
`STATUS206-AUDIT.md` PRESENT at start+end+endprobe snapshots (55204 B)
`STATUS207-AUDIT.md` PRESENT at start+end+endprobe snapshots (57594 B)
`STATUS208-AUDIT.md` PRESENT at start+end+endprobe snapshots (59010 B)
`STATUS209-AUDIT.md` PRESENT at start+end+endprobe snapshots (64470 B)
`STATUS210-AUDIT.md` PRESENT at start+end+endprobe snapshots (67439 B)
`STATUS211-AUDIT.md` PRESENT at start+end+endprobe snapshots (56172 B)
`STATUS212-AUDIT.md` PRESENT at start+end+endprobe snapshots (57527 B)
`STATUS213-AUDIT.md` PRESENT at start+end+endprobe snapshots (58998 B)
`STATUS214-AUDIT.md` PRESENT at start+end+endprobe snapshots (57919 B)
`STATUS215-AUDIT.md` PRESENT at start+end+endprobe snapshots (58089 B)
`STATUS216-AUDIT.md` PRESENT at start+end+endprobe snapshots (61049 B)
`STATUS217-AUDIT.md` PRESENT at start+end+endprobe snapshots (56260 B)
`STATUS218-AUDIT.md` PRESENT at start+end+endprobe snapshots (58653 B)
`STATUS219-AUDIT.md` PRESENT at start+end+endprobe snapshots (60391 B)
`STATUS220-AUDIT.md` PRESENT at start+end+endprobe snapshots (62847 B)
`STATUS221-AUDIT.md` PRESENT at start+end+endprobe snapshots (66300 B)
`STATUS222-AUDIT.md` PRESENT at start+end+endprobe snapshots (59181 B)
`STATUS223-AUDIT.md` PRESENT at start+end+endprobe snapshots (61671 B)
`STATUS224-AUDIT.md` PRESENT at start+end+endprobe snapshots (61818 B)
`STATUS225-AUDIT.md` PRESENT at start+end+endprobe snapshots (60678 B)
`STATUS226-AUDIT.md` PRESENT at start+end+endprobe snapshots (61186 B)
`STATUS227-AUDIT.md` PRESENT at start+end+endprobe snapshots (61213 B)
`STATUS228-AUDIT.md` PRESENT at start+end+endprobe snapshots (65312 B)
`STATUS229-AUDIT.md` PRESENT at start+end+endprobe snapshots (69293 B)
`STATUS230-AUDIT.md` PRESENT at start+end+endprobe snapshots (58405 B)
`STATUS231-AUDIT.md` PRESENT at start+end+endprobe snapshots (52919 B)
`STATUS232-AUDIT.md` PRESENT at start+end+endprobe snapshots (53336 B)
`STATUS233-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS234-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS235-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS236-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS237-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS238-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS239-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS240-AUDIT.md` ABSENT at start+end+endprobe snapshots
`ASSETS258-AUDIT.md` PRESENT at start+end+endprobe snapshots (20337 B)
`ASSETS259-AUDIT.md` PRESENT at start+end+endprobe snapshots (21865 B)
`ASSETS260-AUDIT.md` PRESENT at start+end+endprobe snapshots (22209 B)
`ASSETS261-AUDIT.md` PRESENT at start+end+endprobe snapshots (22872 B)
`ASSETS262-AUDIT.md` PRESENT at start+end+endprobe snapshots (21905 B)
`ASSETS263-AUDIT.md` PRESENT at start+end+endprobe snapshots (22495 B)
`ASSETS264-AUDIT.md` PRESENT at start+end+endprobe snapshots (23447 B)
`ASSETS265-AUDIT.md` PRESENT at start+end+endprobe snapshots (22871 B)
`ASSETS266-AUDIT.md` PRESENT at start+end+endprobe snapshots (23689 B)
`ASSETS267-AUDIT.md` PRESENT at start+end+endprobe snapshots (24180 B)
`ASSETS268-AUDIT.md` PRESENT at start+end+endprobe snapshots (24472 B)
`ASSETS269-AUDIT.md` PRESENT at start+end+endprobe snapshots (25443 B)
`ASSETS270-AUDIT.md` PRESENT at start+end+endprobe snapshots (26676 B)
`ASSETS271-AUDIT.md` PRESENT at start+end+endprobe snapshots (25230 B)
`ASSETS272-AUDIT.md` PRESENT at start+end+endprobe snapshots (22970 B)
`ASSETS273-AUDIT.md` PRESENT at start+end+endprobe snapshots (24117 B)
`ASSETS274-AUDIT.md` PRESENT at start+end+endprobe snapshots (24546 B)
`ASSETS275-AUDIT.md` PRESENT at start+end+endprobe snapshots (25379 B)
`ASSETS276-AUDIT.md` PRESENT at start+end+endprobe snapshots (26050 B)
`ASSETS277-AUDIT.md` PRESENT at start+end+endprobe snapshots (26810 B)
`ASSETS278-AUDIT.md` PRESENT at start+end+endprobe snapshots (27422 B)
`ASSETS279-AUDIT.md` PRESENT at start+end+endprobe snapshots (27767 B)
`ASSETS280-AUDIT.md` PRESENT at start+end+endprobe snapshots (28182 B)
`ASSETS281-AUDIT.md` PRESENT at start+end+endprobe snapshots (28797 B)
`ASSETS282-AUDIT.md` PRESENT at start+end+endprobe snapshots (29003 B)
`ASSETS283-AUDIT.md` PRESENT at start+end+endprobe snapshots (29661 B)
`ASSETS284-AUDIT.md` PRESENT at start+end+endprobe snapshots (30376 B)
`ASSETS285-AUDIT.md` PRESENT at start+end+endprobe snapshots (26881 B)
`ASSETS286-AUDIT.md` PRESENT at start+end+endprobe snapshots (27026 B)
`ASSETS287-AUDIT.md` PRESENT at start+end+endprobe snapshots (29477 B)
`ASSETS288-AUDIT.md` PRESENT at start+end+endprobe snapshots (27274 B)
`ASSETS289-AUDIT.md` PRESENT at start+end+endprobe snapshots (27065 B)
`ASSETS290-AUDIT.md` PRESENT at start+end+endprobe snapshots (27257 B)
`ASSETS291-AUDIT.md` PRESENT at start+end+endprobe snapshots (27730 B)
`ASSETS292-AUDIT.md` PRESENT at start+end+endprobe snapshots (27558 B)
`ASSETS293-AUDIT.md` PRESENT at start+end+endprobe snapshots (27753 B)
`ASSETS294-AUDIT.md` PRESENT at start+end+endprobe snapshots (28142 B)
`ASSETS295-AUDIT.md` PRESENT at start+end+endprobe snapshots (28505 B)
`ASSETS296-AUDIT.md` PRESENT at start+end+endprobe snapshots (29348 B)
`ASSETS297-AUDIT.md` PRESENT at start+end+endprobe snapshots (30477 B)
`ASSETS298-AUDIT.md` PRESENT at start+end+endprobe snapshots (26774 B)
`ASSETS299-AUDIT.md` PRESENT at start+end+endprobe snapshots (28342 B)
`ASSETS300-AUDIT.md` PRESENT at start+end+endprobe snapshots (28144 B)
`ASSETS301-AUDIT.md` PRESENT at start+end+endprobe snapshots (28241 B)
`ASSETS302-AUDIT.md` PRESENT at start+end+endprobe snapshots (28222 B)
`ASSETS303-AUDIT.md` PRESENT at start+end+endprobe snapshots (28491 B)
`ASSETS304-AUDIT.md` PRESENT at start+end+endprobe snapshots (28660 B)
`ASSETS305-AUDIT.md` PRESENT at start+end+endprobe snapshots (29067 B)
`ASSETS306-AUDIT.md` PRESENT at start+end+endprobe snapshots (29333 B)
`ASSETS307-AUDIT.md` PRESENT at start+end+endprobe snapshots (29746 B)
`ASSETS308-AUDIT.md` PRESENT at start+end+endprobe snapshots (30221 B)
`ASSETS309-AUDIT.md` PRESENT at start+end+endprobe snapshots (31383 B)
`ASSETS310-AUDIT.md` PRESENT at start+end+endprobe snapshots (31389 B)
`ASSETS311-AUDIT.md` PRESENT at start+end+endprobe snapshots (31108 B)
`ASSETS312-AUDIT.md` PRESENT at start+end+endprobe snapshots (31366 B)
`ASSETS313-AUDIT.md` PRESENT at start+end+endprobe snapshots (31855 B)
`ASSETS314-AUDIT.md` PRESENT at start+end+endprobe snapshots (32111 B)
`ASSETS315-AUDIT.md` PRESENT at start+end+endprobe snapshots (32240 B)
`ASSETS316-AUDIT.md` ABSENT at start+end+endprobe snapshots
`ASSETS317-AUDIT.md` ABSENT at start+end+endprobe snapshots
`PUSH296-AUDIT.md` PRESENT at start+end+endprobe snapshots (4340 B)
`PUSH297-AUDIT.md` PRESENT at start+end+endprobe snapshots (4384 B)
`PUSH298-AUDIT.md` PRESENT at start+end+endprobe snapshots (4514 B)
`PUSH299-AUDIT.md` PRESENT at start+end+endprobe snapshots (4650 B)
`PUSH300-AUDIT.md` PRESENT at start+end+endprobe snapshots (4710 B)
`PUSH301-AUDIT.md` PRESENT at start+end+endprobe snapshots (4718 B)
`PUSH302-AUDIT.md` PRESENT at start+end+endprobe snapshots (4901 B)
`PUSH303-AUDIT.md` PRESENT at start+end+endprobe snapshots (4711 B)
`PUSH304-AUDIT.md` PRESENT at start+end+endprobe snapshots (4626 B)
`PUSH305-AUDIT.md` PRESENT at start+end+endprobe snapshots (4335 B)
`PUSH306-AUDIT.md` PRESENT at start+end+endprobe snapshots (4533 B)
`PUSH307-AUDIT.md` PRESENT at start+end+endprobe snapshots (4614 B)
`PUSH308-AUDIT.md` PRESENT at start+end+endprobe snapshots (4563 B)
`PUSH309-AUDIT.md` PRESENT at start+end+endprobe snapshots (4517 B)
`PUSH310-AUDIT.md` PRESENT at start+end+endprobe snapshots (4550 B)
`PUSH311-AUDIT.md` PRESENT at start+end+endprobe snapshots (4669 B)
`PUSH312-AUDIT.md` PRESENT at start+end+endprobe snapshots (4611 B)
`PUSH313-AUDIT.md` PRESENT at start+end+endprobe snapshots (4768 B)
`PUSH314-AUDIT.md` PRESENT at start+end+endprobe snapshots (4620 B)
`PUSH315-AUDIT.md` PRESENT at start+end+endprobe snapshots (4165 B)
`PUSH316-AUDIT.md` PRESENT at start+end+endprobe snapshots (4577 B)
`PUSH317-AUDIT.md` PRESENT at start+end+endprobe snapshots (4547 B)
`PUSH318-AUDIT.md` PRESENT at start+end+endprobe snapshots (4390 B)
`PUSH319-AUDIT.md` PRESENT at start+end+endprobe snapshots (4566 B)
`PUSH320-AUDIT.md` PRESENT at start+end+endprobe snapshots (4569 B)
`PUSH321-AUDIT.md` PRESENT at start+end+endprobe snapshots (4509 B)
`PUSH322-AUDIT.md` PRESENT at start+end+endprobe snapshots (4075 B)
`PUSH323-AUDIT.md` PRESENT at start+end+endprobe snapshots (4464 B)
`PUSH324-AUDIT.md` PRESENT at start+end+endprobe snapshots (4577 B)
`PUSH325-AUDIT.md` PRESENT at start+end+endprobe snapshots (5492 B)
`PUSH326-AUDIT.md` PRESENT at start+end+endprobe snapshots (4706 B)
`PUSH327-AUDIT.md` PRESENT at start+end+endprobe snapshots (4810 B)
`PUSH328-AUDIT.md` PRESENT at start+end+endprobe snapshots (3892 B)
`PUSH329-AUDIT.md` PRESENT at start+end+endprobe snapshots (4410 B)
`PUSH330-AUDIT.md` PRESENT at start+end+endprobe snapshots (5085 B)
`PUSH331-AUDIT.md` PRESENT at start+end+endprobe snapshots (4568 B)
`PUSH332-AUDIT.md` PRESENT at start+end+endprobe snapshots (4885 B)
`PUSH333-AUDIT.md` ABSENT at start+end+endprobe snapshots
`PUSH334-AUDIT.md` ABSENT at start+end+endprobe snapshots
`PUSH335-AUDIT.md` ABSENT at start+end+endprobe snapshots
`PUSH336-AUDIT.md` ABSENT at start+end+endprobe snapshots
`PUSH337-AUDIT.md` ABSENT at start+end+endprobe snapshots
`PUSH338-AUDIT.md` ABSENT at start+end+endprobe snapshots
`PUSH339-AUDIT.md` ABSENT at start+end+endprobe snapshots
`PUSH340-AUDIT.md` ABSENT at start+end+endprobe snapshots
`PUSH341-AUDIT.md` ABSENT at start+end+endprobe snapshots
## 4. Git HEAD (read-only)
- Lane-start briefed token: HEAD 5cde681d6c1c01f8625ed87e625ce0d644ead12a per ASSETS315 snapshot / actual HEAD at start+end+endprobe 5cde681d6c1c01f8625ed87e625ce0d644ead12a (token form as found 5cde681d, short 5cde681; parent token form as found 026ef168, short 026ef16) (PUSH333 may land note). Actual HEAD at start+end+endprobe 5cde681d6c1c01f8625ed87e625ce0d644ead12a (token form as found 5cde681d, short 5cde681) (HEAD unchanged since ASSETS315 — push331 record still HEAD at snapshots, parent 026ef168f671ea580af0f823b48f5d2f673b2926; PUSH333 may land note, PUSH333 audit file ABSENT at start+end+endprobe snapshots, PUSH332 audit file PRESENT at start+end+endprobe snapshots (4885 B) but HEAD still push331 record at end+endprobe).
- Recorded start snapshot (`logs/phase-assets316-snapshot.log`): HEAD_SHORT 5cde681, token 5cde681d, HEAD_FULL `5cde681d6c1c01f8625ed87e625ce0d644ead12a`, parent `026ef168f671ea580af0f823b48f5d2f673b2926` (token 026ef168, short 026ef16), subject `work: push331 record, status231, release232, health258, assets245, tmpimage233`.
- Recorded end snapshot (`logs/phase-assets316-snapshot-end.log`): HEAD_SHORT 5cde681, HEAD_FULL `5cde681d6c1c01f8625ed87e625ce0d644ead12a`, parent `026ef168f671ea580af0f823b48f5d2f673b2926` (token 026ef168), subject `work: push331 record, status231, release232, health258, assets245, tmpimage233`. HEAD UNCHANGED between formal start and end snapshots (5cde681d at start and end):
ANC0 5cde681d6c1c01f8625ed87e625ce0d644ead12a 026ef168f671ea580af0f823b48f5d2f673b2926 work: push331 record, status231, release232, health258, assets245, tmpimage233
ANC1 026ef168f671ea580af0f823b48f5d2f673b2926 44ab9709d1d72e7c549d85a1fddbdb107a457a10 work: push330 record, status230, release231, health257, assets244, tmpimage232
ANC2 44ab9709d1d72e7c549d85a1fddbdb107a457a10 b66290756450194eda76a20b304e438bd7e4caad work: push329 record, status229, release230, health256, assets243, tmpimage231
ANC3 b66290756450194eda76a20b304e438bd7e4caad 5f56509ad26b4b964b2c033275e7c6a5131a844e work: push328 record, status228, release229, health255, assets242, tmpimage230
ANC4 5f56509ad26b4b964b2c033275e7c6a5131a844e ad03f8f35512296ef8025c33f94076ca59ab743a work: push327 record, status227, release228, health254, assets241, tmpimage229
ANC5 ad03f8f35512296ef8025c33f94076ca59ab743a 9edaaec91712d04cab09b27cff78703a10d0553f work: push326 record, status226, release227, health253, assets240, tmpimage228
ANC6 9edaaec91712d04cab09b27cff78703a10d0553f a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2 work: push325 record, status225, release226, health252, assets239, tmpimage227
ANC7 a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2 ae218326a120ab0f988219b8033d9b9945cfd6e2 work: push324 record, status224, release225, health251, assets238, tmpimage226
ANC8 ae218326a120ab0f988219b8033d9b9945cfd6e2 7e180a82417c24bff539a6f5d1c60d70e83d09c8 work: push323 record, status223, release224, health250, assets237, tmpimage225
ANC9 7e180a82417c24bff539a6f5d1c60d70e83d09c8 6c13e0a8b84fbf0df949b245a05cc0a40f798135 work: push322 record, status222, release223, health249, assets236, tmpimage224
ANC10 6c13e0a8b84fbf0df949b245a05cc0a40f798135 2093a462536e7c0b38b2ed21b71738c9fe4962f7 work: push321 record, status221, release222, health248, assets235, tmpimage223
ANC11 2093a462536e7c0b38b2ed21b71738c9fe4962f7 f48f69eda5f0bd8bddb9b263b6a54e5e35b54096 work: push320 record, status220, release221, health247, assets234, tmpimage222
ANC12 f48f69eda5f0bd8bddb9b263b6a54e5e35b54096 48c32e66559a0783056b7e75e84bec406b473792 work: push319 record, status219, release220, health246, assets233, tmpimage221
- HEAD actual: start+end+endprobe 5cde681d — full 5cde681d6c1c01f8625ed87e625ce0d644ead12a verified above; tokens 5cde681d6c1c01f8625ed87e625ce0d644ead12a, 5cde681d, 5cde681, work:, carried.
- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE` token as found at run time, volatile), not hard-asserted (volatile under concurrent push lanes); if PUSH333 record bundle lands after end snapshot it will show there.
PUSH333 may land note carried; PUSH333 may land note. PUSH332 may land note superseded — PUSH332 audit file PRESENT at snapshots, HEAD still push331 record at snapshots (HEAD unchanged).
## Harness / seed / cleanup
`scripts/test-assets316.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 48528629760`, gate 7441920000 + margins + arithmetics as in section 1 + gate verdict token as found PASS, end DF 48537055232 + endprobe DF 48536985600, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, HEAD token form as found 5cde681d + full 5cde681d6c1c01f8625ed87e625ce0d644ead12a + short 5cde681 + ancestry tokens as in section 4, PUSH333 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, OUT_COUNT 27, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, trio-absent token form as found (`tmp/phase-fd10` ABSENT at start+end+endprobe snapshots etc) + DELETED-BY-USER-ORDER + reclaim conditional 0B tokens, briefed 1367084995 + 7903002624 tokens, keeper tokens tmp/stockxbl/xbl.elf PRESENT 4194304 + tmp/phase-flash-pit.txt PRESENT 389, sibling PRESENT/ABSENT tokens as listed in section 3, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, trio absent not-exists, keepers present sizes; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).
- Normal: PASS rc0 (`logs/phase-assets316-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets316/seed-audit.md`, df token flipped 48528629760 to 48528629761, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets316-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets316-harness-postclean.log`), seed FAIL (`logs/phase-assets316-seed-postclean.log`), scratch absent verified (`logs/phase-assets316-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets316-cleanup-final.log`, `SCRATCH_ABSENT_OK`).
Deliverables only: this audit, `scripts/test-assets316.py`, `logs/phase-assets316-*.log`.
