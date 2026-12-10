---
title: Import and sync leads from a Google Sheet
description: Create and update CRM leads from a Google Sheet, map its columns to lead fields, preview the result and keep the sheet in sync on a schedule.
---

# Import and sync leads from a Google Sheet

Bring the leads in a Google Sheet into CRM and keep them up to date. At the end, every row is a lead, and rows for leads you already have update those leads instead of adding duplicates.

## Before you start

- You can see **CRM** in the left rail, with **Leads** in its panel.
- Your role can add leads. The **Import** button shows only then.
- The sheet has 1 header row and 1 lead per row below it.
- You know which Google account can open the sheet. Your browser allows pop-ups for Ohanvi, because Google sign-in and the Google file picker open in a pop-up. See [Connect Google Workspace](../settings/connect-google-workspace.md).
- Optional: your own lead fields are set up first, so you can map columns to them. See [Set up stages and fields](set-up-stages-and-fields.md).
- Everyone in the sheet agreed to be contacted by you. You confirm this before every import.

## Steps

### Choose the sheet

1. Open **CRM** in the left rail, then select **Leads**.
2. Click **Import** at the top right. The import window opens.
3. Click **Import from Google Sheet**.

    [SCREENSHOT: Import window with the Excel/CSV upload and the Import from Google Sheet option]

4. If Ohanvi asks, connect or choose your Google account. In the Google window, allow access and click **Continue**.
5. In Google's file picker, select the spreadsheet and click **Select**. Ohanvi can open only the sheets you pick here.
6. Under **Tab**, choose the tab that holds your leads.

### Map your columns

1. For each column header in your sheet, pick the lead field it fills, or **Don't import**.

    [SCREENSHOT: Column mapping with each sheet header and its lead field dropdown]

2. Pick from these fields: **First name**, **Last name**, **Full name**, **Phone**, **Mobile**, **Email**, **Company**, **Designation**, **Website**, **Industry**, **Stage**, **Rating**, **Address**, **City**, **State**, **Country**, **Pincode**, **Description**, **Follow-up date** and **Lead ID**. Your own fields from **Stages & fields** are listed too.
3. Map a **Phone** or **Mobile** column, or a **Lead ID** column. A new row with neither a Lead ID nor a phone is skipped, so a later run cannot add it twice.

### Confirm consent and set the schedule

1. Tick **Everyone in this sheet agreed to be contacted by us, and we can show it.** You cannot import without it.
2. Optional: turn on **Keep in sync** to run the import again on a schedule.
3. Under **How often**, pick **Every 15 minutes**, **Every 30 minutes**, **Every hour** (the default), **Every 6 hours** or **Every 24 hours**.

    [SCREENSHOT: Consent checkbox, Keep in sync switch and the how-often list]

### Preview, then import

1. Click **Preview**. Ohanvi works through the sheet without saving anything and shows what would happen, for example **Would have: 12 created, 3 updated…**.
2. Fix the sheet or the mapping if the numbers look wrong, then click **Preview** again.
3. Click **Import now**. Ohanvi creates and updates the leads.
4. Read the summary of the run. Skipped rows are named in it, so you can fix them in the sheet. To check the last result later, open the import again and pick the sheet under **Sheets already set up**. Any error is shown there too.

    [SCREENSHOT: Last run summary with created, updated and skipped counts]

With **Keep in sync** on, the import runs again on your schedule. Each run replaces the summary with its own.

## How rows match your leads

Ohanvi looks for the lead each row belongs to, in this order:

1. **Lead ID**. If you map a **Lead ID** column, the ID is saved on the lead, so the next run finds the same lead.
2. **Phone** or **Mobile**.
3. No match: a new lead is created.

When a row matches a lead:

- The sheet wins on every field you mapped. A field you did not map is left as it is.
- A blank cell never clears a value already in CRM.
- A converted lead is never changed.
- **Stage** must match a stage name or code on your board. An unknown stage, or a won stage, is reported in the summary and not applied. The rest of the row still imports.
- If the sheet changes the phone of a **Lead ID**, the lead gets the new phone. If that new phone already belongs to another lead from the sheet, the row is skipped and named in the summary.
- Two rows with different **Lead ID**s can share a phone, for example family members. Each becomes its own lead.
- **Follow-up date** sets the lead's next planned call, the one under **Today's calls** and **Overdue** on the board, with its reminder. Write the day first: `12/01/2027`, `12 Jan 2027` or `12/01/2027 11:30`. A date without a time is due at 10:00. The same date on the next run adds nothing. A new date replaces the older follow-up.

## What else happens on import

- Imports are silent. Automations that start when a lead is created do not run for imported leads. See [Manage CRM automations](manage-automations.md).
- New leads still get an owner by your usual assignment rules.

!!! note "Sheet import updates leads, file import does not"
    [Import leads and deals](import-leads-and-deals.md) from an Excel or CSV file leaves a lead already on file as it is. The Google Sheet import updates that lead with the sheet's values.

!!! warning "Import only people who agreed to be contacted"
    The consent box applies to every row, on every run. Add only people who agreed to hear from you to the sheet.

## Add leads from a flow instead

Use a flow when each new row should do more than add a lead, for example also send a WhatsApp welcome.

1. Start the flow with **A row is added to a Google Sheet, or is due today**. See [Answer from a Google Sheet](../flows/answer-from-a-google-sheet.md).
2. Add the **Create or update lead** step from the **CRM** group.
3. Fill each field with a sheet column, for example **Phone** with `{{trigger.fields.phone}}`. Fill **Lead ID** or **Phone**: a row with neither is skipped.

The step matches leads the same way as the import above. Later steps can read `{{N.outcome}}` (**CREATED**, **UPDATED**, **UNCHANGED** or **SKIPPED**) and `{{N.leadId}}`.

!!! note "A flow sees new rows only"
    The sheet trigger starts a flow once for each new row. A row edited later does not start it again. To carry edits into CRM, use the import above with **Keep in sync** on.

## Video walkthrough

[VIDEO]

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| A lead did not update | The lead is converted, the cell was blank, or the stage did not match your board. | Converted leads are never changed. Fill the cell, or use a stage name from your board. |
| A row was skipped | The row has no name, or a new row has neither a **Lead ID** nor a phone. | Add a name, and a phone or **Lead ID**, to the row. |
| A row with a **Lead ID** was skipped | Its new phone already belongs to another lead from the sheet, or the **Lead ID** is longer than 1,000 characters. | Correct the phone or the **Lead ID** in the sheet. |
| A follow-up date was not set | The date is not in a form Ohanvi reads. The summary names the row. | Write it day first, like `12/01/2027` or `12/01/2027 11:30`. |
| The run stopped with an error about a field | A column is mapped to one of your own fields that no longer exists. | Add the field again in **Stages & fields**, or map that column to **Don't import**. |
| The sheet is not in the Google file picker | The file is in another Google account. | Choose the Google account that can open the sheet. |
| **Import now** cannot be clicked | The consent box is not ticked, or no column is mapped. | Tick the box after you check that everyone agreed, and map at least one column. |
| Syncing stopped being needed | **Keep in sync** is on. | Open the import, pick the sheet under **Sheets already set up**, and turn off **Keep in sync**. Leads already imported stay in CRM. |
| A row deleted from the sheet still has its lead | Import never deletes leads. | Delete or close the lead in CRM. |

## Related

- [Import leads and deals](import-leads-and-deals.md)
- [Work with leads](leads.md)
- [Set up stages and fields](set-up-stages-and-fields.md)
- [Connect Google Workspace](../settings/connect-google-workspace.md)
