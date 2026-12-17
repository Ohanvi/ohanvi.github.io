---
title: Use WhatsApp task commands
description: What staff can type, tap or say on WhatsApp to list, begin, finish, give and remind tasks, send photo proof and ask for documents.
---

# Use WhatsApp task commands

Run your tasks from WhatsApp: list them, begin and finish them, give work to others, set reminders and send photo proof. Share this page with your staff. Each reply also updates the **WhatsApp Tasks** board.

## Before you start

- Your admin has set up WhatsApp Tasks. See [Set up WhatsApp Tasks](set-up-whatsapp-tasks.md).
- You are on the staff list with your WhatsApp number. See [Add staff](../hr/add-staff.md).
- You have the number your team uses for tasks saved in your phone.
- You have sent `hi` to that number once, so it can send you messages freely.

## How your message is read

Ohanvi checks a message in this order and stops at the first match:

1. A button you tapped, or a reply to a task card.
2. An attendance word, such as `in` or `out`, if attendance on WhatsApp is on.
3. A built-in command, such as `2 done` or `my tasks`.
4. Your team's own words, such as `2 khatam`. See [Set your own command words](set-your-own-command-words.md).
5. Your team's own commands, such as `tea break`. See [Make your own command](set-your-own-command-words.md#make-your-own-command).
6. Anything else goes to the task assistant (AI), if AI is on for your team.

Capital letters do not matter. A full stop or `!` at the end is ignored. A `?` at the end turns a change into a question, so `2 done?` does not finish the task.

Your admin can remove a built-in word, for example when the team uses its own word instead. A removed word is no longer read as a command.

Send `help` (or `menu`, or `?`) at any time. The reply lists the commands in groups, such as **See your tasks**, **Update a task** and **Add new**, then your team's own words and the buttons **My tasks** and **Today**. Admins and managers also see their own commands under **Admins & managers**, with the projects and team attendance commands.

## Steps

### See your tasks

1. Send `my tasks`. `tasks`, `task` and `my task` work the same. The reply is **Task List for …:** with each open task numbered, its status and due time.
2. Read the line **Progress: …% (… Done)** and the footer **Reply *1 done* or *1 begin* to update a task.**

Other lists:

| Send | You get |
| --- | --- |
| `today tasks` (or `today`, `aaj`) | Today's tasks. |
| `completed tasks` | What you finished in the last 7 days. |
| `personal tasks` | Tasks you gave yourself. |
| `my reminders` | Your coming reminders. |
| `tasks #Project` | Your tasks in one project, for example `tasks #Website`. |

The numbers belong to the last list you got. They work for 12 hours by default. Your admin can change this.

### Update a task by its number

1. Send `my tasks` to see the numbers.
2. Send the number and a word, for example `2 done`. `task 2 done` works too.

| Send | What happens |
| --- | --- |
| `2 begin` | Task 2 is in progress. `2 in progress` and `2 shuru` work too. |
| `2 done` | Task 2 is done. `2 complete` and `2 ho gaya` work too. You get the updated list back. |
| `2 paused` | Task 2 moves to **Paused** on the board. |
| `2 discuss` | Task 2 moves to **Discuss** on the board. |
| `2 cancel` | Task 2 is cancelled. Only the person who gave it, or an admin, can cancel. |
| `2 #Website` | Task 2 is added to the **Website** project. |

The number plus any board column name works too, for example `2 review` for a column your team named **Review**.

### Use the buttons on a task card

When someone gives you a task, you get a card such as **New Task from …** with the task, notes and due time.

1. Tap **Begin** when you pick up the work. In Hindi or Hinglish, the button reads in that language.
2. Tap **Done** when it is finished. The reply is **Task marked as COMPLETED** with the task name.

    [SCREENSHOT: WhatsApp New Task card with the Begin and Done buttons]

You can also swipe to reply to a card and type `done` or `begin`. That acts on the task in the card, without a number. A reminder card has the buttons **In progress** and **Done**.

