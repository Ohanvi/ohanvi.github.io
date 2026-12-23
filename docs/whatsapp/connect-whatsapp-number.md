---
title: Connect your WhatsApp number
description: Link your WhatsApp Business number to Ohanvi - keep it on the WhatsApp Business app, move it fully, add a new number or use Cloud API credentials - then activate, verify and manage your numbers.
---

# Connect your WhatsApp number

Link your WhatsApp Business number to Ohanvi so you can message customers from the app. At the end, your number shows as connected, the WhatsApp **Dashboard** opens, and you can run more than one number from **Configuration**.

## Before you start

- You can see **WhatsApp** in the left rail. If not, ask your admin to give your role WhatsApp access. See [Manage team members, roles and permissions](../settings/roles-and-permissions.md).
- You are the admin of your business in Meta Business Manager, or you can sign in to Facebook as that admin.
- You have a phone number that can receive a text message or a call. For a new number, it must not be linked to any WhatsApp app, personal or business.
- You use the web app. The Facebook popup does not run on mobile. On mobile, use Cloud API credentials instead.

## Steps

### Choose how to connect

1. Open **WhatsApp** in the left rail, then select **Dashboard**. Until a number is connected, the **Connect your WhatsApp number** screen opens here. The stages at the top read **Connect**, **Verify** and **Go live**.
2. Answer **Is this number on WhatsApp today?** Pick one card:

    | Answer | What happens | You'll need |
    | --- | --- | --- |
    | **Yes — on the WhatsApp Business app** (Recommended) | Keep chatting from your phone. Ohanvi uses the same number for campaigns, bots and the shared inbox. | Your phone with WhatsApp Business open. |
    | **Yes — and I'll move it fully to Ohanvi** | The number leaves the phone app and runs only here. Best for high-volume teams. | To delete the number from the WhatsApp app first. |
    | **No — it's a new number** | A number that has never been used on WhatsApp. Meta will send it a 6-digit code. | The phone that gets this number's SMS or calls. |
    | **I have Cloud API credentials** (for developers) | Already set up a Meta app? Paste your access token, WABA ID and Phone Number ID and go live instantly. | A permanent System User token from Meta. |

3. Click **Continue**. The row at the top shows your answer, for example **New number · Change**. Click it to pick again.

![Connect your WhatsApp number with the question Is this number on WhatsApp today and its four answers](../assets/screenshots/whatsapp-connect-1-question.png)

| Callout | What it shows |
| --- | --- |
| 1 | The stages: **Connect**, **Verify** and **Go live**. |
| 2 | The four answers to **Is this number on WhatsApp today?** |
| 3 | **Continue**. |

To add a second or third number later, click **Add number** in **Configuration**. The same screen opens as **Add a WhatsApp number** — **Connect another number. Your existing numbers stay as they are.** See [Run several WhatsApp numbers](run-multiple-whatsapp-numbers.md).

!!! note "Use a computer"
    Connecting with Facebook works on the web app. On mobile, the screen shows **Connecting with Facebook works on the web app**. Open Ohanvi in a browser on your computer, or use Cloud API credentials.

### Connect a number on the WhatsApp Business app

Your number stays on your phone, and Ohanvi brings in your chats and contacts.

1. Select **Yes — on the WhatsApp Business app** and click **Continue**.
2. Check **You need**: your number on the WhatsApp Business app, version 2.24.17 or newer, and that phone in your hand. You will scan a code on it.
3. Click **Continue with Facebook**. A Facebook window opens. In it, log in and pick your business, then choose **Connect your existing WhatsApp Business app** and enter your number.
4. On your phone, open the message from WhatsApp and scan the QR code.
5. When asked, choose **Share chat history**, so your last 6 months of chats come into Ohanvi.
6. Wait for **Number connected**. The screen then shows **Importing your chats…** and **Importing your phone contacts…** with progress. When done, your chats are in Team Inbox and your phone contacts are in Ohanvi.

Good to know:

- Messages you send from the phone stay free.
- Group chats and calls stay on the phone only.
- On the phone, broadcast lists become read-only.
- Linked devices (WhatsApp Web, desktop) sign out once. Link them again.
- Open the app on your phone at least once every 14 days, or the link stops.
- Ohanvi sends up to 20 messages a second from this number.

If it is on personal WhatsApp, move it to the Business app on the phone first.

### Connect a new number, or move a number fully to Ohanvi

