# IR codes for Home Assistant

Ready-made infrared codes, so you don't have to learn them yourself.

## Just want the codes?

- [Krinner Lumix Christmas tree lights](devices/krinner_lumix/README.md#codes)
- [Kremmerhuset cube lights (Z19202)](devices/kremmerhuset_cube_lights/README.md#codes)

**Tested with the MOES UFO-R11** and Zigbee2MQTT. The codes should work with most other IR emitters:

- **Tuya/Zosung emitters:** use the codes as they are.
- **Other emitters:** use the raw timings or NEC codes on the device page.

Check Home Assistant's [built-in infrared integrations](https://www.home-assistant.io/integrations/infrared/) first.
If your device is supported there, you don't need this repo.

## Set up in Home Assistant

1. **Test a code.** Paste the "On" code into the **IR code to send** field on your emitter's device page.
2. **Add the script.** Create a new script, choose **Edit in YAML** and paste
   [`ir_send.yaml`](home_assistant/ir_send.yaml). Change the entity to your emitter. Save it as `IR send`, so that the
   entity ID is `script.ir_send`.
3. **Turn on packages.** Add this to `configuration.yaml`, then create the folder `/config/packages/`:

   ```yaml
   homeassistant:
     packages: !include_dir_named packages
   ```

4. **Add your device.** Copy its `.yaml` file to `/config/packages/`:
   [`krinner_lumix.yaml`](devices/krinner_lumix/krinner_lumix.yaml) or
   [`kremmerhuset_cube_lights.yaml`](devices/kremmerhuset_cube_lights/kremmerhuset_cube_lights.yaml).
5. **Restart Home Assistant.** You now have lights and buttons to use in dashboards and automations.

### Another device, or only some codes

1. Copy [`device_template.yaml`](home_assistant/device_template.yaml) to `/config/packages/my_device.yaml`.
2. Replace each `PASTE_...` text with a code.
3. Give every entity its own `name` and `unique_id`, and restart.

To learn a code from your own remote, press **Learn IR code** on the emitter, press the button on the remote, and copy
**Learned IR code**. Save each code before you learn the next one.

## Set up with ESPHome

1. Copy [`ir_blaster.yaml`](esphome/ir_blaster.yaml) and the `esphome_*.yaml` file for your device to your ESPHome folder.
2. Under `packages:`, remove the devices you don't use.
3. Set your board and pins, add the secrets, and install.

## Troubleshooting

| Problem | Solution |
|---|---|
| Some lights don't react | Add `times: 3` under `code:`, or move the emitter. Only repeat on, off and brightness. |
| The UFO-R11 stops responding | A [known problem](https://github.com/Koenkk/zigbee2mqtt/issues/23686). Take the batteries out for 10 seconds. Use new batteries, and pair it through a router that always has power. Ours has worked since we moved it from an IKEA bulb to a Namron dimmer, but we don't know if IKEA was the cause. |
| It keeps happening | Try a USB-powered IR emitter. |
| You want to know when it stops | Add the [`blaster_alert.yaml`](home_assistant/blaster_alert.yaml) automation. |
| It stopped after you renamed the emitter | Update the entity in the `IR send` script. |
| The status is wrong | IR is one-way. Home Assistant only shows the last command it sent. |

If you use motion sensors, only send codes when the light is off. Otherwise you drain the batteries.

## Convert codes

[`ir2tuya.py`](tools/ir2tuya.py) converts between ESPHome and Tuya codes. It needs Python 3.

```bash
python3 ir2tuya.py raw "2000,-1000,400,-1000,2000,-5600" --times 5 --wait-ms 16
python3 ir2tuya.py nec 0xFF00 0xC639
python3 ir2tuya.py esphome my_config.yaml    # needs PyYAML
python3 ir2tuya.py decode "PASTE_CODE_HERE"
```

## Contribute

Open an issue or pull request with the brand, model, codes and the emitter you tested with.

## License

[MIT-0](LICENSE). Use it however you like. Not affiliated with any of the brands mentioned.
