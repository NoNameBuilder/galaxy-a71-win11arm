# R08FD audit — ABORTED-BY-USER (resource stop)

Verdict: **ABORTED-BY-USER**. User override during/just after build: stop, no new steps, delete scratch, skip harness + pack. No img created (`out/Mu-a71-boot-r08rev.img` absent). B1-split asset only was planned; NOT a fix; flash gate unchanged.

Stage reached:
- Gates PASS before build (`logs/phase-r08fd-gate.log`): script rsync-copies `SRC→$SCRATCH/uefi` (lines 159, 166 patches under `$UEFI` only); sentinel-before all 6 patched files = MEMMAPFD pins (MemoryMapLib.c `3f4872e5…bfde99`, a71.dsc `ed82f9d7…f58cc53`, etc.).
- Dependency probe PASS (`logs/phase-r08fd-depprobe.log`): tmp re-anchored fwregions-minus-msa + reserved-minus-msa on pristine → 71→74→77, reserved2 → 88, heap-fix literal rc0, heap2 rc0. WLAN absent in probe source.
- Tmp script copy (`logs/phase-r08fd-scriptdiff.log`): omit ONLY step 206 (R08 msa, R-number comment), re-anchored 207/208 tmp patches, heap-fix literal kept, merged8 default, DWC3 on; `bash -n` OK.
- Build completed before override took effect (`logs/phase-r08fd-build.log`): `BUILD_RC=0`, EDK2 `- Done -`, total 00:00:47; scratch FD `3145728 B`, sha256 `4fdf97c33f94f9ea45891c64490b348033094b24ddb3ea23b8134a1553436010`. **Discarded with scratch — unverified (no descriptor/strings check), not packed, not a deliverable.**
- Skipped per override: FD descriptor/strings verify, BOOT12PACK pack, `scripts/test-r08fd.py` harness + seed.

Sentinel state: untouched. Before == pins (gate log); after-delete recheck: MemoryMapLib.c `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99`, a71.dsc `ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53`. Original tree `/home/signalss/a71/uefi` never edited; canonical windows11.fd untouched.

Cleanup: `tmp/phase-r08fd/` (965M) deleted entirely, verified absent (`SCRATCH_ABSENT_OK`); disk free 14G→15G. Logs kept: `logs/phase-r08fd-*.log` (gate, depprobe, scriptdiff, build). No flash/device/git ops.
