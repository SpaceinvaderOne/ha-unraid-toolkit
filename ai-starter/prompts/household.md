# Prompts for your own home

Give your assistant the [instructions](../instructions.md) and pick a prompt. Change the equipment and times to match what you actually use.

## Find the right switch

> I’ve added Unraid to Home Assistant. Where do I find the switch for my gaming VM? Walk me through it in the graphical interface and tell me how to check I’ve got the right one without starting it.

## Give a VM a physical power button

> I’ve got a Zigbee button on my desk. A short press should turn on my desk light and start my gaming VM. A long press should request a normal shutdown. Only turn the monitor off once Unraid says the VM has stopped. If it takes longer than three minutes, leave it on. Ask me how Home Assistant sees each button press. For the first test, replace the real actions with messages in Home Assistant.

## Run a container overnight

> I’d like my video processing container to run from 11 pm on Friday until 6 am on Saturday. How can we check whether it’s still working on a file? If we can’t tell, leave it running. Explain what happens if Home Assistant misses the stop time.

## Avoid interrupting a film

> Restart my media container at 4 am on Sundays, but only if nobody’s watching at home or remotely. Use the matching Restart button. If the container’s stopped or we can’t check every stream, skip the restart. Show me how to test the conditions without restarting anything.

## Cool the cabinet

> My smart plug powers just the extra cabinet fan. Turn it on at 35 °C and off at 30 °C once it’s been running for at least five minutes. Keep cooling if the temperature reading goes missing. How can I test the thresholds without heating up the cabinet?

## Find out why an automation didn’t run

> I pressed the button and nothing happened. Show me where to find the trace and which part you need to see. Help me remove any private details before sharing it. Explain the smallest change that would solve the problem and how to undo it.

## Finish the session

> Tell me what changed and what you couldn’t test. Does the automation call any outside services? Help me remove just the temporary access we used. I’ll close this session and try the automation myself.
