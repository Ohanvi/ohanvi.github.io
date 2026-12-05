---
title: Send a template and wait for a button tap
description: Send a WhatsApp template with quick-reply buttons from a flow, pause the run until the person taps one, and give each button its own path.
---

# Send a template and wait for a button tap

Send an approved WhatsApp template with quick-reply buttons, then hold the run until the person taps a button or the wait ends. Each button you tick gets its own path on the canvas, so the flow does something different for each answer.

## Before you start

- Your role can create and change flows. See [Understand flows and the Flows list](flows-overview-and-list.md).
- You have an approved template with quick-reply buttons. For example, a template that asks `Has order {{1}} been dispatched?` with the buttons `Dispatched` and `Not yet`. See [Create a WhatsApp message template](../whatsapp/create-message-template.md).
- The template is approved on the WhatsApp account of the number the step sends from. See [Send a WhatsApp template](../whatsapp/flow-action-and-condition-steps.md#send-a-whatsapp-template).

## How the wait works

- The step sends the template like a normal template step. Then the run pauses on this step.
- A tap on one of the template's quick-reply buttons ends the wait. A typed reply does not.
- Only the first tap counts, and only from the person the template went to. A tap after the wait has ended is not counted.
- While the run waits, the tap belongs to the flow. The chatbot, AI replies and other automatic replies do not also answer it. This works on every connected number, including one set to **Team Inbox only**.
- If nobody taps before the wait ends, the run carries on as "no tap".
- If the template is held back and not sent, for example because the same message was already sent, the step does not wait. The run takes the **No tap** path, as if the wait ran out.

The step gives later steps these fields. `N` is the wait step's number.

| Field | What it holds |
| --- | --- |
| `{{N.outcome}}` | `REPLIED` when a button was tapped, `TIMED_OUT` when the wait ran out or nothing was sent. |
| `{{N.button}}` | The words on the tapped button, for example `Dispatched`. Empty when nothing was tapped. |
| `{{N.buttonId}}` | The button's id from WhatsApp. |
| `{{N.repliedAt}}` | When the button was tapped. |

## Steps

### Turn on the wait

1. Open the flow in the builder. Click the **+** where the message should go. The **Add a step after** menu opens.
2. Under **Apps**, open **WhatsApp** and click **Send template**. You can also add an **Action** step and choose **Send a WhatsApp template** in **This step will**.
3. Fill in **Send to**, **Template** and the variables. See [Send a WhatsApp template](../whatsapp/flow-action-and-condition-steps.md#send-a-whatsapp-template). If the template has more than one language, choose one in **Language** first.
4. Turn on **Wait for a button tap**. The line under it reads **The run pauses until they tap a button or the wait ends.** The switch shows only when the chosen template has quick-reply buttons.
5. Next to **Wait up to**, type a number and choose **minutes**, **hours** or **days**. The wait starts at 1 day. It can be from 1 minute to 30 days.

The step now sends the template and then waits. With nothing ticked under **Paths**, the flow carries on after the wait on the same line.

[SCREENSHOT: template step panel with Wait for a button tap turned on, the Paths ticks and Wait up to]

### Give buttons their own paths

1. Under **Paths**, tick each button that needs its own path. Each button row reads **Own path**.
2. To do something when nobody taps, tick **No tap (wait ran out)**.
3. Read the note under the ticks. With a tick, it reads **Anything not ticked goes down one "Everything else" path.**
4. Look at the canvas. The template card shows a split badge, with the tooltip **Takes a path per button tapped**. Each path's line carries a chip: the button's words, **No tap ·** with the wait (for example **No tap · 1 day**), or **Everything else**.
5. Click the dashed **+** box at the start of a path and add its first step. Any step can go first, including a **Wait**.
6. Repeat for each path. In the step panel, **Paths (from the template's buttons)** lists each path with its first step, or **Nothing yet**.

A path left empty ends the run there. **Everything else** is always the last path. It takes a tap on a button you did not tick and, when **No tap (wait ran out)** is not ticked, a wait that ran out or a template that was not sent.

For example, tick `Dispatched` and **No tap (wait ran out)**. The flow gets 3 paths:

| Path | Runs when | Example next step |
| --- | --- | --- |
| `Dispatched` | The person taps `Dispatched`. | Update the order's row in Google Sheets. |
| **No tap · 1 day** | Nobody tapped within 1 day. | Send a reminder template. |
| **Everything else** | The person taps `Not yet`. | Message your team. |

[SCREENSHOT: canvas with the template card, its split badge and the Dispatched, No tap and Everything else chips]

### Change or remove the paths

- To remove a path, untick its button. A path that still holds steps stays, and the step is flagged until you move or delete those steps.
- To send without waiting, turn off **Wait for a button tap**. If a path still holds steps, the paths stay and the step is flagged. Clear the paths first.
- If you pick another template, the paths follow its buttons. A path for a button the template no longer has is flagged.

Nothing on the paths is deleted for you. Steps are only removed when you delete them.

### Use the tapped button without paths

1. Leave every box under **Paths** unticked. The note reads **Nothing ticked: the flow carries on after the wait, and later steps can still check which button was tapped.**
2. Add a **Continue only if…** step after the wait.
3. Under **Only continue if**, click **Add condition**. Set **Field** to `{{N.button}}`, choose **is**, and type the button's words in **Value**, for example `Dispatched`.

You can also put `{{N.button}}` in a message, for example `They answered: {{N.button}}`.

### Test the wait

Click **Run test** in the builder. See [Test a flow and fix failed runs](test-and-monitor-flows.md).

- With **Don't send, just show me**, nothing is sent and the step does not wait. Its output reads `Dry test run: nothing was sent, so there is no tap to wait for.` The run takes the **No tap** path, or **Everything else** when **No tap (wait ran out)** is not ticked.
- With **Send the replies to my phone**, the template goes to your phone. Tap a button there to end the wait.

Both choices appear only for a flow that starts from a WhatsApp message. Any other test sends the template to its real recipient.

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **Wait for a button tap** does not show | The template has no quick-reply buttons, or its language is not chosen yet. | Pick a template with quick-reply buttons and choose its **Language**. |
| **Wait for a tap: give from 1 minute to 30 days.** | **Wait up to** is 0 or longer than 30 days. | Set a wait from 1 minute to 30 days. |
| **"…" has no quick-reply buttons, so nobody can answer this wait. Pick a template with buttons.** | The template has no quick-reply button to tap. Publish is refused. | Pick a template with quick-reply buttons, or turn off **Wait for a button tap**. |
| **"…" is no longer ticked, but its path still holds steps. Move or delete them to remove the path.** | You unticked a button whose path has steps. | Move or delete the steps on that path, or tick the button again. |
| **Wait for a button tap is off, but its paths still hold steps. Clear the paths first, or turn the wait back on.** | The wait was turned off while its paths held steps. | Move or delete the steps on the paths, or turn the wait back on. |
| **These paths were made for a template's buttons, but the step before them no longer waits for a tap. Clear the paths, then delete this split.** | The paths were left after the wait was turned off. | Move or delete their steps, then delete the split. |
| **The template has no "…" button any more, so its path never runs. Move its steps, then delete the path.** | The template changed, or you picked another one. | Move the steps to another path, then delete the old path. |
| The run always takes **No tap** | The person typed a reply, tapped after the wait ended, or never got the message. | Ask them to tap a button. Make **Wait up to** longer, and check the send in the run's output. |

## Related

- [Build an automation flow](build-automation-flow.md)
- [Use the Action step and conditions in a flow](../whatsapp/flow-action-and-condition-steps.md)
- [Test a flow and fix failed runs](test-and-monitor-flows.md)
- [Create a WhatsApp message template](../whatsapp/create-message-template.md)
