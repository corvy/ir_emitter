# Krinner Lumix Christmas tree lights

For wireless [Krinner Lumix](https://krinner.com/collections/lumix-christbaumkerzen) candles. The codes are based on
information from the manufacturer. Not all Krinner models may use them, so test one first.

**Tested with the MOES UFO-R11:** on, off, brightness 3 and 5 on channel A.

| Setup | File |
|---|---|
| [Home Assistant](../../README.md#set-up-in-home-assistant) | [`krinner_lumix.yaml`](krinner_lumix.yaml) |
| [ESPHome](../../README.md#set-up-with-esphome) | [`esphome_krinner_lumix.yaml`](esphome_krinner_lumix.yaml) |

## Codes

For Tuya/Zosung emitters. For others, use the [raw codes](#raw-codes). Use the channel your candles are set to.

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

**Some candles don't react?** Send the code three times with a 3 second pause. `krinner_lumix.yaml` already does this
for on, off and brightness.

## Raw codes

For other emitters, in microseconds. Positive is on, negative is off. Use 38 kHz and send each code 5 times in a row.

<details>
<summary>Channel A</summary>

| Function | Raw code |
|---|---|
| On (brightness 1) | `2000, -1000, 400, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -400, 2000, -21600` |
| Off | `2000, -1000, 400, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -400, 1000, -400, 1000, -400, 1000, -400, 2000, -21600` |
| Brightness 2 | `2000, -1000, 400, -1000, 400, -400, 1000, -400, 1000, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -400, 2000, -21600` |
| Brightness 3 | `2000, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -400, 2000, -21600` |
| Brightness 4 | `2000, -1000, 400, -400, 1000, -1000, 400, -400, 1000, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -400, 2000, -21600` |
| Brightness 5 | `2000, -1000, 400, -400, 1000, -400, 1000, -1000, 400, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -400, 2000, -21600` |
| Timer start | `2000, -400, 1000, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -400, 1000, -1000, 400, -400, 1000, -400, 2000, -21600` |
| Timer stop | `2000, -400, 1000, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -400, 1000, -400, 1000, -1000, 400, -400, 2000, -21600` |
| Slow blink | `2000, -1000, 400, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -400, 1000, -400, 1000, -1000, 400, -400, 2000, -21600` |
| Fast blink | `2000, -1000, 400, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -400, 1000, -1000, 400, -400, 1000, -400, 2000, -21600` |
| Superlight | `2000, -400, 1000, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -400, 1000, -400, 1000, -400, 1000, -400, 2000, -21600` |

</details>

<details>
<summary>Channel B</summary>

| Function | Raw code |
|---|---|
| On (brightness 1) | `2000, -1000, 400, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -1000, 400, -1000, 400, -1000, 400, -400, 2000, -21600` |
| Off | `2000, -1000, 400, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -1000, 400, -400, 1000, -400, 1000, -400, 2000, -21600` |
| Brightness 2 | `2000, -1000, 400, -1000, 400, -400, 1000, -400, 1000, -1000, 400, -1000, 400, -1000, 400, -1000, 400, -400, 2000, -21600` |
| Brightness 3 | `2000, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -1000, 400, -1000, 400, -1000, 400, -1000, 400, -400, 2000, -21600` |
| Brightness 4 | `2000, -1000, 400, -400, 1000, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -1000, 400, -1000, 400, -400, 2000, -21600` |
| Brightness 5 | `2000, -1000, 400, -400, 1000, -400, 1000, -1000, 400, -1000, 400, -1000, 400, -1000, 400, -1000, 400, -400, 2000, -21600` |
| Timer start | `2000, -400, 1000, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -1000, 400, -1000, 400, -400, 1000, -400, 2000, -21600` |
| Timer stop | `2000, -400, 1000, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -1000, 400, -400, 1000, -1000, 400, -400, 2000, -21600` |
| Slow blink | `2000, -1000, 400, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -1000, 400, -400, 1000, -1000, 400, -400, 2000, -21600` |
| Fast blink | `2000, -1000, 400, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -1000, 400, -1000, 400, -400, 1000, -400, 2000, -21600` |
| Superlight | `2000, -400, 1000, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -1000, 400, -400, 1000, -400, 1000, -400, 2000, -21600` |

</details>

<details>
<summary>Channel C</summary>

| Function | Raw code |
|---|---|
| On (brightness 1) | `2000, -1000, 400, -1000, 400, -400, 1000, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -1000, 400, -400, 2000, -21600` |
| Off | `2000, -1000, 400, -1000, 400, -400, 1000, -1000, 400, -400, 1000, -1000, 400, -400, 1000, -400, 1000, -400, 2000, -21600` |
| Brightness 2 | `2000, -1000, 400, -1000, 400, -400, 1000, -400, 1000, -400, 1000, -1000, 400, -1000, 400, -1000, 400, -400, 2000, -21600` |
| Brightness 3 | `2000, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -1000, 400, -400, 2000, -21600` |
| Brightness 4 | `2000, -1000, 400, -400, 1000, -1000, 400, -400, 1000, -400, 1000, -1000, 400, -1000, 400, -1000, 400, -400, 2000, -21600` |
| Brightness 5 | `2000, -1000, 400, -400, 1000, -400, 1000, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -1000, 400, -400, 2000, -21600` |
| Timer start | `2000, -400, 1000, -1000, 400, -400, 1000, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -400, 1000, -400, 2000, -21600` |
| Timer stop | `2000, -400, 1000, -1000, 400, -400, 1000, -1000, 400, -400, 1000, -1000, 400, -400, 1000, -1000, 400, -400, 2000, -21600` |
| Slow blink | `2000, -1000, 400, -1000, 400, -400, 1000, -1000, 400, -400, 1000, -1000, 400, -400, 1000, -1000, 400, -400, 2000, -21600` |
| Fast blink | `2000, -1000, 400, -1000, 400, -400, 1000, -1000, 400, -400, 1000, -1000, 400, -1000, 400, -400, 1000, -400, 2000, -21600` |
| Superlight | `2000, -400, 1000, -1000, 400, -400, 1000, -1000, 400, -400, 1000, -1000, 400, -400, 1000, -400, 1000, -400, 2000, -21600` |

</details>

## Signal

To build the codes yourself:

- **Carrier:** 38 kHz
- **Frame:** 2000 µs pulse, 8 bits (highest first), 400 µs gap, 2000 µs pulse
- **Bit 0:** 1000 µs gap, 400 µs pulse
- **Bit 1:** 400 µs gap, 1000 µs pulse
- **Repeat:** 5 times, with a 21.6 ms gap

The 8 bits are the function plus the channel: A = `0x04`, B = `0x00`, C = `0x08`. For example, "On" for channel A is
`0x24`.

| Function | Value |
|---|---|
| On (brightness 1) | `0x20` |
| Off | `0x23` |
| Brightness 2 | `0x30` |
| Brightness 3 | `0x40` |
| Brightness 4 | `0x50` |
| Brightness 5 | `0x60` |
| Timer start | `0xA1` |
| Timer stop | `0xA2` |
| Slow blink | `0x22` |
| Fast blink | `0x21` |
| Superlight | `0xA3` |
