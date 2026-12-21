# Unraid blueprints for Home Assistant

If you’re setting up your first server, [connect Unraid to Home Assistant](../guides/getting-started.md) first. You can use the blueprints without the mobile dashboard or an AI assistant.

## Import a blueprint

1. Choose a blueprint below and select its blue import button. Open your Home Assistant instance and check the preview.
2. Select Import blueprint. Go to Settings > Automations & scenes > Blueprints and select the one you imported.
3. Fill in the form and save your automation with a name you’ll recognise. Try the trigger you chose, such as a button press. Run actions skips the trigger and can operate real equipment.

If the button doesn’t open your instance, copy the link labelled View YAML. In [Blueprints](https://my.home-assistant.io/redirect/blueprints), choose Import blueprint and paste the link. Select Preview.

To change a time or swap a device later, open the saved automation under Automations, not Blueprints. To use different settings for a second server, create another automation from the same blueprint.

## Before using power controls

Choose a spare container or VM for your first test. Keep the VM running Home Assistant or your router out of any shutdown routine. Dashboard locks apply to the card only. An automation runs independently, including when your phone is off.

[Check API permissions](../guides/api-permissions.md) · [Enable a missing button](../guides/enabling-entities.md)

## VM control

[![Import VM control into Home Assistant](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import?blueprint_url=https%3A%2F%2Fgithub.com%2FSpaceinvaderOne%2Fha-unraid-toolkit%2Fblob%2Fmain%2Fblueprints%2Fvm-control.yaml) · [View YAML](https://github.com/SpaceinvaderOne/ha-unraid-toolkit/blob/main/blueprints/vm-control.yaml)

![Example button sequence for starting and shutting down a VM](../images/vm-button.png)

Choose your VM switch and add a short press under When to start. Under Starting the VM, add an action to turn on your desk light before startup. A running VM may still be loading its operating system.

For shutdown, choose a different gesture such as a long press. Put the monitor’s off action under Once Unraid reports the VM stopped. That way the screen stays on if the guest doesn’t shut down. Further presses are ignored while the automation waits.

## Container schedule

[![Import Container schedule into Home Assistant](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import?blueprint_url=https%3A%2F%2Fgithub.com%2FSpaceinvaderOne%2Fha-unraid-toolkit%2Fblob%2Fmain%2Fblueprints%2Fcontainer-schedule.yaml) · [View YAML](https://github.com/SpaceinvaderOne/ha-unraid-toolkit/blob/main/blueprints/container-schedule.yaml)

Choose the container’s power switch, not Autostart. For daytime use, try 08:00 to 23:00. For a Friday night job, select Friday and set 22:00 to 06:00. It’ll stop on Saturday morning, even if you started it yourself.

Additional conditions apply at both times. A missed start or stop is skipped. Both scheduling blueprints check the original English names and standard entity IDs.

## Scheduled restart

[![Import Scheduled restart into Home Assistant](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import?blueprint_url=https%3A%2F%2Fgithub.com%2FSpaceinvaderOne%2Fha-unraid-toolkit%2Fblob%2Fmain%2Fblueprints%2Fcontainer-restart.yaml) · [View YAML](https://github.com/SpaceinvaderOne/ha-unraid-toolkit/blob/main/blueprints/container-restart.yaml)

Choose the container switch and its matching Restart container button on the same server. Select Sunday and 04:00 for a weekly restart, or leave every day selected. The container must be running. If you have a sensor showing how many people are streaming, add a condition to require zero active streams.

If you’ve renamed the button or switch, check the automation trace if it skips a restart.

## Docker control

[![Import Docker control into Home Assistant](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import?blueprint_url=https%3A%2F%2Fgithub.com%2FSpaceinvaderOne%2Fha-unraid-toolkit%2Fblob%2Fmain%2Fblueprints%2Fdocker-control.yaml) · [View YAML](https://github.com/SpaceinvaderOne/ha-unraid-toolkit/blob/main/blueprints/docker-control.yaml)

Choose a trigger, such as switching on the TV. Select the container switches you want and choose Start. You can add actions to run once all the containers report that they’re running.

For a different stop routine, create another automation and choose Stop. A TV switching off doesn’t tell you whether someone else is watching remotely. Add a condition if you need to check that first.

## Wake on demand

[![Import Wake on demand into Home Assistant](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import?blueprint_url=https%3A%2F%2Fgithub.com%2FSpaceinvaderOne%2Fha-unraid-toolkit%2Fblob%2Fmain%2Fblueprints%2Fwake-on-demand.yaml) · [View YAML](https://github.com/SpaceinvaderOne/ha-unraid-toolkit/blob/main/blueprints/wake-on-demand.yaml)

[Set up Wake on LAN and Ping](../guides/wake-on-lan.md). Choose the event that should wake your server and pick the matching button and Ping sensor. Home Assistant needs to stay on while the server sleeps.

If the next action depends on storage, select Array state under Readiness and timing. A reply to Ping alone tells you the server is reachable. The ready actions also run if the server is already awake.

## Cabinet cooling

[![Import Cabinet cooling into Home Assistant](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import?blueprint_url=https%3A%2F%2Fgithub.com%2FSpaceinvaderOne%2Fha-unraid-toolkit%2Fblob%2Fmain%2Fblueprints%2Fcabinet-cooling.yaml) · [View YAML](https://github.com/SpaceinvaderOne/ha-unraid-toolkit/blob/main/blueprints/cabinet-cooling.yaml)

Choose a temperature sensor and a fan or smart plug that powers only the extra fan. The default settings start the fan at 35 °C and stop it at 30 °C after at least five minutes. Set the thresholds in Celsius even if the sensor reports Fahrenheit.

With several sensors, any hot reading starts the fan. All must cool before it stops. A missing reading keeps the fan running, so I’d use a cupboard sensor rather than a drive that stops reporting when it spins down.

## Status light

[![Import Status light into Home Assistant](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import?blueprint_url=https%3A%2F%2Fgithub.com%2FSpaceinvaderOne%2Fha-unraid-toolkit%2Fblob%2Fmain%2Fblueprints%2Fstatus-light.yaml) · [View YAML](https://github.com/SpaceinvaderOne/ha-unraid-toolkit/blob/main/blueprints/status-light.yaml)

Choose a dedicated colour bulb and problem sensors where On means a fault. Try Disks missing and Disks disabled. Add the parity check sensor under Activity sensors to show when a check is running.

The default colours are red for a fault and amber for a missing reading. Blue means busy. Green means all the checks you selected are clear. A fault takes priority over activity.

## Server health actions

[![Import Server health actions into Home Assistant](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import?blueprint_url=https%3A%2F%2Fgithub.com%2FSpaceinvaderOne%2Fha-unraid-toolkit%2Fblob%2Fmain%2Fblueprints%2Fserver-health.yaml) · [View YAML](https://github.com/SpaceinvaderOne/ha-unraid-toolkit/blob/main/blueprints/server-health.yaml)

Choose the problem sensors for one server and decide what should happen when a fault appears. For example, turn on a warning light and switch it off when the last fault clears. Choose an action that’s safe to repeat if a second disk reports a problem.

This responds to changes. If you want a light to reflect the current state when Home Assistant starts, use Status light instead.

## Container watchdog

[![Import Container watchdog into Home Assistant](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import?blueprint_url=https%3A%2F%2Fgithub.com%2FSpaceinvaderOne%2Fha-unraid-toolkit%2Fblob%2Fmain%2Fblueprints%2Fcontainer-watchdog.yaml) · [View YAML](https://github.com/SpaceinvaderOne/ha-unraid-toolkit/blob/main/blueprints/container-watchdog.yaml)

When a running container stops for five minutes, you’ll get a message in Home Assistant. You can replace that action with one of your own.

Automatic recovery is optional. Select the same server’s Array state sensor and enable one start attempt. A manual stop looks like a crash, so leave recovery off for containers you shut down at night. The wait and cooldown reset when Home Assistant restarts or automations reload.

## Docker update review

[![Import Docker update review into Home Assistant](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import?blueprint_url=https%3A%2F%2Fgithub.com%2FSpaceinvaderOne%2Fha-unraid-toolkit%2Fblob%2Fmain%2Fblueprints%2Fdelayed-update.yaml) · [View YAML](https://github.com/SpaceinvaderOne/ha-unraid-toolkit/blob/main/blueprints/delayed-update.yaml)

Under Settings > Devices & services > Helpers, create a blank Text helper. Leave the defaults and give it a name such as Jellyfin update timer. Choose the container’s update entity and this helper. Use a separate helper for each automation.

After seven days you’ll get a link to review the update. The wait starts when the automation first sees the update. A change in the reported version starts a new wait. Unraid sometimes reports only Update available, so the image itself could be newer. You decide whether to install it.

## Changing the automation

Use the form for routine changes. If you need to edit the underlying logic, make a separate copy first. Take control converts that copy into a regular automation. It won’t pick up later blueprint changes.

[Home Assistant’s guide to editing and reimporting blueprints](https://www.home-assistant.io/docs/automation/using_blueprints/) · [Download all ten YAML files](https://github.com/SpaceinvaderOne/ha-unraid-toolkit/releases/latest/download/ha-unraid-blueprints.zip) · [Back to the toolkit](../README.md)
