# Find entity IDs with the Home Assistant API

If you only need one switch, I’d copy its entity ID from Settings > Devices & services > Entities. For a server with lots of containers, the [Python helper](../ha_session.py) lets you search by part of the ID.

Run it yourself in a terminal on your computer, outside the assistant and any screen recording. The helper makes read requests to Home Assistant. You decide which results to paste into chat.

## Create a token for this session

1. Sign in to Home Assistant. I’d use a separate account without administrator rights if it can see the devices you need.
2. Open your profile and select Security > Long-lived access tokens. Create a token with a name you’ll recognise, such as Desk demo. Keep it in a password manager until you’ve finished. The token has the permissions of that account, which can include control of your equipment. It stays valid for years unless you revoke it.
3. Note your Home Assistant web address up to the first slash after the server name and port. For example, if your browser shows `https://ha.example.org/dashboard/home`, you’d enter `https://ha.example.org`.

Use HTTPS with a trusted certificate where possible. For HTTP, the helper needs a private numeric IP address, including the port if you use one. HTTP sends your token in plain text. If you don’t trust the network, use the Entities page instead.

## Check the connection

Open a terminal in the folder containing `ha_session.py`. You’ll need Python 3.10 or later. On Windows you can use the Python launcher instead of `python3`.

```sh
python3 ha_session.py check
```

On Windows, use this instead.

```powershell
py -3 ha_session.py check
```

Enter your address and compare the destination with the one in your browser. Type `yes` if it’s correct. Paste the token at the hidden prompt, then clear your clipboard. You should see the following message.

```text
Home Assistant API connected.
```

## Find a container

```sh
python3 ha_session.py list
```

Enter the address again. When asked for part of an entity ID, try `jellyfin`. Use 3 to 80 letters, digits or underscores. The search checks IDs rather than display names.

The helper reads the states your account can see and filters them on your computer. It prints up to 100 matching IDs for common devices and sensors. Disabled entities won’t appear. If a switch is missing, check Settings > Devices & services > Entities and include disabled entries.

For a TV automation, you might share just the TV and Jellyfin switch IDs. Check the names first, as they can identify people or rooms. The helper doesn’t save your token or keep a connection open.

## If your assistant already has a Home Assistant connector

Check what it can read or control. Use the connector’s private credential store and restrict it to the entities and actions you need. If you can’t keep credentials out of the model’s input and logs, use the search above instead.

[Revoke the token when you finish](disconnect.md). See [Home Assistant authentication](https://www.home-assistant.io/docs/authentication/) for account settings and the [REST API guide](https://developers.home-assistant.io/docs/api/rest/) for the requests the helper uses.
