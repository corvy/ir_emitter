# IR codes for Home Assistant

Ready-to-use infrared codes for lights and other devices with a remote control, so you can control them from
[Home Assistant](https://www.home-assistant.io/) without learning the codes yourself.

## Devices

| Device | What it is | Channels |
|---|---|---|
| [Krinner Lumix](devices/krinner_lumix/) | Wireless Christmas tree candles | A, B and C |
| [Kremmerhuset cube lights](devices/kremmerhuset_cube_lights/) | LED cube lights with remote Z19202 | One |

Each device page has a table with the codes, a finished Home Assistant file and a finished ESPHome file.

## Check the built-in integrations first

Home Assistant has built-in [infrared support](https://www.home-assistant.io/integrations/infrared/) with ready-made
integrations for a growing number of TVs, lights, fans and other devices. If your device is supported there, use
that. You do not need any scripts or codes from this repo.

For example, many cheap LED candles with a 10-key remote work with the **LED Infrared** integration.

This repo is for devices that Home Assistant does not support yet.

## Which hardware do I need?

| Option | Hardware | Start here |
|---|---|---|
| **Zigbee IR blaster** | Moes UFO-R11 or another Tuya/Zosung blaster, with [Zigbee2MQTT](https://www.zigbee2mqtt.io/) | [Quick start](#quick-start-moes-ufo-r11) |
| **ESPHome** | ESP8266 or ESP32 with an IR LED | [ESPHome](#esphome) |

The codes have been tested with a UFO-R11. Other blasters that use the same code format should work too.

## Quick start: Moes UFO-R11

### 1. Test one code

1. Pair the blaster with Zigbee2MQTT and point it at your device.
2. Open the page for your device in the table above and copy the code for "On".
3. In Home Assistant, open the blaster and paste the code into the **IR code to send** field.

If the device reacts, the codes work for you. If not, check the batteries, the distance and the channel.

### 2. Add the sender script

All devices use one small script to send their codes. When you add it in the user interface, you can edit it there
later.

1. In Home Assistant, go to **Settings > Automations & scenes > Scripts** and create a new script.
2. Open the menu with the three dots and choose **Edit in YAML**.
3. Replace everything with the contents of [`home_assistant/ir_send.yaml`](home_assistant/ir_send.yaml).
4. Change `text.my_ir_blaster_ir_code_to_send` to the entity of your own blaster. You find it on the device page in
   Home Assistant.
5. Save the script with the name **IR send**. Check that its entity ID is `script.ir_send`, because the device files
   use that ID.

### 3. Turn on packages

Packages let you keep each device in its own file. Add this to `/config/configuration.yaml`. If you already have a
`homeassistant:` section, only add the `packages` line to it.

```yaml
homeassistant:
  packages: !include_dir_named packages
```

Then create the folder `/config/packages/`.

### 4. Add your device

1. Copy the `.yaml` file for your device to `/config/packages/`, for example
   [`krinner_lumix.yaml`](devices/krinner_lumix/krinner_lumix.yaml).
2. In **Developer tools > YAML**, check the configuration and then restart Home Assistant.

You now have normal lights and buttons that you can use in dashboards, automations and voice assistants.

IR only goes one way. Home Assistant shows the last command it sent, not what the light is really doing.

## Tips for reliable control

These tips come from using the codes in a real living room.

**If some lights do not react**

- Send the code several times with a pause, instead of one long signal. In the device file, add `times: 3` under
  `code:`. Only do this for commands that are safe to repeat, such as on, off and a fixed brightness.
- Change the angle of the blaster, or add one more. With two blasters, use the one with the best view for each device.
  If a device needs both, send from one first and then the other, so that the signals do not overlap.

**Go easy on battery-powered blasters**

- Keep the codes short. Long codes with many repeats made our UFO-R11 stop responding.
- Do not let a motion sensor send a code every time it sees motion. A busy room can trigger hundreds of times a day.
  Add a condition so that the automation only runs when the light is off.

**If the blaster stops working**

- Look in the Zigbee2MQTT log. If it says `IR transmission timed out`, the blaster is not responding. Take the batteries
  out for 10 seconds and put them back in. If it happens often, use new batteries and shorter codes.
- Home Assistant does not notice this by itself, and still shows the light as on or off.
  [`home_assistant/blaster_alert.yaml`](home_assistant/blaster_alert.yaml) is an automation that sends a message to
  your phone when it happens.
- If you rename the blaster in Zigbee2MQTT, its entity ID can change. Then you must update the `IR send` script.

## Add your own device

You can use the template for a device that is not listed here, or if you only want some of the codes. Do steps 1 to 3
of the quick start first.

1. Copy [`home_assistant/device_template.yaml`](home_assistant/device_template.yaml) to `/config/packages/` and rename
   it, for example to `my_device.yaml`. Use only small letters, numbers and underscores.
2. Copy a code from a device page and paste it between the quotation marks:

   ```yaml
   template:
     - light:
         - name: "Christmas tree"
           unique_id: ir_christmas_tree
           turn_on:
             - action: script.ir_send
               data:
                 code: "PASTE_ON_CODE_HERE"
           turn_off:
             - action: script.ir_send
               data:
                 code: "PASTE_OFF_CODE_HERE"
   ```

3. Give each entity its own `name` and `unique_id`.
4. Check the configuration and restart Home Assistant.

### Learn a code from your own remote

1. In Zigbee2MQTT, open the blaster and turn on **Learn IR code**.
2. Point the remote at the blaster and press the button once.
3. Copy the text in **Learned IR code** and paste it into the template.

The blaster does not keep a list of learned codes. The next code you learn replaces the last one, so save each code
before you continue.

Home Assistant text fields hold at most 255 characters. For longer codes, replace the `text.set_value` step in
the script with this, using the name of your blaster in Zigbee2MQTT:

```yaml
  - action: mqtt.publish
    data:
      topic: "zigbee2mqtt/MY_BLASTER/set"
      payload: "{{ {'ir_code_to_send': code} | to_json }}"
```

## ESPHome

If you have built your own IR blaster with ESPHome, use the original codes directly.

1. Copy [`esphome/ir_blaster.yaml`](esphome/ir_blaster.yaml) to your ESPHome folder.
2. Copy the `esphome_*.yaml` file for each device you want to the same folder.
3. In `ir_blaster.yaml`, remove the devices you do not need under `packages:`, and change the board and pins to match
   your hardware.
4. Add the listed values to `secrets.yaml` and install.

If you already have an ESPHome device with a `remote_transmitter`, you only need the device file and the `packages:`
part.

## Convert codes

[`tools/ir2tuya.py`](tools/ir2tuya.py) converts between ESPHome codes and the format used by the UFO-R11. It needs
Python 3, and also PyYAML to read whole ESPHome files.

```bash
# A raw code, sent 5 times with a 16 ms wait
python3 ir2tuya.py raw "2000,-1000,400,-1000,2000,-5600" --times 5 --wait-ms 16

# A NEC code, written as in ESPHome
python3 ir2tuya.py nec 0xFF00 0xF807

# All raw and NEC codes in an ESPHome file
python3 ir2tuya.py esphome my_config.yaml

# The other way: from a UFO-R11 code to raw timings
python3 ir2tuya.py decode "PASTE_CODE_HERE"
```

The script expects a 38 kHz carrier, which is what most remotes use.

## Contribute

Codes for more devices are welcome. Open an issue or a pull request with:

- the brand, the model and a link or a description
- the code for each button
- which hardware you tested with

## License

[MIT-0](LICENSE): use everything here as you like, also commercially, with no need to give credit.

This is a community project. It is not connected to Krinner, Moes or any other brand mentioned here.
