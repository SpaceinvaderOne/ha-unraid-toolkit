# Disconnect and check the automation still works

If you only pasted an automation into the editor, close the chat and try the trigger again. You can skip the access checks below.

Otherwise stop any running assistant tasks and close its remote sessions, including SSH shells and tunnels. Disconnect any Home Assistant connector you used and remove its saved credentials. If the assistant used a browser, sign it out of Home Assistant and check the sessions listed under your profile’s Security tab. Keep your own browser session open.

## If you created an API token

In the account that created the token, open your profile and go to Security > Long-lived access tokens. Delete the entry you made for this job, for example Desk demo. Leave the Unraid integration’s own API key in place.

You can check the old token once from your own terminal in the starter folder. Use the same address and token that worked earlier. Home Assistant may log this as a failed login, so skip the check if another failed login could block your IP address.

```sh
python3 ha_session.py verify
```

| Result | What it means |
| --- | --- |
| HTTP 401 | That address rejected the token you supplied. |
| The request still works | Check which account and token you used. |
| Connection error or another response | You haven’t confirmed whether the token still works. |

Remove your temporary copy of the token from the password manager when you’re done. Clear the clipboard as well.

## If you added an SSH key

Removing a key stops new logins. It won’t close an existing shell, so close those sessions first.

In Terminal & SSH > Configuration, remove only your temporary public key from Authorized Keys. The example key ends in `ha-desk-demo`.

- If you installed the app for this job alone, restore the blank SSH Port setting, save your changes and stop the app. Turn off Start on boot.
- If the app normally stays running, keep its usual login settings and port. Save and restart the app when it’s safe to interrupt other sessions.

If SSH stays available, try the removed key once from your own terminal. Use the same address and port as before. Enter the key’s passphrase locally if prompted.

```sh
ssh -p 2222 -i ~/.ssh/ha_desk_demo -o IdentitiesOnly=yes -o IdentityAgent=none -o ControlPath=none -o PreferredAuthentications=publickey root@homeassistant.local hostname
```

You’re looking for the server to refuse the key. If you get a hostname back, the login still works. A network error or incorrect passphrase doesn’t tell you whether the server would accept the key. Remove the dedicated key pair from your computer once you’ve finished with it.

## Try the trigger again

With the assistant closed, try the desk light and check Notifications. For your own automation, look at its trace to see which actions ran.

These steps cover the access you set up for this job. If you want the automation to run entirely at home, check its actions and integrations for calls to external services. Revoking access can’t recall information you’ve already shared with a model provider.
