---
title: Run Python in a Code step
description: Write a short Python script in a flow's Code step to calculate, reshape or clean the data of an earlier step, and pass the result to the next step.
---

# Run Python in a Code step

Add a **Code** step that runs your own Python on the data of an earlier step. At the end, the flow has a calculated or reshaped value, such as a GST amount or a cleaned list, for the next steps to use.

## Before you start

- The flow is an automation. See [Build an automation flow](build-automation-flow.md).
- An earlier step gives the data to work on, as a list of records or one record, for example **Parse CSV** or an app step that finds rows. See [Parse CSV, build CSV and flatten JSON](parse-csv-build-csv-and-flatten-json.md).
- The **Code** step is switched on for your workspace. It is on unless an administrator turned it off.
- You can read a short Python script. The step is for small jobs, not for calling other services.

## How the Code step works

- **Code** belongs to the built-in **Formatter** app. It needs no account.
- The script gets the step's input as `_items` (a list) or as `_item` (one record), depending on **Mode**. Each record looks like `{"json": {...}}`.
- The script gives its result back with `return`. Return one object, or a list of objects.
- The script has no files and no network. It can import only these modules: `base64`, `calendar`, `collections`, `copy`, `csv`, `dataclasses`, `datetime`, `decimal`, `difflib`, `enum`, `fractions`, `functools`, `hashlib`, `html`, `itertools`, `json`, `math`, `operator`, `random`, `re`, `statistics`, `string`, `textwrap`, `time`, `typing`, `unicodedata`, `urllib.parse` and `uuid`.
- It cannot reach your secrets, your data or other services. Each run is separate and keeps nothing.
- Only Python is supported.

| Limit | Value |
| --- | --- |
| Time | At most 30 seconds. **Time limit (seconds)** can lower it. |
| Memory | 512 MB |
| Script size | 50,000 characters |
| Input | 5 MB |
| Output | 1 MB |
| Printed text kept in **logs** | 10 KB |

## Steps

### Add the step

1. Open the flow in the builder. Click **+** after the step that gives the data. The **Add a step after** panel opens.
2. Scroll to **Apps** and click **Formatter**. Click **Code**. [VERIFY: Code is listed under Formatter, or searched as "Code"]
3. In **Language**, keep **Python**.
4. In **Mode**, choose how the script runs:
    - **Run once for all items**: the script runs one time and sees every record in `_items`.
    - **Run once for each item**: the script runs once per record and sees it as `_item`.
5. In **Input items**, click the braces icon and choose the output of the earlier step, for example `{{1.value[0].rows}}`. It must be a list of records or one record. Plain text is refused.
6. In **Code**, write the script. This field is required.
7. Optional: in **Time limit (seconds)**, type a number from 1 to 30. The default is 30.
8. Click **Test** to run the script on real data.

    [SCREENSHOT: the Code step with Mode, Input items and the script box]

### Write the script

The **Code** field is a large box with fixed-width text, made for scripts.

Calculate one value from the first record:

```python
return {"gst": _items[0]["json"]["amount"] * 0.18}
```

Work on every record in **Run once for all items**:

```python
out = []
for item in _items:
    row = item["json"]
    out.append({
        "name": row["name"].strip().title(),
        "phone": "91" + "".join(c for c in row["phone"] if c.isdigit())[-10:],
    })
return out
```

Work on one record in **Run once for each item**:

```python
row = _item["json"]
return {"total": float(row["qty"]) * float(row["rate"])}
```

Notes on writing it:

- End with `return`, so the next step gets a result.
- Use `print(...)` to see values while you test. The text shows in **logs**.
- Return numbers as numbers and text as text. They reach the next step as you return them.

### Use the result in later steps

`N` is the step's number in its path. It can differ from the number on its card. Pick values with the braces icon.

| Output | What it holds |
| --- | --- |
| `{{N.value[0].items}}` | Every object the script returned, as a list |
| `{{N.value[0].first}}` | The first object. For the example above, `{{N.value[0].first.gst}}` is the GST amount. |
| `{{N.value[0].count}}` | How many objects the script returned |
| `{{N.value[0].logs}}` | The text the script printed |

To send a message for each object, add **Repeat for each** after the step and pick `{{N.value[0].items}}`.

!!! note "A retry runs the script again"
    Ohanvi may run the step again after a failure. The script has no files or network, so it cannot send or save anything twice, but it should give the same answer each time. Do not depend on the time or on random numbers for its result.

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **The Code step is not switched on for your workspace. Ask an administrator to turn it on in Settings.** | An administrator turned the step off for your workspace. A flow published before that also stops. | Ask an administrator to turn it on again. |
| **The code runner is not switched on for this server.** | The runner is off for your environment. | Ask your Ohanvi contact. |
| **Write the code to run.** | **Code** is empty. | Write a script that ends with `return`. |
| **The code is longer than 50000 characters.** | The script is too long. | Shorten it, or split it over two **Code** steps. |
| **'Input items' must be a list or an object, not plain text.** | **Input items** holds text, not records. | Pick the output that is a list or an object, for example `{{1.value[0].rows}}`. |
| **'Input items' is not valid JSON.** | The value is JSON text that does not parse. | Fix the JSON, or pick the output of a step. |
| **Every input item must be an object.** | The list holds numbers or text, not records. | Pass a list of records. |
| A message that starts with `import of '…' is not allowed in a Code step` | The script imports a module outside the list. | Use only the listed modules. |
| `TIMEOUT` | The script ran longer than the time limit. | Do less work per run, for example use **Run once for each item**. |
| `MEMORY` or `RESOURCE_LIMIT` | The script used more than 512 MB, or too much CPU. | Process fewer records at a time. |
| `OUTPUT_TOO_LARGE` | The result is over 1 MB. | Return only the values you need. |
| `SYNTAX_ERROR` or `CODE_ERROR`, with a line number | A mistake in the script. | Fix the line shown, then **Test** again. |
| `INVALID_RESULT` | The script returned something that is not an object or a list of objects. | Return an object or a list of objects. |

## Related

- [Parse CSV, build CSV and flatten JSON](parse-csv-build-csv-and-flatten-json.md)
- [Use ChatGPT, Claude and Gemini in a flow](use-chatgpt-claude-gemini-steps.md)
- [Read a PDF in a flow](read-a-pdf.md)
- [Build an automation flow](build-automation-flow.md)
