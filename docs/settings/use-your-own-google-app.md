---
title: Use your own Google app to connect Gmail
description: Step-by-step guide to connect your Gmail to an Ohanvi flow using your own free Google app. No technical knowledge needed. Takes about 15 minutes.
---

# Use your own Google app to connect Gmail

Before a flow can read your Gmail, Google needs to know that you allow it. You do this by making a small, free "app" in your Google account and linking it to Ohanvi. This guide walks you through every click. You do not need any technical knowledge. It takes about 15 minutes, and you only do it once.

## What you will do

| Part | What you do | Time |
| --- | --- | --- |
| **1** | Create a free project in Google Cloud | 2 min |
| **2** | Turn on Gmail for that project | 1 min |
| **3** | Add your Gmail as an allowed user | 2 min |
| **4** | Get two codes from Google: a **Client ID** and a **Client secret** | 5 min |
| **5** | Paste the two codes into Ohanvi and sign in | 3 min |

## Before you start

- You have the Gmail address that the flow should read. You will sign in with it at the end.
- You are signed in to that Gmail in your browser.
- Your browser allows pop-ups for Ohanvi. Google opens in a new window.
- Keep **two browser tabs** open side by side: one with Ohanvi and one with Google Cloud. You will copy things from one and paste into the other.

!!! tip "First time using Google Cloud?"
    Google may ask you to turn on **2-step verification** for your account before it opens Google Cloud. Follow the steps Google shows, then come back to this guide.

## Steps

### Part 1: Create a Google Cloud project

A project is just a folder in Google where your app lives. It is free.

You can set up your Google app either in **Integrations** → **Security** → **[Custom Auth](custom-auth.md)** before opening your flow, or directly from the Gmail flow step below.

