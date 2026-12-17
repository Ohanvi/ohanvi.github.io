---
title: Send mail bills on WhatsApp
description: Start a flow when a mail with a PDF arrives, find the party named in the subject on WhatsApp, send them the PDF once, and get an alert when a run fails.
---

# Send mail bills on WhatsApp

Send the PDF of a mail to the party named in its subject. At the end, a mail such as `B601570 - IDEAL PHARMA` reaches that party's WhatsApp as a document, once, and your team gets an alert when a bill cannot be sent.

## Before you start

- You are an admin and you saved your own Google app in **Custom Auth**. Gmail in flows needs it. See [Custom Auth](../settings/custom-auth.md) and [Use your own Google app to connect Gmail](../settings/use-your-own-google-app.md).
- A Gmail inbox is connected from the trigger of the flow, with read access to the mailbox. See [Use your own Google app to connect Gmail](../settings/use-your-own-google-app.md).
- Your parties are WhatsApp contacts, saved with the same name that the mail subject carries.
- A WhatsApp number is connected, and a template with a **document** header is approved by Meta. See [Connect your WhatsApp number](../whatsapp/connect-whatsapp-number.md).
- The mail subject holds the bill number and the party's name in a fixed shape, for example `B601570 - IDEAL PHARMA`.

## How the flow works

The recipe **Mail with a PDF → WhatsApp** is 7 steps:

| # | Step | What it does |
| --- | --- | --- |
| Trigger | Gmail, **new email** [VERIFY: trigger name in What starts this flow?] | Checked every 5 minutes. One run per new mail in the inbox. |
| 1 | **Only the mails to send** | Stops the run unless the subject matches your pattern. |
| 2 | **Read the bill number and party** | Pulls `billNo` and `party` out of the subject. |
| 3 | **Find the party on WhatsApp** | Finds the one contact with that name. |
| 4 | **Only once per bill** | Lets a bill and party through one time. |
| 5 | **Skip a bill already sent** | Stops the run when step 4 says the bill was sent before. |
| 6 | **Get the PDF from the mail** | Takes the mail's first PDF attachment. |
| 7 | **Send the PDF on WhatsApp** | Sends your template with the PDF as the header document. |

