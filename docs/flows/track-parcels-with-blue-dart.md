---
title: Track parcels with Blue Dart
description: Connect your own Blue Dart account, follow the dockets you book with Blue Dart in Store → Shipping, and message the party from a flow when a docket moves.
---

# Track parcels with Blue Dart

Follow the Blue Dart dockets you book yourself, for example the ones typed into a dispatch sheet. At the end, each docket shows in **Store → Shipping → Tracked dockets**, and a flow messages the party when it is out for delivery, delivered or fails.

## Before you start

- You have a Blue Dart account with API access. Your Blue Dart account manager gives you the **Login ID** and the tracking licence key.
- You have an app on developer.dhl.com with the Blue Dart APIs. Its page shows the API key (Client ID) and the API secret.
- You are a manager. Other roles can see delivery partners but not connect them.
- For the sheet flow: a Google account is connected with Google Sheets allowed. See [Connect Google Workspace](../settings/connect-google-workspace.md).
- For WhatsApp updates: your WhatsApp templates for out for delivery, delivered and delivery failed are approved by Meta.
- [VERIFY: the Blue Dart card shows under Delivery Partners on app.ohanvi.com. At release/28-11-26 it is switched off on production.]

## How Blue Dart tracking works

- Blue Dart is **Tracking only**. Ohanvi follows dockets you booked with Blue Dart. It does not book Blue Dart parcels from **Store → Shipping**.
- A flow's **Track a parcel** step adds a docket. The same docket added again stays one parcel.
- Blue Dart does not send updates. Ohanvi checks your dockets every two hours. **Update tracking** checks them now.
- Ohanvi sends the party nothing for a docket. Your own flow sends the messages, from the trigger **A parcel's status changes**.
- If Blue Dart still does not know a docket 3 days after it was added, tracking stops. The docket shows **Not found at the courier**.

## Steps

### Connect Blue Dart

1. Click your initials in the bottom-left corner, then click **Settings**.
2. In the left list, under **Workspace**, select **Integrations**.
3. Under **Connectors**, click **Delivery Partners**. The **Delivery Partners** page opens.
4. On the **Blue Dart** card, click **Connect Blue Dart**. The card shows **Not connected** and **Tracking only** until then.
5. Read the 3 numbered instructions. Click **Open Blue Dart** to open developer.dhl.com.
6. Fill in **Client ID (API key)**, **Client secret (API secret)**, **Login ID** and **Tracking licence key**.
7. Click **Check and connect**. The button reads **Checking with Blue Dart…** while Ohanvi tries your keys with Blue Dart.

    [SCREENSHOT: the Blue Dart card open on Delivery Partners, with the 4 fields and Check and connect]

The message **Blue Dart connected. Its dockets are tracked every two hours.** appears. The card shows **Connected** and **Account** followed by your Login ID.

If Blue Dart refuses a value, **Blue Dart did not connect** appears in the card with Blue Dart's reason. Fix the field and click **Check and connect** again.