### Add a task for yourself or a reminder

1. Send `add my task call the supplier`. `add task call the supplier` and `my task: call the supplier` work too. The task goes on your personal list.
2. Send `remind me at 5 pm to call the client`. The reply is **Reminder Scheduled** with the time. The reminder arrives at that exact time.

A reminder needs a time. Times like `5 pm`, `5:30 pm tomorrow`, `monday 11 am` and `kal shaam 5 baje` work. Each reply has a **Cancel** button if you change your mind.

`add task for Ravi …` is not your own task. It goes to the task assistant, which gives it to Ravi.

### Give a task to someone

1. Send `assign fix the printer to Rahul by 5 pm`. The time is optional.
2. Read the reply **Task Created & Assigned** with **To**, **Task** and **Due**. Rahul gets the task card.

The person can also come first: `assign task to Rahul to fix the printer by 5 pm`. Common misspellings, such as `asign`, work too.

With AI on, you can write it as you would say it: `Rahul, fix the printer by 5 pm` or `Rahul ko printer theek karna hai kal tak`. Write `urgent` to mark it urgent.

- For a due time, `by 5 pm today`, `by tomorrow 11 am` and `by EOD` work. A day with no hour means 6 PM that day.
- If 2 people match the name, the reply asks you to send it again with the full name.
- If no one on the staff list has that name, the message goes to the task assistant.
- A small spelling mistake in the name still finds the person when you give a task, for example `prnv` for Pranav or `Sunta` for Sunita. The name must start with the same letter and have at least 3 letters. In a typed command, the name must match exactly.
- Work with no name gets **Who should do …?** with an example to send again, for example `assign Send the invoice to Name`. A name with no work gets **What should … do?**. For yourself, **What is the task?** shows `add my task Call the supplier`. A reminder with nothing to remind about gets **What should I remind you about?**.
- If your team turned on **Confirm before assigning**, you first get a draft with **Confirm**, **Edit** and **Cancel**. A draft more than a day old is dropped.
- If your team allows only admins and managers to give tasks, you can still add tasks for yourself.

### Send a voice note

Hold the microphone and say what you would type, for example "Rahul, fix the printer by 5 pm". Ohanvi turns it into text and reads it like a typed message.

- Your admin must keep **WhatsApp voice notes** on under **Settings → Features → AI**. See [Turn AI features on or off](../settings/turn-ai-features-on-or-off.md).
- A sentence in your own words also needs AI on.
- If the voice note could not be turned into text, the reply is **I couldn't hear that voice note. Please type it.**

### Change a task by chat (AI on)

Send the number and the change in your own words, for example `2 kal tak kar do` (move task 2 to tomorrow) or `3 Ravi ko de do` (give task 3 to Ravi). Only the person who gave the task, or an admin, can change it. The assignee gets a notice.

### Send a photo or file as proof

1. Swipe to reply to the task card, and attach a photo, video or document.
2. Optional: type `done` as the caption to attach it and finish the task in one go.
3. Read the reply **Photo added to "…".**

If you send a file without replying to a card, it goes to your only task that is in progress. If you have none or several, the reply asks **Which task is this for?** Voice notes and stickers are not saved as proof.

If your team turned on **Photo proof to finish**, `done` works only after a photo or file is attached.

### Ask for a document (AI on)

Send the document's name, for example `send the GST certificate` or `GST certificate bhejo`. If your admin has shared the file, it arrives in the chat. If several files match, the reply lists them so you can pick one.

### Repeat a task (AI on)

Send `every Monday stock check` or `har Monday stock check`. The reply confirms the schedule and the first date. To end it, say `turn off` with its name, for example `turn off Monday stock check`. Your admin can also manage these in the **Recurring** tab.

### Talk to the assistant (AI on)

Say hello, or ask for today's date, for example `hi` or `aaj kya date hai`. The assistant answers in one short line, with the usual help buttons. A message that is not about tasks gets **I can only help with tasks. Type one of these:** followed by the commands you may use.

