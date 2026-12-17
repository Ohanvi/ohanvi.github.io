---
title: Fill a Word template and send it as a PDF
description: Turn a Word (.docx) template and a sheet row into a finished document or PDF, then send it on WhatsApp, using the Microsoft Word steps in a flow.
---

# Fill a Word template and send it as a PDF

Make a contract, quote or letter from a template. Write the template once in Word with gaps like `{{customer_name}}`. A flow fills the gaps from a sheet row, saves the new Word file in OneDrive, turns it into a PDF, and sends it on WhatsApp.

## Before you start

- Your organisation has set up its Microsoft app and you can sign in. See [Use your own Microsoft app](../settings/use-your-own-microsoft-app.md).
- The template is a `.docx` file saved in OneDrive.
- For the WhatsApp part, your number is connected and you have an approved template message that takes a document in its header.
- Your role can create and change flows. See [Understand flows and the Flows list](flows-overview-and-list.md).

## Write the template

1. Open the document in Word and type each gap as a name inside double curly brackets, for example `Dear {{customer_name}}, your order {{order_no}} is ready.`
2. Use the same names later in the flow. Spaces inside the brackets are ignored, so `{{ customer_name }}` is the same gap.
3. Gaps work in paragraphs, tables, headers and footers. Formatting inside a gap, such as one bold letter, does not break it.
4. Save the file in OneDrive, for example `/Templates/Quote.docx`.

!!! note "Keep gap names simple"
    Use letters, numbers and `_`. A gap cannot contain `{` or `}`.

## Steps

### Build the flow

1. Create a flow that starts when a row is added to a Google Sheet. See [Answer from a Google Sheet](answer-from-a-google-sheet.md). Or start from any other trigger that has the customer's details.
2. Add a step: **Apps**, **Microsoft Word**, **Create document from template**. See [Add an app step](add-an-app-step.md).
3. Under **1 · Account**, choose your Microsoft account or click **Sign in with Microsoft**.
4. Fill in the step:

| Field | What to enter |
| --- | --- |
| **Template (.docx)** | The OneDrive path, for example `/Templates/Quote.docx`, or a OneDrive link. |
| **Placeholder values** | One line per gap, for example `{"customer_name": "{{trigger.Name}}", "order_no": "{{trigger.Order}}"}`. The left side is the gap name. The right side is the value. |
| **Destination folder (optional)** | Leave empty to save next to the template. |
| **New file name** | For example `Quote-{{trigger.Order}}.docx`. `.docx` is added if you leave it out. |
| **If the name is taken** | **Keep both (rename the new one)**, **Replace the old file** or **Fail the step**. |
| **When a {{key}} is missing** | **Replace with blank**, or **Keep {{key}} as text** to see which gap was not filled. |

5. Add the step **Convert document to PDF**. In **Word file (.docx)**, map the new file's `{{2.value[0].itemRef}}` (use the step number your flow shows). Turn on **Save PDF back to OneDrive** if you want a copy in OneDrive.
6. Add a **WhatsApp template** step. In its header file, map `{{3.value[0].fileKey}}` from the PDF step. The PDF step returns a **fileKey** that a template can attach, up to 40 MB.

    [SCREENSHOT: the Create document from template step with Placeholder values filled]

7. Publish the flow. See [Test a flow and fix failed runs](test-and-monitor-flows.md).

!!! tip "Test before you publish"
    Open the Word step and click **Test this step**. It really creates the file in OneDrive, so check the **New file name** first. See [Test a step and pin sample data](test-a-step-and-pin-sample-data.md).

### Read what the step returns

The step returns the file's name, its path and **placeholdersReplaced**, the number of gaps it filled. If it says `0`, no gap in your template matched a name in **Placeholder values**.

## Other Word steps

| Step | Use it to |
| --- | --- |
| **Create document from text** | Make a plain `.docx` from text and an optional heading, with no template. |
| **Get document text** | Read the text of a `.docx` (paragraphs, tables, headers and footers) and use it in later steps. |
| **Convert document to PDF** | Make a PDF of any `.docx` in OneDrive. |

## Limits

- A Word file can be up to 40 MB. A file that unpacks to more than 100 MB is refused.
- Only `.docx` is supported. An old `.doc` file must be saved as `.docx` first.
- The step is not safe to repeat: running it twice makes two files unless **If the name is taken** is **Replace the old file**.

## Troubleshooting

| What you see | What it means | What to do |
| --- | --- | --- |
| **Choose the Word template (.docx) from OneDrive or a previous fileKey.** | **Template (.docx)** is empty. | Enter the template's OneDrive path. |
| **Enter the output file name, e.g. Contract.docx.** | **New file name** is empty. | Type a name for the new file. |
| **Values must be an object mapping placeholder names to text, e.g. {"name": "Asha"}.** | **Placeholder values** is not a list of `"name": "value"` pairs. | Write it as JSON inside `{ }`, with quotes around each name and value. |
| **placeholdersReplaced** is `0`. | The gap names in Word and in the step do not match. | Check spelling and capitals. Set **When a {{key}} is missing** to **Keep {{key}} as text** to see which gaps stay. |
| A gap shows as `{{name}}` in the new file. | That name has no value, and **Keep {{key}} as text** is on. | Add the name to **Placeholder values**. |
| The sign-in or access message. | Your Microsoft connection needs attention. | See [If something goes wrong](../settings/use-your-own-microsoft-app.md#if-something-goes-wrong). |

## Related

- [Use Microsoft 365 apps in flows](use-microsoft-365-apps-in-flows.md)
- [Use your own Microsoft app](../settings/use-your-own-microsoft-app.md)
- [Add an app step](add-an-app-step.md)
- [Start a flow from a webhook](start-a-flow-from-a-webhook.md)
