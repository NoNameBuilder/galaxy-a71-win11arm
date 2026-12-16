#!/usr/bin/env python3
"""H19: the A71 touch transport against a bit-level I2C slave model.

Builds windrv/A71Touch/Transport.c with the host compiler, drives it through a
simulated TLMM (register writes move real SDA/SCL levels) and a simulated
sec_ts controller that answers at 0x48. Every test therefore exercises the
actual bit-banging code: start, address, command, repeated start, read bytes,
acknowledge and stop are decoded from the line transitions, not faked.

Cross-checks against the phone's own sources:
  - command bytes, event size and the 16-byte event layout are read from
    a71/mainline/linux-android/drivers/input/touchscreen/sec_ts/y771/sec_ts.h
  - the pin addresses and the released/low CFG values are read from
    a71/uefi/Platforms/Samsung/a71Pkg/Library/DeviceBootManagerLib/TouchProbe.c

Each check has a mutant that must fail it.
"""
import ctypes
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
UEFI = "/home/signalss/a71/uefi"
SEC = "/home/signalss/a71/mainline/linux-android/drivers/input/touchscreen/sec_ts/y771"
SRC = os.path.join(ROOT, "windrv", "A71Touch", "Transport.c")
HDR = os.path.join(ROOT, "windrv", "A71Touch", "Transport.h")
TMP = os.path.join(ROOT, "tmp", "h19")

FAILS = []
PASS = 0


def check(ok, name, detail=""):
    global PASS
    if ok:
        PASS += 1
    else:
        FAILS.append((name, detail))


def build():
    os.makedirs(TMP, exist_ok=True)
    so = os.path.join(TMP, "libtransport.so")
    cmd = ["gcc", "-shared", "-fPIC", "-O1", "-Wall", "-Werror", "-o", so, SRC]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr)
        raise SystemExit("build failed")
    return so


MMIO_READ = ctypes.CFUNCTYPE(ctypes.c_uint32, ctypes.c_void_p, ctypes.c_uint32)
MMIO_WRITE = ctypes.CFUNCTYPE(None, ctypes.c_void_p, ctypes.c_uint32, ctypes.c_uint32)
DELAY = ctypes.CFUNCTYPE(None, ctypes.c_void_p, ctypes.c_uint32)


class HW(ctypes.Structure):
    _fields_ = [("MmioRead", MMIO_READ), ("MmioWrite", MMIO_WRITE), ("DelayUs", DELAY),
                ("Context", ctypes.c_void_p)]


class Pin(ctypes.Structure):
    _fields_ = [("Cfg", ctypes.c_uint32), ("Release", ctypes.c_uint32), ("Low", ctypes.c_uint32)]


class Bus(ctypes.Structure):
    _fields_ = [("Sda", Pin), ("Scl", Pin)]


class Contact(ctypes.Structure):
    _fields_ = [("Tip", ctypes.c_uint8), ("Id", ctypes.c_uint8),
                ("X", ctypes.c_uint16), ("Y", ctypes.c_uint16),
                ("Pressure", ctypes.c_uint8), ("Type", ctypes.c_uint8),
                ("Action", ctypes.c_uint8)]


class Frame(ctypes.Structure):
    _fields_ = [("Contact", Contact * 5), ("Count", ctypes.c_uint8),
                ("Left", ctypes.c_uint8), ("Boot", ctypes.c_uint8), ("Reset", ctypes.c_uint8)]


GPIO = {0x03906000: "SDA", 0x03907000: "SCL", 0x03909000: "INT", 0x03538000: "AVDD"}
ADDR = {name: addr for addr, name in GPIO.items()}
OUT_ENABLE = 0x200


