# Home Assistant and Unraid AI starter pack

You can ask an AI assistant to write a Home Assistant automation without giving it access to your home. Describe what you want to happen and give it the names Home Assistant uses for the devices involved.

I’d start with a desk light. You’ll switch it on yourself and get a message in Home Assistant. Once you’ve saved the automation, close the chat and try it again.

## Try it with your own light

1. In Home Assistant, go to Settings > Devices & services > Entities. Find your light and open its settings. Copy the entity ID, which looks something like `light.desk`.
2. Paste the [instructions](instructions.md) into a new chat. If you’re using a coding assistant, open the extracted folder and ask it to read `instructions.md` instead. Leave its network and terminal tools off for this example.
3. Replace `light.desk` in this prompt with your own entity ID.

   > When I turn on light.desk, I’d like a message in Home Assistant saying the desk is ready. Give me the YAML for a single automation that I can paste into the editor. Explain how to test it. Don’t connect to anything or change any files.

4. Compare the reply with the [desk light example](examples/desk-light.yaml). You can use the example itself if you change the entity ID. Check that the only action is `persistent_notification.create`.
5. In Settings > Automations & scenes, create a new empty automation. Open the three dots menu and choose Edit in YAML. Replace the editor contents with the automation, leaving out any lines of backticks around the code. Save it.
6. Close the assistant. Switch the light from off to on and open Notifications in Home Assistant. If the message doesn’t appear, open the saved automation and check Traces. You can disable the test automation when you’ve finished.

## Try it with Unraid

Once you’ve set up [Unraid for Home Assistant](https://github.com/tinkerologie/ha-unraid), try the [gaming VM and container prompts](prompts/household.md). If you already use a blueprint, [change its settings](prompts/blueprints.md) before asking for new code.

## Optional access

- [Find entity IDs with the API](setup/api.md) if you’ve got a long list of containers. You run the search yourself and choose which results to share.
- [Use SSH on Home Assistant OS](setup/ssh.md) if you want to copy a blueprint file from your computer.

A desktop assistant may send your messages and tool output to a cloud model. If the data needs to stay at home, check where your model runs and whether your tools use any external services before sharing it.

If you gave the assistant access or created a temporary login, [disconnect and check it](setup/disconnect.md). The desk light example runs entirely in Home Assistant.
