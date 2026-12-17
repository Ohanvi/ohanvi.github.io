---
title: Read a PDF in a flow
description: Pull the party's name, phone, invoice number, date and amount out of a PDF with the Read PDF step, or save your own template from a sample PDF.
---

# Read a PDF in a flow

Add the **Read PDF** step after a step that gives a PDF, such as a mail attachment or a Drive file. At the end, later steps get the named values from the file, for example the phone to message and the invoice number to put in the text.

## Before you start

- The flow is an automation. See [Build an automation flow](build-automation-flow.md).
- An earlier step gives the PDF as a file, for example **Download attachment** from Gmail or **Download file** from Google Drive. See [Send mail bills on WhatsApp](send-gmail-bills-on-whatsapp.md).
- The PDF is 10 MB or smaller.
- To read your own layout: a sample PDF of it, saved on your computer.

## How the step reads a PDF

- **Read PDF** belongs to the built-in **Formatter** app. It needs no account.
- It reads a typed PDF and a scanned one. For a scan it uses OCR and sets `scanned` to `true`. OCR can misread any digit, phone numbers too. Check the first runs against the original.
- It finds a value by a rule. A rule looks for a label such as `Party Mobile No :` on the left half of the page, the right half, or the whole page, and keeps the text after it.
- It never gives later steps the full text of the PDF. Invoices carry bank and tax details.
- Every page is checked. When 2 pages give different values for the same field, the file may hold more than one invoice. The field stays empty, so the file is not sent to a wrong party.
- A phone counts only when the file holds exactly one mobile number. A 10-digit number gets the **Default country code** in front.

## Steps

### Add the step

1. Open the flow in the builder. Click **+** after the step that gives the PDF. The **Add a step after** panel opens.
2. Scroll to **Apps** and click **Formatter**. Click **Read PDF**. The step lands on the canvas and its **Step** panel opens.
3. In **PDF file**, click the braces icon and choose the file key of the earlier step, for example `{{1.value[0].fileKey}}`. This field is required.
4. In **Template**, choose how to read the file. See the next parts.
5. Click **Test** to run the step on a real file. [VERIFY: Test button label and that Read PDF can be tested with a pinned file]

    [SCREENSHOT: the Read PDF step panel with PDF file, Template and Must find]

### Read a BUSY GST invoice

1. In **Template**, keep **BUSY GST Invoice**. It is the default.
2. Leave **Must find** as `name,phone`. The step fails when the name or the phone is missing.
3. Leave **Default country code** as `91`, or type your own digits.

The template reads these fields:

| Field | Read from | The label it looks for |
| --- | --- | --- |
| `name` | Left half | The line under `Party Details :` |
| `phone` | Left half | `Party Mobile No :` |
| `invoiceNo` | Right half | `Invoice No.` |
| `date` | Right half | `Dated :`, as `05-12-2026` |
| `amount` | Whole page | The amount after `Grand Total`, such as `12,500.00` |

Only the label's own line is read. An empty value never takes the next line's text.

### Add or change a field of your own

1. Under **Fields**, click **Add field**. A row with **Output field** and **Regex pattern** appears.
2. In **Output field**, type the name later steps will use, for example `gstin`.
3. In **Regex pattern**, type a pattern. The part in (brackets) is kept. For example `GSTIN[ \t]*:[ \t]*(\w+)`.
4. To change a field of the template, give the row the same name. Your rule replaces the template's rule.
5. To use only your own fields, choose **Custom** in **Template**. A custom step needs at least one field.

### Save a template from a sample PDF

Use this when your bills do not look like a BUSY invoice. You save the template once, and every flow can pick it.

1. In the step, open **Template** and choose **+ Upload sample PDF**. Pick a PDF from your computer.
2. The **New PDF template** window opens with the values Ohanvi found on the first page. It offers each `Label : value` pair, with the value beside it.
3. In **Template name**, type a name, for example `Sharma Traders bill`.
4. Tick each value to read. In **Field name**, name it. Name the customer's number field `phone` if a later step sends WhatsApp to it.
5. Click **Save template**. The step now shows the template in **Template**.

    [SCREENSHOT: the New PDF template window with 3 ticked values and their field names]

Things to know:

- Ohanvi offers only values written as `Label : value`, on the same line or with the value on the next line. A total inside a table has no such label. For it, use a **Fields** row on a **Custom** step.
- The window warns **This PDF is a scan, so numbers are read by OCR and sent as read. Check them against the original.** when the sample is a scan.
- The sample PDF is not kept.
- Each template has its own name in your workspace. Two live templates cannot share a name.

### Edit a template

1. In the step, choose the template in **Template**, then click **Edit template**.
2. Change the name or the ticked values. The window says **Every flow that uses this template changes with it.**
3. Click **Save template**.

An edit takes effect at once. You do not publish the flows again.

!!! warning "A saved template replaces the step's Fields"
    [VERIFY: with a saved template chosen, the step's own **Fields** rows are not used. Only the template's fields are read.]

## What the step gives later steps

`N` is the step's number in its path, and it can differ from the number on its card. Pick values with the braces icon. A Formatter step stores its result as `{{N.value[0].…}}`.

| Output | What it holds |
| --- | --- |
| `{{N.value[0].name}}`, `{{N.value[0].phone}}`, `{{N.value[0].invoiceNo}}`, `{{N.value[0].date}}`, `{{N.value[0].amount}}` | The BUSY GST Invoice fields. A saved template gives its own field names instead. |
| `{{N.value[0].missing}}` | The fields the step did not find |
| `{{N.value[0].pages}}` | The number of pages read |
| `{{N.value[0].scanned}}` | `true` when any page was read by OCR |
| `{{N.value[0].fileKey}}`, `{{N.value[0].fileName}}`, `{{N.value[0].mimeType}}` | The same file, so a WhatsApp template step can attach it |

The phone comes as digits with the country code, for example `919000000001`.

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **Map 'PDF file' to the fileKey of an earlier step, such as Download attachment.** | **PDF file** is empty, or it holds something that is not a stored file. | Pick the `fileKey` output of a step that downloads the file. |
| **Could not find phone in 'Invoice-1042.pdf'.** with **It must be one mobile number, written where the template looks.** | The file has no phone, 2 numbers in the field, or a layout the template does not read. | Check the file. For another layout, save a template from a sample of it. |
| **The pages show different values, so the file may hold more than one invoice.** | 2 pages of the file give different values for a **Must find** field. | Split the file so each invoice is its own PDF. |
| **The PDF is larger than 10 MB.** | The file is over the limit. | Send a smaller file. |
| **The file is empty or no longer available.** | The staged file is gone or has no bytes. | Run the flow again from the step that downloads the file. |
| **The template chosen for this step no longer exists. Choose another one.** or **The template '…' was deleted. Choose another one.** | The saved template was deleted. | Choose another template in **Template**, then publish. |
| **No "Label : value" pairs found in this PDF. Try a clearer copy.** | The sample has no label followed by a colon, or it is too blurry to read. | Upload a clearer sample, or use a **Custom** step with your own **Fields**. |
| **The PDF reader could not be reached. It will be retried.** or **The PDF reader is busy (429). It will be retried.** | The reading service is busy for a moment. | Wait. The run retries by itself. |

## Related

- [Build an automation flow](build-automation-flow.md)
- [Send mail bills on WhatsApp](send-gmail-bills-on-whatsapp.md)
- [Send Drive files on WhatsApp](send-drive-files-on-whatsapp.md)
- [Parse CSV, build CSV and flatten JSON](parse-csv-build-csv-and-flatten-json.md)
