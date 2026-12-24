# Kremmerhuset cube lights

For LED cube lights from Kremmerhuset (Norway) with remote **Z19202**.

**Tested with the MOES UFO-R11:** on and off.

| Setup | File |
|---|---|
| [Home Assistant](../../README.md#set-up-in-home-assistant) | [`kremmerhuset_cube_lights.yaml`](kremmerhuset_cube_lights.yaml) |
| [ESPHome](../../README.md#set-up-with-esphome) | [`esphome_kremmerhuset_cube_lights.yaml`](esphome_kremmerhuset_cube_lights.yaml) |

## Codes

Use the Tuya code for Tuya/Zosung emitters, and the NEC command for others. The NEC address is `0xFF00`, and values are
written as in ESPHome.

| Function | Tuya code | NEC command |
|---|---|---|
| On | `BSgjlBEwAuAXAQGaBuAZA+ALK+ALQ+ALEw==` | `0xC639` |
| Off | `BSgjlBEwAuAXAQGaBuAZA+ADK+ATQ+ALTw==` | `0xF609` |
| Timer 6 hours | `BSgjlBEwAuAXAQGaBuAVA+ALK+APP+ALEw==` | `0xE718` |

Do you have codes for more buttons? Please [open an issue](https://github.com/corvy/ir_emitter/issues).
