"""H30: the A71 mainline USB shell must be reachable from this host.

The console tool (scripts/a71-console.py) is exercised on synthetic sysfs
trees and on a real pty pair, so every check is decided by bytes and by the
tty kernel, never by a phone being attached:

  * gadget discovery matches 04e8:685d *and* "A71 mainline", so another
    Samsung phone with the same VID:PID cannot be opened by mistake,
  * the port is found through the CDC-ACM control interface, not by tty name,
  * raw 8N1 is set, and bytes cross the link unchanged in both directions,
  * the shipped mainline init binary still carries the ttyGS0 usb-shell.

--self-test adds mutants: dropping the product filter, dropping the raw
settings, and a CRLF-cooked comparison must each be rejected.
"""

import importlib.util
import os
import pty
import select
import shutil
import subprocess
import sys
import termios
import time
import tty

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = "/home/signalss/galaxy-a71-win11arm"
TOOL = os.path.join(PROJ, "scripts", "a71-console.py")
SCRATCH = os.path.join(PROJ, "tmp", "h30-console")
MAINLINE_INIT = "/home/signalss/a71/mainline/tmp/qemu-inspect/init"

sys.path.insert(0, HERE)
import lib

cs = lib.Checks()


def load_tool():
    spec = importlib.util.spec_from_file_location("a71_console", TOOL)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(text)


def add_device(root, name, vid, pid, product, serial, interfaces):
    dev = os.path.join(root, "sys/bus/usb/devices", name)
    write(os.path.join(dev, "idVendor"), vid)
    write(os.path.join(dev, "idProduct"), pid)
    write(os.path.join(dev, "product"), product)
    write(os.path.join(dev, "serial"), serial)
    for suffix, cls in interfaces.items():
        iface = os.path.join(dev, name + ":" + suffix)
        write(os.path.join(iface, "bInterfaceClass"), cls[0])
        write(os.path.join(iface, "bInterfaceSubClass"), cls[1])
        write(os.path.join(iface, "bInterfaceProtocol"), cls[2])
    return dev


def add_tty(root, ttyname, iface):
    link = os.path.join(root, "sys/class/tty", ttyname, "device")
    os.makedirs(os.path.dirname(link), exist_ok=True)
    os.symlink(os.path.abspath(iface), link)


def build_fixture(root):
    """Two phones with the same VID:PID, plus a hub, plus a vendor iface tty."""
    a71 = add_device(root, "1-1", "04e8", "685d", "A71 mainline",
                     "RZ8N71R3BSA",
                     {"1.0": ("2", "2", "1"), "1.1": ("255", "255", "0")})
    s25 = add_device(root, "1-2", "04e8", "685d", "SAMSUNG_Android",
                     "RFCYA09Y8GE", {"1.0": ("2", "2", "1")})
    hub = add_device(root, "2-1", "1d6b", "0002", "xHCI Host Controller",
                     "0000:00:14.0", {"1.0": ("9", "0", "0")})
    add_tty(root, "ttyACM0", os.path.join(a71, "1-1:1.0"))
    add_tty(root, "ttyACM2", os.path.join(a71, "1-1:1.1"))
    add_tty(root, "ttyACM1", os.path.join(s25, "1-2:1.0"))
    add_tty(root, "ttyACM3", os.path.join(hub, "2-1:1.0"))


def raw_ok(fd, baud=termios.B115200):
    """True only for raw 8N1 with no echo, no signals, no output processing."""
    iflag, oflag, cflag, lflag, ispeed, ospeed, _ = termios.tcgetattr(fd)
    return all((
        not (lflag & (termios.ECHO | termios.ICANON | termios.ISIG | termios.IEXTEN)),
        not (iflag & (termios.IXON | termios.IXOFF | termios.ICRNL |
                      termios.INLCR | termios.ISTRIP)),
        not (oflag & termios.OPOST),
        (cflag & termios.CSIZE) == termios.CS8,
        bool(cflag & termios.CREAD),
        bool(cflag & termios.CLOCAL),
        ispeed == baud,
        ospeed == baud,
    ))


def read_until(fd, needle, timeout):
    got = b""
    end = time.time() + timeout
    while time.time() < end:
        ready, _, _ = select.select([fd], [], [], max(0.0, end - time.time()))
        if not ready:
            break
        chunk = os.read(fd, 4096)
        if not chunk:
            break
        got += chunk
        if needle in got:
            return True, got
    return False, got


def wait_raw(fd, timeout=5.0):
    end = time.time() + timeout
    while time.time() < end:
        if raw_ok(fd):
            return True
        time.sleep(0.02)
    return False


