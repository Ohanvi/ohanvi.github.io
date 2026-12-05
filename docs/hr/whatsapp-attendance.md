---
title: Mark attendance on WhatsApp
description: Let staff check in, check out and take breaks by sending one word on WhatsApp. Turn it on, set the words, add named breaks, and read what HR records.
---

# Mark attendance on WhatsApp

Let staff mark attendance by sending one word, such as `in` or `out`, to your WhatsApp number. HR records the time against the person who owns that number and replies to them with the time.

## Before you start

- WhatsApp tasks is set up, so staff have a number to message. See [Set up WhatsApp tasks](../tasks/set-up-whatsapp-tasks.md).
- Your role has access to Task Manager. These settings are stored with WhatsApp tasks. Without it, the page says **No access to WhatsApp attendance**.
- Each staff member has their own WhatsApp number in **App User**. See [Add staff](add-staff.md).

## Steps

### Turn on WhatsApp attendance

1. In the sidebar, open **HR**, then click **WhatsApp attendance**. The status card at the top reads **Off**, **Needs setup** or **On**.
2. If the card says **Set up WhatsApp tasks first**, click **Open WhatsApp tasks settings** and finish that setup first.
3. Click **Turn on**. The card shows **Setting up…** while Ohanvi creates the attendance flow and WhatsApp template. The message **WhatsApp attendance is on.** appears.
4. Read the result under **Attendance set up**. It lists the attendance policy, how many staff were added, and the flows it made.

    [SCREENSHOT: WhatsApp attendance status card showing On, the Attendance set up result and the Run setup again button]

5. If the card says **These were left as drafts so your live version is not overwritten. Check them, then publish.**, click **Review and publish** beside each flow. Check the flow, then publish it.

Setup creates a **Default attendance policy** for your organisation if it has none. It never changes a policy you already have. You can click **Run setup again** at any time. It only adds what is missing.

If the card shows **Needs setup**, attendance is switched on but staff messages are not recorded yet. Click **Run setup**. A line starting **Not ready:** names any flow or template that is not live yet.

### Fix staff who can't use it yet

If some staff cannot be matched, the status card shows **… staff can't use it yet: they need their own WhatsApp number in App User.**

1. Click **Show** to see the names and the reason under each one. For example, the person has no WhatsApp number, or shares one with someone else.
2. Click **Add number** or **Fix number** beside the name. The person's **Edit** window opens.
3. Enter their own number, then click **Save**.

## Words staff send

A message counts only when it is exactly one of the words. `in` works, but `in at the shop` does not. Case, extra spaces and a full stop, `!` or `?` at the end are ignored.

| List on the page | What it records | Default words |
| --- | --- | --- |
| **In** | Check in | `in`, `check in`, `checkin`, `login`, `present`, `aa gaya`, `aa gayi`, `pahunch gaya`, `pahunch gayi` |
| **Out** | Check out | `out`, `check out`, `checkout`, `logout`, `bye`, `ja raha`, `ja rahi`, `nikal raha`, `nikal rahi` |
| **Lunch break begins** | A lunch or a break begins | `lunch`, `break` |
| **Lunch break ends** | The open break ends | `lunch end`, `break end`, `back` |

A start word that contains "lunch" records a **Lunch**. Any other start word records a **Break**.

### Use your own words

1. On the **WhatsApp attendance** page, find the **Punch words** card.
2. Under **In**, **Out**, **Lunch break begins** or **Lunch break ends**, click **Add a word to …**.
3. Type the word and press Enter. The word appears as a chip and is saved straight away. Press Esc to close the box.
4. To remove a word, click the **×** on its chip. Each list must keep at least one word.
5. To go back to the defaults, click **Reset to defaults**. The message **Back to the default words.** appears.

You can also edit these words in **WhatsApp tasks → Settings → What staff can type**, under **Attendance**.

Each list holds up to 30 words, and each word up to 40 characters. Ohanvi refuses a word that:

- is already on another list, for example the same word for **In** and **Out**
- is already a task command, such as `2 done`
- contains a word WhatsApp keeps for opting in or out of messages

