---
title: Send IVR calls
description: Start an IVR campaign with New call - pick what the call is for, a ready message, a call flow or your own recording, the people to call, retries and the timetable, then follow its results.
---

# Send IVR calls

Call a whole list in one go with a ready message, your own recording, or a call flow. At the end, the campaign is running, people are called from your Plivo number, and each call's result shows in the campaign.

## Before you start

- Your calling number is set up and tested. See [Set up IVR calls](set-up-ivr-calling.md). Without it, **New call** shows **Set up your calling number first**.
- Your list is ready: a contact group, contacts you pick, or an Excel (.xlsx) or CSV file with a `phone` column.
- For a call flow, the flow is published. See [Build an IVR call flow](build-an-ivr-call-flow.md).
- For your own recording, it is uploaded. See [Add a recording](#add-a-recording).

## Steps

### Start a new call

1. Open **IVR Calls** in the left rail (under **More** if it is not pinned), then select **Overview** or **Campaigns**.
2. Click **New call**. The **New call** window opens.
3. Type a **Campaign name**, for example `December dues`. Only your team sees it.

<!-- SCREENSHOT TODO: add the image, then restore this line: ![The New call window with What for, What it says, Who to call and the timetable](../assets/screenshots/ivr-new-call-1-dialog.png) -->

### Choose what the call is for

Under **What for**, pick one:

| Type | Use it for |
| --- | --- |
| **Payment collection** | Money already due. One call to each person, or again through the day until you mark it paid. |
| **Invoice reminder** | A bill about to fall due. Calls on the days you pick, every month if you like. |
| **Notice** | One call to each person: invoice sent, appointment, order, holiday. |
| **Marketing** | Offers and greetings. Goes out only from a 140 number. |
| **Own recording** | Your own voice or jingle, played to everyone on the list. |

If the message has an offer or a promotion, turn on **It has an offer or a promotion**. Such calls must go out from a 140 number. Turn it off only for plain information.

For **Payment collection**, tick **These are genuine business dues, and not a personal matter or harassment.**

### Choose what it says

Under **What it says**, pick one:

- **Ready message** — Ohanvi's voice reads a ready message for this type. Pick the **Language**, a **Female voice** or **Male voice**, and **Your business name**, which the call says it is from. Click **Listen with an example** to hear it.
- **Call flow** — people press keys, type a number or talk to you. Pick a published flow that starts with **IVR call**. If there is none, the window shows **No published call flows** with **Open Flows**.
- **Recording** — pick one of your recordings, or **New recording…**.

To say each person's own amount, date or invoice number, turn on **Say something different to each person (optional)**, then click **Add a value**. Each value comes from a column of your list. Under **What people hear, in order**, check the full message.

### Choose who to call

Under **Who to call**, use one or more:

- **Contact groups** — pick groups from Contacts.
- **Pick contacts** — search by **Name or number** and add people.
- **Upload a list** — drop your Excel or CSV file. Click **Get a sample file** for the columns. The first row must have a `phone` column. Other columns can be said as values.

Repeats and anyone on your do-not-call list are left out. Under **Check before you start**, see **Will be called** and **Left out**.

### Set the timetable

1. Under **Calling**, choose **Start now**, or **Schedule for** a day and time.
2. Under **If not answered**, choose **Nobody** (no retry), **Try once more** or **Try [n] more times**, and how far apart: for example **Again every hour**, or **Keep trying all day**.
3. Set **Last call by**. Calls go out only inside your calling hours. Anything left waits for the next day.
4. For **Invoice reminder**, pick the days under **Remind on**, and turn on **Repeat every month** if needed.
5. Click **Start calling**.

### Follow a campaign

1. Open **IVR Calls**, then select **Campaigns**. Filter by **Any status** or **Any type**, or search by **Name or code**.
2. Click a campaign. Its pane shows **Results**, **People**, **What people pressed** and the **Timetable**.
3. Under **People**, each person shows their **Last result** and **Next call**. For a collection, click **Mark paid** when someone pays. The message **Marked paid. No more calls.** appears.
4. Click **Export** to download the list.
5. To pause, click pause; **Paused. Nobody is called until you resume.** Click **Resume** to go on.
6. To stop for good, click stop and confirm **Stop this campaign?**. Everyone on this list stops getting calls.

### Add a recording

1. Open **IVR Calls**, then select **Recordings**.
2. Click **Add recording**. The **Add a recording** window opens.
3. Type a name, for example `Diwali offer`.
4. Click **Choose the file** and pick an MP3 or WAV up to one minute long, under 12 MB. It plays exactly as you recorded it.
5. Click **Save recording**.

Everyone hears the same recording. To say each person's own details, use a ready message or a call flow with values.

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **No number can make these calls yet** | No tested number is set up. | Click **Open Overview** and finish setup. |
| **You need a 140 number for this** | The call has an offer, and your number is a landline. | Add a 140 number with its DLT header, or turn off **It has an offer or a promotion** for plain information. |
| **No phone numbers found in this file.** | The file has no `phone` column, or it is empty. | Add a column called `phone` to the first row of the file. |
| **No ready message for this yet.** | There is no ready message for this type and language. | Use a call flow or your own recording. |
| **This amount is too big to be said.** | A value is larger than the voice can say. | Check the amount column in your list. |
| **Keep the recording under 12 MB.** | The audio file is too large. | Shorten it, or save it at a lower quality. |

## Related

- [Set up IVR calls](set-up-ivr-calling.md)
- [Build an IVR call flow](build-an-ivr-call-flow.md)
- [Read replies and the call log](read-ivr-replies-and-call-log.md)
- [Contact groups](../crm/contact-groups.md)
