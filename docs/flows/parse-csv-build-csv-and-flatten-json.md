---
title: Parse CSV, build CSV and flatten JSON
description: Use the Formatter steps Parse CSV, Build CSV and Flatten JSON to turn CSV text into rows, rows into CSV text, and nested JSON into flat fields.
---

# Parse CSV, build CSV and flatten JSON

Add a built-in step that reshapes data between two other steps. At the end, a flow can loop over the rows of a CSV, write a list as a CSV file's text, or read nested JSON as one field per value.

## Before you start

- The flow is an automation. See [Build an automation flow](build-automation-flow.md).
- Your role can create and change flows. See [Understand flows and the Flows list](flows-overview-and-list.md).
- An earlier step or the trigger gives the data to reshape: CSV text, a list of rows, or a JSON object.

## The three steps

All three belong to the built-in **Formatter** app. It needs no account, so the step panel shows **What to send** and **Test**, without numbers.

| Step | What it does | It gives later steps |
| --- | --- | --- |
| **Parse CSV** | Splits CSV text into rows, up to 500. The first line is the header unless you turn it off. | `{{N.value[0].rows}}`, `{{N.value[0].headers}}`, `{{N.value[0].count}}` |
| **Build CSV** | Writes a list of rows as CSV text, up to 5000 rows. Columns default to every key seen. | `{{N.value[0].text}}`, `{{N.value[0].count}}` |
| **Flatten JSON** | Turns nested JSON into one key per value, such as `order.id` or `items.0.sku`. | `{{N.value[0].flat}}`, `{{N.value[0].count}}` |

`N` is the step's number on the canvas.

## Steps

### Add the step

1. Open the flow in the builder. Click **+** after the step whose data you want to reshape. The **Add a step after** panel opens.
2. Scroll to **Apps** and click **Formatter**. Its actions open.
3. Click **Parse CSV**, **Build CSV** or **Flatten JSON**. The step lands on the canvas and its **Step** panel opens.

    [SCREENSHOT: the Add a step after panel with Formatter open, showing Parse CSV, Build CSV and Flatten JSON]

You can also type the step's name in **Search steps**. See [Add an app step to a flow](add-an-app-step.md).

### Turn CSV text into rows (Parse CSV)

1. In **CSV text**, pick the field that holds the CSV. Click the braces icon beside the box and choose it. This field is required.
2. Optional: click **+2 more fields** to show the options.
3. In **Delimiter**, type the character between columns, for example `;`. It must be one character. Left empty, it is a comma.
4. Leave **First line is a header** untouched when the first line names the columns. **Default: on** shows under it.
5. When the first line is already data, set **First line is a header** to off. The switch can show off before you touch it, so click it until it is saved as off. [VERIFY: the switch's start state when the field is empty]
6. Under **Test**, click **Test this step**. Check the rows and the count.

    [SCREENSHOT: a Parse CSV step with CSV text filled in and the test result showing rows, headers and count]

Each row is keyed by its header. With the header `order_id,item,qty`, a **For each** loop reads `{{item.order_id}}`. To loop over the rows, add a **For each** step and type `{{N.value[0].rows}}` in **For each item in**.

How the headers are read:

- Without a header line, the columns are named `col1`, `col2` and so on. An empty header cell also gets a `colN` name.
- A header that repeats gets a number, for example `phone` and `phone_2`.
- Quotes, commas and line breaks inside a quoted cell are kept. Blank lines are skipped.

!!! tip "A CSV sent to a webhook is already split"
    A flow started by a webhook that receives a CSV body gets the rows as `{{trigger.rows}}`. You need no **Parse CSV** step. See [Start a flow from a webhook](start-a-flow-from-a-webhook.md#send-a-csv-file).

### Turn rows into CSV text (Build CSV)

1. In **Rows**, pick a list of rows, for example `{{trigger.rows}}`. You can also type a JSON list, for example `[{"order_id": "1042", "qty": 2}]`. This field is required.
2. Optional: click **+3 more fields** to show the options.
3. In **Columns**, type the columns to write, in order, as a JSON list. Example: `["order_id", "item", "qty"]`. Left empty, every key in the rows becomes a column.
4. In **Delimiter**, type the character between columns. It must be one character. Left empty, it is a comma.
5. Optional: turn on **Also keep + and - cells as text**. See the note below.
6. Under **Test**, click **Test this step**. The result's `text` holds the CSV.

Use `{{N.value[0].text}}` in a later step that takes text. The first line is always the header. A cell that holds a list or object is written as JSON. A missing value is an empty cell.

!!! note "Cells that start with = or @"
    Spreadsheets run a cell that starts with `=` or `@` as a formula. **Build CSV** puts a `'` in front of such cells, so they stay text. **Also keep + and - cells as text** does the same for cells that start with `+` or `-`. Leave it off when the data has numbers such as `+91…` phones or negative amounts, because they get a `'` too.

### Turn nested JSON into flat fields (Flatten JSON)

1. In **Source object**, pick a JSON object, for example `{{trigger.order}}`. You can also type a JSON object. This field is required.
2. Optional: click **+1 more field**. In **Key separator**, type the text that joins the names. Left empty, it is a dot (`.`).
3. Under **Test**, click **Test this step**. Check the keys under `flat`.

For example, `{"order": {"id": "1042"}, "items": [{"sku": "A1"}]}` becomes `order.id` and `items.0.sku`. A list counts from 0. An empty object or list stays as its own value.

!!! warning "Use another separator to read one value"
    A later step reads a field path dot by dot. So `{{N.value[0].flat.order.id}}` finds nothing when the key itself is `order.id`. Set **Key separator** to `_`, then read `{{N.value[0].flat.order_id}}`. [VERIFY: whether the field picker offers dotted keys from the step's sample]

To pass all the keys on at once, use `{{N.value[0].flat}}` as one value. For example, in **Data to send (JSON)** of a **Send to Zapier / Pabbly** step, type `{ "order": "{{N.value[0].flat}}" }`.

### Save and publish

1. Click **Save**.
2. Click **Publish**. A required field left empty stops the publish. See [Build an automation flow](build-automation-flow.md#save-and-publish).

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **The delimiter must be one character.** | **Delimiter** holds more than one character, such as `tab` or `;;`. | Type one character, for example `;`. |
| **The CSV has a quote that is never closed.** | A cell opens a `"` and never closes it. | Fix the source file, or send the cell with its closing `"`. |
| **The CSV has … rows; one step handles at most 500. Split the file.** | **Parse CSV** got more than 500 rows. A loop walks at most 500. | Send the file in parts of 500 rows or fewer. |
| **More than 5000 rows to write.** | **Build CSV** got more than 5000 rows. | Build the CSV in smaller parts. |
| **'rows' must be a list; it is empty.** or **'rows' is not valid JSON.** | **Rows** points at a missing field, or the typed list is broken. | Pick the list again with the braces icon, or fix the JSON. Similar messages name `columns` or `source`. |
| **Two fields flatten to the same key '…'. Use another separator.** | The source has both `a.b` as one key and `a` → `b` nested. | Set **Key separator** to `_` or another text. |
| **The source has more than 2000 fields to flatten.** or **The source is nested more than 30 levels deep.** | The object is too large for one step. | Flatten a smaller part, for example one nested object such as `{{trigger.order.shipping}}` instead of `{{trigger.order}}`. |

## Related

- [Add an app step to a flow](add-an-app-step.md)
- [Start a flow from a webhook](start-a-flow-from-a-webhook.md)
- [Test a step and pin sample data](test-a-step-and-pin-sample-data.md)
- [Build an automation flow](build-automation-flow.md)