!!! note "Your own words on a separate staff number"
    Your own words work when staff write to your business number. On a separate staff number, they work once the staff assistant flow from the latest setup is live. Click **Repair setup** in **WhatsApp tasks → Settings**, then publish the new draft of **WhatsApp tasks: staff assistant**. [VERIFY: the **Punch words** card still says only the default words punch on a separate staff number. The latest staff assistant flow reads the team's own words]

### Try a message

1. In the **Try a message** card, type what a staff member would send, for example `aa gaya`.
2. Read the result:
    - **Counts as In** means HR records it and replies to the staff member.
    - **A command, not a punch** means it is a task or attendance command.
    - **Not a punch word** means it goes on to WhatsApp tasks. Add it under **Punch words** if staff really send it.

## Add a named break

A named break, such as a tea break or a site visit, is its own word that starts a break with that name. Staff end it with a **Lunch break ends** word, such as `back`.

1. In the **Your own attendance commands** card, click **New command**. The **New WhatsApp command** window opens with **Break punch in HR** picked.
2. In **Command name**, type the break's name, for example `Tea break`.
3. Under **What staff type**, type a word, for example `tea`, and press Enter.
4. Click **Create & open flow**. The flow opens in the flow builder.
5. Check the step **Start break: Tea break**, then publish the flow.

    [SCREENSHOT: Your own attendance commands card with a Tea break command and its words]

The card lists each command with its words. Its switches are in **WhatsApp tasks → Settings**, in the **Your own commands** card. See [Make your own command](../tasks/set-your-own-command-words.md#make-your-own-command).

### Words for attendance reports

The **What staff can type** card lists the commands staff send to ask for their attendance. To add your own words for them:

1. Click **Add your own words**. Pick the command under **Does the same as**.
2. Type the phrase under **Words**, for example `meri hazri {period}`. Check it under **Try it**.
3. Click **Save**. A message says **Words saved**.

See [Read attendance reports and the dashboard](attendance-reports-and-dashboard.md).

## What staff get back

HR replies to every word with the time it recorded.

| Staff sends | Reply |
| --- | --- |
| An **In** word | **Checked in at 9:32 AM.** |
| An **Out** word | **Checked out at 6:05 PM.** |
| `lunch` | **Lunch break started at 1:10 PM.** |
| `break` | **Break started at 4:00 PM.** |
| A named break, such as `tea` | **Tea break started at 4:00 PM. Send "back" when you're done.** |
| A **Lunch break ends** word | **Lunch break ended at 1:40 PM.**, **Break ended at 4:15 PM.** or **Tea break ended at 4:15 PM (15 min).** |

When HR cannot record the word, it replies with the reason instead:

| Reply | Why |
| --- | --- |
| **You already checked in at 9:32 AM today.** | They sent an **In** word twice. The first time is kept. |
| **You haven't checked in today, so there's nothing to check out from. Please check in first.** | They sent an **Out** word with no check-in today. |
| **You haven't checked in today. Please check in first.** | They started a break before checking in. |
| **You've already checked out today.** | They started a break after checking out. |
| **You're already on lunch since 1:10 PM.** | A lunch or break is still open. A named break shows its name, for example **You're already on Tea break since 4:00 PM.** |
| **You're not on a break right now.** | They sent a **Lunch break ends** word with no open break. |
| **You can't check in today: you're on approved leave.** | The day is approved leave. A holiday or week off gets a similar reply. |
| **Your number isn't linked to a staff profile yet. Please ask your admin to add it.** | No active person has this WhatsApp number. |
| **Attendance isn't set up for you yet. Ask your admin to set it up in HR.** | Setup has not run, your organisation has no active attendance policy, or the person has no HR record. |

## What HR records

- **Check-in and check-out:** the time of each, saved on that day's attendance record with source **WhatsApp**. The **Source** column on the dashboard shows it.
- **Late:** a check-in after the shift start plus the policy's grace time counts as late. Without a shift start, lateness is not judged.
- **Status:** at check-out, HR sets the day's status from the time between check-in and check-out, against the shift's expected hours.
- **Breaks:** each lunch or break is saved with its start, end and name, so the dashboard can show **On break** and which break. Breaks are recorded only. They don't change worked hours, the day's status or payroll.
- **Second check-out:** if staff send an **Out** word again the same day, the check-out time moves to the later time.
- **Open breaks at check-out:** checking out ends any break that is still open, at the check-out time.

WhatsApp replies never state worked hours, because breaks are not deducted from them.

### Night shifts

A break can end after midnight. Ohanvi treats a check-in from the last 20 hours as still open, so `back` after midnight ends the break that began before it.

[VERIFY: night-shift check-out after midnight. The check-out looks only for a record on the new date, so an **Out** word after midnight may get **You haven't checked in today…**]

## Daily attendance messages

- **Check-in reminder:** staff not checked in by a set time get **You haven't checked in yet today. Reply *in* when you begin work.** Turn it on in **WhatsApp tasks → Settings → Daily messages**.
- **Evening report:** with attendance on, the evening report holds the day's attendance in the same message as the tasks.

See [Set up task reminders and the daily summary](../tasks/whatsapp-task-reminders-and-summary.md).

## Turn WhatsApp attendance off

1. On the **WhatsApp attendance** page, click **Turn off** on the status card. The message **WhatsApp attendance is off.** appears.
2. The card reads **Off** and **Staff messages are not recorded as attendance.**

Your attendance policy stays as it is. Staff words such as `in` become ordinary messages, and the evening report leaves attendance out.

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| The card shows **Needs setup** | Setup has not run, or no active attendance policy exists. | Click **Run setup**. |
| Staff get **Attendance isn't set up for you yet. Ask your admin to set it up in HR.** | Setup has not run, or the person has no HR record. | Click **Run setup again**. Click **Show** to see staff who can't use it yet. |
| Staff get **Your number is on more than one staff profile (…)** | Two people share the sender's number. | Give each person their own number. See [Add staff](add-staff.md#one-whatsapp-number-one-person). |
| Staff get **Attendance on WhatsApp needs the HR licence. Please contact your admin.** | Your workspace has no HR licence. | Ask your workspace owner to add HR. |
| A word you added does nothing | The message had other words in it, or the staff assistant flow on a separate staff number is an older version. | Ask staff to send the word alone. Click **Repair setup** in WhatsApp tasks and publish the new draft. |
| A new flow stays in **Draft** | Setup kept your live version and made a new draft. | Click **Review and publish**, check the flow, then publish it. |

## Related

- [Add staff](add-staff.md)
- [Read attendance reports and the dashboard](attendance-reports-and-dashboard.md)
- [Set up WhatsApp tasks](../tasks/set-up-whatsapp-tasks.md)
- [Set your own command words](../tasks/set-your-own-command-words.md)
- [Reminders and the daily summary](../tasks/whatsapp-task-reminders-and-summary.md)
