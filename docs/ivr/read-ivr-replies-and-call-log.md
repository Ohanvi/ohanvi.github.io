---
title: Read IVR replies and the call log
description: See what people pressed, typed or said on IVR calls in Replies, check every call's result and talk time in the Call log, filter by campaign and export both.
---

# Read IVR replies and the call log

See who answered your IVR calls and what they did. At the end, you know who pressed which key, who was not reached, and you have the lists exported.

## Before you start

- You have sent at least one IVR campaign. See [Send IVR calls](send-ivr-calls.md).
- Your role can see **Replies** and **Call log**. Each is shown only with its own permission.

## Steps

### Read the replies

A campaign that runs a call flow can ask people to press a key, type a number or speak. What they do shows in **Replies**.

1. Open **IVR Calls** in the left rail (under **More** if it is not pinned), then select **Replies**.
2. Filter by **One campaign**, **Any reply** and **Any day**. Search by **Person, number or reply**.
3. Each row shows **Replied by**, the **Campaign** and the reply: **Pressed [key]**, the number they typed, or **Voice** with its length. Click a voice reply to play it.
4. Click **Export** to download the replies. The message **Replies saved.** appears.

### Read the call log

1. Open **IVR Calls**, then select **Call log**.
2. Filter by **One campaign**, **Any result** and **Any day**. Search by **Person, number or campaign**.
3. Each call shows the **Result**, **Called from**, the **Seconds** it lasted and, where it went wrong, the **Problem**.
4. Click **Export** to download the log. The message **Call log saved.** appears.

From a campaign's pane, click **See every reply** or **See every call** to open these screens for that campaign only.

### What the results mean

| Result | Meaning |
| --- | --- |
| **Heard it all** | They listened to the whole message. |
| **Pressed a key** | They pressed a key in a call flow. |
| **Typed a number** | They typed a date or number. |
| **Spoke** | They left a voice message. |
| **Put through** | They were connected to your team. |
| **Hung up early** | They hung up before the message ended. |
| **No answer** | Nobody picked up. |
| **Answering machine** | A machine answered. |
| **Not reached** | No try reached them. |
| **Not called** | They were left out, for example on the do-not-call list. |

### Read the Overview

**IVR Calls** → **Overview** shows **Calls today**, **Replies today**, **Talk time today**, **Calling now**, **How calls ended** over the **Last 14 days**, and the **Newest campaigns**. Click **See all** for every campaign.

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **No replies yet** | No campaign has run a call flow that asks something. | Use a call flow with **Ask for a key** or **Ask for a number**. Click **Open Flows**. |
| **No calls match** / **No replies match** | The search or filters match nothing. | Change the search or the filters. |
| Many **No answer** results | People were busy or away. | Add retries under **If not answered** in **New call**. |

## Related

- [Send IVR calls](send-ivr-calls.md)
- [Build an IVR call flow](build-an-ivr-call-flow.md)
- [Set up IVR calls](set-up-ivr-calling.md)
