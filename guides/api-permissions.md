# Choose Unraid API permissions

The API key lets Home Assistant read information from your Unraid server. If you want a light to turn red when a disk fails, Viewer is enough. Home Assistant controls the light, so it only needs to read the disk status from Unraid.

If you want Home Assistant to operate something on the server itself, add the permission for that job to Viewer.

| What you want to do | Permission to add in Unraid |
| --- | --- |
| Start, stop or restart a Docker container | `DOCKER:UPDATE_ANY` |
| Start or shut down a VM | `VMS:UPDATE_ANY` |

For example, if a button on your desk starts your gaming VM, add the VM permission. You can leave Docker access at Viewer.

These permissions apply across the server. Choosing one VM in a blueprint limits what that automation operates, but the key can control other VMs too. The mobile dashboard’s Protection settings only apply to the card. Leave the VM running Home Assistant or your router out of shutdown automations.

## If you can see a switch but it won’t work

Check the key for that server under Settings > Management Access > API Keys in Unraid. Home Assistant can show a switch even when the key only has permission to read its state. Check the current state in Unraid before trying again.

[Browse the blueprints](../blueprints/README.md) · [Back to the toolkit](../README.md)
