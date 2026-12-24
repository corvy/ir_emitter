# Krinner Lumix Christmas tree lights

IR codes for the remote-controlled wireless [Krinner Lumix](https://krinner.com/collections/lumix-christbaumkerzen)
Christmas tree candles, for channels A, B and C.

These codes can be hard to learn with an IR receiver. The codes here are based on information from the
manufacturer, so you do not have to learn them yourself.

> Krinner sells several models, and not all of them may use these codes. Test one code before you set up
> everything.

## Use with Home Assistant and a UFO-R11

Follow the [quick start](../../README.md#quick-start-moes-ufo-r11), then copy [`krinner_lumix.yaml`](krinner_lumix.yaml) to
`/config/packages/`. You get three lights (`Krinner A`, `B` and `C`) and a button for each function.

Only need a few functions? Copy the codes you want from the tables below into the
[device template](../../home_assistant/device_template.yaml).

## Use with ESPHome

Use [`esphome_krinner_lumix.yaml`](esphome_krinner_lumix.yaml) together with [`ir_blaster.yaml`](../../esphome/ir_blaster.yaml).
See [ESPHome](../../README.md#esphome).

## Codes

Use the channel your candles are set to. These codes are for Tuya/Zosung blasters such as the UFO-R11.
The raw timings are in the [ESPHome file](esphome_krinner_lumix.yaml).

### Channel A

| Function | Code |
|---|---|
| On (brightness 1) | `BdAH6AOQAUADQAXgDQsD0AdgVOCXJw==` |
| Off | `BdAH6AOQAUADQAXgAwvgAQMD0AdgVOCXJw==` |
| Brightness 2 | `BdAH6AOQAUADgAUB6APAC+ABFwPQB2BU4Jcn` |
| Brightness 3 | `CdAH6AOQAZAB6ANAB8AD4AMPBZAB0AdgVOCXJw==` |
| Brightness 4 | `CdAH6AOQAZAB6APgCweACwPQB2BU4Jcn` |
| Brightness 5 | `B9AH6AOQAZABQAUB6AOABYAP4AELA9AHYFTglyc=` |
| Timer start | `CdAHkAHoA+gDkAHAB+ADC4ANA9AHYFTglyc=` |
| Timer stop | `CdAHkAHoA+gDkAHAB8AL4AEXA9AHYFTglyc=` |
| Slow blink | `BdAH6AOQAUADQAXgAwvADwWQAdAHYFTglyc=` |
| Fast blink | `BdAH6AOQAUADQAXgBwuADQPQB2BU4Jcn` |
| Superlight | `CdAHkAHoA+gDkAHAB8AL4AEDA9AHYFTglyc=` |

### Channel B

| Function | Code |
|---|---|
| On (brightness 1) | `BdAH6AOQAUADQAXAC+ADAwWQAdAHYFTglyc=` |
| Off | `BdAH6AOQAUADQAXAC8APgAMD0AdgVOCXJw==` |
| Brightness 2 | `BdAH6AOQAUADgAUB6APAD+ABFwPQB2BU4Jcn` |
| Brightness 3 | `CdAH6AOQAZAB6ANAB+ALAwWQAdAHYFTglyc=` |
| Brightness 4 | `CdAH6AOQAZAB6APgAwfgAwMFkAHQB2BU4Jcn` |
| Brightness 5 | `B9AH6AOQAZABQAUB6AOABeAFAwWQAdAHYFTglyc=` |
| Timer start | `CdAHkAHoA+gDkAHAB+ADA4AFA9AHYFTglyc=` |
| Timer stop | `CdAHkAHoA+gDkAHAB8AD4AEXA9AHYFTglyc=` |
| Slow blink | `BdAH6AOQAUADQAXAC+ADDwWQAdAHYFTglyc=` |
| Fast blink | `BdAH6AOQAUADQAXAC+ADEwWQAdAHYFTglyc=` |
| Superlight | `CdAHkAHoA+gDkAHAB8AD4AEJA9AHYFTglyc=` |

### Channel C

| Function | Code |
|---|---|
| On (brightness 1) | `BdAH6AOQAUADQAXgAwfgARcD0AdgVOCXJw==` |
| Off | `BdAH6AOQAUADQAXgBweAAwPQB2BU4Jcn` |
| Brightness 2 | `BdAH6AOQAUADgAWAA+ABCUAXA9AHYFTglyc=` |
| Brightness 3 | `CdAH6AOQAZAB6ANAB+AHC4APA9AHYFTglyc=` |
| Brightness 4 | `CdAH6AOQAZAB6APAB8ALwAMFkAHQB2BU4Jcn` |
| Brightness 5 | `B9AH6AOQAZABQAUB6APAC4ANgAMFkAHQB2BU4Jcn` |
| Timer start | `CdAHkAHoA+gDkAHgBwfACwWQAdAHYFTglyc=` |
| Timer stop | `CdAHkAHoA+gDkAHgEQcD0AdgVOCXJw==` |
| Slow blink | `BdAH6AOQAUADQAXgDQcD0AdgVOCXJw==` |
| Fast blink | `BdAH6AOQAUADQAXgAwfACwWQAdAHYFTglyc=` |
| Superlight | `CdAHkAHoA+gDkAHgCweAAwPQB2BU4Jcn` |

## Tested

With a UFO-R11: on, off, brightness 3 and brightness 5 on channel A. The other codes are converted from the ESPHome
codes in the same way. If you test more of them, please
[open an issue](https://github.com/corvy/ir_emitter/issues) and tell us.

## Why the UFO-R11 codes are shorter

The first version of these codes repeated the signal 15 times, like the ESPHome file. With a battery-powered UFO-R11,
that made the blaster stop responding after a few button presses, until the batteries were taken out and put back in.
Zigbee2MQTT then logged `IR transmission timed out`. With 5 repeats the problem went away.

Five repeats in one go were sometimes too few to reach every candle on the tree. Sending the short code **three times
with a pause in between** fixed that without making the blaster hang. The Home Assistant file does this for on, off
and brightness, with `times: 3`. The timer, blink and superlight codes are sent once, because we do not know if
sending them again would switch them back.

If some candles still do not react, see [Tips for reliable control](../../README.md#tips-for-reliable-control).

You can make codes with another number of repeats with [`ir2tuya.py`](../../tools/ir2tuya.py):

```bash
python3 ir2tuya.py raw "2000,-1000,400,-1000,400,-400,1000,-1000,400,-1000,400,-400,1000,-1000,400,-1000,400,-400,2000,-5600" --times 8 --wait-ms 16
```

This example is "On" for channel A. The raw code for each function is in the
[ESPHome file](esphome_krinner_lumix.yaml).

## Signal details

For those who want to use the codes with other hardware:

- Carrier frequency: 38 kHz
- Each frame is a 2000 µs pulse, 8 bits, a 400 µs gap and a 2000 µs pulse
- Bit 0: 1000 µs gap, then a 400 µs pulse
- Bit 1: 400 µs gap, then a 1000 µs pulse
- The highest bit is sent first
- The frame is repeated with a gap of 21.6 ms in between
- The UFO-R11 codes on this page send it 5 times, which takes about 0.19 seconds
- The ESPHome file sends it 15 times, which takes about 0.56 seconds

The 8 bits are the function code plus the channel:

| Function | Code | | Channel | Add |
|---|---|---|---|---|
| On (brightness 1) | `0x20` | | A | `0x04` |
| Brightness 2 | `0x30` | | B | `0x00` |
| Brightness 3 | `0x40` | | C | `0x08` |
| Brightness 4 | `0x50` | | | |
| Brightness 5 | `0x60` | | | |
| Off | `0x23` | | | |
| Fast blink | `0x21` | | | |
| Slow blink | `0x22` | | | |
| Timer start | `0xA1` | | | |
| Timer stop | `0xA2` | | | |
| Superlight | `0xA3` | | | |

For example, "On" for channel A is `0x20 + 0x04 = 0x24`.