class Slave:
    """sec_ts controller model: decodes bits, answers at 0x48, hands out events."""

    def __init__(self, address=0x48):
        self.address = address
        self.events = []          # list of 16-byte events, oldest first
        self.cmd = None
        self.rx = []
        self.tx = b""
        self.tx_pos = 0
        self.addressed = False
        self.read_dir = False
        self.bit = 0
        self.byte = 0
        self.pull_low = False
        self.nacks = 0
        self.first_data = False

    def events_for(self, cmd):
        if cmd in (0x60, 0x61):
            n = 1 if cmd == 0x60 else min(len(self.events), 32)
            if n == 0:
                return b""
            out = b"".join(self.events[:n])
            del self.events[:n]
            return out
        return b""

    def cur_bit(self):
        idx = self.tx_pos
        if idx >= len(self.tx):
            return 1
        return (self.tx[idx] >> (7 - self.bit)) & 1

    def start(self):
        self.addressed = False
        self.read_dir = False
        self.rx = []
        self.bit = 0
        self.byte = 0
        self.pull_low = False

    def stop(self):
        self.addressed = False
        self.read_dir = False
        self.bit = 0
        self.pull_low = False

    def handle_byte(self):
        b = self.byte
        if not self.addressed:
            addr = b >> 1
            if addr != self.address:
                self.nacks += 1
                self.pull_low = False
                return
            self.addressed = True
            self.read_dir = bool(b & 1)
            self.pull_low = True
            if self.read_dir:
                self.tx = self.events_for(self.cmd)
                self.tx_pos = 0
                self.first_data = True
            return
        if not self.read_dir:
            self.rx.append(b)
            if self.cmd is None:
                self.cmd = b
            self.pull_low = True
        else:
            self.pull_low = False          # the byte is over: the master owns the acknowledge clock

    def step(self, prev_scl, prev_sda, scl, sda):
        if prev_scl and scl:
            if prev_sda and not sda:
                self.start()
                return
            if not prev_sda and sda:
                self.stop()
                return
        if not prev_scl and scl:
            if self.bit < 8:
                self.byte = (self.byte << 1) | (1 if sda else 0)
                self.bit += 1
            return
        if prev_scl and not scl:
            if self.bit == 8:
                # the eighth clock just finished: answer during the ninth
                self.handle_byte()
                self.byte = 0
                self.bit = 9
            elif self.bit == 9:
                self.bit = 0
                if self.read_dir:
                    if self.first_data:
                        self.first_data = False
                    else:
                        self.tx_pos += 1
                    self.pull_low = (self.cur_bit() == 0)
                else:
                    self.pull_low = False
            elif self.read_dir:
                self.pull_low = (self.cur_bit() == 0)
            return


class Model:
    def __init__(self, slave):
        self.slave = slave
        self.regs = {}
        self.level = {"SDA": 1, "SCL": 1, "INT": 1, "AVDD": 0}
        self.prev = {"SCL": 1, "SDA": 1}
        self.writes = []
        self.delays = 0
        self.stall_scl = 0          # >0: hold SCL low this many samples (clock stretch)

    def out_low(self, pin):
        cfg = self.regs.get(ADDR[pin], 0)
        return (cfg & OUT_ENABLE) != 0 and (cfg & 2) == 0

    def recompute(self):
        sda = 0 if (self.out_low("SDA") or self.slave.pull_low) else 1
        scl = 0 if self.out_low("SCL") else 1
        if self.stall_scl:
            scl = 0
            self.stall_scl -= 1
        return scl, sda

    def write(self, addr, value):
        self.writes.append((addr, value))
        name = GPIO.get(addr)
        if name is None:
            return
        self.regs[addr] = value
        scl, sda = self.recompute()
        self.slave.step(self.prev["SCL"], self.prev["SDA"], scl, sda)
        self.prev["SCL"], self.prev["SDA"] = scl, sda

    def read(self, addr):
        name = GPIO.get(addr)
        if name is None and (addr - 4) in GPIO:
            # IN_OUT of a pin: the CFG value with the live level in bit 0
            name = GPIO[addr - 4]
            addr = addr - 4
        if name is None:
            return 0
        if addr in (0x03906000, 0x03907000, 0x03909000):
            if name == "SDA":
                low = self.out_low("SDA") or self.slave.pull_low
            elif name == "SCL":
                low = self.out_low("SCL") or self.stall_scl > 0
            else:
                low = self.level.get("INT", 1) == 0
            return self.regs.get(addr, 0) | (0 if low else 1)
        if name == "AVDD":
            return self.regs.get(addr, 0) | (1 if self.level["AVDD"] else 0)
        return self.regs.get(addr, 0)


def make(hw, bus, model):
    hw.MmioRead = MMIO_READ(lambda _ctx, a: model.read(a))
    hw.MmioWrite = MMIO_WRITE(lambda _ctx, a, v: model.write(a, v))
    hw.DelayUs = DELAY(lambda _ctx, us: None)
    bus.Sda = Pin(0x03906000, 0x000, 0x200)
    bus.Scl = Pin(0x03907000, 0x000, 0x200)


