---
title: Set up IVR calls
description: Connect your own Plivo account to Ohanvi IVR in five steps - get the Plivo account ready, connect its Auth ID and token, pick your numbers, set limits and calling rules, and pass a test call.
---

# Set up IVR calls

Connect your own Plivo number once, so IVR campaigns can call from it. At the end, at least one number has passed a test call, and **New call** is open on the IVR **Overview**. It takes about 10 minutes if your Plivo account is ready.

## Before you start

- You are an admin. Others see **Ask your admin to fix it on this page.**
- You have a computer with the web app open.
- Your mobile phone is with you, for the test call.

## Steps

Open **IVR Calls** in the left rail (under **More** if it is not pinned), then select **Overview**. Until a number is ready, it shows **Set up your calling number** with five steps:

1. **Plivo account** — Account, KYC, number, credits
2. **Connect it** — Auth ID and token
3. **Your numbers** — Pick which ones IVR calls from
4. **Limits and rules** — How many calls at once
5. **Test call** — We call you; you press 1

![Set up your calling number on the IVR Overview with its five steps](../assets/screenshots/ivr-setup-1-steps.png)

| Callout | What it shows |
| --- | --- |
| 1 | **IVR CALLS** in the left rail, under **More** if it is not pinned. |
| 2 | The five setup steps. |
| 3 | **I have these, continue**, once the four things are ready in Plivo. |

### Step 1: Get your Plivo account ready

Calls go out from your own Plivo number and are paid from your Plivo account. Do these four things in Plivo once. Already done? Click **I have these, continue**.

1. **An account in Plivo's India region.** Choose India when you sign up. The region can't be changed later. Click **Open Plivo**.
2. **KYC approved.** Choose Business KYC: 50 calls at once. Individual KYC allows only 5 at once and ₹2,500 a month. Click **Open KYC**.
3. **A number to call from.** A landline like 080 or 022 for reminders and updates. Offers need a 140 number, which takes longer. Click **Open guide**.
4. **Add credits.** ₹2,000 or more by Indian card. Turn on auto-recharge so a campaign never stops halfway.

Plivo charges about ₹0.38 a minute and ₹200 a month for the number, from your Plivo account. You don't need to make an application or paste any web address in Plivo. Ohanvi sends those with each call.

### Step 2: Connect it

1. Open the home page of your Plivo console.
2. Copy the **Plivo Auth ID** and **Plivo Auth token** into Ohanvi. They are stored encrypted.
3. Click **Connect**. The step shows **Reading your numbers from Plivo…**, then **Connected**.

If you already connected Plivo for AI calling, the step shows **We found your Plivo number in AI Hub**. Use it, or click **Use another key**.

### Step 3: Your numbers

1. Under **Which numbers will IVR call from?**, tick one or more numbers. Customers see this number when the phone rings.
2. Under **When a customer calls this number back**, pick:
    - **Leave it as it is in Plivo today** — Ohanvi changes nothing on your number. If another system answers it today, that keeps working.
    - **Let my Ohanvi AI calling agent answer** — your AI Hub agent answers callbacks.
3. For offers, add the **DLT voice header** for a 140 number. Without it, the step shows **Add the DLT header first**.
4. Click **Continue**.

### Step 4: Limits and rules

1. Under **Which KYC does your Plivo account have?**, pick Business or Individual KYC. You can see it in Plivo under **Phone Numbers** → **KYC**.
2. In **Calls at once in your contract**, give the number of calls Plivo allows at once.
3. Tick each calling rule under **We will follow these calling rules**:
    - **Only people who should hear from you** — your customers for reminders and updates; people who agreed to it for offers.
    - **Between 9 am and 9 pm** — Ohanvi never calls outside these hours, and never calls anyone who asked you to stop.
    - **Answer complaints within 7 days** — if someone complains, Plivo asks for proof. Without it, Plivo suspends your numbers.
4. Click **Continue**.

### Step 5: Test call

1. In **Your mobile number**, type your mobile number.
2. Click **Call me**. Ohanvi calls you from your number. This is a real call on your Plivo account.
3. Pick up and press 1. The step shows **You picked up and pressed 1. Sound, keypad and hang-up all work.**
4. Click **Finish setup**. **Overview** shows **Setup is done** — **Your number is ready. Start with a small list of your own team.**

One number must pass the test. You can test the other numbers later.

### Change the setup later

On **Overview**, click **Manage numbers** to change the key, add a number or test one again.

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **This account has no Indian number** | The Plivo account has no Indian number yet. | Finish KYC and buy a number in Plivo, then click **Check again**. |
| **Voice calls are off on this number in Plivo.** | Plivo turned voice off for the number. | Turn voice on for it in Plivo, or pick another number. |
| **Plivo stopped accepting your key, so calls are paused** | The Auth token was changed in Plivo. | Click **Add the new token** and paste the new one from the Plivo home page. Waiting calls go on. |
| **No tested number is left to call from** | No number has passed a test call. | Click **Add or test a number** and pass a test call. |
| The test call never rings | The mobile number is wrong, or Plivo has no credit. | Check the number and your Plivo balance, then click **Call again**. |

## Related

- [Send IVR calls](send-ivr-calls.md)
- [Build an IVR call flow](build-an-ivr-call-flow.md)
- [Set up AI calling](../ai-hub/set-up-ai-calling.md)
