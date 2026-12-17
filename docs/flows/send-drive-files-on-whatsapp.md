---
title: Send Drive files on WhatsApp
description: Start a flow when a PDF lands in a Google Drive folder, read the party's phone from it, and send the file on WhatsApp with a template.
---

# Send Drive files on WhatsApp

Watch a Google Drive folder, read the phone number on each new PDF, and send the file to that number. At the end, a PDF dropped in the folder reaches the party on WhatsApp as a document, about 5 minutes later.

## Before you start

- You are an admin and you saved your own Google app in **Custom Auth**. See [Custom Auth](../settings/custom-auth.md). Reading a folder needs the Google Drive read-only permission, and it is asked from your own app, not from Ohanvi's shared one.
- In your Google Cloud project, the **Google Drive API** is turned on and your app is **Internal**, or **External** with Publishing status **In production**.
- A Google account is connected in **Settings → Integrations → Google Workspace**, with Drive allowed. See [Connect Google Workspace](../settings/connect-google-workspace.md).
- That account has access to the Drive folder you watch.
- [VERIFY: Drive folder steps with your own Google app. At release/14-12-26 the server asks for the Drive read-only permission only when `integrations.connector-google-drive.full-read-enabled` is on, and it is off on UAT and prod. Until the code asks for it per workspace, the trigger refuses to publish with "This server only has Drive access to files created through Ohanvi". Remove this line once a workspace with its own app can publish.]
- A WhatsApp number is connected and a template with a **document** header is approved by Meta. See [Connect your WhatsApp number](../whatsapp/connect-whatsapp-number.md).
- The text to read: the PDF has a phone number written as `Mobile : 98xxxxxxxx` or any 10-digit mobile number.
- For the Vision route below: a Google Cloud API key with the Cloud Vision API turned on.

## How the flow works

The recipe is 5 steps, one after the other:

| # | Step | What it does |
| --- | --- | --- |
| Trigger | **New file in folder** (Google Drive) | Checked every 5 minutes. Starts one run per new PDF, JPG or PNG in the folder. |
| 1 | **Download file** | Copies the Drive file to Ohanvi's temporary storage, up to 40 MB. |
| 2 | **File to Base64** | Turns the file into text that Google Vision accepts. |
| 3 | **HTTP Request (with API Key)** | Sends the file to Google Vision, which reads its text. |
| 4 | **Extract name, email & phone** | Pulls the name, email and phone out of that text. |
| 5 | **Send the file on WhatsApp** | Sends your template to the phone, with the file as the header document. |

Billing for Google Vision goes to your own Google Cloud project, not to Ohanvi.

For a typed PDF, such as a BUSY invoice, you can skip steps 2 to 4 and use **Read PDF** after **Download file**. See [Read a PDF in a flow](read-a-pdf.md).

## Steps

### Start from the recipe

The recipe builds the whole example flow for you.

