# Krinner Christmas tree lights over IR in Home Assistant

IR codes for remote-controlled Krinner Christmas tree lights (channels A, B and C), in two forms:

- **ESPHome:** raw timings for an ESP8266 with an IR LED.
- **Zigbee2MQTT:** the same codes converted for the Moes UFO-R11 (Tuya/Zosung) IR blaster.

A cheap LED candle that uses the NEC protocol is included as a second example.

## Files

| File | Contents |
|---|---|
| `esphome-ir-blaster.yaml` | Original ESPHome config (ESP-01 1M, IR LED on GPIO14) |
| `living_room_ir.yaml` | Home Assistant package with lights and buttons for the UFO-R11 |
| `convert_ir.py` | Converts the ESPHome codes to UFO-R11 codes |

## Status

The converted "channel A on" code has been confirmed on real lights with a UFO-R11. The other codes
were converted the same way from the ESPHome config, but have not been individually confirmed here.

## Option 1: ESPHome

Add these to your ESPHome `secrets.yaml`: `wifi_ssid`, `wifi_password`, `esp_pw`,
`web_server_password`, `key` and `ota_pw`. Then flash `esphome-ir-blaster.yaml`.

## Option 2: Moes UFO-R11 with Zigbee2MQTT

1. Pair the UFO-R11 with Zigbee2MQTT.
2. Test it: paste a code from the tables below into the device's `ir_code_to_send` field.
3. In `living_room_ir.yaml`, change `text.stue_ir_fjernkontroll_ir_code_to_send` to your own entity.
4. Save the file in `/config/packages/` and add this to `configuration.yaml`:

   ```yaml
   homeassistant:
     packages: !include_dir_named packages
   ```

5. Check the configuration and restart Home Assistant.

IR is one-way, so Home Assistant shows the last command sent, not the real state of the lights.
Commands go through a queued script, about one second apart, so they do not overlap.

## Codes for the UFO-R11

### Channel A

| Function | Code |
|---|---|
| On / brightness 1 | `BdAH6AOQAUADQAXgDQsD0AdgVOD/J+D/J+AXJw==` |
| Off | `BdAH6AOQAUADQAXgAwvgAQMD0AdgVOD/J+D/J+AXJw==` |
| Brightness 2 | `BdAH6AOQAUADgAUB6APAC+ABFwPQB2BU4P8n4P8n4Bcn` |
| Brightness 3 | `CdAH6AOQAZAB6ANAB8AD4AMPBZAB0AdgVOD/J+D/J+AXJw==` |
| Brightness 4 | `CdAH6AOQAZAB6APgCweACwPQB2BU4P8n4P8n4Bcn` |
| Brightness 5 | `B9AH6AOQAZABQAUB6AOABYAP4AELA9AHYFTg/yfg/yfgFyc=` |
| Timer start | `CdAHkAHoA+gDkAHAB+ADC4ANA9AHYFTg/yfg/yfgFyc=` |
| Timer stop | `CdAHkAHoA+gDkAHAB8AL4AEXA9AHYFTg/yfg/yfgFyc=` |
| Slow blink | `BdAH6AOQAUADQAXgAwvADwWQAdAHYFTg/yfg/yfgFyc=` |
| Fast blink | `BdAH6AOQAUADQAXgBwuADQPQB2BU4P8n4P8n4Bcn` |
| Superlight | `CdAHkAHoA+gDkAHAB8AL4AEDA9AHYFTg/yfg/yfgFyc=` |

### Channel B