1. Select **No — it's a new number** (or **Yes — and I'll move it fully to Ohanvi** after you deleted the number from the WhatsApp app) and click **Continue**.
2. Under **Your business details**, fill in **WhatsApp number**, **Business name** (shown to customers on WhatsApp), **Business category** and **Website (recommended)**. The website helps Meta approve you without asking for documents. We fill these into Meta's popup so you don't type them twice.
3. Check **HAVE THESE READY**: the Facebook login that's admin of your Meta business, and the phone for this number, to get a code.
4. Click **Continue with Facebook**. The popup opens (about 2 minutes). In it:
    1. Log in and allow the permissions Meta asks for.
    2. Pick your existing business portfolio — your details are already filled in.
    3. Create a new WhatsApp Business account and profile — best if you used another WhatsApp tool before.
    4. Choose **Add a new number** and enter the code Meta sends.
5. Finish the popup. Ohanvi saves the connection and opens your **Dashboard**.

![Your business details for a new number with WhatsApp number, Business name, Website, Business category and Continue with Facebook](../assets/screenshots/whatsapp-connect-2-new-number.png)

| Callout | What it shows |
| --- | --- |
| 1 | Your answer, for example **New number · Change**. Click it to pick again. |
| 2 | **Your business details**: **WhatsApp number**, **Business name**, **Website (recommended)** and **Business category**. |
| 3 | **HAVE THESE READY**. |
| 4 | **Continue with Facebook**. |

!!! tip "Avoid "Get a free WhatsApp number""
    It can't run Click-to-WhatsApp ads, and Meta asks for documents later. Choose **Add a new number** instead.

### Connect a number already verified on Meta

If your number is already on the WhatsApp Business Platform, for example with another provider, the token is fetched from Meta for you.

1. Click **Continue with Facebook** and pick your existing business portfolio, WhatsApp Business account and phone number. No code is needed.
2. To enter the details by hand instead, click **Enter API credentials manually**. Fill in **Phone Number ID**, **WABA ID**, **Meta Business Manager ID** and **Access Token**, then click **Save & Connect**.

To move a number from another provider, see [Move your number to Ohanvi](migrate-to-ohanvi.md).

### Connect with Cloud API credentials

1. Select **I have Cloud API credentials** and click **Continue**.
2. Paste your **Permanent access token**.
3. Fill in **WhatsApp Business Account ID (WABA ID)**, **Phone Number ID** and, optionally, **Meta Business Manager ID**.
4. Keep or change the **Configuration name**. The default is **Cloud API**.
5. Copy the **Webhook verify token**. Paste the same token in Meta → App Dashboard → WhatsApp → Configuration → Webhooks.
6. Click **Verify & Connect WhatsApp**. When Meta accepts the token, **Opening your dashboard…** appears.

!!! warning "Use a permanent token"
    Tokens copied from Meta Developer Console → API Setup expire in 24 hours, and messaging stops. Use a permanent System User token from Meta Business Settings. Click **Meta: create a System User token** for Meta's steps.

No Meta account yet? Click **No credentials? Get Cloud API access →**. The **Cloud API Access** page opens. Choose **Apply for Assisted Setup** to have the Ohanvi team set Meta up for you, or follow **How to apply on Meta yourself**.

### Activate the number

If Meta has not activated the number yet, the Dashboard shows **Connect Account** with 4 steps instead.

1. Under **Connect WhatsApp**, connect your WhatsApp Business account.
2. Under **Request verification code from Meta**, pick **Text message** or **Voice Call**, then click **Send Verification Code**.
3. Under **Enter the verification code**, type the 6-digit code and click **Verify**. The code expires in 10 minutes. Click **Resend code** if it does not arrive.
4. Under **Register & activate your number**, set a 6-digit PIN for Meta two-step verification. Click **Register & Activate**.

Keep the PIN safe. You need it if you ever register the number again.

### Verify a number Meta asks about

Sometimes Meta wants a connected number verified again. Messages from it are on hold until then. The number shows **Meta wants this number verified** in **Configuration**.

1. Click your initials in the bottom-left corner, then **Settings** → **WhatsApp** → **Configuration**.
2. Click **Verify number** on the number.
3. Pick **SMS** or **Voice call**, then click **Send code**. The line **Code sent by SMS to [number].** or **Meta is calling [number] with the code.** appears. Already have a code from Meta? Enter it straight away. A code lasts about 10 minutes.
4. Type the 6-digit code from Meta. The number shows **Number verified.**
5. If it shows **Verified. Register to start sending**, type the **Two-step verification PIN**. If this number already has a two-step PIN, enter that same PIN. Otherwise choose a new one and keep it safe. Click **Register**. The message **Number registered. It can send messages now.** appears.

Only admins can verify and register a number. Others see **Ask an admin to verify this number.**

### Get help with the Cloud API

