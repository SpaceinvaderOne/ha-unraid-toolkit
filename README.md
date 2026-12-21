# Home Assistant Toolkit for Unraid

Give a gaming VM a physical power button or have your media server wake up when you switch on the TV.

I’d start with one job you already do by hand. If you stop a container every night and start it again in the morning, try the container schedule. Choose the container and set the times in Home Assistant.

[Browse the ten blueprints](blueprints/README.md) · [Connect your first server](guides/getting-started.md)

## Pick a job

| I’d like to… | Use this blueprint |
| --- | --- |
| Start my VM with a Zigbee button and turn on my monitor | [VM control](blueprints/README.md#vm-control) |
| Stop a container overnight | [Container schedule](blueprints/README.md#container-schedule) |
| Restart a running container once a week | [Scheduled restart](blueprints/README.md#scheduled-restart) |
| Start several containers when I get home | [Docker control](blueprints/README.md#docker-control) |
| Wake my server when I switch on the TV | [Wake on demand](blueprints/README.md#wake-on-demand) |
| Switch on an extra fan when the cupboard gets hot | [Cabinet cooling](blueprints/README.md#cabinet-cooling) |
| See when a parity check is running from across the room | [Status light](blueprints/README.md#status-light) |
| Choose what happens if a disk goes missing | [Server health actions](blueprints/README.md#server-health-actions) |
| Take action when a container stays stopped | [Container watchdog](blueprints/README.md#container-watchdog) |
| Wait a week before reviewing a Docker update | [Docker update review](blueprints/README.md#docker-update-review) |

Each blueprint has its own import button. Home Assistant opens a form where you choose the devices to use. You can create another automation from the same blueprint with different settings.

## Want to write your own automation?

The optional [AI starter pack](ai-starter/README.md) shows you how to describe what you want in plain English. The first example works without giving an assistant access to your network. If you do connect it, the guide explains how to [remove that access afterwards](ai-starter/setup/disconnect.md).

[Download the AI starter pack](https://github.com/SpaceinvaderOne/ha-unraid-toolkit/releases/latest/download/ha-unraid-ai-starter.zip)

## Useful links

- [Unraid for Home Assistant](https://github.com/tinkerologie/ha-unraid) connects your server to Home Assistant.
- [HA Unraid Mobile Dashboard](https://github.com/SpaceinvaderOne/ha-unraid-mobile-dashboard) is a separate card for checking your servers from your phone.
- [API permissions](guides/api-permissions.md) explains which controls need more than a Viewer key.
- [Find a missing switch or sensor](guides/enabling-entities.md) if you can’t see it in a form.
- [Set up Wake on LAN](guides/wake-on-lan.md) before trying Wake on demand.

## Help

[Open an issue](https://github.com/SpaceinvaderOne/ha-unraid-toolkit/issues) with the blueprint name and what you expected to happen. Include your Home Assistant version and the version of the Unraid integration. Check screenshots for private details before sharing them.

[MIT licence](LICENSE)
