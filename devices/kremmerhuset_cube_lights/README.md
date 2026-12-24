# Kremmerhuset cube lights

IR codes for LED cube lights from the Norwegian store Kremmerhuset, with remote control **Z19202**.

The remote uses the common NEC protocol, but we have not found the same set of codes in any of Home Assistant's
built-in LED remotes (checked December 2026).

## Use with Home Assistant and a UFO-R11

Follow the [quick start](../../README.md#quick-start-moes-ufo-r11), then copy [`kremmerhuset_cube_lights.yaml`](kremmerhuset_cube_lights.yaml) to
`/config/packages/`. You get one light (`Cube Lights`) and a button for the 6 hour timer.

Only need a few functions? Copy the codes you want from the table below into the
[device template](../../home_assistant/device_template.yaml).

## Use with ESPHome

Use [`esphome_kremmerhuset_cube_lights.yaml`](esphome_kremmerhuset_cube_lights.yaml) together with [`ir_blaster.yaml`](../../esphome/ir_blaster.yaml).
See [ESPHome](../../README.md#esphome).

## Codes

The address is `0xFF00`. The commands are written the way ESPHome uses them.

| Function | NEC command | Code for UFO-R11 |
|---|---|---|
| On | `0xC639` | `BSgjlBEwAuAXAQGaBuAZA+ALK+ALQ+ALEw==` |
| Off | `0xF609` | `BSgjlBEwAuAXAQGaBuAZA+ADK+ATQ+ALTw==` |
| Timer 6 hours | `0xE718` | `BSgjlBEwAuAXAQGaBuAVA+ALK+APP+ALEw==` |

The remote may have more buttons than these. If you record any of them, please
[open an issue](https://github.com/corvy/ir_emitter/issues).

These codes are cleaned up. The recorded codes also contained the repeat signals that a remote sends while you hold the
button down, and they are not needed.

## Tested

With a UFO-R11: on and off. The timer has not been tested with the cleaned-up code.
