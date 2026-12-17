---
title: Set up WhatsApp Tasks
description: Pick the WhatsApp number your staff message, add staff, get the task message templates approved, and choose whether flows answer staff.
---

# Set up WhatsApp Tasks

Connect a WhatsApp number to Tasks so your staff can get, begin and finish their tasks by chatting with it. At the end, staff on your list get new tasks on WhatsApp, and their replies update the **WhatsApp Tasks** board.

## Before you start

- You are the account owner, a Super Admin or a System Admin. Everyone else sees the settings read-only, with **Only a Super Admin or System Admin can change these settings.**
- Your role can open WhatsApp tasks. Without it, the **WhatsApp tasks** row is hidden. See [Manage team members, roles and permissions](../settings/roles-and-permissions.md).
- A WhatsApp number is connected. See [Connect your WhatsApp number](../whatsapp/connect-whatsapp-number.md).
- You know each staff member's WhatsApp number. You add them in **Settings → App User**. See [Add staff](../hr/add-staff.md).

## Choose how staff messages arrive

Staff can reach Tasks in 2 ways. You pick one under **More settings → Number options**.

| Option | How it works | Choose it when |
| --- | --- | --- |
| **Use a separate number only for staff** | Staff write to a number used only for tasks. Ready-made task flows read every message and answer it. This is where setup starts. | You have a spare number. |
| **Staff message this number** | Staff write to your normal business number. Tasks answers people on your staff list. Everyone else keeps getting your chatbot. | You want one number for customers and staff. |

The trade-off in plain terms:

- **Separate number:** every message to it is read as a task command, so customers must not use it. The number must be set to **Automation flows only**. You publish the task flows once, and you can edit them like any other flow. Someone not on your staff list gets a short reply, at most once a day.
- **Your business number:** customers and staff share the number. With **Staff messages through flows** off, Tasks answers staff itself, using the login of the admin who turned it on. If that admin is switched off, replies stop until another admin clicks **Use my login**. With it on, which is the default, flows answer, as in the next part.

### Let flows answer staff on your business number

