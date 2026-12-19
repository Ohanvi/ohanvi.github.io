---
title: Use HubSpot steps in flows
description: Find or save a HubSpot contact, create a deal, move it to a stage and add a note from a flow. Connect HubSpot with your own private-app token.
---

# Use HubSpot steps in flows

Flows can work with your HubSpot CRM. Find a contact by email, create or update one, create a deal, move a deal to another stage, and add a note. At the end, a form fill or a WhatsApp chat can leave a contact, a deal and a note in HubSpot.

## Before you start

- You have a HubSpot account and can create a private app in it.
- HubSpot is connected to Ohanvi. See [Connect HubSpot](#connect-hubspot). Until then, a step stops with **HubSpot is not connected for this organisation.**
- Your role can create and change flows. See [Understand flows and the Flows list](flows-overview-and-list.md).
- The flow is an automation or a store journey.
- The HubSpot steps are in the **Add a step after** panel under **Store**. Search for `hubspot` to find them.

## Connect HubSpot

There are two ways. This page covers the second.

- **Connect HubSpot** signs in with Ohanvi's HubSpot app and syncs contacts and deals both ways.
- **Use your own HubSpot token** connects with a private-app token from your own HubSpot. Flows work. **Contacts and deals do not sync, and HubSpot sends Ohanvi no webhooks.**

### Connect with your own private-app token

1. Click your initials in the bottom-left corner, then click **Settings**.
2. In the left list, under **Workspace**, select **Integrations**.
3. Under **Connectors**, click **HubSpot**.
4. Click **Use your own HubSpot token**. A window opens.
5. In HubSpot, open **Settings** → **Integrations** → **Legacy Apps** (or **Private Apps**). Create a private app and give it the scopes you need. See [Scopes the steps need](#scopes-the-steps-need).
6. Copy the app's access token. Paste it into **Private-app token** in Ohanvi.
7. Click **Connect**.

    [SCREENSHOT: the Use your own HubSpot token window with the Private-app token field (TODO)]

Ohanvi checks the token with HubSpot before it saves anything. The message **HubSpot connected with your private-app token.** appears. The page shows **Connected with a private-app token**, with **Flows work. Contacts and deals do not sync with a private-app token.**

If HubSpot refuses the token, the field shows **HubSpot refused this token:** followed by HubSpot's own reason, for example a bad token or a missing scope. Fix it and click **Connect** again.

The window clears the token when it closes. If **Use your own HubSpot token** is greyed out, your role cannot connect integrations. [VERIFY: which roles can connect HubSpot]

!!! note "No sync with a token"
    The **Sync** section, **Sync now** and the WhatsApp and email activity settings are not shown for a token connection. Use the **Connect HubSpot** sign-in if you want contacts and deals to sync.

### Scopes the steps need

| Step | Scope HubSpot must allow |
| --- | --- |
| **Create or update a HubSpot contact** | `crm.objects.contacts.write` |
| **Create a HubSpot deal** | `crm.objects.deals.write` |
| **Move a HubSpot deal to a stage** | `crm.objects.deals.write` |
| **Add a HubSpot note** | `crm.objects.contacts.write` when you give a contact, `crm.objects.deals.write` when you give a deal |
| **Find a HubSpot contact** | A scope to read contacts, `crm.objects.contacts.read` [VERIFY: the code does not check a read scope] |

Ohanvi cannot read the scopes of a token you paste in. If one is missing, HubSpot refuses the step and names the scope.

## The steps

| Step | What it does |
| --- | --- |
| **Find a HubSpot contact** | Finds the contact with an email. |
| **Create or update a HubSpot contact** | Creates the contact, or updates the one with that email. |
| **Create a HubSpot deal** | Creates a deal, optionally linked to a contact. |
| **Move a HubSpot deal to a stage** | Moves an existing deal to another stage. |
| **Add a HubSpot note** | Adds a note to a contact, a deal, or both. |

In later steps, `N` in `{{N.field}}` is the step's number in its lane.

### Find a HubSpot contact

1. Add **Find a HubSpot contact**.
2. In **Email**, type or map the email, for example `{{trigger.email}}`.

Finding changes nothing, so a retry is safe. An email HubSpot does not know gives `found` as `false`, not an error.

| Output | What it holds |
| --- | --- |
| `{{N.found}}` | `true` or `false` |
| `{{N.contactId}}` | The contact's HubSpot id |
| `{{N.email}}`, `{{N.firstName}}`, `{{N.lastName}}`, `{{N.phone}}` | The contact's details |
| `{{N.lifecycleStage}}` | Their lifecycle stage, for example `lead` |

When nothing is found, every field is blank.

### Create or update a HubSpot contact

1. Add **Create or update a HubSpot contact**.
2. Fill in **Email** (required), **First name**, **Last name** and **Phone**.

If a contact with that email exists, it is updated. If not, one is created. Running the step twice leaves one contact. Only the fields you fill are sent, so a blank **Last name** never wipes an existing one.

| Output | What it holds |
| --- | --- |
| `{{N.created}}` | `true` when this run made a new contact |
| `{{N.contactId}}` | The contact's HubSpot id |
| `{{N.email}}` | Their email |

### Create a HubSpot deal

1. Add **Create a HubSpot deal**.
2. Fill in:
    - **Deal name**, required.
    - **Amount**, a number of zero or more, for example `5000`.
    - **Contact id (optional)**, for example `{{2.contactId}}` from a contact step. The deal is linked to that contact.
    - **Pipeline id (optional)** and **Stage id (optional)**.

!!! warning "Use HubSpot's stage id, not its name"
    **Stage id** is HubSpot's internal id, for example `appointmentscheduled` or `closedwon`. The label you see in HubSpot does not work.

| Output | What it holds |
| --- | --- |
| `{{N.dealId}}` | The deal's HubSpot id |
| `{{N.dealName}}` | The deal name |
| `{{N.pipelineId}}`, `{{N.stageId}}` | The ones you gave. Blank if you gave none. |

### Move a HubSpot deal to a stage

1. Add **Move a HubSpot deal to a stage**.
2. Fill in **Deal id** (for example `{{2.dealId}}`) and **Stage id**, both required.

Nothing else on the deal changes. Running it twice leaves the same stage. Outputs: `{{N.dealId}}` and `{{N.stageId}}`.

### Add a HubSpot note

1. Add **Add a HubSpot note**.
2. Type the **Note** (required, up to 65,536 characters).
3. Fill in **Contact id**, **Deal id**, or both. A note with neither stops with **Map a contact or a deal to attach the note to.**

The note is plain text. Characters such as `<` and `&` show as typed. Output: `{{N.noteId}}`.

!!! note "Each run adds a note"
    Running the step again adds another note. Unlike the other steps, its help text does not promise a retry is safe.

## Example: a new lead becomes a contact, deal and note

1. Start the flow from a trigger that gives an email, such as a form or a sheet row.
2. Add **Create or update a HubSpot contact** with **Email** `{{trigger.email}}`.
3. Add **Create a HubSpot deal**. Set **Deal name** to the lead's name, and **Contact id** to `{{2.contactId}}`.
4. Add **Add a HubSpot note** with **Contact id** `{{2.contactId}}` and the lead's message.
5. Save and publish.

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **HubSpot is not connected for this organisation.** | No active HubSpot connection. | Connect HubSpot, then run the flow again. |
| **HubSpot was connected without the permission '…'. Reconnect HubSpot and accept it.** | The sign-in connection lacks a scope the step needs. | Click **Reconnect HubSpot** and approve the permission. |
| **HubSpot refused this token:** … | HubSpot did not accept the token you pasted. | Copy the token again, and check its scopes in HubSpot. |
| **Map the contact's email.**, **Map the deal.** or **Map the stage id.** | The field is empty, or still holds an unfilled `{{…}}`. | Map the field to a value an earlier step gives. |
| **Amount must be a number of zero or more.** | **Amount** has text or a negative number. | Use a plain number. |
| The deal does not move | **Stage id** is the stage's label. | Use HubSpot's internal stage id. |
| Contacts and deals from HubSpot do not appear in Ohanvi | HubSpot is connected with a private-app token. | Connect with **Connect HubSpot** to sync. |

## Related

- [Use WooCommerce steps in flows](use-woocommerce-steps-in-flows.md)
- [Add an app step to a flow](add-an-app-step.md)
- [Build an automation flow](build-automation-flow.md)
- [Connect an app and use it in a flow](connect-apps-for-flows.md)