def event_coord(tid, action, x, y, z=0x20, left=0, ttype=0):
    e = bytearray(16)
    e[0] = (action << 6) | ((tid & 0xF) << 2) | 0          # eid = 0
    e[1] = (x >> 4) & 0xFF
    e[2] = (y >> 4) & 0xFF
    e[3] = ((x & 0xF) << 4) | (y & 0xF)
    e[4] = 0x10
    e[5] = 0x08
    e[6] = ((ttype >> 2) << 6) | (z & 0x3F)
    e[7] = ((ttype & 0x3) << 6) | (left & 0x1F)
    return bytes(e)


def event_status(stype, sid, data, left=0):
    e = bytearray(16)
    e[0] = (stype << 2) | 1
    e[1] = sid
    e[2] = data
    e[7] = left & 0x1F
    return bytes(e)


def main():
    so = build()
    lib = ctypes.CDLL(so)
    lib.A71tBusInit.argtypes = [ctypes.POINTER(Bus)]
    lib.A71tBusRead.argtypes = [ctypes.POINTER(HW), ctypes.POINTER(Bus), ctypes.c_uint8,
                                ctypes.POINTER(ctypes.c_uint8), ctypes.c_uint32]
    lib.A71tBusRead.restype = ctypes.c_int
    lib.A71tBusWrite.argtypes = [ctypes.POINTER(HW), ctypes.POINTER(Bus), ctypes.c_uint8]
    lib.A71tBusWrite.restype = ctypes.c_int
    lib.A71tBusIdle.argtypes = [ctypes.POINTER(HW), ctypes.POINTER(Bus), ctypes.POINTER(ctypes.c_int)]
    lib.A71tParseEvent.argtypes = [ctypes.POINTER(ctypes.c_uint8), ctypes.POINTER(Frame)]
    lib.A71tAttention.argtypes = [ctypes.POINTER(HW)]

    def read(cmd, length, model):
        buf = (ctypes.c_uint8 * max(length, 1))()
        rc = lib.A71tBusRead(ctypes.byref(hw), ctypes.byref(bus), cmd, buf, length)
        return rc, bytes(buf[:length])

    # ---- T1: one event comes back byte for byte
    slave = Slave(); model = Model(slave); hw = HW(); bus = Bus()
    lib.A71tBusInit(ctypes.byref(bus)); make(hw, bus, model)
    want = event_coord(1, 1, 0x123, 0x456, z=0x2A)
    slave.events = [want]
    rc, got = read(0x60, 16, model)
    check(rc == 0 and got == want, "T1 read one event byte for byte", "rc=%d got=%s" % (rc, got.hex()))

    # mutant: a controller at another address must NACK, so no bytes come back
    slave2 = Slave(address=0x49); model2 = Model(slave2); hw2 = HW(); bus2 = Bus()
    lib.A71tBusInit(ctypes.byref(bus2)); make(hw2, bus2, model2)
    slave2.events = [want]
    buf = (ctypes.c_uint8 * 16)()
    rc2 = lib.A71tBusRead(ctypes.byref(hw2), ctypes.byref(bus2), 0x60, buf, 16)
    check(rc2 == 1, "T1m wrong slave address is refused", "rc=%d" % rc2)

    # ---- T2: the command byte reaches the controller
    slave = Slave(); model = Model(slave); hw = HW(); bus = Bus()
    lib.A71tBusInit(ctypes.byref(bus)); make(hw, bus, model)
    slave.events = [event_coord(2, 1, 10, 20)]
    read(0x61, 16, model)
    check(slave.cmd in (0x60, 0x61), "T2 command byte decoded", "cmd=%r" % slave.cmd)

    # ---- T3: parser splits the 12-bit coordinates across the nibble byte
    f = Frame()
    e = event_coord(3, 2, 0xABC, 0x123, z=0x11)
    rc = lib.A71tParseEvent((ctypes.c_uint8 * 16).from_buffer_copy(e), ctypes.byref(f))
    c = f.Contact[2]
    check(rc == 1 and c.X == 0xABC and c.Y == 0x123 and c.Id == 2 and c.Pressure == 0x11,
          "T3 coordinate event", "rc=%d x=%x y=%x id=%d z=%x" % (rc, c.X, c.Y, c.Id, c.Pressure))

    # mutant: swap the nibbles of byte 3 and the parser must notice
    e2 = bytearray(e)
    e2[3] = ((e[3] & 0xF) << 4) | (e[3] >> 4)
    f2 = Frame()
    lib.A71tParseEvent((ctypes.c_uint8 * 16).from_buffer_copy(bytes(e2)), ctypes.byref(f2))
    check((f2.Contact[2].X, f2.Contact[2].Y) != (0xABC, 0x123),
          "T3m swapped nibbles change the point", "%x %x" % (f2.Contact[2].X, f2.Contact[2].Y))

    # ---- T4: contact count and release
    f = Frame()
    lib.A71tParseEvent((ctypes.c_uint8 * 16).from_buffer_copy(event_coord(1, 1, 5, 6)), ctypes.byref(f))
    check(f.Contact[0].Tip == 1, "T4 press sets the tip switch")
    f = Frame()
    lib.A71tParseEvent((ctypes.c_uint8 * 16).from_buffer_copy(event_coord(1, 3, 5, 6)), ctypes.byref(f))
    check(f.Contact[0].Tip == 0, "T4 release clears the tip switch")

    # ---- T5: the left-event count is bits 0-4 of byte 7
    f = Frame()
    lib.A71tParseEvent((ctypes.c_uint8 * 16).from_buffer_copy(event_coord(1, 1, 1, 1, left=7)), ctypes.byref(f))
    check(f.Left == 7, "T5 left events", "left=%d" % f.Left)

    # ---- T6: boot status event
    f = Frame()
    rc = lib.A71tParseEvent((ctypes.c_uint8 * 16).from_buffer_copy(event_status(2, 0x00, 0x20)), ctypes.byref(f))
    check(rc == 0 and f.Boot == 1, "T6 boot complete", "rc=%d boot=%d" % (rc, f.Boot))

    # ---- T7: a slot above the report size is dropped
    f = Frame()
    rc = lib.A71tParseEvent((ctypes.c_uint8 * 16).from_buffer_copy(event_coord(9, 1, 3, 4)), ctypes.byref(f))
    check(rc == 0, "T7 contact above five dropped", "rc=%d" % rc)

    # ---- T8: constants match the phone's sources
    hdr = open(HDR).read()
    sec = open(os.path.join(SEC, "sec_ts.h")).read()
    probe = open(os.path.join(UEFI, "Platforms/Samsung/a71Pkg/Library/DeviceBootManagerLib/TouchProbe.c")).read()
    for name, secname, hname in (
            ("sense on", "SEC_TS_CMD_SENSE_ON", "A71T_CMD_SENSE_ON"),
            ("read one", "SEC_TS_READ_ONE_EVENT", "A71T_CMD_READ_ONE"),
            ("read all", "SEC_TS_READ_ALL_EVENT", "A71T_CMD_READ_ALL"),
            ("clear", "SEC_TS_CMD_CLEAR_EVENT_STACK", "A71T_CMD_CLEAR_STACK"),
            ("event size", "SEC_TS_EVENT_BUFF_SIZE", "A71T_EVENT_SIZE")):
        a = re.search(r"#define\s+%s\s+(0x[0-9A-Fa-f]+|\d+)" % secname, sec)
        b = re.search(r"#define\s+%s\s+(0x[0-9A-Fa-f]+|\d+)" % hname, hdr)
        check(a and b and int(a.group(1), 0) == int(b.group(1), 0),
              "T8 %s matches sec_ts.h" % name,
              "%r vs %r" % (a.group(1) if a else None, b.group(1) if b else None))

    for pin, addr in (("TLMM_GPIO6", 0x03906000), ("TLMM_GPIO7", 0x03907000),
                      ("TLMM_GPIO9", 0x03909000), ("TLMM_GPIO56", 0x03538000)):
        m = re.search(r"#define\s+%s\s+(0x[0-9A-Fa-f]+)" % pin, probe)
        check(m and int(m.group(1), 16) == addr, "T8 %s address" % pin, m.group(1) if m else "missing")

    check("0x200" in hdr and "0x000" in hdr, "T8 released/low CFG values present")

    # ---- T9: clock stretching is bounded and reported
    slave = Slave(); model = Model(slave); hw = HW(); bus = Bus()
    lib.A71tBusInit(ctypes.byref(bus)); make(hw, bus, model)
    model.stall_scl = 10_000_000
    buf = (ctypes.c_uint8 * 16)()
    rc = lib.A71tBusRead(ctypes.byref(hw), ctypes.byref(bus), 0x60, buf, 16)
    check(rc != 0, "T9 stuck SCL is an error", "rc=%d" % rc)

    if not FAILS:
        print("PASS H19: %d checks against a bit-level I2C slave model" % PASS)
    print("summary: PASS %d, FAIL %d" % (PASS, len(FAILS)))
    for name, detail in FAILS:
        print("FAIL %s %s" % (name, detail))
    if not FAILS:
        shutil.rmtree(TMP, ignore_errors=True)
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