On your business number, you can have the same ready-made flows answer staff instead. Staff then get the same replies, and you can see and change every step in **Flows**. Your own commands also need this. See [Make your own command](set-your-own-command-words.md#make-your-own-command).

1. Open **Settings → Features** and check that **Staff messages through flows** is on. It is on unless an administrator turned it off. See [Turn AI features on or off](../settings/turn-ai-features-on-or-off.md#open-features) for the **Features** page.
2. Back in **WhatsApp tasks → Settings**, open **More settings → Number options** and click **Repair setup**. Ohanvi drafts the task flows for your business number.
3. Open **Flows**, then review and publish each **WhatsApp tasks: …** flow.

Flows answer only while **WhatsApp tasks: staff assistant** is live on that number. Task notices, reminders and reports go out through their own flow while it is live. If a flow is paused or still a draft, Tasks sends that message itself. To go back, turn **Staff messages through flows** off.

[VERIFY: switching to **Staff message this number** pauses **WhatsApp tasks: staff assistant**. With **Staff messages through flows** on, check whether you must publish or resume it again after the switch]

Either way, task messages to someone who has not written in the last 24 hours go out as approved WhatsApp templates. See [The 24-hour window and templates](whatsapp-task-reminders-and-summary.md#the-24-hour-window-and-templates).

## Steps

### Open the settings

1. In the left panel, under **Task**, click **WhatsApp tasks**. The **WhatsApp tasks** page opens with the tabs **Today**, **Analytics**, **Recurring** and **Settings**.
2. Click **Settings**. A status card is at the top. Its first line reads, for example, **Needs action · 2 of 5 ready** or **Working · 5 of 5 ready**.
3. Click **Details** to see each check and its button. The card opens by itself when something needs action.

Every field on this tab saves itself. The top bar shows **Saving…**, then **Saved**.

### Run setup

1. On the status card, beside **Pick the WhatsApp number your staff will message**, click **Set up**. The **Set up WhatsApp tasks** window opens.
2. Under **Staff WhatsApp number**, pick the number.
3. Click **Set up**. Ohanvi creates the task assistant, the **WhatsApp Tasks** board and the message templates. A message says **WhatsApp tasks are set up. Finish under More settings → Number options.**

    [SCREENSHOT: Set up WhatsApp tasks window with the Staff WhatsApp number list open]

If you plan to use your business number, you still run setup first. **Staff message this number** stays locked with **Set up WhatsApp tasks first.** until you do. [VERIFY: which number to pick in the setup window when the team will switch to the business number right after]

### Finish a separate staff number

1. Open **WhatsApp → Configuration**, open the staff number and set **Who answers** to **Automation flows only**. Until you do, the status card shows **Staff messages don't reach Tasks yet**.
2. Back on the **Settings** tab, open **More settings**. Open the **Number options** row.
3. Under **Task automations**, click **Publish all**. The number in brackets counts the flows not yet published, for example **Publish all (6)**. A message says **Published 6 task automations**.
4. Check that each flow shows **Live**.

Setup creates these flows:

| Flow | What it sends |
| --- | --- |
| **WhatsApp tasks: staff assistant** | Answers every staff message: commands, buttons, photos, punch words and free text. |
| **WhatsApp tasks: reminders** | Reminders before a task is due, follow-ups and the morning lists. |
| **WhatsApp tasks: daily summary for owners** | The evening report, with attendance when it is on. |
| **WhatsApp tasks: tell the assignee** | The new task card, with **Begin** and **Done** buttons. |
| **WhatsApp tasks: tell the creator when it's done** | A notice to the person who gave the task. |
| **WhatsApp tasks: change notice** | A notice to the assignee when the task is changed. |

With WhatsApp attendance on, setup also adds **WhatsApp attendance: check-in reminder**. See [Mark attendance on WhatsApp](../hr/whatsapp-attendance.md).

If you edit a flow later, it shows **Changes waiting**. The live version keeps running until you publish again. To open the flows, click **Open Automations**. See [Use Tasks and HR steps in flows](../flows/use-tasks-and-hr-steps-in-flows.md).

!!! warning "Running setup again"
    Setup rewrites **WhatsApp tasks: staff assistant** while it is still a draft. If it is live, setup adds a new draft version instead, and the live one keeps running. Check that draft before you publish it, or your own edits to the flow are replaced.

### Or switch to your business number

1. Open **More settings → Number options**.
2. Click **Staff message this number**.
3. Under **Business number staff write to**, pick the number. Numbers set to **Automation flows only** are not offered.
4. Read the confirmation **Staff message …?** and click **Switch**. The task templates are sent to Meta again for this number.
5. Check the line **Replies use …'s login**. If it names someone who has left, click **Use my login**.

To go back, click **Use a separate number only for staff**. Pick the number in **Pick the separate staff number**, click **Next**, then **Switch**. Staff get no reply on the separate number until its flows are live.

### Add staff

1. In the **Staff on WhatsApp** card, click **Add staff**. **Settings → App User** opens. Add each person with their WhatsApp number. See [Add staff](../hr/add-staff.md).
2. Come back to **Settings**. Each person appears under **Staff on WhatsApp** with their number. People who have not written yet show **Waiting for hi** and are listed first.
3. Click a person's row to open their task settings. Each change saves itself.
    - **Other names**: what others call them in messages, for example "Ravi ji". Press Enter after each one.
    - **Reply language**: **Org default** uses the language under **Daily messages**.
    - **Admin**: can see the team list and cancel anyone's task.
    - **Gets the evening report**: receives the evening report for the team.
4. Ask each person to send `hi` to the number once. Their row then shows **Active**.

    [SCREENSHOT: Staff on WhatsApp card with the Admin, Manager and Evening report badges and one row open]

A person shows **Manager** when someone reports to them in HR. Managers can use team commands for the people below them. With many staff, use **Search staff** or **Show … more staff**.

The **WhatsApp Tasks** board follows this list. People who are switched off or lose their WhatsApp number leave its members and assignee pickers. Tasks already given to them keep their name.

### Check the message templates

1. On the status card, read the line **… of … message templates approved**.
2. If some are waiting, Meta usually answers within a few hours. Click **Check again** later.
3. If one needs a fix, click **Fix**. **WhatsApp → Templates** opens. See [Create a WhatsApp message template](../whatsapp/create-message-template.md).

Under **More settings → Number options**, **Repair setup** resubmits templates that were never sent. It also re-creates anything missing. Your tasks and settings stay.

## Try a message

Use the **Try a message** card to check how a message would be read before staff send it.

1. Type a message under **Message to try**, for example `2 done`.
2. Read the result: **Built-in command**, **Your own words → …** or **No match**.
3. For **No match**, click **Add as your own words** to give the message a meaning. See [Set your own command words](set-your-own-command-words.md).

## AI on or off

Short commands, buttons, punch words and photos never use AI. Free-text messages do.

| | AI on | AI off |
| --- | --- | --- |
| `2 done`, `my tasks`, buttons | Work | Work |
| `assign fix the printer to Rahul by 5 pm` | Works | Works |
| "Rahul, fix the printer by 5 pm" (free text) | Read by the task assistant | Staff get **AI is off. Type one of these:** and the list |
| "Send the GST certificate" (a document) | Sent if it is shared with the assistant | Not available |
| Hindi or Hinglish sentences | Understood | Only the commands and your own words |

An admin who writes free text while AI is off gets **AI is off for WhatsApp tasks. Turn it on in Settings → Features → AI → WhatsApp tasks and attendance.** and the list.

AI is switched on or off under **Settings → Features**: the **AI** switch, and below it **WhatsApp tasks and attendance**. Staff voice notes are turned into text only while **WhatsApp voice notes** is on. Only an administrator can change these. See [Turn AI features on or off](../settings/turn-ai-features-on-or-off.md).

## Attendance on WhatsApp

Staff can also mark attendance on the same number. You switch it on in **HR → WhatsApp attendance**. It needs WhatsApp Tasks set up first. See [Mark attendance on WhatsApp](../hr/whatsapp-attendance.md).

## Other settings

These sit under **More settings**. Each row shows what is set now. Click it to change it.

| Row | Setting | Default | What it does |
| --- | --- | --- | --- |
| **Rules** | **Confirm before assigning** | **Off: assign straight away** | With **When assigning to someone else** or **Always**, a task given by chat first comes back with **Confirm**, **Edit** and **Cancel** buttons. |
| **Rules** | **Who can give tasks** | **Everyone** | With **Admins and managers**, a manager gives tasks only to the people below them in HR. Anyone can always add a task for themselves. |
| **Rules** | **Photo proof to finish** | Off | A task can be marked done by chat only after a photo or file is sent for it. |
| **Documents staff can ask for** | — | **None shared** | Files from Knowledge Base that staff can ask for by chat. |
| **Times and replies** | **Timezone** | India (IST) | Due times, "today" and the daily messages follow this clock. |
| **Times and replies** | **Reply to unknown numbers** | Default text | Sent at most once a day to a number not on your staff list (separate number only). |
| **Times and replies** | **List numbers like "2 done" work for (hours)** | 12 | How long a number from the last list stays valid. 1 to 48. |

Reminders, follow-ups, extra reports and the **Daily messages** card are covered in [Set up task reminders and the daily summary](whatsapp-task-reminders-and-summary.md).

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **Staff messages on the separate number get no reply until the automations are live** | The task flows are still drafts. | Click **Publish** on the status card, or **Publish all** under **More settings → Number options**. |
| **Staff messages don't reach Tasks yet** | The separate number still answers with the chatbot or the inbox. | Set **Who answers** to **Automation flows only** in **WhatsApp → Configuration**. |
| **Staff messages on this number don't reach Tasks** | Staff write to your business number, but it is set to **Automation flows only**. | Change who answers it in **WhatsApp → Configuration**, or pick another number. |
| **The login Tasks replies with is switched off** | The admin whose login sends replies was deactivated. | An active admin opens **More settings → Number options** and clicks **Use my login**. |
| **… people have no WhatsApp number: …** | These people are in **App User** without a WhatsApp number. | Click **Add number** and add it. |
| Staff get no new-task messages | Templates are not approved yet, and they have not written in 24 hours. | Ask them to send `hi`. Wait for approval, then click **Check again**. |
| Flows don't answer staff on your business number | **Staff messages through flows** is off, or **WhatsApp tasks: staff assistant** is not live on that number. | Turn the switch on, click **Repair setup**, and publish the flow. |

## Related

- [Use WhatsApp task commands](use-whatsapp-task-commands.md)
- [Set your own command words](set-your-own-command-words.md)
- [Set up task reminders and the daily summary](whatsapp-task-reminders-and-summary.md)
- [Add staff](../hr/add-staff.md)
- [Mark attendance on WhatsApp](../hr/whatsapp-attendance.md)
