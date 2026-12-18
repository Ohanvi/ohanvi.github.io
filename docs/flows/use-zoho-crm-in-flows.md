---
title: Use Zoho CRM in flows
description: Connect Zoho CRM with your own Zoho app on your data centre, then create, find and update records, add notes, convert leads and start a flow when a record is created or changed.
---

# Use Zoho CRM in flows

Flows can read and write your Zoho CRM. Create or update a lead, contact, deal or account, find one, add a note, convert a lead, and start a flow when a record is created or changed. At the end, a sheet row or a WhatsApp message can leave a record in Zoho CRM.

Zoho CRM signs in through **your own Zoho app**, set up once in **Custom Auth**. Everyone then connects their account with one click.

## Before you start

- An admin of your organisation sets up your Zoho app once. See [Set up your Zoho CRM app](#set-up-your-zoho-crm-app). Until then, connecting a Zoho CRM step shows **Set up your Zoho CRM app before signing in.**
- You know which Zoho data centre your account lives in. It is the web address you see when you log in to Zoho, for example `zoho.in`.
- Your role can create and change flows. See [Understand flows and the Flows list](flows-overview-and-list.md).

## Set up your Zoho CRM app

An admin does this once.

1. Open **Custom Auth**. See [Custom Auth](../settings/custom-auth.md#open-custom-auth).
2. On the **Zoho CRM** card, click **Set up**. The **Zoho CRM sign-in app** window opens.
3. Read the warning **Pick your own data centre**. Choose the data centre your Zoho account lives in. A wrong one makes sign-in fail.
4. Under **Redirect URI to paste into Zoho**, click **Copy**.
5. Open the **Zoho API Console** [VERIFY: the button's exact label] and follow **Set it up in Zoho API Console**:
    - Open the Zoho API Console for your data centre and choose **Add Client**.
    - Pick **Server-based Applications**.
    - Paste the Redirect URI into **Authorized Redirect URIs**.
    - Copy the **Client ID** and **Client Secret**.
6. Back in Ohanvi, paste the **Client ID** and **Client secret**, choose the **Data centre**, and click **Save app**.

    [SCREENSHOT: the Zoho CRM sign-in app window with Data centre, Client ID and Client secret (TODO)]

The data centres you can choose are United States (.com), India (.in), Europe (.eu), Australia (.com.au), Japan (.jp), Canada (.zohocloud.ca), Saudi Arabia (.sa), United Kingdom (.uk) and China (.com.cn).

!!! warning "Changing the data centre"
    Changing the **Data centre** later makes existing connections reconnect.

For removing or updating the app, see [Custom Auth](../settings/custom-auth.md#update-or-remove-an-app).

## Connect your Zoho CRM account

1. Open the flow in the builder. See [Build an automation flow](build-automation-flow.md).
2. Click **+**, open **Apps**, and click **Zoho CRM**. See [Add an app step](add-an-app-step.md).
3. Click **Connect Zoho CRM**. Zoho opens in a new window.
4. Choose your Zoho account and approve access.

Ohanvi asks for the Zoho scope `ZohoCRM.modules.ALL`, so flows can read and write records in every module. Ohanvi keeps the API address Zoho gives for your account, so calls go to your own data centre.

## The steps

Every step has a **Module** choice: **Leads**, **Contacts**, **Deals** or **Accounts**. The default is **Leads**. In later steps, `N` in `{{N.value[0].field}}` is the step's number in its lane. A Zoho step's result is stored as a list, so its fields read `{{N.value[0].x}}`.

| Step | Group | What it does |
| --- | --- | --- |
| **Create or update record** | Records | Creates the record, or updates the one that matches. |
| **Find record** | Records | Searches one module by email, phone or a word. |
| **Update record** | Records | Changes fields on one record by its Zoho id. |
| **Add note** | Notes | Adds a note to a record. |
| **Convert lead** | Leads | Turns a lead into a contact and an account. |
| **Convert lead with deal** | Leads | Turns a lead into a contact, an account and a new deal. |
| **Record created or changed** | Records | Trigger. Starts a flow for each new or edited record. |

### Create or update record

1. Add **Create or update record** and choose the **Module**.
2. In **Fields**, type the record as JSON. For example:

```
{"Last_Name":"{{trigger.name}}","Email":"{{trigger.email}}","Company":"Acme"}
```

3. In **Match existing by**, keep `["Email"]`, or list other Zoho field names used to find an existing record.

Leads need `Last_Name` and `Company`. Without a value in the **Match existing by** fields, a new record is made every time.

Outputs: `{{N.value[0].details.id}}` is the record's Zoho id. `{{N.value[0].code}}` is `SUCCESS` when it worked.

### Find record

1. Add **Find record** and choose the **Module**.
2. Fill in exactly one of **Email**, **Phone** or **Any word**. **Any word** matches a name, a company or any text field.
3. **Most results** is how many records to return, up to 200. The default is 10.

Fields read as `{{N.value[0].Email}}`, `{{N.value[0].id}}`, `{{N.value[0].Last_Name}}` and so on.

When Zoho finds nothing, the step returns an **empty result**, not an error. Add a branch after it to handle "not found".

### Update record

1. Add **Update record** and choose the **Module**.
2. In **Record ID**, map the id, for example `{{2.value[0].id}}` from a **Find record** step.
3. In **Fields to change**, type JSON, for example `{"Lead_Status":"Contacted"}`.

### Add note

1. Add **Add note** and choose the **Module**.
2. In **Record ID**, map the record's id. Type a **Title** if you like.
3. In **Note**, type the text. Zoho allows up to 32,000 characters and refuses longer ones.

!!! warning "A retry adds a second note"
    This step is not safe to retry. Do not set **Handle a failed step** to retry it. See [Handle a failed step](choose-what-happens-when-a-step-fails.md).

### Convert lead and Convert lead with deal

1. Add **Convert lead** or **Convert lead with deal**.
2. In **Lead ID**, map the lead's Zoho id.
3. For **Convert lead with deal**, fill **Deal** as JSON, for example:

```
{"Deal_Name":"Acme order","Stage":"Qualification","Closing_Date":"2027-01-31"}
```

Zoho creates a contact and an account, and with a deal, a deal too. The new ids are in `{{N.value[0].details.Contacts}}`, `{{N.value[0].details.Accounts}}` and, with a deal, `{{N.value[0].details.Deals}}`.

!!! warning "A converted lead cannot be converted again"
    Both steps are not safe to retry. Add a condition before them so a lead is converted once.

### Start a flow when a record is created or changed

1. Click the trigger and open **What starts this flow?**. See [Start a flow from an app event](start-a-flow-from-an-app-event.md).
2. Under **Zoho CRM**, choose **Record created or changed**.
3. Choose the **Module** and the connected account.

Ohanvi checks Zoho **every minute**. It reads the 200 most recently modified records of the module and starts the flow once for each one created or edited. The trigger gives `id`, `Email`, `Phone`, `First_Name`, `Last_Name`, `Company` and `Modified_Time`. Zoho does not send instant notifications.

## Example: a sheet row becomes a Zoho lead

1. Start the flow when a row is added to a sheet. See [Answer from a Google Sheet](answer-from-a-google-sheet.md#start-a-flow-from-a-new-sheet-row).
2. Add **Create or update record** with **Module** **Leads** and **Fields** `{"Last_Name":"{{trigger.row.Name}}","Email":"{{trigger.row.Email}}","Company":"{{trigger.row.Company}}"}`.
3. Add **Add note** with **Record ID** `{{2.value[0].details.id}}` and the row's message as the **Note**.
4. Save and publish.

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **Set up your Zoho CRM app before signing in.** | No admin has saved a Zoho app. | Ask an admin to follow [Set up your Zoho CRM app](#set-up-your-zoho-crm-app). |
| Zoho's sign-in page fails or says the client is not found | The **Data centre** does not match your Zoho account. | Open the app in **Custom Auth**, choose the right **Data centre** and save. Then reconnect. |
| **Your own app credentials for Zoho CRM were rejected, so reconnecting will not help; update them in your app settings.** | The Client ID or Client secret is wrong or was deleted in Zoho. | Open **Custom Auth** → **Zoho CRM** → **Manage**, paste the current values and save. |
| **This connection was made with a different app than the one set up now. Reconnect it.** | The app or its data centre was changed after the account connected. | Click **Connect Zoho CRM** again in the step. |
| A flow made a new lead every time | **Match existing by** is empty, or the matched field has no value. | Keep `["Email"]` and map an email. |
| **Find record** gives nothing | Zoho found no match. | Check the value. Branch on an empty result. |
| A **Record created or changed** flow starts late | Zoho is checked every minute. | No fix needed. |

## Related

- [Custom Auth](../settings/custom-auth.md)
- [Add an app step to a flow](add-an-app-step.md)
- [Start a flow from an app event](start-a-flow-from-an-app-event.md)
- [Connect an app and use it in a flow](connect-apps-for-flows.md)
