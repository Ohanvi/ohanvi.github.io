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

### Open New call

1. Open **IVR Calls** in the left rail (under **More** if it is not pinned), then select **Overview** or **Campaigns**.
2. Click **New call** at the top right. The **New call** window opens on step 1 of 4: **What for**, **What it says**, **Who to call** and **When**.

Click **Next** to go to the next step and **Back** to change an earlier one. Nothing is called until you click **Start calling** or **Schedule** on the last step.

### Step 1: What for

Pick one card, then click **Next**.

| Card | Use it for |
| --- | --- |
| **Payment collection** | Money already due. One call to each person, or again through the day until you mark it paid. |
| **Invoice reminder** | A bill about to fall due. Calls on the days you pick, every month if you like. |
| **Notice** | One call to each person: invoice sent, appointment, order, holiday. |
| **Marketing** | Offers and greetings. Goes out only from a 140 number. |
| **Own recording** | Your own voice or jingle, played to everyone on the list. |

![Step 1 What for of the New call window with Payment collection, Invoice reminder, Notice, Marketing and Own recording](../assets/screenshots/ivr-new-call-1-what-for.png)

| Callout | What it shows |
| --- | --- |
| 1 | The four steps: **What for**, **What it says**, **Who to call** and **When**. |
| 2 | The five kinds of call. Pick one. |
| 3 | **Next**. |

### Step 2: What it says

1. At the top, pick how the call speaks:
    - **Ready message** — Ohanvi's voice reads a ready message for this kind of call.
    - **Call flow** — people press keys, type a number or talk to you. Pick a published flow that starts with **IVR call**. If there is none, the step shows **No published call flows** with **Open Flows**. See [Build an IVR call flow](build-an-ivr-call-flow.md).
    - **Own recording** — pick one of your recordings, or click **Add recording**.
2. For a ready message, pick the **Message**, for example **EMI or bill due** (says name, amount, due date).
3. Under **Voice and name**, pick the **Language**, the **Voice**, **Your business name** (as the call says it) and the **Greeting**, for example **Usual**.
4. Under **What they hear**, read the full message. Words in brackets, like **[Name]** or **[Amount]**, are filled in for each person. Click **Listen** to hear it.
5. For a recording, you can still say each person's own amount, date or invoice number: under **Say something different to each person (optional)**, click **Add a value**. Each value comes from your list. **What people hear, in order** shows the full call. Click **Listen with an example** to hear it.
6. For **Own recording**, turn on **It has an offer or a promotion** if it advertises something. Such calls must go out from a 140 number. Turn it off only for plain information.
7. Click **Next**.

![Step 2 What it says with Ready message, the Message, Voice and name and What they hear](../assets/screenshots/ivr-new-call-2-what-it-says.png)

| Callout | What it shows |
| --- | --- |
| 1 | **Ready message**, **Call flow** or **Own recording**. |
| 2 | **Message**: the ready message this call reads. |
| 3 | **Voice and name**: **Language**, **Voice**, **Your business name** and **Greeting**. |
| 4 | **What they hear**, with **Listen**. |

### Step 3: Who to call

1. At the top, pick how to add people. You can use more than one:
    - **Upload a list** — drop your Excel (.xlsx) or CSV file. Click **Get a sample file** for the columns. The first row must have a `phone` column. Other columns, like `amount` or `due_date`, can be said in the call.
    - **Add people** — type each **Number**, the **Name** (optional), and for collections and reminders the **Amount** and **Due date**. Click **Next person** for another row. Copied from Excel? Paste it in a **Number** field and every line fills in.
    - **Contact groups** — tick groups from Contacts.
    - **Pick contacts** — search by **Name or number** and add people.
2. If everyone owes the same, tick **Same amount and due date for everyone** and type it once.
3. Check the count at the bottom left, for example **1 person ready**. Repeats and anyone on your do-not-call list are left out.
4. Click **Next**.

![Step 3 Who to call with Upload a list, Add people, Contact groups and Pick contacts](../assets/screenshots/ivr-new-call-3-who.png)

| Callout | What it shows |
| --- | --- |
| 1 | **Upload a list**, **Add people**, **Contact groups** and **Pick contacts**. |
| 2 | A person: **Number**, **Name**, **Amount** and **Due date**. |
| 3 | **Next person**. |
| 4 | **Same amount and due date for everyone**. |
| 5 | How many people are ready to be called. |

### Step 4: When

1. Choose when calls start. For an invoice reminder, pick the **First day**. For other calls, pick **Start now** or **Pick a day**, then the day.
2. Under **Calling**, set how often:
    - **Payment collection**: under **Calls**, pick **Once to each person**, or **Again every hour** until you mark it paid.
    - **Invoice reminder**: under **Remind on**, pick **1 day** or several days in a row.
    - Under **If not answered**, pick **Don't try again**, **Try once more**, **Try [n] more times** or, for reminders, **Keep trying all day**.
3. Under **Call from**, pick your Plivo number, for example **+91 80456 78900 · Main line**.
4. Optional: type a **Campaign name**, for example `December dues`. Only your team sees it.
5. For an invoice reminder, tick **Repeat every month** to call again on the same days next month.
6. Read the line under it, for example **Calls go out from 9 AM to 9 PM on each day. Nobody is called again that day once they hear it.**
7. Under **Check before you start**, check **Will be called**, **Left out**, **First call** and **Last call by**.
8. For payment collection and invoice reminders, tick **These are genuine business dues, and not a personal matter or harassment.**
9. Click **Start calling**, or **Schedule** for a later day. The campaign opens in **Campaigns**.

![Step 4 When with First day, Remind on, If not answered, Call from, Campaign name, Repeat every month and Schedule](../assets/screenshots/ivr-new-call-4-when.png)

| Callout | What it shows |
| --- | --- |
| 1 | **First day**. |
| 2 | **Remind on** and **If not answered**. |
| 3 | **Call from**: the Plivo number the calls go out from. |
| 4 | **Campaign name (optional)**. |
| 5 | **Repeat every month**. |
| 6 | The check you must tick for dues. |
| 7 | **Schedule**. It turns on when every required field is filled. |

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