You can also connect Blue Dart from a flow step. See [Add an app step to a flow](add-an-app-step.md#connect-a-delivery-partner-shiprocket-or-blue-dart).

### Add the ready-made tracking flows

1. On the connected **Blue Dart** card, under **Used by**, click **Set up tracking flows**.
2. The message **2 tracking flow drafts added in Flows. Open Flows to choose your sheet and WhatsApp templates, then publish.** appears. Click **Open Flows**.
3. Two drafts are in your Flows list:
    - **Dispatch sheet → track parcel**: a new sheet row adds its docket and writes **Status** and **Tracking Link** back to the row.
    - **Parcel status → update sheet & WhatsApp**: a docket's move updates its row and sends your template.
4. Finish both drafts as in the next two parts, then publish them.

Clicking **Set up tracking flows** again adds nothing new. The message says the flows are already in Flows.

The drafts read these column headers in your sheet: `Docket`, `Invoice`, `Party`, `Status`, `Tracking Link` and `Last Scan`. Add them, or change the fields in the steps to your own headers.

### Track dockets from a sheet

1. Open **Dispatch sheet → track parcel** in the builder.
2. Click the trigger. Choose the Google account, then click **Choose from Google Drive** and pick the dispatch sheet. See [Answer from a Google Sheet](answer-from-a-google-sheet.md#start-a-flow-from-a-new-sheet-row).
3. Choose the **Tab**. In **Column that is different on every row**, choose `Docket`.
4. Choose the **Phone number column**, the column with the party's mobile number.
5. Click the **Track a parcel** step. Check that **Docket (AWB) number** reads `{{trigger.row.Docket}}`. See [The Track a parcel step](#the-track-a-parcel-step).
6. Click **Save**, then **Publish**.

Each new row with a docket now shows in **Tracked dockets**. Its row gets the status and the tracking link.

### Message the party when a docket moves

1. Open **Parcel status → update sheet & WhatsApp** in the builder. Its trigger is **A parcel's status changes**, under **Store** in **What starts this flow?**.
2. Keep the first step, **Only dockets you track from the sheet**. It checks that `{{trigger.sourceType}}` is `EXTERNAL`.
3. Click **Update the dispatch sheet row** and pick the same spreadsheet and tab. It finds the row by the `Docket` column.
4. In each of the 3 send steps, choose your approved WhatsApp template and its language:
    - **Send out-for-delivery template**: variables 1–3 are the party name, the docket and the tracking link.
    - **Send delivered template**: variables 1–2 are the party name and the docket.
    - **Send delivery-failed template**: variables 1–3 are the party name, the docket and the last scan.
5. Click **Save**, then **Publish**.

    [SCREENSHOT: the Parcel status → update sheet & WhatsApp flow with the Which parcel status? split and its 3 send steps]

!!! warning "Keep the first step"
    **A parcel's status changes** also starts for parcels of your Store orders. Those customers already get Ohanvi's own shipping messages. Without the first step, they get each update twice.

### Read tracked dockets

1. In the left menu, open **Store** → **Shipping**.
2. Click the **Tracked dockets** tab. It appears once a flow has added a docket, with the count beside it.
3. Read each row:
    - Your reference and the party's name, with **Blue Dart** under them.
    - The docket number. Click it to copy it.
    - The status, with Blue Dart's last scan under it.
    - What is next, for example **Arrives** followed by a day, or **Waiting for the first scan**.
4. Click **Track** to open the docket on Blue Dart's tracking page.
5. Click **Update tracking** to check every docket now. The message says **Tracking is up to date.** or how many parcels moved on.

A docket has no **Cancel**. Cancel, re-deliver or return it with Blue Dart. After a failed delivery, the row says **Ask Blue Dart to deliver it again or return it.**

### Disconnect Blue Dart

1. On the **Blue Dart** card, click **Disconnect**.
2. Read **Disconnect Blue Dart?**. Tracked dockets stop updating, and flows using Blue Dart stop working. The dockets stay in **Store → Shipping**.
3. Click **Disconnect**.

## What the statuses mean

| Status | What it means |
| --- | --- |
| **Ready for pickup** | The docket is added. Blue Dart has not scanned it yet. |
| **Picked up** | Blue Dart has the parcel. |
| **In transit** | The parcel is on its way. |
| **Out for delivery** | The parcel is out for delivery. |
| **Delivered** | Blue Dart delivered it. Tracking stops. |
| **Delivery failed** | A delivery attempt failed. Blue Dart tries again or sends it back. |
| **Returning to you** | Blue Dart is sending it back. |
| **Not found at the courier** | Blue Dart did not know the docket for 3 days. Tracking stopped. |

## The Track a parcel step

Find it in the **Add a step after** panel under **Apps** → **Store**. It is offered in automations, not in WhatsApp chatbots.

| Field | What to put |
| --- | --- |
| **Docket (AWB) number** | Required. The docket, for example `{{trigger.row.Docket}}`. Spaces are removed. |
| **Courier** | `Blue Dart`. Leave it empty when Blue Dart is your only connected delivery partner. |
| **Your reference** | Optional. An invoice or order number, for example `{{trigger.row.Invoice}}`. |
| **Party phone** | Optional. The party's mobile number. A 10-digit number gets `91` in front. |
| **Party name** | Optional. The party's name, for example `{{trigger.row.Party}}`. |

The step checks Blue Dart once when it runs, so its outputs show where the docket is now. A retry of the step does not add the docket twice.

`N` is the step's number in its path. It can differ from the number on its card, so pick values with the braces icon.

| Output | What it holds |
| --- | --- |
| `{{N.state}}` | The status code, for example `IN_TRANSIT` or `NOT_FOUND` |
| `{{N.stateLabel}}` | The status in words, for example `In transit` |
| `{{N.statusLabel}}` | Blue Dart's own status text |
| `{{N.lastScan}}` | The last scan and its place |
| `{{N.at}}` | When the last scan happened |
| `{{N.trackingUrl}}` | The docket's Blue Dart tracking page |
| `{{N.awb}}` | The docket number as saved, without spaces and in capitals |
| `{{N.carrier}}` | `Blue Dart` |
| `{{N.reference}}` | Your reference |
| `{{N.shipmentId}}` | The parcel's ID in Ohanvi |
| `{{N.created}}` | `true` when this run added the docket, `false` when it was already tracked |
| `{{N.problem}}` | Why tracking stopped, for example for a docket not found |

The trigger **A parcel's status changes** gives later steps `{{trigger.awb}}`, `{{trigger.carrier}}`, `{{trigger.state}}`, `{{trigger.stateLabel}}`, `{{trigger.previousState}}`, `{{trigger.statusLabel}}`, `{{trigger.lastScan}}`, `{{trigger.at}}`, `{{trigger.trackingUrl}}`, `{{trigger.reference}}`, `{{trigger.phone}}`, `{{trigger.partyName}}`, `{{trigger.shipmentId}}` and `{{trigger.sourceType}}`.

To read a docket's scans once without adding it to **Tracked dockets**, use **Apps** → **Blue Dart** → **Track dockets**. [VERIFY: Blue Dart row and Track dockets show under Apps]

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **Blue Dart did not accept this Client ID and Client secret (Blue Dart says: …).** | The API key or API secret is wrong. | Copy both again from your app on developer.dhl.com. |
| **Blue Dart did not accept this Login ID and tracking licence key (Blue Dart says: …).** | The Login ID or the licence key is wrong. | Check both with your Blue Dart account manager. |
| The card shows **Connect again** and **Blue Dart stopped accepting Ohanvi** | Blue Dart refused the tracking call, for example after the licence key changed. | Click **Connect again** and enter the current values. |
| **Connect Blue Dart in Integrations → Delivery partners first.** | The **Track a parcel** step ran with Blue Dart not connected. | Connect Blue Dart, then run the flow again. |
| **Say which courier this docket is with: …** | More than one delivery partner is connected and **Courier** is empty. | Type `Blue Dart` in **Courier**. |
| A docket shows **Not found at the courier** | Blue Dart did not know the number for 3 days. | Check the number. Add it again with **Track a parcel** to restart tracking. |

## Related

- [Add an app step to a flow](add-an-app-step.md)
- [Answer from a Google Sheet](answer-from-a-google-sheet.md)
- [Build an automation flow](build-automation-flow.md)
- [Automate store messages](store-journeys.md)
