# Copy a blueprint using SSH

For a single automation, I’d paste the YAML into the Home Assistant editor. If you’ve written a blueprint on your computer and want to copy it to Home Assistant OS, you can use the official [Terminal & SSH app](https://github.com/home-assistant/addons/blob/master/ssh/DOCS.md).

You’ll log in to the app as `root`. That gives you access to Home Assistant’s configuration files, including secrets. I’d run the commands in my own terminal and leave the assistant to work on the local draft.

## Make a separate key

These examples use OpenSSH on macOS or Linux. If you already have a key called `ha_desk_demo`, choose a different name and use it throughout. Set a passphrase when prompted.

```sh
ssh-keygen -t ecdsa -b 521 -f ~/.ssh/ha_desk_demo -C ha-desk-demo
```

Display the public key.

```sh
cat ~/.ssh/ha_desk_demo.pub
```

Copy the whole line ending in `ha-desk-demo`. Keep the private key on your computer, outside the project folder.

## Set up Terminal & SSH

1. Make a backup under Settings > System > Backups. Keep a copy you can reach if Home Assistant goes offline.
2. Open Settings > Apps > Install app and choose Terminal & SSH. On older versions, look under Add-ons. If someone already uses the app, agree any changes with them first. Changing the login method can lock them out.
3. In Configuration, add your public key under Authorized Keys (`authorized_keys`). Keep any existing keys. For a new installation, leave Password blank.
4. Under Network, set SSH Port to an unused port on your local network. This example uses 2222. Leave TCP forwarding off and keep the port off the internet. Save and start the app.
5. From the app’s Info tab, open the web terminal. Run this there to see the server’s public key fingerprints.

```sh
for key in /etc/ssh/ssh_host_*_key.pub; do ssh-keygen -lf "$key"; done
```

## Check the connection

Back on your own computer, replace `homeassistant.local` with your Home Assistant address and `2222` with the SSH port you chose. Before accepting a new key, match the fingerprint and key type with the ones in the web terminal. If you can’t verify them, stop here.

```sh
ssh -p 2222 -i ~/.ssh/ha_desk_demo -o IdentitiesOnly=yes -o ForwardAgent=no -o ControlPath=none root@homeassistant.local hostname
```

The official app normally replies with `core-ssh`. The copy command below checks that name before writing.

## Copy a blueprint you’ve reviewed

Run this from the folder containing your own automation blueprint, named `desk-demo.yaml` in this example. Check that the file starts with a `blueprint:` section. The desk light example in this pack is an ordinary automation, so use the editor for that one.

```sh
ssh -p 2222 -i ~/.ssh/ha_desk_demo -o IdentitiesOnly=yes -o ForwardAgent=no -o ControlPath=none root@homeassistant.local 'set -eC; test "$(hostname)" = core-ssh; mkdir -p /config/blueprints/automation/local; cat > /config/blueprints/automation/local/desk-demo.yaml' < desk-demo.yaml
```

This creates a new file and refuses to overwrite one with the same name. Open Settings > Automations & scenes > Blueprints and look for the name in your blueprint. If you need to reload automations, wait until it’s safe to interrupt any that are running. To undo the test, remove the automation you created from the blueprint, then remove the unused blueprint.

If you decide to give a coding assistant terminal access, use its permission settings to approve one reviewed command at a time. A prompt alone can’t limit which files it can open.

[Remove the temporary key and check access](disconnect.md).
