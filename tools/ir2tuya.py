#!/usr/bin/env python3
"""Convert IR codes to and from the Tuya/Zosung format used by the Moes UFO-R11 and similar blasters.

Examples:
  ir2tuya.py raw "2000,-1000,400,-5600" --times 5 --wait-ms 16
  ir2tuya.py nec 0xFF00 0xF807
  ir2tuya.py esphome my_config.yaml        (needs PyYAML)
  ir2tuya.py decode "BdAH6AOQ..."

A Tuya code is a list of pulse and gap lengths in microseconds, stored as little-endian
16-bit numbers, compressed with a simple LZ scheme and base64 encoded.
"""
import argparse
import base64
import struct


def compress(data):
    out, literal, i = bytearray(), bytearray(), 0

    def flush():
        for k in range(0, len(literal), 32):
            chunk = literal[k:k + 32]
            out.append(len(chunk) - 1)
            out.extend(chunk)
        literal.clear()

    while i < len(data):
        best_len = best_dist = 0
        for start in range(max(0, i - 8192), i):
            n = 0
            while n < 264 and i + n < len(data) and data[start + n] == data[i + n]:
                n += 1
            if n >= best_len:
                best_len, best_dist = n, i - start
        if best_len >= 3:
            flush()
            length, dist = best_len - 2, best_dist - 1
            if length >= 7:
                out.extend([(7 << 5) | (dist >> 8), length - 7, dist & 0xFF])
            else:
                out.extend([(length << 5) | (dist >> 8), dist & 0xFF])
            i += best_len
        else:
            literal.append(data[i])
            i += 1
    flush()
    return bytes(out)


def decompress(data):
    out, i = bytearray(), 0
    while i < len(data):
        head = data[i]
        i += 1
        length, dist = head >> 5, head & 0x1F
        if length == 0:
            out.extend(data[i:i + dist + 1])
            i += dist + 1
            continue
        if length == 7:
            length += data[i]
            i += 1
        dist = (dist << 8 | data[i]) + 1
        i += 1
        for _ in range(length + 2):
            out.append(out[-dist])
    return bytes(out)


def encode(timings):
    if not all(0 < t <= 65535 for t in timings):
        raise SystemExit("Every timing must be between 1 and 65535 microseconds.")
    return base64.b64encode(compress(struct.pack(f"<{len(timings)}H", *timings))).decode()


def decode(code):
    raw = decompress(base64.b64decode(code))
    return list(struct.unpack(f"<{len(raw) // 2}H", raw))


def raw_to_timings(code, times=1, wait_us=0):
    """ESPHome raw code (gaps are negative), repeated with an extra wait after each frame."""
    frame = [abs(int(t)) for t in code]
    if times == 1:
        return frame
    if len(frame) % 2:
        if not wait_us:
            raise SystemExit("A repeated code must end with a gap, or have a wait time.")
        return ((frame + [wait_us]) * times)[:-1]
    return (frame[:-1] + [frame[-1] + wait_us]) * times


def nec_to_timings(address, command):
    """Same bit order as ESPHome: address, then command, 16 bits each, lowest bit first."""
    out = [9000, 4500]
    for word in (address, command):
        for bit in range(16):
            out += [560, 1690 if word >> bit & 1 else 560]
    return out + [560]


def to_us(value):
    text = str(value).strip()
    for unit, factor in (("us", 1), ("ms", 1000), ("s", 1000000)):
        if text.endswith(unit):
            return round(float(text[:-len(unit)]) * factor)
    return int(text)


def from_esphome(path):
    """Yield (id, code) for each transmit_raw or transmit_nec action in an ESPHome file."""
    import yaml

    class Loader(yaml.SafeLoader):
        pass

    Loader.add_multi_constructor("!", lambda loader, suffix, node: None)

    def walk(node, name):
        if isinstance(node, list):
            for item in node:
                yield from walk(item, name)
        elif isinstance(node, dict):
            name = node.get("id") or node.get("name") or name
            for key, value in node.items():
                if key == "remote_transmitter.transmit_raw":
                    repeat = value.get("repeat") or {}
                    if not isinstance(repeat, dict):
                        repeat = {"times": repeat}
                    yield name, encode(raw_to_timings(
                        value["code"], int(repeat.get("times", 1)), to_us(repeat.get("wait_time", "25ms"))))
                elif key == "remote_transmitter.transmit_nec":
                    yield name, encode(nec_to_timings(value["address"], value["command"]))
                else:
                    yield from walk(value, name)

    with open(path, encoding="utf-8") as handle:
        yield from walk(yaml.load(handle, Loader), None)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="mode", required=True)
    p = sub.add_parser("raw", help="convert ESPHome raw timings")
    p.add_argument("code")
    p.add_argument("--times", type=int, default=1)
    p.add_argument("--wait-ms", type=float, default=0)
    p = sub.add_parser("nec", help="convert an ESPHome NEC address and command")
    p.add_argument("address", type=lambda x: int(x, 0))
    p.add_argument("command", type=lambda x: int(x, 0))
    p = sub.add_parser("esphome", help="convert all raw and NEC codes in an ESPHome file")
    p.add_argument("file")
    p = sub.add_parser("decode", help="turn a Tuya code into ESPHome raw timings")
    p.add_argument("code")
    args = parser.parse_args()

    if args.mode == "raw":
        code = [int(t) for t in args.code.strip("[] ").split(",")]
        print(encode(raw_to_timings(code, args.times, round(args.wait_ms * 1000))))
    elif args.mode == "nec":
        print(encode(nec_to_timings(args.address, args.command)))
    elif args.mode == "esphome":
        for name, code in from_esphome(args.file):
            print(f"{name}: {code}")
    else:
        print([t if i % 2 == 0 else -t for i, t in enumerate(decode(args.code))])


if __name__ == "__main__":
    main()
