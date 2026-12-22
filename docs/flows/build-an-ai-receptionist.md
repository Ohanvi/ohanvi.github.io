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
- You have an AI agent. See [Set up the AI agent](../whatsapp/set-up-ai-agent.md).
- For reminders and the follow-up, you have approved WhatsApp templates. See [Create a WhatsApp template](../whatsapp/create-message-template.md).
- For the team alert, a Telegram bot is connected. See [Connect an app](connect-apps-for-flows.md).
- Your role can create and change flows. See [Understand flows and the Flows list](flows-overview-and-list.md).

## What the agent can do

Start the agent from the **Receptionist** library agent, made for clinics and salons. It needs these tools, which are in the **Appointments** group. [VERIFY: the library Receptionist agent does not carry these tools yet, so today only a platform admin can add them in the full agent editor. Confirm before publishing this page.]

| Tool | What it does |
| --- | --- |
| **Find services and doctors** | Lists the services with their length and price, and the providers by display name |
| **Find free times** | Offers the next bookable days and times for a service |
| **Book an appointment** | Books one time for the person writing |
| **Find their appointments** | Lists the person's own upcoming appointments |
| **Cancel or move an appointment** | Cancels or moves one of their own appointments |

The agent only works with the appointments of the person it is answering. It cannot read, book, move or cancel anyone else's. It never sees your staff usernames.

These rules apply when the agent changes an appointment:

- **Cancelling or moving inside your cancellation notice is refused.** The agent tells the person to call. Set the notice in **Cancellation notice (minutes, 0 = any time)**. See [Set booking rules and reminders](../appointments/set-booking-rules-and-reminders.md).
- **A request that is still waiting for your approval cannot be moved by the agent.** The agent tells the person that your team will confirm it. They can still cancel it.
- **A visit that has already passed cannot be moved or cancelled.**
- **Booking a time the person already holds gives the booking back.** A double tap on a button does not tell them the time is taken.

## Steps

### Set up the receptionist flow

1. Create a flow. See [Build an automation flow](build-automation-flow.md#create-the-flow-and-choose-a-trigger).
2. On the blank canvas, click **Add first step…**, then **Start from a recipe**.
3. Click **AI receptionist for a clinic**. The trigger and the steps appear.
4. Click the trigger. In **Which WhatsApp number**, choose your clinic number. See [Start a flow from a WhatsApp message](start-a-flow-from-a-whatsapp-message.md).
5. Set that number's **Who answers incoming messages** to **Automation flows only**. See [Start a flow from a WhatsApp message](start-a-flow-from-a-whatsapp-message.md). On any other number, voice notes and pictures never reach the flow.
6. Click **Ask the AI receptionist**. In **Agent**, choose your agent. Leave **Task** as `{{trigger.text}}`.
7. Click **Tell the clinic on Telegram**. In **Chat id**, type the chat or group to alert.

    [SCREENSHOT: the receptionist flow on the canvas with the Branch paths shown]

8. Click **Save**, then **Publish**.

### How the flow handles a message

1. **Only once per message** and **Continue only if not seen before** stop a message that WhatsApp sent twice from running twice.
2. **What came in?** sorts the message:
    - A picture, file, video, sticker or location goes to **Ask them to type**. The patient is asked to type what they need.
    - A voice note that stayed unread goes to the same reply. A voice note is read only on a number set to **Automation flows only**, with voice transcription on. Otherwise its text stays `[Audio]`.
    - Anything else, including a tapped button, goes to **Ask the AI receptionist**. A tapped button arrives as its title, so typed words and taps use the same path.
3. **Did the agent finish?** reads the agent's `outcome`:
    - `DONE` sends the agent's `{{4.summary}}` as the reply.
    - `NEEDS_HUMAN` or `NOT_POSSIBLE` tells the patient that your team will get back to them. Then it alerts your team on Telegram with the patient's number and what they wrote.

The patient is answered before the Telegram alert, so a Telegram problem never leaves them waiting.

### Send reminders through a flow

By default Ohanvi sends reminders itself. Use a flow when you want to change the message, add steps, or send it another way.

1. Open **Settings** → **Appointments** → **Booking Rules**. Under **Reminders**, turn on **Send appointment reminders** and choose a template. See [Set booking rules and reminders](../appointments/set-booking-rules-and-reminders.md).
2. Turn on **Let an automation flow send the reminder**.
3. Create a flow from the recipe **Appointment reminder on WhatsApp**.
4. Click **Send the reminder on WhatsApp** and choose your approved template. Variable `1` is the service name and variable `2` is the date and time.
5. Click **Save**, then **Publish**.

Ohanvi still checks each reminder before it goes out. A reminder for an appointment that was cancelled, completed or moved is never sent, and neither is one for a time that has passed.

If no published flow starts on **Appointment reminder is due**, Ohanvi sends the template itself, so switching this on early loses no reminder. A second reminder for the same appointment starts its own run.

### Follow up on missed visits

1. In **Mark as no-show after (minutes, 0 = never)**, type how long after a visit ends Ohanvi marks it **No-show**. See [Set booking rules and reminders](../appointments/set-booking-rules-and-reminders.md). Staff can also mark one by hand.
2. Create a flow from the recipe **Missed appointment follow-up**.
3. Click **Offer a new time on WhatsApp** and choose your approved template. Variable `1` is the patient's name and variable `2` is the service.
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
| `{{trigger.name}}`, `{{trigger.phone}}`, `{{trigger.email}}` | The person's details. The name and email can be empty. |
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
| Voice notes and pictures never reach the flow | The number is not set to **Automation flows only**. | Change **Who answers incoming messages** for the number, then publish the flow again. |
| A voice note gets "I couldn't play that voice note" | Voice transcription is off, so the text stays `[Audio]`. | Turn on voice transcription for the number, or ask people to type. |
| The patient hears nothing and the run shows **Failed** | The agent run failed. A failed agent step stops the flow on purpose, so you can see it. | Open the run. See [Read a run's output](read-a-runs-output.md). |
| The agent says it cannot find a time, or refuses | Services or providers are missing, or the time is outside your booking rules. | See [Set booking rules and reminders](../appointments/set-booking-rules-and-reminders.md). |
| The patient gets the reminder template, not your flow's message | **Let an automation flow send the reminder** is off, or no published flow starts on **Appointment reminder is due**. | Turn the switch on and publish the reminder flow. |
| **Choose a chat** or a required field blocks publishing | The Telegram chat id is empty. | Type the chat id in **Tell the clinic on Telegram**. |
| The agent answers "taken" for a time the patient booked | They are a different number from the booking. | Check the number on the appointment under **Appts**. |

## Related

- [Take bookings on WhatsApp](../appointments/take-bookings-on-whatsapp.md)
- [Set booking rules and reminders](../appointments/set-booking-rules-and-reminders.md)
- [Start a flow from a WhatsApp message](start-a-flow-from-a-whatsapp-message.md)
- [Start a flow from an app event](start-a-flow-from-an-app-event.md)
- [Start a flow from a template](use-flow-templates.md)
- [Test and fix runs](test-and-monitor-flows.md)
