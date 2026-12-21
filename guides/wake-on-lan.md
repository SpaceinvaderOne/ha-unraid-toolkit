# Wake your server when you switch on the TV

Home Assistant needs to stay running while your Unraid server sleeps. If Home Assistant runs in a VM on that same server, it’ll be asleep too.

## Test the wake button first

Enable Wake on LAN in the server’s firmware and network adapter settings. I’d start with Home Assistant and the server on the same local network. You’ll need the MAC address of the wired network adapter that’ll wake the server.

1. In Home Assistant, open Settings > Devices & services > Add integration.
2. Add [Wake on LAN](https://www.home-assistant.io/integrations/wake_on_lan/) using that MAC address. This gives you a button that sends the wake request.
3. Add [Ping](https://www.home-assistant.io/integrations/ping/) using the server’s IP address. Choose its connectivity sensor to check whether the server responds.
4. While the server’s awake, check that Ping shows it’s connected. If it doesn’t, check the IP address and whether the server answers pings.
5. The next time your server’s asleep, press the Wake on LAN button in Home Assistant. Check the server wakes and the Ping sensor shows it’s connected again.

## Add the TV trigger

Import [Unraid Wake on Demand](../blueprints/README.md). Under When to wake the server, choose a trigger your TV provides. For example, if the TV reports off and on, use a state change from off to on. Select the Wake on LAN button and Ping sensor you just tested.

Ping can reply before your files are available. If your next action needs the array, open Readiness and timing and select Array state under Wait for the array to start. This needs the [Unraid integration](getting-started.md).

Under When the server is ready, you could turn on your amplifier. This action runs even if the server was already awake. If you only want to wake the server, leave it blank.

[Back to the toolkit](../README.md)
