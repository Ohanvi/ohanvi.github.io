---
title: Build an AI receptionist for a clinic or salon
description: Let an AI agent book, move and cancel appointments on WhatsApp, send reminders through a flow, and follow up on missed visits.
---

# Build an AI receptionist for a clinic or salon

Let patients or customers book, move and cancel appointments by writing to your WhatsApp number. At the end, an AI agent answers them, a flow sends your reminders, and a second flow follows up on missed visits. Anything the agent cannot do alerts your team on Telegram.

This is three flows, because every flow starts from one thing. Each has a ready-made starter.

| Starter | Starts when | What it does |
| --- | --- | --- |
| **AI receptionist for a clinic** | Someone writes to your WhatsApp number | The AI agent answers and handles their appointment |
| **Appointment reminder on WhatsApp** | A reminder falls due | Sends the reminder with your approved template |
| **Missed appointment follow-up** | An appointment is marked as missed | Waits 1 hour, then offers a new time |

## Before you start

- Your WhatsApp number is connected. See [Connect your WhatsApp number](../whatsapp/connect-whatsapp-number.md).
- You have set up services, providers and booking rules. See [Take bookings on WhatsApp](../appointments/take-bookings-on-whatsapp.md) and [Set booking rules and reminders](../appointments/set-booking-rules-and-reminders.md).
- You can open **AI Hub** → **AI Agents** and make an agent there. If you cannot see it, ask your admin. See [Manage team members, roles and permissions](../settings/roles-and-permissions.md).
- For reminders and the follow-up, you have approved WhatsApp templates. See [Create a WhatsApp template](../whatsapp/create-message-template.md).
- For the team alert, a Telegram bot is connected. See [Connect an app](connect-apps-for-flows.md).
- Your role can create and change flows. See [Understand flows and the Flows list](flows-overview-and-list.md).

## What the agent can do

