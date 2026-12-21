# Connect Unraid to Home Assistant

If you can already see a current CPU reading for your Unraid server in Home Assistant, you can go straight to the [blueprints](../blueprints/README.md).

Otherwise, here’s how to connect your first server.

1. Open [Unraid for Home Assistant](https://github.com/tinkerologie/ha-unraid) and follow the installation instructions for Marketplace or HACS. Choose the integration, not the mobile dashboard.
2. Restart Home Assistant once the integration’s installed.
3. In the Unraid webGUI, go to Settings > Management Access > API Keys. Create a key for Home Assistant and copy it. I’d start with [Viewer permissions](api-permissions.md) for monitoring.
4. In Home Assistant, go to Settings > Devices & services > Add integration and search for Unraid.
5. Enter your server’s IP address or hostname and the API key you just copied.
6. Open Unraid under Devices & services and select your server. Look for CPU usage.

Home Assistant calls each reading or control an entity. For example, your server’s CPU usage is a sensor and each virtual machine (VM) has its own switch. If you can’t find a particular one, [check whether it’s enabled](enabling-entities.md).

## Set up your first automation

A blueprint is a template you can reuse. Choose one from the [catalogue](../blueprints/README.md) and use its import link. In Home Assistant, check the preview and select Import blueprint.

Open Settings > Automations & scenes > Blueprints and select the blueprint you imported. Choose your devices and save the automation with a name you’ll recognise. To change its settings later, open that name under Automations. To use it on another server, select the blueprint again and save a second automation.

[Back to the toolkit](../README.md)
