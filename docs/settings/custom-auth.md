---
title: Custom Auth
description: Set up and manage your own Google Cloud, Microsoft Entra and Zoho sign-in apps under Integrations → Custom Auth so Gmail, Microsoft 365 and Zoho CRM in flows can connect.
---

# Custom Auth

**Custom Auth** is where admins store and manage the OAuth sign-in apps your workspace owns. Set an app up once here, and every service under it uses that app when someone connects an account.

## Which services use Custom Auth

| Provider | Used by | When you need your own app |
| --- | --- | --- |
| **Google** | **Gmail (in flows)** | Required for Gmail steps and triggers in flows. Once you save your own app, **every** Google service in your organisation (**Sheets**, **Calendar**, **Meet**, **Forms**, **Contacts**, **Search Console**, **Analytics**, **Drive**) signs in through it instead of Ohanvi's shared app. Connect them from [Google Workspace](connect-google-workspace.md). |
| **Microsoft** | **OneDrive**, **Excel**, **Outlook**, **Teams**, **Word** | Required before anyone can connect a Microsoft 365 account in flows. |
| **Zoho CRM** | **Zoho CRM (in flows)** | Required before anyone can connect a Zoho CRM account in flows. |

## Before you start

- You are signed in as an admin. **Custom Auth** is admin-only — if you do not see it in the left rail, ask your workspace admin.
- Keep **two browser tabs** open side by side: one on Ohanvi's **Custom Auth** screen and one on your Google Cloud Console or Microsoft Entra admin center.

## Open Custom Auth

1. In the left rail, open **Integrations** → **Security** → **Custom Auth** (or open **Manage in Custom Auth →** from the bottom of [Google Workspace](connect-google-workspace.md), or **Settings** → **Integrations** → **Custom Auth**).
2. Use the filter pills (**All**, **Configured**, **Not set up**) to check which provider apps are ready.
3. Click **Set up** on a card to configure it for the first time, or **Manage** to update or remove an existing app.

## Set up a Google sign-in app (for Gmail in flows)

1. On the **Google** card, click **Set up** (or **Manage**). The **Google sign-in app** popup opens.
2. Copy the **Redirect URI** shown in the popup using **Copy**.
3. Click **Open Google Cloud Console →** to open Credentials in Google Cloud.
4. Create or pick a Google Cloud project and enable every API you use: **Gmail**, **Sheets**, **Drive**, **Calendar**, **Contacts**, **Forms**, **Analytics** and **Search Console** (**APIs & Services** → **Library**). A service whose API is not enabled stops working once your app is saved.
5. Open **Google Auth platform** → **Audience**, choose **Internal** (Google Workspace organisations) or **External**, and set Publishing status to **In production** (otherwise Google expires access every 7 days).
6. Open **Google Auth platform** → **Clients** → **Create client** → **Web application**, and paste the Redirect URI under **Authorized redirect URIs**.
7. Copy the **Client ID** and **Client secret**, paste them into the Ohanvi popup, and click **Save app**.

!!! note "Connecting Gmail after saving"
    Saving your Google app here makes it available to the workspace. Connect your Gmail inbox directly from any Gmail step or trigger in a flow — see [Use your own Google app to connect Gmail](use-your-own-google-app.md).

## Set up a Microsoft sign-in app (for Microsoft 365)

1. On the **Microsoft** card, click **Set up** (or **Manage**). The **Microsoft sign-in app** popup opens.
2. Copy the **Redirect URI** shown in the popup using **Copy**.
3. Click **Open Microsoft Entra admin center →** and go to **App registrations** → **New registration**.
4. Under **Supported account types**, choose your work or school directory (or any organizational directory). Personal Microsoft accounts do not work with Teams and Excel.
5. Pick **Web** as the redirect platform and paste the Redirect URI you copied from Ohanvi.
6. Open **Certificates & secrets** → **New client secret**, and copy the secret **Value** (not the Secret ID).
7. Open **API permissions** → **Add a permission** → **Microsoft Graph** → **Delegated permissions**, add the permissions for the Microsoft services you use (you can expand **Required Microsoft Graph permissions** inside the popup for the exact list), and grant admin consent.
8. Paste the **Application (client) ID**, optional **Directory (tenant) ID** (leave blank for `common`, or enter your tenant GUID / `organizations`), and **Client secret** into the Ohanvi popup, then click **Save app**.

## Set up a Zoho CRM sign-in app (for Zoho CRM in flows)

1. On the **Zoho CRM** card, click **Set up** (or **Manage**). The **Zoho CRM sign-in app** popup opens.
2. Read **Pick your own data centre**. Choose the **Data centre** your Zoho account lives in, the domain you see when you log in. A wrong one makes sign-in fail.
3. Copy the **Redirect URI** shown in the popup using **Copy**.
4. Open the **Zoho API Console** for your data centre and choose **Add Client**, then **Server-based Applications**.
5. Paste the Redirect URI into **Authorized Redirect URIs**.
6. Copy the **Client ID** and **Client Secret**, paste them into the Ohanvi popup, and click **Save app**.

Changing the **Data centre** later makes existing connections reconnect. For what you can do once it is saved, see [Use Zoho CRM in flows](../flows/use-zoho-crm-in-flows.md).

## Update or remove an app

- **Keep your existing secret on update**: Ohanvi encrypts and never displays a saved **Client secret** back. When updating an app with the same Client ID, leave **Client secret** blank to keep the existing secret.
- **Remove an app**: Click **Remove app** in the bottom-left of the popup and confirm in the dialog.
    - Removing the **Google** app disconnects **Gmail** in flows until you set up an app again. Other Google accounts connected through your app must be reconnected with Ohanvi's shared app.
    - Removing the **Microsoft** app stops **OneDrive**, **Excel**, **Outlook**, **Teams**, and **Word** connections until an app is saved and reconnected.
    - Removing the **Zoho CRM** app stops Zoho CRM connections, and flows that use them fail until you set up an app again.

## Troubleshooting

| What you see | What it means | What to do |
| --- | --- | --- |
| **Must end with .apps.googleusercontent.com (no spaces)** | The Google Client ID has extra spaces or is incomplete. | Re-copy the full Web Client ID from Google Cloud Console. |
| **Must be a GUID** | The Microsoft Application (client) ID is not a UUID/GUID. | Copy the **Application (client) ID** from the App registration Overview page in Entra. |
| Connection expires after 7 days (Google) | The Google app is still in Testing mode. | Set Publishing status to **In production** under **Google Auth platform** → **Audience**. |
| Error `redirect_uri_mismatch` | The redirect URI in Google Cloud or Entra does not match Ohanvi's. | Use the **Copy** button in the popup and paste the exact URI into your provider's Web redirect URIs. |
| You do not see **Custom Auth** in the sidebar | Your role does not have admin integration access. | Ask a workspace administrator to open **Integrations** → **Security** → **Custom Auth**. |

## Related

- [Use your own Google app to connect Gmail](use-your-own-google-app.md)
- [Connect Google Workspace](connect-google-workspace.md)
- [Connect an app and use it in a flow](../flows/connect-apps-for-flows.md)
- [Use Zoho CRM in flows](../flows/use-zoho-crm-in-flows.md)
