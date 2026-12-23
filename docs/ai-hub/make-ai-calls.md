---
title: Make AI calls and read the call log
description: Have your AI call one contact, make call templates, run a calling campaign to a list, and read, listen to or take over calls in the AI Hub call log.
---

# Make AI calls and read the call log

Once AI calling is set up, your AI can call one person, or a whole list in a campaign. At the end, the calls have gone out and each one is in the **Call log** with its summary, result, transcript and recording.

## Before you start

- AI calling is set up and live. See [Set up AI calling](set-up-ai-calling.md).
- The people you call have a phone number in **Contacts**, and they may be called: you have their consent, and they are not on your do-not-call list.
- Outgoing calls go out only inside your calling hours (**Settings** → **Voice Calling** → **Rules & options**), and never outside 9 am to 9 pm.

## Steps

### Call one contact

1. Open **Contacts** in the left rail, then open the contact.
2. Click **AI Call**. The **AI call to [name]** window opens.
3. Under **Which AI speaks**, keep **Your phone AI (Train AI)**, or pick an AI agent with its own knowledge.
4. Check the line **Ready to call**. Outside calling hours it reads **Outside calling hours** and offers **Schedule call** instead.
5. Click **Call now**. The window shows the call as it goes. When it ends, it shows the **Result**, **Length** and **Summary**.

If the contact asked not to be called, the button reads **AI Call — contact asked not to be called** and cannot be clicked.

### Make a call template

A template is a call you run again: who calls, and the script they say. Campaigns use templates.

1. Open **AI Hub**, then select **Call templates**.
2. Click **New template**. The **New call template** window opens.
3. Type a **Template name**.
4. Under **The agent**, choose who calls: **The all-in-one assistant** (your phone AI from Train AI) or one of your AI agents.
5. Under **Script: what the agent says on the call**, type the script. Click **Insert:** to add a field filled in for each person, such as `{{name}}` or `{{company}}`. For example: `Namaste {{name}}, {{company}} se call hai. Aapke order ke baare mein…`
6. Optional: under **Test on my mobile**, type a 10-digit Indian mobile number and call it to hear the script on a real call. A test call is charged like a normal call.
7. Click **Save template**.

On every call, the agent says who is calling, why you are calling and your script, a line or two at a time. If the person cuts in with a question, it answers from your Knowledge, then ends the call itself.

<!-- SCREENSHOT TODO: add the image, then restore this line: ![Call templates with a template open on the right showing Who calls, How the call opens and What it records](../assets/screenshots/ai-calling-templates-1-list.png) -->

### Run a calling campaign

A campaign has your AI call a set of people from Contacts with a call template, a few at a time.

1. Open **AI Hub**, then select **Campaigns**.
2. Click **New campaign**.
3. Type a **Campaign name**. Only your team sees it.
4. Under **Template**, pick a call template. If you have none, the window shows **Make a call template first**.
5. Under **Who to call**, choose **Contact groups** or **Pick contacts**. You can also upload a CSV file or paste numbers, one per line, like `9876543210,Asha`.
6. Under **Schedule**, choose **Start now**, or pick a date and time at least 5 minutes from now.
7. Tick **I confirm these people may be called: the consent and do-not-call rules for them are respected.**
8. Click **Start calling now** or **Schedule campaign**.

Open the campaign from the list to set more before launch:

- **Sequence** — **Attempts per person**, **Gap between attempts**, **Double dial**, and **Auto-schedule callbacks**.
- **Numbers** — the numbers it calls from and **Calls at once**. These can still change after launch.
- **WhatsApp follow-up template** — sent to people still not reached after the last attempt.
- **Test call** — click **Call me** to hear Conversation 1 on your own phone before anyone else does. Test calls do not count.

Contacts, screening and the sequence lock at launch. To change them, duplicate the campaign.

The **Analytics** tab shows **Dialed**, **Connected**, **Converted**, **Conversion rate**, **Dials over time** and the **Disposition mix**.

![A campaign open with its setup, sequence and analytics](../assets/screenshots/ai-calling-campaigns-1-pane.png)

### Read the call log

1. Open **AI Hub**, then select **Call log**. Every call your AI placed or answered is listed, newest first.
2. Use the boxes at the top to filter: **All calls**, **Callbacks owed**, **Complaints** and **Queries**.
3. Filter by **Incoming** or **Outgoing**, by **Handled by** (**AI only**, **AI → teammate**, **A teammate took it**), and by date, such as **Last 7 days**.
4. In **Search name, number or what was said**, type a name, number or words from the call.
5. Click a call to read **What happened**, the summary, the result and the transcript, and to play the recording.
6. To call the person again, click **Call again**.

### Listen in or take over a live call

Calls your AI is on show at the top of the **Call log** under **On call now**.

1. Click **Listen** to hear the call. Click **Stop listening** to stop.
2. Click **Take over** to talk to the caller yourself. Your phone rings; pick up to join. Add your phone first with **My phone** at the top of the screen.
3. Click **End call** to end it. The AI says goodbye to the caller and hangs up.

Turn on **Pass callers to a person** to keep callers who ask for a person on the line while your team is rung. Off, the AI tells them a teammate will get back to them soon.

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **Outside calling hours** | It is outside your calling hours or outside 9 am to 9 pm. | Click **Schedule call**, or change your hours in **Rules & options**. |
| **Choose at least one contact.** | Nobody is picked in the campaign. | Pick contacts, a group, a file or paste numbers. |
| **Pick a time at least 5 minutes from now.** | The start time is too close. | Pick a later time, or **Start now**. |
| **Confirm the consent and do-not-call rules.** | The confirm box is not ticked. | Tick it, then start again. |
| **Add your phone first** | You took over or tested without a saved phone. | Click **My phone** and add your mobile number. |
| **No calls match** | The search or a filter matches no call. | Clear the search or a filter, or pick another box. |

## Related

- [Set up AI calling](set-up-ai-calling.md)
- [Make and publish an AI agent](make-an-ai-agent.md)
- [Train how the AI answers](train-ai.md)
- [Send IVR calls](../ivr/send-ivr-calls.md)
- [Contact groups](../crm/contact-groups.md)