## Commands for admins and managers

Admins can use these for everyone. A manager can use them for the people below them in HR.

| Send | You get |
| --- | --- |
| `team report` | Today's numbers per person. |
| `pending team tasks` | Your team's open tasks. |
| `completed team tasks` | Your team's finished tasks. |
| `send task reminder` | Each person in your team gets their own list of open tasks. |
| `send Asha task reminder` | Only Asha gets her list of open tasks. |
| `@Ravi tasks` | One person's tasks. They are not messaged. |
| `@Ravi 2 cancel` | Cancels task 2 on Ravi's list. |
| `delete task 2 @Ravi` | Deletes task 2 on Ravi's list. It stays on the board under **Cancelled**. |
| `projects` | All projects. |
| `create project Website Redesign` | A new project. The reply gives its tag without spaces, `#WebsiteRedesign`. |

After `send task reminder`, the reply is **Sent to … staff; … had no open tasks.** It works once an hour per team. A second try in the same hour gets **Already sent this hour. Try again next hour.**

To send one person's list, write the name after `send`. These work the same way: `send Asha pending tasks`, `send pending tasks to Asha`, `send task reminder to Asha` and `Asha ko pending tasks bhejo`. Writing `send all pending tasks to all staff` or `send all task reminders` sends to the whole team. The reply to one person is **Sent Asha their open tasks: 3.** Each person can be sent their list once an hour.

- You can send only to people in your own team. Others get **You can send reminders only to your own team.**
- A person with no open tasks gets nothing. The reply is **Asha has no open tasks.** It does not use up the hour.
- `send reminder to Asha` can also mean a new reminder for Asha, so an unknown name there goes to the task assistant.

The `help` reply lists `assign … to … by …` under **Admins & managers:**. Staff can still give tasks while **Who can give tasks** is **Everyone**.

If attendance on WhatsApp is on, attendance commands work too. See [Mark attendance on WhatsApp](../hr/whatsapp-attendance.md).

## When AI is off

Commands, buttons, card replies, punch words and photos still work. Typed `assign … to … by …` and `remind me at … to …` still work. Any other sentence gets **AI is off. Type one of these:** followed by the list. Admins get **AI is off for WhatsApp tasks. Turn it on in Settings → Features → AI → WhatsApp tasks and attendance.** instead. Documents by chat and repeating tasks by chat need AI.

If AI is on but could not read a message, the reply is **I couldn't read that right now. Type one of these:** with the list.

## Messages from people not on the staff list

- **Separate staff number:** someone not on the list gets **This WhatsApp number is for staff tasks only. Please contact us on our main number.** at most once a day. Your admin can change this text.
- **Business number:** customers keep getting your chatbot. Tasks answers only people on the staff list.

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **Send *my tasks* first to see the numbers.** | You have no recent list, or it is older than the time limit. | Send `my tasks`, then the number. |
| **There is no task 5 in your last list.** | The number is not on your last list. | Send `my tasks` and use a number from it. |
| **That task isn't yours.** | Only the assignee, the person who gave it, their manager or an admin can change a task. | Send `my tasks` and pick one of yours. |
| **Send a photo of the work first** | Your team requires photo proof to finish. | Reply to the task card with a photo, with `done` as the caption. |
| **Only admins and managers can send task reminders to the team.** | You sent `send task reminder` without a team. | Ask your manager or an admin. |
| **I couldn't hear that voice note. Please type it.** | The voice note was not turned into text. | Type the message, or ask your admin to check **WhatsApp voice notes**. |
| A command that used to work is no longer understood | Your admin removed that word. | Send `help` to see your team's words. |

## Related

- [Set up WhatsApp Tasks](set-up-whatsapp-tasks.md)
- [Set your own command words](set-your-own-command-words.md)
- [Set up task reminders and the daily summary](whatsapp-task-reminders-and-summary.md)
- [Move tasks across the board](move-tasks-on-board.md)