| Function | Code |
|---|---|
| On / brightness 1 | `BdAH6AOQAUADQAXAC+ADAwWQAdAHYFTg/yfg/yfgFyc=` |
| Off | `BdAH6AOQAUADQAXAC8APgAMD0AdgVOD/J+D/J+AXJw==` |
| Brightness 2 | `BdAH6AOQAUADgAUB6APAD+ABFwPQB2BU4P8n4P8n4Bcn` |
| Brightness 3 | `CdAH6AOQAZAB6ANAB+ALAwWQAdAHYFTg/yfg/yfgFyc=` |
| Brightness 4 | `CdAH6AOQAZAB6APgAwfgAwMFkAHQB2BU4P8n4P8n4Bcn` |
| Brightness 5 | `B9AH6AOQAZABQAUB6AOABeAFAwWQAdAHYFTg/yfg/yfgFyc=` |
| Timer start | `CdAHkAHoA+gDkAHAB+ADA4AFA9AHYFTg/yfg/yfgFyc=` |
| Timer stop | `CdAHkAHoA+gDkAHAB8AD4AEXA9AHYFTg/yfg/yfgFyc=` |
| Slow blink | `BdAH6AOQAUADQAXAC+ADDwWQAdAHYFTg/yfg/yfgFyc=` |
| Fast blink | `BdAH6AOQAUADQAXAC+ADEwWQAdAHYFTg/yfg/yfgFyc=` |
| Superlight | `CdAHkAHoA+gDkAHAB8AD4AEJA9AHYFTg/yfg/yfgFyc=` |

### Channel C

| Function | Code |
|---|---|
| On / brightness 1 | `BdAH6AOQAUADQAXgAwfgARcD0AdgVOD/J+D/J+AXJw==` |
| Off | `BdAH6AOQAUADQAXgBweAAwPQB2BU4P8n4P8n4Bcn` |
| Brightness 2 | `BdAH6AOQAUADgAWAA+ABCUAXA9AHYFTg/yfg/yfgFyc=` |
| Brightness 3 | `CdAH6AOQAZAB6ANAB+AHC4APA9AHYFTg/yfg/yfgFyc=` |
| Brightness 4 | `CdAH6AOQAZAB6APAB8ALwAMFkAHQB2BU4P8n4P8n4Bcn` |
| Brightness 5 | `B9AH6AOQAZABQAUB6APAC4ANgAMFkAHQB2BU4P8n4P8n4Bcn` |
| Timer start | `CdAHkAHoA+gDkAHgBwfACwWQAdAHYFTg/yfg/yfgFyc=` |
| Timer stop | `CdAHkAHoA+gDkAHgEQcD0AdgVOD/J+D/J+AXJw==` |
| Slow blink | `BdAH6AOQAUADQAXgDQcD0AdgVOD/J+D/J+AXJw==` |
| Fast blink | `BdAH6AOQAUADQAXgAwfACwWQAdAHYFTg/yfg/yfgFyc=` |
| Superlight | `CdAHkAHoA+gDkAHgCweAAwPQB2BU4P8n4P8n4Bcn` |

### LED candle (NEC, address `0xB708`)

| Function | NEC command | Code |
|---|---|---|
| On | `0xFF00` | `BSgjlBEwAuADAQGaBuAFD8ATwAPgAw/gDy/gEz/gCwM=` |
| Off | `0xFD02` | `BSgjlBEwAuADAQGaBuAFD8ATwAPgAw/gAy/gCzfgB1PgA0fgAwM=` |
| Candle mode | `0xF30C` | `BSgjlBEwAuADAQGaBuAFD8ATwAPgAw/gBy/gAxfgCz/gC09AAw==` |
| Steady light | `0xF10E` | `BSgjlBEwAuADAQGaBuAFD8ATwAPgAw/gAy/gByPgE1PgAytAAw==` |
| Dimmer | `0xEF10` | `BSgjlBEwAuADAQGaBuAFD8ATwAPgAw/gEy/gDz/gB0NAAw==` |
| Brighter | `0xED12` | `BSgjlBEwAuADAQGaBuAFD8ATwAPgAw/gAy/gAzfgB0PgDzfAAw==` |

## Signal format

- Carrier: 38 kHz.
- Each Krinner frame starts and ends with a 2000 µs pulse. The pulses and gaps in between are 400 or 1000 µs.
- Each frame is followed by a 5.6 ms gap plus a 16 ms wait, and is sent 15 times (about 0.56 s in total).

UFO-R11 codes are the pulse and gap lengths in microseconds, stored as little-endian 16-bit numbers,
compressed with a simple LZ scheme and base64 encoded.

## Converting codes

The script needs only Python 3:

```
python3 convert_ir.py esphome-ir-blaster.yaml codes.json
```

It reads `transmit_raw` (38 kHz, with `repeat`) and `transmit_nec` outputs laid out like the ones in
`esphome-ir-blaster.yaml`. It is not a general ESPHome parser.
