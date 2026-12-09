---
title: Connect an app and use it in a flow
description: Add a connection to a connector app, test it, and call the app's operations from a flow step or start a flow from its records or webhooks.
---

# Connect an app and use it in a flow

Connect an outside app, such as a store or a CRM, through the connector catalog and use it in your flows. At the end, you have a tested connection and a flow step that calls one of the app's operations as that connection.

## Before you start

- You can see **Connectors** in the **Connect** panel. This screen is for admins by default. If you do not see it, ask your admin.
- To connect an app while you build a flow, you can do it from the step instead. See [Add an app step to a flow](add-an-app-step.md#choose-the-account).
- You have the app's credentials, for example an API key, or you can sign in to the app to approve access.
- The app is listed in the catalog. Apps built into Ohanvi, such as your store, WhatsApp and Google Workspace, are connected on their own screens and do not need the catalog. For Google apps, see "Connect a Google app" below.

## How connectors work

- A **connector** (an app in the catalog) describes an outside app and its **operations**, such as "find a customer" or "create an order".
- A **connection** holds your account's credentials for that app. Credentials are stored encrypted.
- A flow step picks an operation and the connection it signs in with. Published flows stay on the operation version they were built with, so a catalog change does not alter them.

## Steps

### Connect a Google app

Google Sheets, Google Calendar, Google Meet, Google Forms and Google Contacts are built into Ohanvi, so they do not go through the connector catalog.

1. Open **Connect** in the left rail, then select **Google Workspace** under **Connectors**.
2. Read each card. **In flows** says what the app can do in a flow, for example **Add a row · Read rows · Create a spreadsheet** for Google Sheets. A card shows **Not connected** until you sign in.

    ![Google Workspace with the Google Sheets, Calendar, Meet, Forms and Contacts cards](../assets/screenshots/flows-connect-1-google-workspace.png)

3. Click the button on the card you need, for example **Connect Google Sheets**. The **Sign in with Google** window opens.
4. Choose your Google account and allow access. Each app asks only for its own access.

    ![Sign in with Google window, Choose an account to continue to Ohanvi](../assets/screenshots/flows-connect-2-google-signin.png)

The connected account then shows under **Google accounts**. To grant several apps at once, use **Connect Google**.

Ohanvi opens only the spreadsheets and forms you choose for it with **Choose from Google Drive**, and the spreadsheets it creates. For every option, including disconnecting, see [Connect Google Workspace](../settings/connect-google-workspace.md).

### Open the connector catalog

1. Open **Connect** in the left rail, then select **Connectors** under **Connectors**. The **Connectors** screen opens.
2. Type in **Search connectors**, or filter by lifecycle (**Published**, **Draft**, **Deprecated**) and scope (**Shared catalog**, **Private connector**).
3. On the app's card, click **Manage**. The app opens with the tabs **Overview**, **Operations**, **Connections** and, when the app has them, **Webhooks**.

### Add a connection

1. Open the **Connections** tab.
2. Click **Add connection**. The **Connect** window opens with the app's name.
3. In **Label**, type a name that tells this account apart, for example `Main store`. The label must be unique for the app.
4. Fill in any fields the app asks for, such as a shop address. Required fields are marked.
5. In **Credentials (JSON)**, paste the key in the format shown, for example `{"apiKey": "…"}`. For apps that sign in with OAuth, leave it blank.
6. In **Who can build on this**, choose **Only me**, **Everyone in this organisation** or **A specific role**. For a role, type it in **Role**.
7. Click **Connect**. The message **Connection saved.** appears and the connection is listed.

### Connect a Microsoft 365 app

OneDrive, Excel, Outlook, Teams and Word sign in with **your own Microsoft app**, so each company uses its own Client ID and secret. Ohanvi has no shared Microsoft app.

1. In a flow step, pick a Microsoft app and click **Connect**. If your company has not set up its Microsoft app yet, the step asks for the Client ID, the secret and the directory. Only an admin can save them.
2. Click **Connect account** and sign in with a Microsoft account. Excel and Teams need a work or school account. Teams also needs an admin to approve it for the company.
3. If sign-in fails, the message names the cause, for example an expired secret or a missing admin approval.

For the Microsoft side of the set-up, see [Use your own Microsoft app](../settings/use-your-own-microsoft-app.md). For what each app can do in a flow, see [Use Microsoft 365 apps in flows](use-microsoft-365-apps-in-flows.md).

### Sign in to an OAuth app

1. On the connection's row, click **Connect account**. The app's consent screen opens in a new window.
2. Sign in to the app and approve access there.
3. Return to Ohanvi. In the **Approve in the other window** message, click **Done**.
4. Check the message. **Connected.** means the app sent its token.

The consent link expires after 15 minutes. If it expires, click **Connect account** again.

### Test the connection

1. On the connection's row, click **Test connection**.
2. Read the message. **Looks good.** means the app accepted the credentials. The row shows **Last tested** with the time.

To try one operation for real, open the **Operations** tab and click the play icon, tooltip **Test run**, on the operation. Choose a **Connection**, type the **Input (JSON)**, and click **Run**. The **Test result** window shows the HTTP status and the response.

!!! warning "A test run is a real call"
    Test runs call the app for real. An operation marked **Not retry-safe — a retry would duplicate its effect** creates a real record each time you run it.

### Use an operation in a flow step

1. Open the flow in the builder. See [Build an automation flow](build-automation-flow.md).
2. Click **+** after a step. In the **Add a step after** panel, scroll to **Apps** and click the app.
3. Click the action. The step opens in the **Step** panel.
4. Under **1 · Account**, choose the account in **Account**.
5. Under **2 · What to send**, fill in the fields.
6. Click **Save**, then **Publish**.

For every option, including connecting from the step, see [Add an app step to a flow](add-an-app-step.md).

### Start a flow from an app

1. Click the trigger at the start of the canvas, then click the box that reads **Change**.
2. In **What starts this flow?**, click an event under the app's name, for example **New or updated order** under **Shopify**.
3. Under **1 · Account**, choose the account in **Listens to**.

Ohanvi checks some apps on a timer and hears from others at once. See [Start a flow from an app event](start-a-flow-from-an-app-event.md).

### Fix or remove a connection

1. If a row shows **needs re-auth** or **error**, read the note under it.
2. Click **Reconnect** to refresh the token, or **Connect account** to approve access again.
3. To change the label or credentials, open the row's **More** menu and click **Edit**.
4. To stop using it, click **Revoke** (clears the credentials) or **Delete** (removes the connection).

!!! warning "Flows using the connection stop working"
    After **Revoke** or **Delete**, steps that sign in with this connection fail, and webhooks registered on it stop. Past run history is kept.

## Video walkthrough

[VIDEO]

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| Step panel says **No … account connected yet.** | The app has no connection you can use. | Click **Connect** followed by the app's name in the step, or add a connection here. |
| **Connector apps couldn't be loaded right now, so only Ohanvi's own actions are listed. Reopen the flow to try again.** | The catalog did not load. | Close the flow and open it again. |
| **No token arrived yet. If you approved, press Connect account again…** | You did not finish approving, or the link expired. | Click **Connect account** again and approve within 15 minutes. |
| **The provider rejected the stored credential. Use Connect account to consent again.** | The key or token expired or was revoked in the app. | Click **Connect account**, or **Edit** and paste a new key. |
| **You cannot publish a flow that uses a connection you do not have access to.** | The step signs in with a connection shared only with someone else. | Pick your own connection in **Account**, or ask the owner to share it. |
| **The connection this step uses no longer exists.** | The connection was deleted. | Choose another connection in **Account**, then publish. |

## Related

- [Build an automation flow](build-automation-flow.md)
- [Add an app step to a flow](add-an-app-step.md)
- [Start a flow from an app event](start-a-flow-from-an-app-event.md)
- [Test a flow and fix failed runs](test-and-monitor-flows.md)
- [Understand flows and the Flows list](flows-overview-and-list.md)
- [Use Microsoft 365 apps in flows](use-microsoft-365-apps-in-flows.md)
- [Choose your own or Ohanvi's managed services](../settings/choose-connectors.md)
