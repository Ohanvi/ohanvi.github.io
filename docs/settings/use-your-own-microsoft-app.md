---
title: Use your own Microsoft app to connect OneDrive, Excel, Outlook, Teams and Word
description: Step-by-step guide to connect Microsoft 365 to Ohanvi flows with your own free Microsoft Entra app. An admin does this once, then everyone signs in with one click. Takes about 20 minutes.
---

# Use your own Microsoft app to connect Microsoft 365

Before a flow can read your OneDrive files or send from your Outlook, Microsoft needs to know that you allow it. You do this by registering a small, free "app" in Microsoft Entra (the place where Microsoft keeps your sign-in settings) and linking it to Ohanvi. One app serves OneDrive, Excel, Outlook, Teams and Word.

This guide walks you through every click. You do not need any technical knowledge. It takes about 20 minutes. An **admin of your Ohanvi organisation** does it once. After that, every teammate connects with one click: **Sign in with Microsoft**.

## What you will do

| Part | What you do | Time |
| --- | --- | --- |
| **1** | Open **Your Microsoft app** in Ohanvi and copy the **Redirect URI** | 2 min |
| **2** | Register a free app in Microsoft Entra | 3 min |
| **3** | Add the Redirect URI to that app | 2 min |
| **4** | Give the app its permissions and approve them | 5 min |
| **5** | Make a client secret and copy its **Value** | 3 min |
| **6** | Paste the codes into Ohanvi and sign in | 3 min |

## Before you start

