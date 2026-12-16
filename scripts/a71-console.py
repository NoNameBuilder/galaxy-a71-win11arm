#!/usr/bin/env python3
"""Talk to the A71 mainline USB shell over its CDC-ACM gadget.

The mainline initramfs binds acm.0 into usb_gadget/g1, so the phone shows up
as 04e8:685d with the product string "A71 mainline" and exposes ttyGS0 on the
phone side as /dev/ttyACM* on the host.  The initramfs usb-shell answers:
help | sh | ls | cat | uname | install | reboot | poweroff.

Same VID:PID is used by other Samsung phones (for example an S25 whose product
string is "SAMSUNG_Android"), so the gadget is matched on the product string and
optionally on the serial number, never on VID:PID alone.

  python3 scripts/a71-console.py --list
  python3 scripts/a71-console.py                 # wait, then attach
  python3 scripts/a71-console.py --send help     # one command, print the reply
"""

import argparse
import glob
import os
import select
import sys
import termios
import time
import tty

VID = "04e8"
PID = "685d"
PRODUCT = "A71 mainline"
ACM_CLASS = ("2", "2", "1")  # Communications / Abstract modem / AT


def _read(path):
    try:
        with open(path, "r", errors="replace") as f:
            return f.read().strip()
    except OSError:
        return ""


def _acm_interfaces(device_dir):
    """Interface dirs of one USB device that are CDC-ACM control interfaces."""
    da = os.path.basename(device_dir.rstrip("/"))
    out = []
    for iface in glob.glob(os.path.join(device_dir, da + ":*")):
        cls = (_read(os.path.join(iface, "bInterfaceClass")),
               _read(os.path.join(iface, "bInterfaceSubClass")),
               _read(os.path.join(iface, "bInterfaceProtocol")))
        if cls == ACM_CLASS:
            out.append(iface)
    return out


def _tty_for_interface(iface_dir, tty_root):
    """The /sys/class/tty entry whose device link resolves to this interface."""
    want = os.path.realpath(iface_dir)
    ports = []
    for name in sorted(os.listdir(tty_root)):
        if not name.startswith("ttyACM"):
            continue
        link = os.path.join(tty_root, name, "device")
        if os.path.realpath(link) == want:
            ports.append(name)
    return ports


def find_ports(sysfs="/sys", tty_root="/sys/class/tty", dev_root="/dev",
               product=PRODUCT, serial=None, any_product=False):
    """USB devices that look like the A71 gadget, with their host tty nodes."""
    ports = []
    pattern = os.path.join(sysfs, "bus/usb/devices/*")
    for device in sorted(glob.glob(pattern)):
        if not os.path.isdir(device):
            continue
        if _read(os.path.join(device, "idVendor")) != VID:
            continue
        if _read(os.path.join(device, "idProduct")) != PID:
            continue
        got_product = _read(os.path.join(device, "product"))
        if not any_product and got_product != product:
            continue
        got_serial = _read(os.path.join(device, "serial"))
        if serial is not None and got_serial != serial:
            continue
        for iface in _acm_interfaces(device):
            for ttyname in _tty_for_interface(iface, tty_root):
                ports.append({
                    "port": os.path.join(dev_root, ttyname),
                    "device": os.path.basename(device),
                    "product": got_product,
                    "serial": got_serial,
                })
    return ports


def configure(fd, baud=termios.B115200):
    """Raw 8N1, no echo, no flow control: bytes cross the link unchanged."""
    tty.setraw(fd, termios.TCSANOW)
    attr = termios.tcgetattr(fd)
    attr[4] = baud
    attr[5] = baud
    attr[2] |= termios.CLOCAL | termios.CREAD
    termios.tcsetattr(fd, termios.TCSANOW, attr)


def open_port(path):
    fd = os.open(path, os.O_RDWR | os.O_NOCTTY | os.O_NONBLOCK)
    configure(fd)
    os.set_blocking(fd, True)
    return fd