The flow stops with an error, not quietly, when the subject does not fit, the party is not found or is found twice, or the mail has no PDF. That is what lets a failure flow tell someone. See [Get an alert when a flow fails](#get-an-alert-when-a-flow-fails).

Mail from before you chose the inbox, and mail the inbox sends itself, start nothing.

## Steps

### Start from the recipe

1. Create a flow. See [Build an automation flow](build-automation-flow.md#create-the-flow-and-choose-a-trigger).
2. On the blank canvas, click **Add first step…**, then **Start from a recipe**.
3. Click **Mail with a PDF → WhatsApp**. The trigger and 7 steps appear.
4. Fill in the parts below that the recipe leaves blank: the inbox, the subject pattern, the template and the number.

    [SCREENSHOT: the Mail with a PDF → WhatsApp recipe on the canvas with its trigger and 7 steps]

### Choose the inbox and which mails count

1. Click the trigger. Under **Which inbox**, choose your Gmail account. If none is listed, connect it here. See [Use your own Google app to connect Gmail](../settings/use-your-own-google-app.md).
2. Optional: narrow the mails the trigger reads. These options are in the trigger panel:
    - **Search**, for example `has:attachment subject:invoice`.
    - **Sender**, for example `billing@acme.com` or `@stripe.com`.
    - **Read status**, to take only unread mail.
    - **Labels**, to take only mail with a Gmail label.
3. Leave **Simplify output** on. It passes the sender, subject and date, which the recipe needs. Turn it off only to use the body text, the recipients or the labels.
4. **Max emails per poll** limits how many mails one check takes.

### Read the bill number and party

1. Click **Only the mails to send**. Its condition reads `{{trigger.subject}}` **matches regex**. Type a pattern in the empty value box that fits your subjects, for example `^B\d+ - .+$`.
2. Click **Read the bill number and party**. **Text** is `{{trigger.subject}}`.
3. Under **Fields**, give each value a pattern. The part in (brackets) is kept. For `B601570 - IDEAL PHARMA`:
    - `billNo`: `^(B\d+)`
    - `party`: `-\s*(.+)$`
4. Leave **Must find** as `billNo, party`. The step fails when one is missing.

### Find the party on WhatsApp

1. Click **Find the party on WhatsApp**. This is the **Find a WhatsApp contact** step.
2. **Contact name** is `{{2.value[0].party}}`. It takes the party from the step before.
3. Under **If it is not exactly one contact**, keep **Fail the flow**. The recipe sets it. **Carry on (branch on the count)** goes on with no phone, so choose it only if you add a path for it.

The step matches the full name, the first name or the WhatsApp name exactly, in any letter case. It never matches part of a name, because a bill sent to the wrong party cannot be taken back. It finds only the contacts you can see in WhatsApp.

It gives later steps these outputs:

| Output | What it holds |
| --- | --- |
| `{{N.found}}` | `true` when a contact matched |
| `{{N.count}}` | How many contacts matched |
| `{{N.phone}}` | The WhatsApp number, with country code. Empty when more than one contact matched. |
| `{{N.name}}` | The contact's name |
| `{{N.contactId}}` | The contact's ID in Ohanvi |
| `{{N.optedIn}}` | Whether the contact has opted in |

### Send each bill only once

1. Click **Only once per bill**. This is the **Only once** step.
2. **What must happen only once** is `{{2.value[0].billNo}}|{{3.contactId}}`: the bill and the party together.
3. Optional: in **Allow again after (days)**, type a number. Left blank, the same bill never goes again.
4. Click **Skip a bill already sent**. This is a **Continue only if…** step that lets the run on when `{{4.first}}` is `true`.

`{{N.first}}` is `true` the first time and `false` for a repeat. A test run never uses up a key. A run that fails after this step gives the key back, so its retry sends the bill. Keep this step right before the send.

### Send the PDF

1. Click **Get the PDF from the mail**. This is **Download attachment** in the Gmail app. **Mail ID** is `{{trigger.messageId}}`.
2. Leave **Attachment type** as `application/pdf`. The step takes the first PDF of the mail.
3. Leave **Google account (optional)** empty to use your default account.
4. Click **Send the PDF on WhatsApp**. Choose the WhatsApp number it goes from and your approved template. It needs a document header.
5. **To** is `{{3.phone}}`. Under **Header document**, **File** is `{{6.value[0].fileKey}}` and **File name shown** is `{{6.value[0].fileName}}`.
6. Fill in the template's variables. The recipe uses `{{2.value[0].billNo}}` for variable 1 and `{{3.name}}` for variable 2.

    [SCREENSHOT: the Send the PDF on WhatsApp step with To, the header document and the 2 variables]

7. Click **Save**, then **Publish**.

### Get an alert when a flow fails

A failure flow runs when this flow fails. It starts once and tells your team which step failed and why.

1. Create a flow from the recipe **Alert when a flow fails**. It has one step, **Send the alert**.
2. In that step, choose who gets it, the WhatsApp number it goes from and an approved template with 3 variables. The variables are the flow name, the step that failed and the reason. Publish the flow.
3. Open the flow you want to watch, here the bill flow. In its trigger panel, find **If this flow fails**.
4. In **Run this flow**, choose the alert flow. Only published flows are offered.

The alert flow can use `{{trigger.flowName}}`, `{{trigger.failedStepLabel}}`, `{{trigger.failedStep}}` and `{{trigger.error}}`. A failure flow that fails does not start another one. To stop it, click **Don't run a flow**.

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **No WhatsApp contact is named 'IDEAL PHARMA'.** | No contact has exactly that name, or you cannot see it in WhatsApp. | Fix the contact's name, or the pattern that reads the party. Run the bill again from **Test and fix runs**. |
| **More than one WhatsApp contact is named 'IDEAL PHARMA'; the name must match exactly one.** | Two contacts share the name. | Rename one of them. |
| The run stops at **Skip a bill already sent** | The bill was sent before. | This is on purpose. To send it again, wait for **Allow again after (days)**, or change the bill's key. |
| The run fails at **Read the bill number and party** | The subject does not fit your patterns. | Open the run, read the subject, and change the patterns. |
| The run fails at **Get the PDF from the mail** | The mail has no PDF attachment. | Ask the sender for a PDF. The run fails on purpose so your alert flow tells you. |
| No run starts for a mail | The mail came before you chose the inbox, the inbox sent it, or it does not match your **Search**, **Sender**, **Read status** or **Labels**. | Check the trigger options. Gmail is checked every 5 minutes. |
| The inbox shows **Connect again** | Google expired the access. This happens every 7 days when your Google app is in **Testing**. | Set your Google app to **In production**, then connect the inbox again. See [Use your own Google app to connect Gmail](../settings/use-your-own-google-app.md#reconnect-after-7-days). |

## Related

- [Read a PDF in a flow](read-a-pdf.md)
- [Send Drive files on WhatsApp](send-drive-files-on-whatsapp.md)
- [Handle a failed step](choose-what-happens-when-a-step-fails.md)
- [Custom Auth](../settings/custom-auth.md)
- [Build an automation flow](build-automation-flow.md)
