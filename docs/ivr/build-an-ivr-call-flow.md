---
title: Build an IVR call flow
description: Build an IVR call flow in the Flows builder with the IVR call start and On the call cards - say something, ask for a key, ask for a number, record their voice, connect to a person, end the call - then test and publish it.
---

# Build an IVR call flow

A call flow is what an IVR call says, and what happens when people press keys, type a number or speak. You build it in the same **Flows** builder as your WhatsApp flows. At the end, the flow is published and you can pick it in **New call**.

## Before you start

- IVR is set up. See [Set up IVR calls](set-up-ivr-calling.md).
- You can open **Flows** and publish flows. See [Understand flows and the Flows list](../flows/flows-overview-and-list.md).

## The cards on a call

Call flows start with **IVR call** — "A campaign calls people, and this flow is what the call says". The cards under **On the call** are:

| Card | What it does |
| --- | --- |
| **Say something** | Words or your own recording. |
| **Ask for a key** | Press 1, press 2: each key has its own path. |
| **Ask for a number** | A date, an order number or a PIN code on the keypad. |
| **Record their voice** | They speak after the beep. |
| **Connect to a person** | Rings your phone and joins the two calls. The time they talk is charged as a second call. |
| **End the call** | Says goodbye and hangs up. |

After the call, use **WhatsApp**, **CRM**, **Logic**, **Email** and **Forms** steps, for example to send a WhatsApp message or update a contact.

## Steps

### Start the flow

1. Open **Flows** in the left rail and create a new flow. The builder opens with an empty start.
2. Click the start. Under the start choices, pick **IVR call** — "A campaign calls people, and this flow is what the call says". The start now reads **A campaign calls someone**.
3. In the start's settings, pick the **Language** and the **Voice**. Write the cards in this language: the words are read as you wrote them.
4. Optional: under **If this flow fails**, pick a flow to run when a call of this flow fails, for example one that alerts your team.

To begin from a ready call flow instead, pick **Start from a recipe** in the start choices, then pick **Payment follow-up call**, **Confirm a COD order by call**, **Confirm an appointment by call** or **Ask for a rating by call**. Change the words, then publish.

### Add the cards

Click **+** after the start, or after a card, to open **What happens next?**. The cards for a call are under **On the call**:

![What happens next with the On the call cards: Say something, Ask for a key, Ask for a number, Record their voice, Connect to a person and End the call](../assets/screenshots/ivr-flow-2-cards.png)

| Callout | What it shows |
| --- | --- |
| 1 | The start, **A campaign calls someone**. |
| 2 | **+**, which opens **What happens next?** |
| 3 | The cards under **On the call**. Steps under **When the call is over** run after the call. |

1. Add **Say something**. Under **Words**, type what the call says. Or select **Recording** and pick one, or **Add a recording…** (MP3 or WAV).
2. Add **Ask for a key**. Type the question, for example `Press 1 to confirm your order, 2 to cancel it.` By default it **Waits 5 seconds, asks 2 times**; click that line to change it.
3. For each key, type what it means, for example **1** `Confirmed` and **2** `Cancelled`. Click **+ Add a key** for more. Each key gets its own path out of the card, and **No answer** gets one too, for when they press nothing.
4. To get a date or a number, add **Ask for a number**, for example `Type the day and month. For 15 December, press 1 5 1 2.` Set **Save it as** to name the answer.
5. To take a voice message, add **Record their voice**, for example `After the beep, tell us what you need.` Set **Record for up to** a number of seconds.
6. To put them through, add **Connect to a person**. Give an Indian phone number to connect to, and how long to **Ring for**.
7. End each path with **End the call**, for example `Thank you. Goodbye.` On a path where the person asks not to be called, turn on **They asked not to be called**. It puts them on your do-not-call list.

![A call flow in the Flows builder with the IVR call start, an Ask for a key card with its key paths and the card's setup on the right](../assets/screenshots/ivr-flow-1-builder.png)

| Callout | What it shows |
| --- | --- |
| 1 | The start, **A campaign calls someone**. |
| 2 | **Ask for a key**, with a path for each key and for **No answer**. |
| 3 | **End the call** on the path of key 2. |
| 4 | The card's words. **Words** or **Recording**, with **+ Add a value** to say each person's own details. |
| 5 | The keys, **What it means** for each, **No answer** and **+ Add a key**. |
| 6 | **Test**, which opens the **Test call** window. |
| 7 | **Publish**. |

### Test the call

1. Click **Test** at the top right. The **Test call** window opens: **Press keys as the customer would. Nobody is called.**
2. Listen to or read each line. Press keys on the keypad, or click **Press nothing** to follow the **No answer** path. Click **Hang up** to end it.
3. Follow the path the call takes. Each key you press shows, for example **Pressed 2: Cancelled**, and the call shows **The call ends.** at the end.
4. Click **Start again** to try another path, then **Done**.

![The Test call window with the call's lines, the key pressed and the keypad](../assets/screenshots/ivr-flow-3-test.png)

| Callout | What it shows |
| --- | --- |
| 1 | What the call said and what was pressed, for example **Pressed 2: Cancelled**. |
| 2 | The keypad. |
| 3 | **Start again**, to try another path. |

### Publish and use it

1. Publish the flow.
2. In **IVR Calls** → **New call**, pick **Call flow** under **What it says**, then pick this flow. See [Send IVR calls](send-ivr-calls.md).

What people press, type or say shows in **IVR Calls** → **Replies**.

### Act after any IVR call

To do something after IVR calls end, for example send a WhatsApp message to people who pressed 1, start a flow from the app event **An IVR call ends**.

1. Under **Which calls**, pick **Every IVR call** or **The chosen call flow**.
2. Check `result` or `pressed` in a condition, then add the steps.

It starts once for each call that ends, also when nobody answered.

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **Start the flow with a card under "On the call".** | The first card after the start is not a call card. | Add **Say something** or **Ask for a key** first. |
| **Add at least one key.** | **Ask for a key** has no keys. | Add a key and its path. |
| **Give an Indian phone number to connect to.** | **Connect to a person** has no number. | Type the number to ring. |
| **No published call flows** in New call | The flow is still a draft, or does not start with **IVR call**. | Publish a flow that starts with **IVR call**. |
| **This call flow was deleted or is not published.** | The flow in a trigger is gone. | Choose another call flow. |

## Related

- [Send IVR calls](send-ivr-calls.md)
- [Read replies and the call log](read-ivr-replies-and-call-log.md)
- [Start from an app event](../flows/start-a-flow-from-an-app-event.md)
- [Understand flows and the Flows list](../flows/flows-overview-and-list.md)
