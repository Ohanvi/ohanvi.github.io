---
title: Use your own Google app to connect Gmail
description: Create a Google Cloud project and OAuth client, add yourself as a test user, and paste the Client ID and Secret into Ohanvi so a flow can read your Gmail.
---

# Use your own Google app to connect Gmail

Connect a Google account to Ohanvi through an OAuth app that you own in Google Cloud. At the end, a flow step such as **A new email arrives in Gmail** is signed in to your inbox, with no shared user cap. Takes about 15 minutes.

## Before you start

- You can open a flow in the builder and add a Google step. See [Build an automation flow](../flows/build-automation-flow.md).
- You have a Google account that can open [Google Cloud Console](https://console.cloud.google.com/). Google asks you to turn on 2-step verification before it lets you use the console.
- You know which Gmail inbox the flow should read. You sign in with this account at the end.
- Your browser allows pop-ups for Ohanvi. Google sign-in opens in a new window.

## When to use your own app

The **Connect Google account** window offers three ways to connect.

| Option | What it is |
| --- | --- |
| **Sign in with Google** | Ohanvi's shared Google app. It is not available for restricted access, such as reading Gmail, until Google finishes reviewing the app. The option shows **After Google's review**. |
| **Use your own Google app** | Your own Google Cloud OAuth client. It works today and is not part of the shared app's 100-user cap. Ohanvi stores the Client ID and Secret encrypted. |
| **Service account** | Not available yet. It shows **later**. |

Use your own app when you need Gmail access now, or when your organisation wants the Google consent screen to carry its own name.

## Steps

### Create the Google Cloud project

1. Open the **Connect Google account** window. In a flow, click the Google trigger or step, then click **Connect a new Google account**.
2. Click **Use your own Google app**. The window shows the **Authorized redirect URI** and the steps to follow in Google Cloud.
3. Click **Open Google Cloud Credentials**. Google Cloud Console opens in a new tab.
4. In Google Cloud Console, open the project list at the top and click **New project**.
5. In **Project name**, type a name such as `Ohanvi Gmail flow`, then click **Create**.
6. Open the project you created. Check that its name shows at the top of the console.

### Turn on the Gmail API

1. In Google Cloud Console, open **APIs & Services**, then **Library**.
2. Search for **Gmail API** and open it.
3. Click **Enable**. The page then shows **API Enabled**.

Enable the API for each Google service your flows use. For example, turn on **Google Sheets API** for Google Sheets steps.

### Set up the consent screen and add test users

1. Open **Google Auth Platform**, then **Audience**.
2. Read **Publishing status**. A new project shows **Testing** and **User type** **External**.
3. Under **Test users**, click **Add users**.
4. Type the Gmail address you will sign in with, press **Enter**, and click **Save**. The list shows the address, and the user count goes up by 1.

!!! warning "Add the test user before you sign in"
    While the status is **Testing**, Google lets only listed test users sign in. Anyone else sees **Access blocked** with **Error 403: access_denied**.

Choose how long the app stays available:

| Choice | What happens |
| --- | --- |
| Stay in **Testing** | Good for a trial. Only your test users can sign in, up to 100, and their access expires after 7 days. |
| **Publish app** | Any Google user can sign in, and access does not expire after 7 days. Google asks you to finish **Branding** first. Until Google verifies the app, users still see the unverified warning. |
| **Make internal** | Only people in your Google Workspace organisation can sign in. The button is switched off for a personal Gmail account. |

### Create the OAuth client

1. In **Google Auth Platform**, open **Clients**, then click **Create client**.
2. In **Application type**, choose **Web application**.
3. In **Name**, type a name for the client, for example `Ohanvi Gmail flow`.
4. Under **Authorized redirect URIs**, click **Add URI**.
5. Go back to the Ohanvi tab and click **Copy** next to **Authorized redirect URI**. The message **Redirect URI copied.** appears.
6. Paste the address into the new URI field in Google Cloud. Do not change it or add a space.
7. Click **Create**. The **OAuth client created** window opens with the **Client ID** and the **Client secret**.
8. Click the copy icon next to **Client ID** and keep the window open.

!!! warning "Google shows the Client secret only once"
    After you close the **OAuth client created** window, you cannot see the secret again. Copy it now, or click **Download JSON**. If you lose it, open the client in Google Cloud, add a new secret, and use that one.

### Paste the Client ID and Secret into Ohanvi

1. Go back to the Ohanvi tab. In **Client ID**, paste the value. It ends in `.apps.googleusercontent.com`.
2. Go to the Google Cloud tab, copy the **Client secret**, and paste it into **Client Secret** in Ohanvi. Click the eye icon to check what you pasted.
3. Check that the footer no longer reads **Fill the Client ID and Client Secret to continue.** The help bar at the top of the form, **Need help filling out these fields?**, also goes away.
4. Click **Save and sign in with Google**. Google opens in a new window.
5. Choose the Gmail account you added as a test user.
6. If Google shows **Google hasn't verified this app**, click **Advanced**, then continue to the app. Google shows this for any app in **Testing**.
7. Allow access to read your Gmail.
8. Return to Ohanvi. The trigger now shows your inbox under **Which inbox**, with the tag **Your own app**.

Ohanvi stores the secret encrypted. The form shows **Stored encrypted and never shown again.**, and nobody can read it back.

### Check the connection

1. In the flow, click the Google step and read **Which inbox**. Your Gmail address is listed.
2. Send an email to that inbox from another account.
3. Wait for the next check. The **Schedule** under **Poll times** sets how often Ohanvi looks, for example **Every 5 Minutes**.
4. Open the run in the flow's logs. See [Test a flow and fix failed runs](../flows/test-and-monitor-flows.md).

### Reconnect after access expires

1. If the project is in **Testing**, repeat **Save and sign in with Google** every 7 days. Or publish the app.
2. Open the Google step and click **Connect a new Google account**, then sign in again.

## Video walkthrough

[VIDEO]

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **Access blocked: … has not completed the Google verification process**, **Error 403: access_denied** | The app is in **Testing** and your Gmail is not a test user. | In Google Cloud, open **Google Auth Platform**, **Audience**, **Add users**, and add the account you sign in with. Then sign in again. |
| **Error 400: redirect_uri_mismatch** | The redirect URI in Google Cloud is different from the one Ohanvi shows. | Open the client in Google Cloud. Replace the URI under **Authorized redirect URIs** with the one you copy from Ohanvi, then wait a few minutes and try again. |
| **Must end with .apps.googleusercontent.com (no spaces)** | The Client ID has extra text or a space. | Copy the **Client ID** again from Google Cloud without the surrounding text. |
| **Google rejected that Client ID or Client Secret (invalid_client).** | The secret or ID is wrong, or the secret was replaced. | Add a new secret to the client in Google Cloud, copy it, and paste it into **Client Secret**. |
| **Google hasn't verified this app** | The app is in **Testing** or not yet reviewed by Google. | Click **Advanced**, then continue. To remove the warning for your users, publish the app and finish **Branding**. |
| The inbox stops working after about a week. | Access for a **Testing** app expires after 7 days. | Sign in again with **Connect a new Google account**, or publish the app. |
| **The Google account this step uses was removed.** | The account was removed, or never connected for this step. | Click **Connect a new Google account** and sign in again. |
| The Google window did not open. | Your browser blocked the pop-up. | Allow pop-ups for Ohanvi, then click **Save and sign in with Google** again. |

## Related

- [Connect Google Workspace](connect-google-workspace.md)
- [Connect an app and use it in a flow](../flows/connect-apps-for-flows.md)
- [Start a flow from an app event](../flows/start-a-flow-from-an-app-event.md)
- [Build an automation flow](../flows/build-automation-flow.md)
