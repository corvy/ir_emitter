"""Convert ESPHome transmit_raw / transmit_nec outputs to Tuya/Zosung IR codes (UFO-R11, zigbee2mqtt)."""
import base64
import json
import re
import struct
import sys


def compress(data: bytes) -> bytes:
    out, lit, i = bytearray(), bytearray(), 0

    def flush():
        for k in range(0, len(lit), 32):
            chunk = lit[k:k + 32]
            out.append(len(chunk) - 1)
            out.extend(chunk)
        lit.clear()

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
            lit.append(data[i])
            i += 1
    flush()
    return bytes(out)


def decompress(data: bytes) -> bytes:
    out, i = bytearray(), 0
    while i < len(data):
        h = data[i]
        i += 1
        length, dist = h >> 5, h & 0x1F
        if length == 0:
            out.extend(data[i:i + dist + 1])
            i += dist + 1
        else:
            if length == 7:
                length += data[i]
                i += 1
            dist = (dist << 8 | data[i]) + 1
            i += 1
            for _ in range(length + 2):
                out.append(out[-dist])
    return bytes(out)


def encode(timings):
    raw = struct.pack(f"<{len(timings)}H", *timings)
    packed = compress(raw)
    assert decompress(packed) == raw
    return base64.b64encode(packed).decode()


def raw_frames(code, times, wait_us):
    frame = [abs(x) for x in code]
    assert len(frame) % 2 == 0, "frame must end in a space"
    gap = frame[:-1] + [frame[-1] + wait_us]  # ESPHome waits after the trailing space
    return gap * times


def nec(address, command):
    # Same as ESPHome: address then command, 16 bits each, LSB first
    t = [9000, 4500]
    for word in (address, command):
        for b in range(16):
            t += [560, 1690 if word >> b & 1 else 560]
    return t + [560]


def main(src, dst):
    text = open(src, encoding="utf-8").read()
    text = text[text.index("\noutput:"):]
    result = {}
    for block in re.split(r"\n\s*- platform: template", text)[1:]:
        ident = re.search(r"\bid: (\w+)", block).group(1)
        if ident == "none":
            continue
        if "transmit_nec" in block:
            a = int(re.search(r"address: (0x\w+)", block).group(1), 16)
            c = int(re.search(r"command: (0x\w+)", block).group(1), 16)
            timings = nec(a, c)
        else:
            assert "carrier_frequency: 38kHz" in block
            code = [int(x) for x in re.search(r"code: \[([^\]]*)\]", block).group(1).split(",")]
            times = int(re.search(r"times: (\d+)", block).group(1))
            wait = int(re.search(r"wait_time: (\d+)ms", block).group(1)) * 1000
            timings = raw_frames(code, times, wait)
        result[ident] = encode(timings)
        print(f"{ident:18} pulses={len(timings):4} ms={sum(timings)/1000:6.1f} chars={len(result[ident])}")
    json.dump(result, open(dst, "w"), indent=2)
    print(len(result), "codes,", len(set(result.values())), "unique")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
