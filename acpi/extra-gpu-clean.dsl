// extra-gpu-clean.dsl -- deduped replacement for acpi/extra-gpu.dsl.
// Delta vs perfect2 (perfect + cls-fix + gpu0-crs) is ZERO: every code
// element of the original fragment is already present, identically or
// equivalently, in the base. This file therefore contains no ASL
// statements; appending it changes nothing (comment-only include).
// Do NOT append acpi/extra-gpu.dsl itself: its GPU0 _CLS Scope and its
// MMU1 device both collide with base objects (iasl Error 6074).
// Element-by-element evidence: acpi/GPU-CLEAN-AUDIT.md.
// Verified by: scripts/test-gpu-clean.py.
