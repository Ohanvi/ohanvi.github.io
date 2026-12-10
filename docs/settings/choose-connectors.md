---
title: Choose your own or Ohanvi's managed services
description: For WhatsApp, AI and email, choose between your own provider account and Ohanvi's managed service, and see how each choice is billed.
---

# Choose your own or Ohanvi's managed services

For WhatsApp, AI and email, choose whether Ohanvi uses your own provider account or its managed service. At the end, each channel shows which option is active and how its usage is billed.

## Before you start

- You can see **Connectors** under your name in **Settings**. If not, ask your workspace owner.
- For the WhatsApp choice, your WhatsApp number is already connected. If not, click **Set up WhatsApp** on the **WhatsApp (Meta)** card.
- To use your own AI or email provider, you have an API key or login from that provider.

## How billing differs

Managed usage is billed from your credits. Your own account is billed by the provider. See [Credits and billing in Ohanvi](../credits-and-billing.md).

| Channel | Ohanvi managed | Your own |
| --- | --- | --- |
| **WhatsApp (Meta)** | **Pay through Ohanvi** — your credits pay Meta's rate plus Ohanvi's commission. | **Pay Meta directly** — you pay Meta; your credits pay only Ohanvi's usage commission. |
| **AI** | **Ohanvi’s AI key** — Ohanvi's shared AI key. | **Your key · connected** — your own Gemini, OpenAI or Anthropic key. |
| **Email** | **Ohanvi’s shared sender** | **Your provider · connected** — your own email provider. |

## Steps

### Open Connectors

1. Click your initials in the bottom-left corner, then click **Settings**.
2. Click your name at the top of the Settings list.
3. Under **Billing & credits**, click **Connectors**. The **Connectors** page opens with 3 cards.

### Choose how WhatsApp is billed

1. On the **WhatsApp (Meta)** card, click **Pay through Ohanvi** or **Pay Meta directly**.
2. The message **WhatsApp billing updated.** appears.

If the card shows **Not set up**, click **Set up WhatsApp** and connect your number first.

### Use your own AI key

1. Open **Settings**, then **Integrations**, then **Your AI Key**. Click **Connect**.
2. Pick **OpenAI**, **Gemini** or **Anthropic**. Paste the **API key**, pick a **Model**, and click **Test connection**, then **Connect**.
3. The card shows your provider with **Connected**, and the list **4 features** opens. Every switch starts **off**, so nothing moves to your key until you choose.
4. Switch on the features that should run on your key:

| Switch | What runs on your key |
| --- | --- |
| **WhatsApp voice notes** | Voice notes sent on WhatsApp turned into text. Needs an **OpenAI** or **Gemini** key; with **Anthropic**, Ohanvi's key is used. |
| **WhatsApp tasks and attendance** | AI reading free-form staff messages. Short commands like "2 done" or "in" never use AI. |
| **WhatsApp replies** | The AI agent, smart replies and AI steps in chatbot flows that answer customers. |
| **Everything else** | Social posts, Google reviews, other AI agents, writing help and images. |

A switched-off feature runs on Ohanvi's key and uses your credits. A feature switched on runs on your key, and each use is billed as one own-key AI message. Under each switch, a line says which key it runs on.

If a feature is off in **Settings › Features**, its row is greyed and says so: it does not run at all, whatever this list says. If your key stops working (no balance, wrong key), those features stop and say why. They never switch to Ohanvi's key on their own. Knowledge base search always uses Ohanvi's model.

To check or change the key later, use **Test key**, **Change key** or **Disconnect** on the same card. Disconnect asks first and keeps your switches for next time.

### Use your own email provider

1. On the **Email** card, click **Connect your own provider**. The email provider page opens.
2. Add your provider's details and save. See the [Email section](../email/index.md) for provider setup.
3. Go back to **Connectors** and click **Refresh**. The card shows **Your provider · connected**.

To change it later, click **Manage email providers**.

## Video walkthrough

[VIDEO]

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **Could not update WhatsApp billing.** | The change did not save. | Try again. If it keeps failing, contact support. |
| **WhatsApp (Meta)** shows **Not set up** | No WhatsApp number is connected. | Click **Set up WhatsApp** and add your WhatsApp configuration. |
| The AI or Email card still shows Ohanvi's service | The page has not reloaded since you added your key. | Click **Refresh**. |
| **Not used for any feature yet** | A new key starts with every switch off. | Open **4 features** and switch on the ones you want. |
| A switch is greyed | The feature is off in **Settings › Features**, or your provider cannot run it. | Read the line under the switch; turn the feature on in **Features**, or use another provider. |
| **Connectors** is missing under your name | Your role cannot see it. | Ask your workspace owner. |

## Related

- [Open Settings and find a setting](open-settings.md)
- [Credits and billing in Ohanvi](../credits-and-billing.md)
- [Send a WhatsApp broadcast campaign](../whatsapp/send-broadcast-campaign.md)
- [Email section](../email/index.md)

