/* Bare-metal AArch64 entry and data-abort vector for the H29 QEMU harness. */
.section .text.boot
.global _start
_start:
    ldr x0, =stack_top
    mov sp, x0
    adrp x0, vectors
    add x0, x0, :lo12:vectors
    msr vbar_el1, x0
    dsb sy
    isb
    bl a71_main

    /* semihosting SYS_EXIT(ADP_Stopped_ApplicationExit) */
    mov x0, #0x18
    ldr x1, =0x20026
    hlt #0xF000
1:  wfe
    b 1b

.section .text
.align 11
.global vectors
vectors:
    .macro VENTRY target
    .align 7
    b \target
    .endm
    VENTRY a71_unexpected
    VENTRY a71_unexpected
    VENTRY a71_unexpected
    VENTRY a71_unexpected
    VENTRY a71_sync
    VENTRY a71_unexpected
    VENTRY a71_unexpected
    VENTRY a71_unexpected
    VENTRY a71_unexpected
    VENTRY a71_unexpected
    VENTRY a71_unexpected
    VENTRY a71_unexpected
    VENTRY a71_unexpected
    VENTRY a71_unexpected
    VENTRY a71_unexpected
    VENTRY a71_unexpected

.align 4
.type a71_unexpected, %function
a71_unexpected:
    /* no output here: a stray exception must fail loudly through the runner */
1:  wfe
    b 1b

.align 4
.type a71_sync, %function
a71_sync:
    sub sp, sp, #272
    stp x0, x1, [sp, #0]
    stp x2, x3, [sp, #16]
    stp x4, x5, [sp, #32]
    stp x6, x7, [sp, #48]
    stp x8, x9, [sp, #64]
    stp x10, x11, [sp, #80]
    stp x12, x13, [sp, #96]
    stp x14, x15, [sp, #112]
    stp x16, x17, [sp, #128]
    stp x18, x19, [sp, #144]
    stp x20, x21, [sp, #160]
    stp x22, x23, [sp, #176]
    stp x24, x25, [sp, #192]
    stp x26, x27, [sp, #208]
    stp x28, x29, [sp, #224]
    str x30, [sp, #240]
    mrs x9, elr_el1
    str x9, [sp, #248]
    mrs x9, spsr_el1
    str x9, [sp, #256]
    mov x0, sp
    bl a71_handle_sync
    ldp x0, x1, [sp, #0]
    ldp x2, x3, [sp, #16]
    ldp x4, x5, [sp, #32]
    ldp x6, x7, [sp, #48]
    ldp x8, x9, [sp, #64]
    ldp x10, x11, [sp, #80]
    ldp x12, x13, [sp, #96]
    ldp x14, x15, [sp, #112]
    ldp x16, x17, [sp, #128]
    ldp x18, x19, [sp, #144]
    ldp x20, x21, [sp, #160]
    ldp x22, x23, [sp, #176]
    ldp x24, x25, [sp, #192]
    ldp x26, x27, [sp, #208]
    ldp x28, x29, [sp, #224]
    ldr x30, [sp, #240]
    ldr x9, [sp, #248]
    msr elr_el1, x9
    ldr x9, [sp, #256]
    msr spsr_el1, x9
    add sp, sp, #272
    eret

.section .bss
.align 4
.space 65536
stack_top:
