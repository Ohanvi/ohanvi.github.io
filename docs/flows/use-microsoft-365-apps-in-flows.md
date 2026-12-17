---
title: Use Microsoft 365 apps in flows
description: Connect OneDrive, Excel, Outlook, Teams and Word to your flows. See every action and trigger, how often triggers check, and five example flows.
---

# Use Microsoft 365 apps in flows

Flows can work with your Microsoft 365: start when a file or email arrives, read or write Excel rows, send Outlook mail, post in Teams, and fill Word templates. The five apps are **OneDrive**, **Excel**, **Outlook**, **Teams** and **Word**.

## Before you start

- An admin of your organisation has set up the Microsoft app once. See [Use your own Microsoft app](../settings/use-your-own-microsoft-app.md). Until then, a member sees **Ask your admin to set up your Microsoft app.**
- Your role can create and change flows. See [Understand flows and the Flows list](flows-overview-and-list.md).
- **Excel** and **Teams** need a work or school Microsoft account. The other three also work with a personal account.

## Connect your Microsoft account

You do this on the first Microsoft step you add. Everyone in the organisation signs in with their own account.

1. Add a Microsoft step. See [Add an app step](add-an-app-step.md). Under **Apps**, choose **Microsoft OneDrive**, **Microsoft Excel**, **Microsoft Outlook**, **Microsoft Teams** or **Microsoft Word**.
2. Under **1 · Account**, click **Sign in with Microsoft**. Microsoft opens in a new window.
3. Choose your account and approve access.

If your organisation has no Microsoft app yet and you are an admin, the **Your Microsoft app** window opens instead. Follow [Use your own Microsoft app](../settings/use-your-own-microsoft-app.md).

One sign-in works for all five apps. A step that needs more access than you approved asks you to sign in again.

## How triggers check for news

Microsoft does not call Ohanvi when something changes. A Microsoft trigger asks Microsoft on a timer, so a new file, row or email starts the flow within about **a minute**, not instantly. Each trigger starts a flow **once per item** and remembers what it has seen.

The first check only notes where things stand. A trigger never replays files, rows or mail that were there before it started, so **add a new item after you publish** to test it. Older items are skipped on purpose, not lost. The tables below say how each trigger works.

## What each app can do

The tables come from the shipped steps. Steps are grouped as they are in the **Add a step after** panel.

## OneDrive

Files and folders in your OneDrive and in shared or SharePoint drives. Works with work, school and personal accounts.

**Triggers** start a flow.

| Trigger | When it starts |
| --- | --- |
| **New file** | Checked every minute. Starts once per file added in a folder (optionally including nested folders) or anywhere in the drive. Reads up to 2,000 items. |
| **File changed** | Checked every minute. Starts once per change to a file inside a folder, anywhere in the drive, or one selected file; a new upload is not a change. |
| **New folder** | Checked every minute. Starts once per folder made inside a folder (optionally nested) or anywhere in the drive. |
| **Folder changed** | Checked every minute. Starts once per change to a folder inside a folder, anywhere in the drive, or one selected folder. |

**Actions** are steps in a flow.

*Drives*

| Action | What it does |
| --- | --- |
| **List drives** | Lists the signed-in user's OneDrive and any shared or SharePoint document libraries they can open. |

*Files*

| Action | What it does |
| --- | --- |
| **Get file** | The file's details and a download link. Microsoft keeps the link valid only for a short while, so use it in the next steps. |
| **Get file for sending** | Copies the file to Ohanvi's temporary storage, so a WhatsApp template step can attach it: map {{N.value[0].fileKey}} into its header file. Up to 40 MB. |
| **Upload file** | Saves a file from a public https link, or text you type, into a folder. Up to 40 MB. Not safe to retry when a taken name is kept as both. |
| **Copy file** | Copies the file into a folder. Microsoft copies in the background: the step waits about 20 seconds, and a larger copy is reported as still running, without its id. |
| **Move file** | Moves the file into another folder of the same OneDrive, optionally renaming it. Safe to run twice. |
| **Rename file** | Gives the file a new name in the same folder. |
| **Delete file** | Moves the file to the OneDrive recycle bin, from where it can be restored. |
| **Share file** | Makes a sharing link for the file. Asking again for the same kind of link returns the same link. |
| **Search files** | Finds files anywhere in the OneDrive by name, details or text inside them, as Microsoft's search matches them. |

*Folders*

| Action | What it does |
| --- | --- |
| **Create folder** | Makes a folder; Invoices/2026 makes each missing level. A folder that already exists is reused, so it is safe to run twice. |
| **List folder** | The files and folders directly inside a folder. |
| **Move folder** | Moves the folder, with everything in it, into another folder. |
| **Rename folder** | Gives the folder a new name. |
| **Delete folder** | Moves the folder and everything in it to the OneDrive recycle bin, from where it can be restored. |
| **Share folder** | Makes a sharing link for the folder and everything in it. |
| **Search folders** | Finds folders anywhere in the OneDrive by name. |

*Advanced*

| Action | What it does |
| --- | --- |
| **Custom API call** | Call any endpoint of Microsoft OneDrive with your saved account. |


## Excel

Workbooks, sheets, rows and tables stored in OneDrive or SharePoint. Needs a work or school account.

**Triggers** start a flow.

| Trigger | When it starts |
| --- | --- |
| **New row in sheet** | Checked every minute. Starts once per row added below the sheet's last row, under its header (first row). A row added straight after a row is deleted can be missed. Work or school accounts. |

**Actions** are steps in a flow.

*Drives*

| Action | What it does |
| --- | --- |
| **List drives** | Lists the signed-in user's OneDrive and any shared or SharePoint document libraries they can open. |

*Workbooks*

| Action | What it does |
| --- | --- |
| **Find workbooks** | Excel workbooks (.xlsx) anywhere in the OneDrive or chosen SharePoint drive. |
| **Delete workbook** | Moves the workbook to the OneDrive recycle bin, from where it can be restored. |
| **List sheets** | The workbook's sheets, in order. |
| **Add sheet** | Adds a sheet to the workbook. A name already in use fails the step. |
| **Delete sheet** | Deletes a sheet from the workbook. Not safe to retry. |

*Rows*

| Action | What it does |
| --- | --- |
| **Get rows** | Rows under the header (first row), by column name, with each row's number. Blank rows are left out. |
| **Find rows** | Rows whose match column equals the value. Reads up to 20,000 rows. |
| **Add row** | Adds a row below the last one, by column name. Two runs at once each get their own row. Not safe to retry: a retry adds a second row. |
| **Update row** | Finds the row by its match column and writes the given columns; the others keep their values. No match fails the step. |
| **Add or update row** | Updates the matching row, or adds one (with the match value filled in) when none matches. Safe to retry. |
| **Delete row** | Deletes a row by its number, or the first row matching a column, and moves the rows below up. Not safe to retry. |
| **Clear range** | Empties a range such as A2:D50. Left empty, every row under the header is cleared and the header kept. |

*Tables*

| Action | What it does |
| --- | --- |
| **List tables** | Lists Excel tables in the workbook or one sheet. |
| **Create table** | Creates a formatted Excel table from a range or the sheet's used range. |
| **Delete table** | Deletes the Excel table (and its table rows). Not safe to retry. |
| **Convert table to range** | Converts an Excel table back into normal worksheet cells while keeping values and formatting. |
| **Get table columns** | The table's column names, in order. |
| **Get table rows** | The table's rows by column name, with each row's index in the table. |
| **Find table rows** | Table rows whose match column equals the value. Reads up to 20,000 rows. |
| **Add table row** | Adds a row at the end of the table, by column name; the table grows to hold it. Not safe to retry: a retry adds a second row. |

*Advanced*

| Action | What it does |
| --- | --- |
| **Custom API call** | Call any endpoint of Microsoft Excel with your saved account. |


## Outlook

Email, calendar events and contacts. Works with work, school and personal accounts.

**Triggers** start a flow.

| Trigger | When it starts |
| --- | --- |
| **New email** | Checked every minute. Starts once per incoming email matching your folder and filter options. Can stage attachments into fileKeys for WhatsApp or Drive steps. |
| **New event** | Checked every minute. Starts once per newly created calendar event. |

**Actions** are steps in a flow.

*Messages*

| Action | What it does |
| --- | --- |
| **Send email** | Sends an email via Outlook, with optional HTML body, CC/BCC, reply-to, and staged fileKey attachments. Not safe to retry. |
| **Reply to email** | Replies (or replies to all) to an existing email, optionally saving as a draft or attaching a fileKey. |
| **Forward email** | Forwards an email with its attachments to one or more recipients, or saves the forward as a draft. |
| **Get email** | Reads an email by ID, with optional body and downloaded attachments staged as fileKeys. |
| **Search emails** | Finds emails in the mailbox or a specific folder using search text or filters (sender, subject, unread, attachments). |
| **Move email** | Moves an email to another folder (e.g. inbox, archive, deleteditems, or a folder ID). |
| **Update email** | Marks an email read/unread, updates its categories, importance, or follow-up flag. |
| **Delete email** | Deletes an email by ID. |

*Drafts*

| Action | What it does |
| --- | --- |
| **Create draft** | Saves an email draft in Outlook without sending it. |
| **Get draft** | Reads a saved email draft by ID. |
| **Update draft** | Updates recipients, subject, body, or importance of an existing draft. |
| **Send draft** | Sends a saved email draft, optionally overriding its recipients before sending. |
| **Delete draft** | Deletes a saved draft by ID. |

*Attachments*

| Action | What it does |
| --- | --- |
| **List attachments** | Lists all attachments on an email or draft. |
| **Add attachment** | Attaches a file from a staged fileKey (up to 25 MB, using an upload session above 3 MB) to a draft or message. |
| **Download attachment** | Downloads an email attachment into Ohanvi temporary storage and returns fileKey, fileName, and mimeType. |

*Folders*

| Action | What it does |
| --- | --- |
| **List folders** | Lists mail folders (or child folders of a parent folder). |
| **Get folder** | Gets a mail folder's details and counts by ID or well-known name (inbox, drafts, sentitems). |
| **Create folder** | Creates a new mail folder at the top level or inside a parent folder. |
| **Rename folder** | Renames a mail folder. |
| **Delete folder** | Deletes a mail folder by ID. |

*Calendars*

| Action | What it does |
| --- | --- |
| **List calendars** | Lists calendars in the mailbox. |
| **Get calendar** | Gets a calendar's details (defaults to your primary calendar when Calendar is empty). |
| **Create calendar** | Creates a secondary calendar in the mailbox. |
| **Update calendar** | Updates a calendar's name or color. |
| **Delete calendar** | Deletes a secondary calendar by ID. |

*Events*

| Action | What it does |
| --- | --- |
| **Create event** | Creates a calendar event with optional attendees and Teams online meeting link. |
| **Get event** | Reads a calendar event by ID. |
| **List events** | Lists calendar events, optionally bounded to a startDateTime/endDateTime window (expands recurring instances). |
| **Update event** | Updates an existing calendar event. |
| **Delete event** | Deletes a calendar event by ID. |

*Contacts*

| Action | What it does |
| --- | --- |
| **Create contact** | Creates a contact in your Outlook contacts. |
| **Get contact** | Reads an Outlook contact by ID. |
| **Find or list contacts** | Lists contacts, or finds contacts matching an email address or search query. |
| **Update contact** | Updates fields on an existing Outlook contact. |
| **Delete contact** | Deletes an Outlook contact by ID. |

*Advanced*

| Action | What it does |
| --- | --- |
| **Custom API call** | Call any endpoint of Microsoft Outlook with your saved account. |


## Teams

Teams, channels, chats and meetings. Needs a work or school account and admin consent.

**Triggers** start a flow.

| Trigger | When it starts |
| --- | --- |
| **New channel message** | Checked every minute. Starts once per message posted in a Teams channel (or across channels/teams when left blank). Work accounts. |
| **New chat message** | Checked every minute. Starts once per message sent in a Teams chat (or across your chats when empty). |
| **New channel** | Checked every minute. Starts once per new channel created in a Team (or across joined teams). |
| **New chat** | Checked every minute. Starts once per newly created 1:1 or group Teams chat. |
| **New team member** | Checked every minute. Starts once when a member joins a Team (seen by membership ID). Up to 900 members across the watched teams. |

**Actions** are steps in a flow.

*Teams*

| Action | What it does |
| --- | --- |
| **List teams** | Lists Microsoft Teams you have joined. |

*Channels*

| Action | What it does |
| --- | --- |
| **List channels** | Lists channels inside a Microsoft Team. |
| **Get channel** | Reads a channel's details by Team ID and Channel ID. |
| **Create channel** | Creates a standard or private channel in a Team. |
| **Update channel** | Updates a channel's display name or description. |
| **Delete channel** | Deletes a non-General channel from a Team. |

*Channel messages*

| Action | What it does |
| --- | --- |
| **Send channel message** | Posts a message (text or HTML) to a Teams channel. Not safe to retry. |
| **Reply to channel message** | Posts a threaded reply under a channel message. |
| **Get channel message** | Reads a channel message by ID. |
| **List channel messages** | Lists recent messages in a Teams channel. |
| **List message replies** | Lists replies under a channel message. |
| **Delete channel message** | Soft-deletes a channel message. |

*Chats*

| Action | What it does |
| --- | --- |
| **List chats** | Lists your Teams 1:1, group, and meeting chats. |
| **Get chat** | Reads a Teams chat and its members by ID. |
| **Create chat** | Starts a 1:1 or group chat with one or more Microsoft 365 users (by email or user ID). Automatically includes the signed-in user. |
| **List chat members** | Lists members of a Teams chat. |
| **Add chat member** | Adds a user to a group Teams chat by user ID or email. |
| **Remove chat member** | Removes a member from a Teams chat by membership ID. |

*Chat messages*

| Action | What it does |
| --- | --- |
| **Send chat message** | Sends a message to a Teams 1:1 or group chat. Not safe to retry. |
| **Get chat message** | Reads a message inside a Teams chat by ID. |
| **List chat messages** | Lists recent messages in a Teams chat. |
| **Delete chat message** | Soft-deletes a message in a Teams chat. |

*Online meetings*

| Action | What it does |
| --- | --- |
| **Create online meeting** | Creates a Teams online meeting (or creates/gets one by External ID) and returns joinWebUrl. |
| **Get online meeting** | Reads an online meeting by ID. |
| **Update online meeting** | Updates an online meeting's subject, times, lobby settings, or recording option. |
| **Delete online meeting** | Deletes a Teams online meeting by ID. |

*Planner tasks*

| Action | What it does |
| --- | --- |
| **List Planner plans** | Lists Planner plans in a Team (or your personal/assigned plans when Team is empty). |
| **List buckets in plan** | Lists buckets inside a Planner plan. |
| **List tasks** | Lists Planner tasks in a plan, or tasks assigned to you when Plan is left empty. |
| **Get task** | Reads a Planner task by ID (including its current etag). |
| **Create task** | Creates a Microsoft Planner task in a plan (optionally in a bucket, with assignees, due date, and notes). |
| **Update task** | Updates a Planner task (automatically reads the latest etag if omitted). |
| **Delete task** | Deletes a Planner task (automatically reads the latest etag if omitted). |

*Advanced*

| Action | What it does |
| --- | --- |
| **Custom API call** | Call any endpoint of Microsoft Teams with your saved account. |


## Word

Word (.docx) documents: fill a template, make a PDF, read the text. See [Fill a Word template](fill-a-word-template.md). Works with work, school and personal accounts.

**Actions** are steps in a flow.

*Drives*

| Action | What it does |
| --- | --- |
| **List drives** | Lists your OneDrive and any shared / SharePoint drives you can open. |

*Documents*

| Action | What it does |
| --- | --- |
| **Create document from template** | Copies a .docx template from OneDrive (or a staged fileKey), fills {{placeholders}} across paragraphs, tables, headers, and footers, and saves the new Word file. |
| **Convert document to PDF** | Converts a Word (.docx) file in OneDrive to PDF via Microsoft Graph and returns a staged fileKey (and optionally saves the PDF back to OneDrive). |
| **Get document text** | Reads plain text from a Word (.docx) file in OneDrive or a staged fileKey (including paragraphs, tables, headers, and footers). |
| **Create document from text** | Creates a formatted .docx document from text (and optional heading) and saves it to OneDrive. |

*Advanced*

| Action | What it does |
| --- | --- |
| **Custom API call** | Call any endpoint of Microsoft Word with your saved account. |


## Example flows

### A new OneDrive file goes to WhatsApp

1. Trigger: **OneDrive**, **New file**. Choose the folder.
2. Step: **OneDrive**, **Get file for sending**. It copies the file so WhatsApp can attach it.
3. Step: a **WhatsApp template** with a document header. Map `{{2.value[0].fileKey}}` into the header file.

### A new Excel row becomes a task

1. Trigger: **Excel**, **New row in sheet**. Choose the workbook and sheet. The first row must be a header.
2. Step: **Create task**. Map the row's columns, for example `{{trigger.Name}}`. See [Use Tasks and HR steps in flows](use-tasks-and-hr-steps-in-flows.md).

### An Outlook email with an attachment goes to WhatsApp

1. Trigger: **Outlook**, **New email**. Turn on **Has attachments** and **Download attachments**. Ohanvi then keeps each attachment for the next steps.
2. Step: a **WhatsApp template** with a document header. In the header file, map `{{trigger.firstAttachmentFileKey}}`.

### A Teams channel message sends a WhatsApp alert

1. Trigger: **Teams**, **New channel message**. Choose the team and channel.
2. Step: a **WhatsApp** step that sends the text. Map the message from the trigger.

### A Word template and a sheet row make a PDF for WhatsApp

See [Fill a Word template](fill-a-word-template.md).

## Limits

- A file up to **40 MB** can be copied, uploaded or sent.
- **Find rows** and **Find table rows** read up to **20,000 rows**.
- **New file** reads up to **2,000 items** at a time. **New team member** covers up to **900 members** across the watched teams.
- An Outlook attachment can be up to **25 MB**.
- Triggers check about once a minute.

## Troubleshooting

| What you see | What it means | What to do |
| --- | --- | --- |
| **Ask your admin to set up your Microsoft app.** | Your organisation has no Microsoft app yet. | Ask an admin. See [Use your own Microsoft app](../settings/use-your-own-microsoft-app.md). |
| **Admin approval is needed in Microsoft 365.** | Your Microsoft 365 needs an admin to approve the permissions. | Ask your IT admin to click **Grant admin consent**, then sign in again. |
| An Excel or Teams step refuses your account. | These apps need a work or school account. | Sign in with a work or school account. |
| The step stopped working after some months. | The client secret of your Microsoft app expired. | An admin makes a new secret. See [Change the secret before it expires](../settings/use-your-own-microsoft-app.md#change-the-secret-before-it-expires). |
| A trigger did not start for a new item. | The check runs about once a minute, and starts once per item. | Wait a minute. Then open the flow's runs. See [Test a flow and fix failed runs](test-and-monitor-flows.md). |

## Related

- [Use your own Microsoft app](../settings/use-your-own-microsoft-app.md)
- [Fill a Word template](fill-a-word-template.md)
- [Add an app step](add-an-app-step.md)
- [Start a flow from an app event](start-a-flow-from-an-app-event.md)
- [Test a step and pin sample data](test-a-step-and-pin-sample-data.md)