Open **WhatsApp** → **Manage** → **API Key**. **Cloud API Access** offers 2 ways to bring your number onto the official Meta Cloud API:

- **Ohanvi Assisted Setup** (recommended): Ohanvi creates your Meta Business Portfolio and developer app, registers your number, sets up the access token and webhook, and gets your first template approved. It is usually live in 2–3 working days, for the one-time fee shown on the card. Click **Apply for Assisted Setup**.
- **Do It Yourself**: no setup charge. Click **Continue with Facebook**, or **I have an Access Token** if you already have a permanent token. Follow **How to apply on Meta yourself** below the cards: 7 steps, about 30–45 minutes if your business documents are ready.

Meta bills conversation charges separately. The Ohanvi platform fee applies to both.

![Cloud API Access with Ohanvi Assisted Setup and Do It Yourself](../assets/screenshots/whatsapp-connect-3-cloud-api-access.png)

### Manage your numbers

1. Click your initials in the bottom-left corner, then click **Settings**.
2. Select **WhatsApp**, then **Configuration**. Your numbers are listed on the left, with **All** and **Not connected** above them. Each number is a row with a badge, its label, a **Default** tag on one number, the phone number and its quality rating.

    ![WhatsApp Configuration with the list of numbers on the left, the Default tag, the quality rating and the open number on the right](../assets/screenshots/whatsapp-numbers-1-list.png)

    | Callout | What it shows |
    | --- | --- |
    | 2 | **Configuration** under **SETTINGS**. |
    | 3 | Your connected numbers: badge, label, **Default** tag, phone number and quality rating. |
    | 4 | **Search label or number**. |
    | 5 | The open number, with **Edit** and **Disconnect**. |
    | 6 | **Add number**. |

3. Click a number to see its details on the right. Use the buttons at the top of the pane:
    - **Make default** — send campaigns, broadcasts and first messages from this number. The default number shows **Default**.
    - **Edit** — change the label, the badge colour, the name, the IDs or the token. Click **Save**.
    - **Disconnect** — stop using this number in Ohanvi. Its chats stay in the inbox.
4. To add another number, click **Add number** at the top right. The **Add a WhatsApp number** page opens with the options above.
5. If a number is in your WhatsApp Business Account and customers are writing to it but it is not connected, it shows under **In your WhatsApp account, not connected**. Click **Connect**, type a **Label** and click **Connect**. No codes or tokens are needed.

The **Call settings** section of a number lets customers call it. It needs Calling API access approved by Meta first. See [Use WhatsApp Calling](whatsapp-calling.md).

To run more than one number, see [Run several WhatsApp numbers](run-multiple-whatsapp-numbers.md).

## Video walkthrough

[VIDEO]

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **Facebook sign-up did not complete. Please try again.** | The Meta popup closed early or permissions were not granted. | Click **Continue with Facebook** again and finish every step in the popup. Allow popups for app.ohanvi.com. |
| **Access token is required. Connect with Facebook or paste your Meta token.** | No token came back from Facebook, and none was pasted. | Finish the Facebook popup, or paste a permanent token. |
| **Access token expired or revoked** on a number | The token was temporary or was removed in Meta. Messages and calls fail. | Click **Fix now**, then paste a fresh permanent token or reconnect with Facebook. |
| **Meta keeps rejecting this request** | The saved phone number is not in that WhatsApp Business account, or the wrong ID was saved. | Click **Edit phone number** and check the number and IDs. |
| **WhatsApp broadcasting is restricted** | Meta has restricted the number. | Resolve it in Meta WhatsApp Manager, then click **Check status again**. |
| **Connecting via Facebook is available on the web app.** | You are on mobile. | Use the web app, or enter your API credentials manually. |
| **Number not found yet** after the WhatsApp Business app popup | Facebook finished, but Meta has not listed your number in Ohanvi yet. | Click **Check again**. Finish setup within 24 hours so your chats can come in. |
| **The popup closed before you finished** | The Facebook window was closed early. Nothing was saved. | Click **Continue with Facebook** again and finish every step. |
| **Meta wants this number verified** | Meta put the number on hold. | Follow [Verify a number Meta asks about](#verify-a-number-meta-asks-about). |

## Related

- [Run several WhatsApp numbers](run-multiple-whatsapp-numbers.md)
- [Set up your WhatsApp business profile](whatsapp-business-profile.md)
- [Move your number to Ohanvi](migrate-to-ohanvi.md)
- [Read the WhatsApp dashboard](whatsapp-dashboard.md)
- [Choose your own or managed services](../settings/choose-connectors.md)
- [Settings overview](../settings/index.md)
