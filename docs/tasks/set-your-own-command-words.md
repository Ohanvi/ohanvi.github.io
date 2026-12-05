---
title: Set your own command words
description: Teach WhatsApp Tasks the words your staff already use, remove built-in words you don't want, and make new commands that run a flow.
---

# Set your own command words

Add the words your staff already use for the built-in task commands, for example `2 khatam` for **Done**, and make new commands of your own, such as `tea break`. At the end, your words work on WhatsApp and appear in the `help` reply.

## Before you start

- WhatsApp Tasks is set up. See [Set up WhatsApp Tasks](set-up-whatsapp-tasks.md).
- You are the account owner, a Super Admin or a System Admin. Others can view the commands but not change words.
- You know which built-in command each phrase should stand for. See [Use WhatsApp task commands](use-whatsapp-task-commands.md).

## How your own words work

- Each phrase stands for one command. It does the same thing and follows the same rules.
- A built-in command wins over your words. If a message is already a built-in command, your words are not checked.
- You can remove a built-in word. Staff then use your word instead. Every command must keep at least one word.
- The whole message must match the phrase. Capital letters do not matter. A full stop, `!` or `?` at the end is ignored.
- A `?` at the end turns a change into a question. `2 khatam?` does not finish task 2.
- Button taps and replies to a task card are never read as your own words.

### Blanks

A blank is the part of the message that changes each time. Type it in curly brackets.

| Blank | Stands for | Example phrase | Staff send |
| --- | --- | --- | --- |
| `{n}` | The task's number in the last list, 1 to 99 | `{n} khatam` | `2 khatam` |
| `{name}` | A person on the staff list | `{name} ka kaam` | `Ravi ka kaam` |
| `{task}` | What needs to be done | `note {task}` | `note order more paper` |
| `{time}` | A due time or reminder time | `{name} ko {task} do {time} tak` | `Ravi ko stock check do 5 pm tak` |
| `{project}` | A project tag | `{project} ke kaam` | `Website ke kaam` |
| `{period}` | A day or month, for attendance | `meri hazri {period}` | `meri hazri october` |

Some commands need a blank. For example, **Done** needs `{n}`. For a command that takes a task number, you can type the phrase with a real number: `2 khatam` is saved as `{n} khatam`.

## Steps

### Add words for a command

1. In the left panel, under **Task**, click **WhatsApp tasks**, then click **Settings**.
2. Find the **What staff can type** card. Commands are listed under **Staff** and **Admins & managers**, then under **Tasks**, **Attendance** and **Your own commands**. Click **Show all …** to see every one.
3. Type in **Search commands or words…** to find a command, for example `done`.
4. Beside the command's green chips, click **+ Add**.
5. Type the phrase, for example `2 khatam`, and press Enter. The phrase appears as a new green chip and saves itself.

    [SCREENSHOT: What staff can type card with a command row, its green chips and the + Add box open]

Rows marked **Fixed words**, such as `delete task {n} @{name}`, cannot be changed.