- You are an **admin** in Ohanvi. Other members see **Ask your admin to set up your Microsoft app.**
- You can sign in to [Microsoft Entra](https://entra.microsoft.com) with a work or school account. If you only have a personal Microsoft account, you can still use OneDrive, Outlook and Word. Excel and Teams need a work or school account.
- Someone who can **grant admin consent** in your Microsoft 365 is available for Part 4. This is often you. Teams always needs it.
- Your browser allows pop-ups for Ohanvi. Microsoft opens in a new window.
- Keep **two browser tabs** open side by side: one with Ohanvi and one with Microsoft Entra.

## Steps

### Part 1: Open Your Microsoft app in Ohanvi

1. In Ohanvi, open a flow and add or click a Microsoft step, for example **New file** in OneDrive. See [Use Microsoft 365 apps in flows](../flows/use-microsoft-365-apps-in-flows.md).
2. Click **Sign in with Microsoft**. If your organisation has no Microsoft app yet, the **Your Microsoft app** window opens. Keep it open.
3. On the **Connection** tab, find **Redirect URI** and click **Copy**. You see **Redirect URI copied.**

The tabs **Services** and **Details** are used later. **Services** lists the permissions to give your app. **Details** shows what you saved.

### Part 2: Register an app in Microsoft Entra

1. Click **Open Microsoft Entra**. Microsoft Entra opens in a new tab.
2. Open **App registrations**, then click **New registration**.
3. In **Name**, type `Ohanvi flows`.
4. Under **Supported account types**, choose **Accounts in any organizational directory and personal Microsoft accounts**. If only people in your own company will connect, choose your organisation only. Teams and Excel need a work or school account either way.
5. Leave **Redirect URI** empty for now. Click **Register**.
6. The app's **Overview** page opens. Keep it open. You need two codes from it in Part 6: **Application (client) ID** and **Directory (tenant) ID**.

### Part 3: Add the Redirect URI

1. In your app, open **Authentication**, then click **Add a platform**.
2. Choose **Web**.
3. Switch to the **Ohanvi** tab, click **Copy** next to **Redirect URI**, switch back and paste it into **Redirect URIs**. Do not change it or add a space.
4. Click **Configure**.

!!! warning "Choose Web, not Single-page application"
    If the address is added under another platform, Microsoft refuses the sign-in with **Redirect URL is not added in your Microsoft Entra app (Authentication → Web)**.

### Part 4: Give the app its permissions

1. In Ohanvi, open the **Services** tab. It lists each Microsoft service with the permissions it needs. The text above the list says: **Add these Microsoft Graph Delegated permissions in Entra API permissions.** Some services show **Admin consent needed** or **Work accounts only**.
2. In Microsoft Entra, open **API permissions**, then **Add a permission**, then **Microsoft Graph**, then **Delegated permissions**.
3. Add the permissions for the services you plan to use. If you are not sure, add them all.
4. Click **Grant admin consent** and confirm. Each permission now shows a green tick.

The permissions per service are:

| Service | Microsoft Graph permissions (Delegated) |
| --- | --- |
| **OneDrive, Excel and Word** | `Files.ReadWrite.All` |
| **Outlook** | `Mail.ReadWrite`, `Mail.ReadWrite.Shared`, `Mail.Send`, `Mail.Send.Shared`, `Calendars.ReadWrite`, `Calendars.ReadWrite.Shared`, `Contacts.ReadWrite`, `Contacts.ReadWrite.Shared`, `MailboxSettings.Read` |
| **Teams** | `User.ReadBasic.All`, `Team.ReadBasic.All`, `Channel.ReadBasic.All`, `Channel.Create`, `ChannelSettings.ReadWrite.All`, `ChannelMessage.Send`, `ChannelMessage.Read.All`, `ChannelMessage.ReadWrite`, `Channel.Delete.All`, `Chat.ReadWrite`, `OnlineMeetings.ReadWrite`, `Tasks.ReadWrite`, `TeamMember.Read.All` |
| **All services** | `User.Read`, `openid`, `email`, `offline_access` (added for you by Microsoft) |

!!! note "The Services tab is the source of truth"
    If this table and the **Services** tab ever differ, follow the **Services** tab.

### Part 5: Make a client secret

1. In Microsoft Entra, open **Certificates & secrets**, then **New client secret**.
2. In **Description**, type `Ohanvi flows`. Choose how long the secret lasts.
3. Click **Add**.
4. Copy the **Value** column right now, using the copy icon next to it. Do **not** copy **Secret ID**.
5. Write down the **Expires** date. You must make a new secret before that day (see [Change the secret before it expires](#change-the-secret-before-it-expires)).

!!! warning "Microsoft shows the Value only once"
    If you leave the page, the Value is hidden for good. Make a new secret if you lose it.

### Part 6: Paste the codes into Ohanvi and sign in

1. In Microsoft Entra, open your app's **Overview** page and copy **Application (client) ID**. In Ohanvi, paste it into **Application (client) ID**. It looks like `11111111-2222-3333-4444-555555555555`.
2. Paste the secret **Value** into **Client secret (Value)**. The form says **Stored encrypted and never shown again.**
3. Leave **Directory (tenant) ID** empty to let any account sign in. Or paste your **Directory (tenant) ID** from the **Overview** page to allow only your organisation. You can also type `organizations` (work and school accounts) or `consumers` (personal accounts).
4. Click **Save and sign in with Microsoft**. Microsoft opens in a new window.
5. Choose your account and click **Accept**. If Microsoft says **Admin approval is needed**, see [If something goes wrong](#if-something-goes-wrong).
6. If your browser opened Microsoft in a tab and Ohanvi says **Approve access in the Microsoft tab, then click "I finished signing in".**, click **I finished signing in** after you approve.

You return to Ohanvi. The step shows your Microsoft account. You are done.

Your admin does Parts 1 to 6 only once. After that, a teammate opens any Microsoft step and clicks **Sign in with Microsoft**.

## Check that it works

1. Open a Microsoft step, for example **List drives** in OneDrive.
2. Click **Test this step**. You should see your OneDrive in the answer. See [Test a step and pin sample data](../flows/test-a-step-and-pin-sample-data.md).

## Change the secret before it expires

A secret stops working on its **Expires** date. To change it:

1. In Microsoft Entra, open **Certificates & secrets**, make a new secret and copy its **Value** (Part 5).
2. In Ohanvi, open a Microsoft step, click **Sign in with Microsoft** and open **Your Microsoft app**.
3. Paste the new **Value** into **Client secret (Value)**. Leave **Application (client) ID** as it is.
4. Save. Existing connections keep working. Nobody signs in again.

!!! note "A new Client ID is different"
    If you register a different app and paste a new **Application (client) ID**, everyone has to sign in again.

## Remove your Microsoft app

Open the **Details** tab and click **Remove app**. Ohanvi asks **Remove your Microsoft app?** Every Microsoft connection in your organisation (OneDrive, Outlook, Excel, Word, Teams) stops working until someone saves an app and signs in again.

## If something goes wrong

| What you see | What it means | What to do |
| --- | --- | --- |
| **Client secret is wrong. Copy the secret Value (not the Secret ID)…** (Microsoft code 7000215) | You pasted the **Secret ID**, or the secret has a typo. | In Microsoft Entra, make a new secret. Copy its **Value** and paste it into **Client secret (Value)**. |
| **Your Microsoft app's client secret expired.** (7000222) | The secret passed its **Expires** date. | Make a new secret and paste its **Value**. See [Change the secret before it expires](#change-the-secret-before-it-expires). |
| **Redirect URL is not added in your Microsoft Entra app (Authentication → Web)** (50011) | The Redirect URI is missing, or was added under another platform. | Do [Part 3](#part-3-add-the-redirect-uri) again. Choose **Web** and paste the URI exactly as copied. |
| **Directory or Client ID is wrong.** (700016) | One of the two codes is wrong. | Copy **Application (client) ID** and **Directory (tenant) ID** again from the app's **Overview** page. |
| **Admin approval is needed in Microsoft 365.** (90094, 90095, 65001) | Your organisation needs an admin to approve these permissions. | Ask your IT admin to open **API permissions** and click **Grant admin consent**, then sign in again. |
| **Must be a GUID (xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx)** | The Client ID has extra text or a space. | Copy **Application (client) ID** again and paste only that. |
| **Must be blank, a GUID, common, organizations, or consumers** | The **Directory (tenant) ID** is not in a valid form. | Leave it empty, or paste the GUID from **Overview**. |
| A Teams or Excel step refuses a personal account. | These services need a work or school account. | Sign in with a work or school account. In Part 2, choose a **Supported account types** option that includes them. |
| **Ask your admin to set up your Microsoft app.** | Your organisation has no Microsoft app yet and you are not an admin. | Ask an admin to follow this guide. |
| **No sign-in has arrived from Microsoft yet.** | You clicked **I finished signing in** too early. | Finish approving in the Microsoft tab, then click it again. |
| The Microsoft window did not open. | Your browser blocked the pop-up. | Allow pop-ups for Ohanvi, then click **Save and sign in with Microsoft** again. |

## Related

- [Use Microsoft 365 apps in flows](../flows/use-microsoft-365-apps-in-flows.md)
- [Fill a Word template](../flows/fill-a-word-template.md)
- [Use your own Google app to connect Gmail](use-your-own-google-app.md)
- [Connect an app and use it in a flow](../flows/connect-apps-for-flows.md)