Start the agent from the **Receptionist** library agent, made for clinics and salons. A new agent made from it comes with the 5 tools below. An agent you made from it earlier does not get them by itself, but an admin of your workspace can add them. See [Add the appointment tools to an agent you already have](#add-the-appointment-tools-to-an-agent-you-already-have).

| Tool | What it does |
| --- | --- |
| **List services and doctors** | Lists the services with their length and price, and the providers by display name |
| **Find free appointment times** | Offers the next bookable days and times for a service |
| **Book an appointment** | Books one time for the person writing |
| **Find my appointments** | Lists the person's own upcoming appointments |
| **Cancel or move an appointment** | Cancels or moves one of their own appointments |

The agent only works with the appointments of the person who sent the WhatsApp message. The flow tells it who that is in **Remember customer by**. It cannot read, book, move or cancel anyone else's. It never sees your staff usernames.

These rules apply when the agent changes an appointment:

- **Cancelling or moving inside your cancellation notice is refused.** The agent tells the person to call. Set the notice in **Cancellation notice (minutes, 0 = any time)**. See [Set booking rules and reminders](../appointments/set-booking-rules-and-reminders.md).
- **A request that is still waiting for your approval cannot be moved by the agent.** The agent tells the person that your team will confirm it. They can still cancel it.
- **A visit that has already passed cannot be moved or cancelled.**
- **Booking the same service at a time the person already holds gives the booking back.** A double tap on a button does not tell them the time is taken.

## Steps

### Create the agent

If you already have a Receptionist agent, skip this part.

1. Open **AI Hub** → **AI Agents** and click **New agent**.
2. Type a **Name**, for example `Front desk`.
3. In **Agent**, choose **Receptionist**. You cannot change this choice later.
4. In **Knowledge sources**, pick what the agent may answer from, such as your website or price list.
5. Under **Instructions**, click **Generate**. Read the text and change what does not fit your business.
6. Click **Save & publish**, then **Publish**. A flow can only run a published agent.

### Set up the receptionist flow

1. Create a flow. See [Build an automation flow](build-automation-flow.md#create-the-flow-and-choose-a-trigger).
2. On the blank canvas, click **Add first step…**, then **Start from a recipe**.
3. Click **AI receptionist for a clinic**. The trigger and the steps appear.
4. Click the trigger. In **Which WhatsApp number**, choose your clinic number. See [Start a flow from a WhatsApp message](start-a-flow-from-a-whatsapp-message.md).
5. Set that number's **Who answers incoming messages** to **Automation flows only**. See [Start a flow from a WhatsApp message](start-a-flow-from-a-whatsapp-message.md). On any other number, this flow does not start.
6. Click **Ask the AI receptionist**. In **Agent**, choose your agent. Leave **Task** as `{{trigger.text}}`.
7. In the same panel, check that **Remember customer by** is `{{trigger.from}}`. The starter fills it in. The appointment tools work only for the person in this field, so they refuse when it is empty. It also lets the agent see its last 5 exchanges with that person.
8. Click **Tell the clinic on Telegram**. In **Chat id**, type the chat or group to alert.

    [SCREENSHOT: the receptionist flow on the canvas with the Branch paths shown]

9. Click **Save**, then **Publish**.

### Add the appointment tools to an agent you already have

Do this for an agent made before the **Receptionist** library agent had the tools. Your role must be able to change and publish AI agents.

1. Open the receptionist flow and click **Ask the AI receptionist**. In **Agent**, choose the agent.
2. Under **What this agent uses**, click **Add a tool**, then **Ohanvi tools**.
3. In **Search tools**, type `appointment`. The tools appear under **APPOINTMENTS**. You see only the tools your own role can use.
4. Tick **List services and doctors**, **Find free appointment times**, **Find my appointments**, **Book an appointment** and **Cancel or move an appointment**.
5. Click **Add 5 tools**. They are now in the agent's draft. The panel lists them under other names, such as **Find appt assistant catalog**.
6. Click **Publish agent**. The window shows what changes and which live flows use the agent. Click **Publish**. Until you do, flows still run the old version.

    [SCREENSHOT: What this agent uses with the appointment tools and the Publish agent button]

7. Open **AI Hub** → **AI Agents**, select the agent and click **Edit**. In **Instructions**, remove any line that says the agent cannot confirm a booking. Older Receptionist agents have one. Add a line such as `Use your appointment tools to book, move and cancel appointments.`
8. Click **Save & publish**, then **Publish**.

If the agent has test calls, the panel has no **Publish agent** button. Publish it from **AI Hub** → **AI Agents** instead.

The tools belong to the agent, not to the flow. The change reaches everywhere this agent is used.

### How the flow handles a message

1. **Only once per message** and **Continue only if not seen before** stop a message that WhatsApp sent twice from running twice.
2. **What came in?** sorts the message:
    - A picture, file, video, sticker or location goes to **Ask them to type**. The patient is asked to type what they need.
    - A voice note that stayed unread goes to the same reply. A voice note is read only on a number set to **Automation flows only**, with **Transcribe voice notes** on. Otherwise its text stays `[Audio]`.
    - Anything else, including a tapped button, goes to **Ask the AI receptionist**. A tapped button arrives as its title, so typed words and taps use the same path.
3. **Did the agent finish?** reads the agent's `outcome`:
    - `DONE` sends the agent's `{{4.summary}}` as the reply.
    - `NEEDS_HUMAN` or `NOT_POSSIBLE` tells the patient that your team will get back to them. Then it alerts your team on Telegram with the patient's number, what they wrote and what the agent said.

The patient is answered before the Telegram alert, so a Telegram problem never leaves them waiting.

### Send reminders through a flow

By default Ohanvi sends reminders itself. Use a flow when you want to change the message, add steps, or send it another way.

1. Open **Settings** → **Appointments** → **Booking Rules**. Under **Reminders**, turn on **Send appointment reminders** and choose a template in **Send as template**. See [Set booking rules and reminders](../appointments/set-booking-rules-and-reminders.md).
2. Turn on **Let an automation flow send the reminder**.
3. Create a flow from the recipe **Appointment reminder on WhatsApp**.
4. Click **Send the reminder on WhatsApp** and choose your approved template. Variable `1` is the service name and variable `2` is the date and time.
5. Click **Save**, then **Publish**.

Ohanvi still checks each reminder before it goes out. A reminder for an appointment that was cancelled, completed or moved is never sent. Neither is one for an appointment that started more than 15 minutes ago.

If no published flow starts on **Appointment reminder is due**, Ohanvi sends the template itself, so switching this on early loses no reminder. A second reminder for the same appointment starts its own run.

### Follow up on missed visits

1. In **Mark as no-show after (minutes, 0 = never)**, type how long after a visit ends Ohanvi marks it **No-show**. See [Set booking rules and reminders](../appointments/set-booking-rules-and-reminders.md). Staff can also mark one by hand.
2. Create a flow from the recipe **Missed appointment follow-up**.
3. Click **Offer a new time on WhatsApp** and choose your approved template. Variable `1` is the patient's name and variable `2` is the service. The name comes from the person's saved contact. The step fails when a variable is empty, so if many of your contacts have no name, choose a template without it.
4. Click **Wait 1 hour** if you want a different wait.
5. Click **Save**, then **Publish**.

## What the appointment triggers carry

Start a flow from any of these under **What starts this flow?** → **Appointments**. See [Start a flow from an app event](start-a-flow-from-an-app-event.md).

| Trigger | When it fires |
| --- | --- |
| **Appointment booked** | An appointment is created, by a patient, staff or the agent |
| **Appointment moved** | An appointment is moved to a new time |
| **Appointment cancelled** | An appointment is cancelled |
| **Appointment missed** | An appointment is marked as missed, by staff or by the automatic check |
| **Appointment reminder is due** | A reminder falls due, when reminders go through a flow |

Later steps read these fields:

| Field | What it holds |
| --- | --- |
| `{{trigger.id}}` | The appointment's id |
| `{{trigger.name}}`, `{{trigger.phone}}`, `{{trigger.email}}` | The person's details. They come from the saved contact, so the name and email can be empty. |
| `{{trigger.serviceName}}` | The service |
| `{{trigger.startText}}` | The start time in your business timezone, for example `Fri 3 Oct, 5:00 PM` |
| `{{trigger.startAt}}`, `{{trigger.endAt}}` | The start and end as a date and time with offset |
| `{{trigger.appointmentStatus}}`, `{{trigger.source}}` | The status and where it came from |
| `{{trigger.previousStartText}}` | **Appointment moved** only: the old time |
| `{{trigger.minutesUntil}}` | **Appointment reminder is due** only: minutes left |

A flow that books on **Appointment booked** can start itself again. Add a filter on `{{trigger.source}}` first.

Class seats do not raise these triggers yet, and neither does an appointment you reject.

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| Messages do not start the flow | The number is not set to **Automation flows only**, or the flow is not published. | Change **Who answers incoming messages** for the number, and publish the flow. |
| The agent says it cannot find or book appointments | **Remember customer by** is empty or wrong, the run did not start from a real WhatsApp message, or the published agent does not have the tools. | In **Ask the AI receptionist**, set **Remember customer by** to `{{trigger.from}}`. Check that the trigger is **A WhatsApp message arrives**, and try it by sending a message to the number, not with a test run. Then check the tools under **What this agent uses**. See [Add the appointment tools to an agent you already have](#add-the-appointment-tools-to-an-agent-you-already-have). |
| The agent takes the details but says your team will confirm | Its **Instructions** still say it cannot confirm a booking, or your booking rules ask for approval. | Remove that line and publish the agent. For approval, see [Set booking rules and reminders](../appointments/set-booking-rules-and-reminders.md). |
| The appointment tools are not under **Ohanvi tools** | The agent already has them, or your role cannot use them. | Check the agent's list of tools first. Then ask your admin for access. |
| A voice note gets "I couldn't play that voice note" | **Transcribe voice notes** is off, or the voice note could not be read. The text stays `[Audio]`. | Turn on **Transcribe voice notes** under **Who answers incoming messages**, or ask people to type. |
| The patient hears nothing and the run shows **Failed** | The agent run failed. A failed agent step stops the flow on purpose, so you can see it. | Open the run. See [Read a run's output](read-a-runs-output.md). |
| The agent says it cannot find a time, or refuses | Services or providers are missing, or the time is outside your booking rules. | See [Set booking rules and reminders](../appointments/set-booking-rules-and-reminders.md). |
| The patient gets the reminder template, not your flow's message | **Let an automation flow send the reminder** is off, or no published flow starts on **Appointment reminder is due**. | Turn the switch on and publish the reminder flow. |
| Publishing is refused with **Chat id is required** | The Telegram chat id is empty. | Type the chat id in **Tell the clinic on Telegram**. |
| The agent answers "taken" for a time the patient booked | They are a different number from the booking. | Check the number on the appointment under **Appts**. |

## Related

- [Take bookings on WhatsApp](../appointments/take-bookings-on-whatsapp.md)
- [Set booking rules and reminders](../appointments/set-booking-rules-and-reminders.md)
- [Start a flow from a WhatsApp message](start-a-flow-from-a-whatsapp-message.md)
- [Start a flow from an app event](start-a-flow-from-an-app-event.md)
- [Start a flow from a template](use-flow-templates.md)
- [Test and fix runs](test-and-monitor-flows.md)