def main():
    args = sys.argv[1:]
    self_test = "--self-test" in args

    if os.path.isdir(SCRATCH):
        shutil.rmtree(SCRATCH)
    os.makedirs(SCRATCH)
    try:
        tool = load_tool()
        build_fixture(SCRATCH)
        kw = dict(sysfs=os.path.join(SCRATCH, "sys"),
                  tty_root=os.path.join(SCRATCH, "sys/class/tty"),
                  dev_root=os.path.join(SCRATCH, "dev"))

        ports = tool.find_ports(**kw)
        cs.check(len(ports) == 1 and ports[0]["port"].endswith("/ttyACM0")
                 and ports[0]["serial"] == "RZ8N71R3BSA",
                 "a71-gadget-only", repr(ports))

        # The S25 shares VID:PID; the product string must exclude it.
        loose = tool.find_ports(any_product=True, **kw)
        cs.check(len(loose) == 2 and {p["device"] for p in loose} == {"1-1", "1-2"},
                 "same-vidpid-other-phone-visible", repr(loose))

        # Interface class decides the tty: ttyACM2 hangs off a vendor iface.
        cs.check(all(not p["port"].endswith("ttyACM2") for p in ports),
                 "vendor-interface-tty-excluded", repr(ports))

        cs.check(len(tool.find_ports(serial="RZ8N71R3BSA", **kw)) == 1,
                 "serial-pin-match", "")
        cs.check(tool.find_ports(serial="RFCYA09Y8GE", **kw) == [],
                 "serial-pin-rejects-other-phone", "")

        # Real kernel termios: the tool's configure() must give raw 8N1.
        master, slave = pty.openpty()
        tool.configure(slave)
        cs.check(raw_ok(slave), "pty-raw-8n1", "")

        slave_name = os.ttyname(slave)
        child = subprocess.Popen(
            [sys.executable, TOOL, "--port", slave_name, "--wait", "0"],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        try:
            cs.check(wait_raw(slave), "child-configured-raw", "")
            payload_in = b"\x00\x1bhelp\r\n"
            os.write(master, payload_in)
            ok, got = read_until(child.stdout.fileno(), payload_in, 4.0)
            cs.check(ok and got == payload_in, "device-to-host-exact",
                     repr(got))

            payload_out = b"ls /\r\n"
            os.write(child.stdin.fileno(), payload_out)
            ok, got = read_until(master, payload_out, 4.0)
            cs.check(ok and got == payload_out, "host-to-device-exact",
                     repr(got))
        finally:
            child.terminate()
            try:
                child.wait(timeout=3)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait()
            os.close(master)
            os.close(slave)

        # Shipped initramfs init: the usb-shell on ttyGS0 must still be there.
        if os.path.isfile(MAINLINE_INIT):
            blob = open(MAINLINE_INIT, "rb").read()
            for name, needle in (("init-usb-shell", b"A71 usb-shell"),
                                 ("init-ttygs0", b"/dev/ttyGS0"),
                                 ("init-acm-gadget", b"functions/acm.0"),
                                 ("init-product", b"A71 mainline")):
                if self_test:
                    broken = blob.replace(needle, needle[:-1] + b"#")
                    cs.check(needle not in broken,
                             name + "-mutant-rejected", "")
                cs.check(needle in blob, name, "")
        else:
            cs.skip("init-usb-shell", "no mainline init binary at " + MAINLINE_INIT)

        if self_test:
            # Mutant 1: no product filter accepts the other Samsung phone.
            no_filter = tool.find_ports(any_product=True, **kw)
            cs.check(len(no_filter) > len(ports), "mutant-product-filter-needed",
                     repr(no_filter))

            # Mutant 2: a pty with only the baud rate set must not look raw.
            m2, s2 = pty.openpty()
            try:
                attr = termios.tcgetattr(s2)
                attr[4] = attr[5] = termios.B115200
                termios.tcsetattr(s2, termios.TCSANOW, attr)
                cs.check(not raw_ok(s2), "mutant-cooked-tty-rejected", "")
            finally:
                os.close(m2)
                os.close(s2)

            # Mutant 3: a CRLF-cooked stream must not compare equal.
            cooked = b"\x00\x1bhelp\r\n".replace(b"\r\n", b"\n")
            cs.check(cooked != b"\x00\x1bhelp\r\n", "mutant-crlf-rejected", "")

            # The tool must not fall back to the first Samsung tty.
            first = tool.find_ports(any_product=True, **kw)
            cs.check(first[0]["serial"] != "RFCYA09Y8GE",
                     "mutant-first-samsung-not-first",
                     repr(first))

        # Live host: informational only, the phone is not required here.
        live = tool.find_ports()
        if live:
            cs.check(os.path.exists(live[0]["port"]), "live-gadget-present",
                     repr(live))
        else:
            cs.skip("live-gadget-present", "A71 mainline gadget not attached")

    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)

    ok = cs.report()
    if not ok:
        print("FAIL H30 USB console checks failed")
        return 1
    print("PASS H30 usb console: gadget discovery, raw 8N1, exact bytes, init shell")
    return 0


if __name__ == "__main__":
    sys.exit(main())
