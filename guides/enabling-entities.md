# Find a missing switch or sensor

Suppose you want to restart Jellyfin on Sunday mornings. You can see the container switch in Home Assistant, but the [scheduled restart blueprint](../blueprints/README.md) also asks for a Restart button. That button may be disabled.

Here’s how to find it.

1. In Home Assistant, go to Settings > Devices & services > Entities.
2. Open Filters and under Status select Disabled.
3. Search for Jellyfin and select Restart container Jellyfin. If you’ve got more than one server, check which one it belongs to.
4. Open the cog in the top right and turn on Enabled.
5. Select Update. Home Assistant will tell you if you need to restart it.

Clear the Disabled filter to see the button again. Give it a moment to appear, then return to the blueprint. Choose Container Jellyfin for the switch and Restart container Jellyfin for the button. Autostart controls whether the container starts with the array.

You can use the same steps for a temperature sensor. If a disk stops reporting its temperature when it spins down, the cabinet cooling blueprint keeps the fan running. For a cupboard fan, I’d use a separate cupboard temperature sensor.

[Home Assistant’s guide to enabling entities](https://www.home-assistant.io/docs/configuration/customizing-entities/#disabling-or-enabling-an-entity) · [Back to the toolkit](../README.md)