1. In Ohanvi, open your flow and click the Google step, for example **A new email arrives in Gmail** (or open **Integrations** → **Security** → **Custom Auth** → **Google** → **Set up**).
2. In the flow step, click **Connect a new Google account**, then **Use your own Google app** (if you haven't already saved it in **Custom Auth**). The window shows an **Authorized redirect URI** and a short checklist. Keep this window open.
4. Click **Open Google Cloud Credentials**. Google Cloud opens in a new tab.
5. At the top of Google Cloud, click the project name, then click **New project**.
6. In **Project name**, type `Ohanvi Gmail flow`, then click **Create**.
7. Wait a few seconds. Then check that `Ohanvi Gmail flow` is shown at the top of the page. If it is not, click the project name and choose it.

### Part 2: Turn on Gmail for the project

1. In Google Cloud, open **APIs & Services**, then **Library**.
2. In the search box, type `Gmail API` and click **Gmail API**.
3. Click **Enable**. When it works, the page shows **API Enabled**.

### Part 3: Add yourself as an allowed user

A new Google app starts in "Testing" mode. In this mode, only people you list can sign in. You list yourself here.

1. In Google Cloud, open **Google Auth Platform**, then **Audience**.
2. Under **Test users**, click **Add users**.
3. Type the Gmail address you will sign in with and press **Enter**.
4. Click **Save**. Your address now shows in the list.

!!! warning "Do not skip this part"
    If your Gmail is not on this list, Google shows **Access blocked** and **Error 403: access_denied** when you sign in. Add the address, then sign in again.

!!! note "Testing mode lasts 7 days"
    In Testing mode, the connection stops working after 7 days. You then sign in again with one click (see [Reconnect after 7 days](#reconnect-after-7-days)). If you do not want this, click **Publish app** on the same **Audience** page. Google may ask you to fill in **Branding** first.

### Part 4: Get your Client ID and Client secret

These two codes work like a user name and password that let Ohanvi use your app.

1. In Google Cloud, open **Google Auth Platform**, then **Clients**.
2. Click **Create client**.
3. In **Application type**, choose **Web application**.
4. In **Name**, type `Ohanvi Gmail flow`.
5. Under **Authorized redirect URIs**, click **Add URI**. An empty box appears.
6. Switch to the **Ohanvi** tab. Next to **Authorized redirect URI**, click **Copy**. You see **Redirect URI copied.**
7. Switch back to **Google Cloud** and paste into the empty box. Do not change it or add a space.
8. Click **Create**. A window named **OAuth client created** opens. It shows your **Client ID** and **Client secret**.

!!! warning "Do not close this window yet"
    Google shows the **Client secret** only once. If you close the window by mistake, open the client in Google Cloud and add a new secret. You can also click **Download JSON** to keep a copy.

### Part 5: Paste the codes into Ohanvi and sign in

1. In the **OAuth client created** window, click the copy icon next to **Client ID**.
2. Switch to the **Ohanvi** tab. Click the **Client ID** box and paste.
3. Switch back to Google Cloud, click the copy icon next to **Client secret**, return to Ohanvi, click the **Client Secret** box and paste. To check what you pasted, click the eye icon.
4. Look at the top of the form. The grey bar **Need help filling out these fields?** disappears once both boxes are filled.
5. Click **Save and sign in with Google**. Google opens in a new window.
6. Choose the Gmail account you added in Part 3.
7. Google may say **Google hasn't verified this app**. This is normal for your own app. Click **Advanced**, then continue to the app.
8. Click **Allow** to let Ohanvi read your Gmail.

You return to Ohanvi. The flow step now shows your Gmail address under **Which inbox**, with the tag **Your own app**. You are done.

Ohanvi keeps your secret encrypted, and nobody can read it back. The form says **Stored encrypted and never shown again.**

### Check that it works

1. From another email account, send a mail to your connected Gmail.
2. Wait a few minutes. The flow looks for new mail on a schedule, for example **Every 5 Minutes**. You can see the schedule under **Poll times** in the flow step.
3. Open the flow's run logs to see the run. See [Test a flow and fix failed runs](../flows/test-and-monitor-flows.md).

### Reconnect after 7 days

If your app is still in Testing mode, the connection stops after 7 days. To fix it:

1. Open your flow and click the Google step.
2. Click **Connect a new Google account**, then **Save and sign in with Google**.
3. Sign in with the same Gmail again.

## If something goes wrong

| What you see | What it means | What to do |
| --- | --- | --- |
| **Access blocked** and **Error 403: access_denied** | Your Gmail is not on the allowed list. | Do [Part 3](#part-3-add-yourself-as-an-allowed-user), then sign in again. |
| **Error 400: redirect_uri_mismatch** | The address in Google Cloud is not the same as the one in Ohanvi. | In Google Cloud, open **Clients**, open your client, and paste the address again from Ohanvi (**Copy** button). Wait a few minutes, then try again. |
| **Must end with .apps.googleusercontent.com (no spaces)** | The Client ID has extra text or a space. | Copy the **Client ID** again and paste only that. |
| **Google rejected that Client ID or Client Secret (invalid_client).** | The Client ID or secret is wrong. | In Google Cloud, open your client, add a new secret, copy it, and paste it into **Client Secret**. |
| **Google hasn't verified this app** | Normal for your own app. | Click **Advanced**, then continue. |
| The connection stopped after about a week. | Testing mode lasts 7 days. | [Reconnect](#reconnect-after-7-days), or click **Publish app** in Part 3. |
| The Google window did not open. | Your browser blocked the pop-up. | Allow pop-ups for Ohanvi, then click **Save and sign in with Google** again. |
| **The Google account this step uses was removed.** | The Gmail is not connected to this step. | Click **Connect a new Google account** and sign in. |

## Related

- [Custom Auth](custom-auth.md)
- [Connect Google Workspace](connect-google-workspace.md)
- [Connect an app and use it in a flow](../flows/connect-apps-for-flows.md)
- [Start a flow from an app event](../flows/start-a-flow-from-an-app-event.md)
- [Build an automation flow](../flows/build-automation-flow.md)