def wait_for_port(args, deadline):
    told = False
    while True:
        ports = find_ports(args.sysfs, args.tty_root, args.dev_root,
                           args.product, args.serial, args.any_product)
        if ports:
            return ports[0]
        if time.time() >= deadline:
            return None
        if not told:
            print("waiting for %s %s:%s%s ..." % (
                args.product if not args.any_product else "any product",
                VID, PID, "" if args.serial is None else " serial " + args.serial),
                file=sys.stderr)
            told = True
        time.sleep(0.25)


def list_ports(args):
    ports = find_ports(args.sysfs, args.tty_root, args.dev_root,
                       args.product, args.serial, args.any_product)
    if not ports:
        print("no A71 mainline gadget (%s:%s %r) on this host"
              % (VID, PID, args.product), file=sys.stderr)
        return 1
    for p in ports:
        print("%s:%s %-16s %-16s -> %s" % (VID, PID, p["product"],
                                          p["serial"], p["port"]))
    return 0


def send_command(port, command, drain):
    fd = open_port(port["port"])
    payload = command.encode() + b"\r"
    os.write(fd, payload)
    sys.stdout.buffer.write(payload)
    sys.stdout.buffer.flush()
    end = time.time() + drain
    while time.time() < end:
        left = end - time.time()
        ready, _, _ = select.select([fd], [], [], left)
        if not ready:
            break
        try:
            data = os.read(fd, 4096)
        except OSError:
            break
        if not data:
            break
        sys.stdout.buffer.write(data)
        sys.stdout.buffer.flush()
    os.close(fd)
    return 0


def attach(port):
    fd = open_port(port["port"])
    print("attached to %s (%s %s)" % (port["port"], port["product"],
                                      port["serial"]), file=sys.stderr)
    stdin_open = True
    while True:
        watch = [fd]
        if stdin_open:
            watch.append(0)
        ready, _, _ = select.select(watch, [], [])
        if fd in ready:
            try:
                data = os.read(fd, 4096)
            except OSError:
                print("\ndevice link dropped", file=sys.stderr)
                break
            if not data:
                break
            os.write(1, data)
        if stdin_open and 0 in ready:
            data = os.read(0, 4096)
            if not data:
                stdin_open = False
                continue
            os.write(fd, data)
    os.close(fd)
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--list", action="store_true", help="print matching ports")
    ap.add_argument("--port", help="use this tty instead of discovering one")
    ap.add_argument("--send", help="write one command, print the reply, exit")
    ap.add_argument("--drain", type=float, default=3.0,
                    help="seconds to keep reading after --send (default 3)")
    ap.add_argument("--wait", type=float, default=10.0,
                    help="seconds to wait for the gadget (default 10)")
    ap.add_argument("--serial", help="require this USB serial number")
    ap.add_argument("--product", default=PRODUCT, help="required product string")
    ap.add_argument("--any-product", action="store_true",
                    help="accept any product string with the same VID:PID")
    ap.add_argument("--sysfs", default="/sys", help=argparse.SUPPRESS)
    ap.add_argument("--tty-root", default="/sys/class/tty", help=argparse.SUPPRESS)
    ap.add_argument("--dev-root", default="/dev", help=argparse.SUPPRESS)
    args = ap.parse_args()

    if args.list:
        return list_ports(args)

    if args.port:
        port = {"port": args.port, "product": "-", "serial": "-"}
    else:
        port = wait_for_port(args, time.time() + args.wait)
        if port is None:
            print("no A71 mainline gadget after %.0fs; is the mainline kernel "
                  "booted and the USB cable attached?" % args.wait, file=sys.stderr)
            return 1

    if args.send:
        return send_command(port, args.send, args.drain)
    return attach(port)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(130)
    except PermissionError as exc:
        print("permission denied on the tty (%s); add your user to the uucp or "
              "dialout group" % exc, file=sys.stderr)
        sys.exit(2)