With attendance on WhatsApp, the **Attendance** rows include the punch words, such as **check in for the day**. Words you add there work like the ones in HR. See [Mark attendance on WhatsApp](../hr/whatsapp-attendance.md#use-your-own-words).

### Rename or remove a word

1. Click a green chip to rename it. Edit the text, then press Enter.
2. Click the **×** on a chip to remove it. A message says **Removed "…".** Click **Undo** to bring it back.

Removing a built-in word works the same way. A command must keep at least one word. If you remove its last one, you see **Keep at least one word for '…'.**

### Try a message first

1. In the **Try a message** card, type a message as staff would send it, for example `2 khatam`.
2. Read the result:
    - **Your own words → …** means your words matched.
    - **Built-in command** means the message already works without your words.
    - **No match** means staff would get the help list or the task assistant.
3. For **No match**, click **Add as your own words**. The **What should "…" mean?** window opens.
4. Pick the command, or type in **Search commands**. A message says **Added "…".**

To give the phrase a new meaning instead, click **Make a new command instead**. See [Make your own command](#make-your-own-command).

### Pick the meaning language

Use the language tabs at the top of **What staff can type** to read the meanings in English, Hindi or Hinglish. This changes only what you see in the app.

## Make your own command

An own command is a new WhatsApp word that runs a flow you choose, for example `tea break` to start a named break. It is not one of the built-in commands.

!!! note "Where own commands work"
    Own commands work on a separate staff number. On your business number, they work only when **Staff messages through flows** is on under **Settings → Features**. Otherwise the card shows **Own commands require "Staff messages through flows"**. See [Let flows answer staff on your business number](set-up-whatsapp-tasks.md#let-flows-answer-staff-on-your-business-number).

1. In the **Your own commands** card, click **New command**. The **New WhatsApp command** window opens.
2. In **Command name**, type a name, for example `Tea break`.
3. Under **What staff type**, type a word or phrase, for example `tea`. Press Enter or click **Add**. Add as many as you need.
4. Under **Start from**, pick a starter:

    | Starter | What the flow does |
    | --- | --- |
    | **Break punch in HR** | Starts a named break (like Tea break) and confirms back on WhatsApp. |
    | **Message each staff member** | Sends every active staff member a WhatsApp message you write in the flow. |
    | **Create a task** | Saves the message as a task for the admin and replies Saved. |
    | **Blank flow** | An empty staff command flow you build step by step. |

5. Click **Create & open flow**. The new flow opens in the flow builder as a draft. Its start shows **Staff command** with your words.
6. Change the steps if you need to, then publish the flow. See [Build an automation flow](../flows/build-automation-flow.md).

    [SCREENSHOT: New WhatsApp command window with Command name, What staff type and the Start from list]

Back in the card, the command shows its status: **Live**, **Paused**, **Draft** or **Switched off**. Use **Publish**, **Pause** or **Resume** beside it, or **Open flow** to edit it. Its words also appear under **Your own commands** in **What staff can type**, where you can add or remove them.

### Who can use own commands

| Switch | What it does |
| --- | --- |
| **Own commands** | Turns all your own commands on or off. On by default. |
| **Staff can use them** | When off, only admins and HR managers can use own commands and see them in `help`. On by default. |

A command that fails again and again is **Switched off**. Open the flow to see why, and turn it back on there.

## Rules for phrases

| Rule | Why |
| --- | --- |
| Up to 50 phrases per team, each 1 to 80 characters. Attendance commands and own commands count toward the 50. Punch words do not. | Keeps matching fast. |
| Include every blank the command needs, and no blank it does not have. | The command cannot run without it. |
| Use each blank once, with at least one word between 2 blanks. | Otherwise Ohanvi cannot tell where one ends. |
| Include at least one word besides the blanks. | A bare `{n}` would catch every number. |
| Do not save a phrase that is already a command, such as `done`, or a punch word, such as `in`. | The built-in one would always win anyway. |
| Do not save the same phrase twice. | One phrase can mean only one thing. |
| Do not use start, stop, subscribe or unstop. | WhatsApp uses these words to opt people in and out, and answers them itself. |

Attendance commands can also get words in **HR → WhatsApp attendance**. See [Mark attendance on WhatsApp](../hr/whatsapp-attendance.md).

## How staff see your words

When staff send `help`, the reply lists the built-in commands, then **Your team's words:** with your phrases and live own commands. If there are more than fit, it ends with **…and … more in the app**. With AI off, the same list follows **AI is off. Type one of these:**.

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **"…" needs {n} for this action.** | The command needs a blank the phrase does not have. | Add the missing blank, or type the phrase with a number such as `2`. |
| **"…" is already a command.** | The phrase is a built-in command, like `done`. | Leave it out. Staff can already send it. |
| **"…" is already an attendance keyword.** | The phrase is a punch word, like `in`. | Pick another phrase. |
| **"…" can't use start, stop, subscribe or unstop: WhatsApp keeps those words for opting in and out.** | The phrase holds a WhatsApp opt-in or opt-out word. | Use another word, such as `begin` or `turn off`. |
| **Keep at least one word for '…'.** | You removed the last word of a command. | Add another word first, then remove this one. |
| An own command does nothing | The flow is not **Live**, a switch is off, or your business number has **Staff messages through flows** off. | Publish the flow, check the 2 switches, and read the note in the card. |

## Related

- [Use WhatsApp task commands](use-whatsapp-task-commands.md)
- [Set up WhatsApp Tasks](set-up-whatsapp-tasks.md)
- [Use Tasks and HR steps in flows](../flows/use-tasks-and-hr-steps-in-flows.md)
- [Manage opt-in and opt-out words](../whatsapp/manage-opt-in-and-opt-out-words.md)
