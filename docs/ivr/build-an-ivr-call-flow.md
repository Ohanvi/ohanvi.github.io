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

1. Open **Flows** in the left rail and create a new flow.
2. For the start, pick **IVR call**.
3. In the start card, pick the **Language**. Write the cards in this language: the words are read as you wrote them.
4. Optional: start from a ready recipe, such as **Paid or not**, **Confirm the order** or **Coming or not**.

<!-- SCREENSHOT TODO: add the image, then restore this line: ![A call flow in the Flows builder with the IVR call start, an Ask for a key card and its paths](../assets/screenshots/ivr-flow-1-builder.png) -->

### Add the cards

1. Click **+** under the start and pick **Say something**. Type what the call says, or click **Add a recording…**.
2. Add **Ask for a key**. Type the question, for example `Press 1 to confirm, 2 to cancel.` Add each key and give its answer a name, for example **Confirmed** and **Cancelled**. Each key gets its own path. Set what happens when they **Press nothing**.
3. To get a date or a number, add **Ask for a number**, for example `Type the day and month. For 15 December, press 1 5 1 2.` Set **Save it as** to name the answer.
4. To take a voice message, add **Record their voice**, for example `After the beep, tell us what you need.` Set **Record for up to** a number of seconds.
5. To put them through, add **Connect to a person**. Give an Indian phone number to connect to, and how long to **Ring for**.
6. End each path with **End the call**, for example `Thank you. Goodbye.`
7. On a path, choose **Stop calling** to put the person on your do-not-call list when they ask not to be called.

### Test the call

1. Click **Test call**.
2. Press keys as the customer would. Nobody is called.
3. Follow the path the call takes. Click **Start again** to try another path.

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
