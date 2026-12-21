# Adapt a blueprint

A blueprint is a template. To change the time your container starts, for example, open Settings > Automations & scenes > Automations and choose the automation you saved. Other automations that use the same blueprint keep their own settings.

> I’ve imported the Unraid VM Control blueprint. I’d like the button to start my gaming VM only before 11 pm on school nights. Which settings should I use? I still want to be able to shut it down at any time. Ask me what I mean by school nights.

If you need to change the logic itself, I’d keep the original and work on a separate copy. Disable the copy until you’re ready to test and make sure only one automation responds to your button at a time.

Open the copy’s three dots menu and select Take control. Check the preview before you confirm. Once you save, the copy becomes a regular automation. You can’t link it back to the blueprint and it won’t pick up future blueprint changes.

> Here’s the part of my automation that starts the VM. I’d like to block startup while I’m doing maintenance. Can I use a toggle in Home Assistant? Show me how to set it up and what you’d change in the copy before I save it.

[Home Assistant’s guide to using blueprints](https://www.home-assistant.io/docs/automation/using_blueprints/)