1. Create a flow. See [Build an automation flow](build-automation-flow.md#create-the-flow-and-choose-a-trigger).
2. On the blank canvas, click **Add first step…**, then **Start from a recipe**.
3. Click **Drive file → WhatsApp**. The trigger and 5 steps appear.
4. Fill in the parts below that the recipe leaves blank: the folder, the Vision key, the template and the number.

    [SCREENSHOT: the Drive file → WhatsApp recipe on the canvas with its trigger and 5 steps]

### Choose the folder to watch

1. Click the trigger **New file in folder**.
2. In **Drive folder**, paste the folder link or its ID. This field is required.
3. In **File types**, keep `pdf,jpg,png`, or type fewer, separated by commas.
4. Leave **Google account (optional)** empty to use your default Google account. Choose one when several are connected.

Only files added after you publish start runs. [VERIFY: files already in the folder do not start runs when the flow is first published]

### Connect Google Vision

1. Click **Call Google Vision OCR**. The URL is already `https://vision.googleapis.com/v1/files:annotate`.
2. Under **Connection**, choose your API key, or add one. The key is stored encrypted. [VERIFY: connection label and the key field names]
3. Leave **Send API key in** as **Query parameter**. The parameter name is `key`.
4. Leave the body as the recipe wrote it. It reads pages 1 to 5.

!!! note "Reading more than 5 pages"
    The recipe reads the first 5 pages. To read more, change the page numbers in the body.

### Choose what to read

1. Click **Extract name, email & phone**.
2. **Text** is already filled with Vision's answer. Do not change it.
3. Under **Fields**, each row is a value to pull out. The recipe has `name`, `email` and `phone`. Change a pattern or click **Add field** for your own. The part in (brackets) is kept.
4. Leave **Must find** as `phone`. The step fails when it finds no phone.
5. Leave **Default country code** as `91`, or type your own digits.

### Choose the WhatsApp template

1. Click **Send the file on WhatsApp**.
2. Choose the WhatsApp number it goes from and your approved template. The template must have a document header.
3. **To** is `{{4.value[0].phone}}`, the phone from step 4. Do not change it.
4. Under **Header document**, **File** is already `{{1.value[0].fileKey}}` and **File name shown** is `{{1.value[0].fileName}}`. They send the Drive file itself.
5. Fill in the template's variables, for example `{{4.value[0].name}}`.

    [SCREENSHOT: the WhatsApp step with To, the Header document File and File name shown]

### Test and publish

1. Drop a sample PDF into the folder. Wait up to 5 minutes.
2. Open **Test and fix runs** and find the run. See [Test and fix runs](test-and-monitor-flows.md).
3. When the file reaches your phone, click **Save**, then **Publish**.

To test without waiting, use a copy of the flow, not the live one.

## What each step gives later steps

`N` is the step's number in its path. Pick values with the braces icon.

| Step | Outputs |
| --- | --- |
| **New file in folder** | `{{trigger.id}}`, `{{trigger.name}}`, `{{trigger.mimeType}}`, `{{trigger.webViewLink}}`, `{{trigger.createdTime}}`, `{{trigger.size}}`, `{{trigger.folderId}}` |
| **Download file** | `{{N.value[0].fileKey}}`, `{{N.value[0].fileName}}`, `{{N.value[0].mimeType}}`, `{{N.value[0].size}}`, `{{N.value[0].fileId}}` |
| **File to Base64** | `{{N.value[0].base64}}` |
| **Extract from text** | One output per field, for example `{{N.value[0].phone}}` |

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **No Google account is connected. Connect one in Integrations → Google Workspace.** | No Google account is connected for your workspace. | Connect one, then run the flow again. |
| **Several Google accounts are connected and none is marked default. Set a default in Integrations → Google Workspace.** | You connected more than one account and left **Google account (optional)** empty. | Choose the account in the trigger and the download step, or set a default. |
| **The Google account … has not granted access to … Use "Grant access" in Integrations → Google Workspace.** | The account did not allow Drive access. | Click **Grant access** on the Drive card. If it is missing, see the note in **Before you start**. |
| **Google Drive is not enabled on this server** | Drive steps are off for your environment. | Ask your Ohanvi contact to turn them on. |
| The run fails at **Extract name, email & phone** with a missing phone | Vision read the page but found no phone, or the number is written in a way the pattern misses. | Open the run, read the text Vision gave, and change the **phone** pattern. |
| The WhatsApp step fails with a template error | The template has no document header, or it is not approved for that number. | Choose a template with a document header, approved on the number you send from. |
| A file is sent twice | The same file was added to the folder twice. | Add an **Only once** step before the send, keyed on `{{trigger.id}}`. See [Send mail bills on WhatsApp](send-gmail-bills-on-whatsapp.md#send-each-bill-only-once). |

## Related

- [Read a PDF in a flow](read-a-pdf.md)
- [Send mail bills on WhatsApp](send-gmail-bills-on-whatsapp.md)
- [Connect Google Workspace](../settings/connect-google-workspace.md)
- [Build an automation flow](build-automation-flow.md)
