---
title: Answer ad leads with AI
description: A worked example that answers every Click-to-WhatsApp lead with AI, for the ad's offer and for general questions, with test messages and fixes.
---

# Answer ad leads with AI

Set up WhatsApp so that a customer who taps your ad gets an answer straight away. One flow answers questions about the ad's offer. The number's own AI agent answers everything else, such as a simple "Hi". At the end, you test both with 5 messages.

The example is a dental clinic that runs an ad for teeth cleaning at ₹499. Use your own offer and words in its place.

## Before you start

- Your WhatsApp number is connected. See [Connect your WhatsApp number](connect-whatsapp-number.md).
- You have an AI agent that is published and knows your prices, timings and address. Find it under **AI Hub** → **AI Agents**. See [Set up the WhatsApp AI agent](set-up-ai-agent.md).
- You have credits. AI replies are charged to your credits.
- Your ad opens a WhatsApp chat. See [Run Click-to-WhatsApp ads](click-to-whatsapp-ads.md).

## Who answers which message

| The customer sends | Who answers | Why |
| --- | --- | --- |
| `Know the price`, tapped in the ad | The offer flow | The text is a keyword of the flow. |
| `Is the 499 offer still on?` | The offer flow | The message has the keyword `499 offer` in it. |
| `Where is your clinic?`, right after that | The offer flow | The flow's AI step keeps listening and answers the next question too. |
| `Hi`, from someone new | The number's AI agent | No flow uses `hi` as a keyword. |
| `Can I talk to a person?` | Your team | The AI agent passes the chat to the inbox. |
| Any message, after a teammate took the chat | Your team | The bot and the AI stay quiet until the chat is resolved. |

## Steps

### Let the AI agent answer general messages

1. Open **WhatsApp** → **Configuration** and open the number.
2. Under **Who answers incoming messages**, choose **AI replies**.
3. In **AI agent for this number**, choose your agent.
4. Click **Save**.

    ![Who answers incoming messages with AI replies selected, the AI agent for this number list and the Save button](../assets/screenshots/whatsapp-ai-ad-leads-1-who-answers.png)

Your chatbot flows still run in this mode. A message that matches a flow goes to the flow. The AI agent gets the rest.

### Create the offer flow

1. Open **WhatsApp** → **Flows** and create a flow. See [Create a WhatsApp chatbot flow](../create-whatsapp-flow.md).
2. On the blank canvas, click **Add first step…**. Under **What triggers this flow?**, choose **When a WhatsApp message matches**.

    ![The What triggers this flow? panel with When a WhatsApp message matches in the list](../assets/screenshots/whatsapp-ai-ad-leads-2-trigger.png)

3. In **Keywords**, type the words people use for this offer: `know the price, 499 offer, teeth cleaning, book my slot`.
4. Leave **Match when the message** on **Has the keyword as a word**.
5. Click **Start building**.

    ![Start a WhatsApp flow window with the keywords filled in and Has the keyword as a word selected](../assets/screenshots/whatsapp-ai-ad-leads-3-keywords.png)

Choose keywords with these rules:

- Add the exact text of every question in the ad's **Greeting & icebreakers**. When someone taps one, that text arrives as their message.
- Leave out `hi` and `hello`. They would send every new customer into this one offer.
- Use a word in one flow only. A keyword can start only one bot.

### Add the AI step

1. Click **+** after the start, type `AI reply` in **Search nodes…** and choose **AI reply**. It can be the first and only step of the flow.

    ![The What happens next? panel with AI reply typed in the search box and the AI reply step at the top](../assets/screenshots/whatsapp-ai-ad-leads-4-add-ai-reply.png)

2. In **AI agent**, choose your agent, or leave **The one set in WhatsApp settings**.
3. In **Guidance for this reply (optional)**, type what this ad promised.
4. Click **Save**, then **Publish**.

    ![The flow on the canvas with the keyword start and the AI reply step, and the step panel with AI agent and Guidance for this reply](../assets/screenshots/whatsapp-ai-ad-leads-5-ai-reply-step.png)

Guidance you can copy and change:

```
The customer came from our teeth cleaning ad. The offer is Rs 499 for one
session, until 31 January. It includes a check-up. It does not include
fillings or whitening. Answer their question first, in 2 or 3 short lines.
Then ask which day suits them. If they ask for a person, hand the chat over.
```

| Guidance | Result |
| --- | --- |
| `Answer the customer helpfully.` | The AI does not know which offer the customer saw, so it can answer with general prices. |
| `The offer is Rs 499 for one session, until 31 January. Answer their question first, then ask which day suits them.` | The AI answers with the price from the ad and moves the customer to a booking. |

!!! tip "Keep the AI step last"
    An **AI reply** step with nothing after it answers and then keeps listening. The customer can ask a second and a third question. If you add a step after it, the AI answers once and the flow moves on.

### Test with 5 messages

Use a phone whose chat nobody on your team has taken over. If someone has, resolve that chat first.

| # | Send | What you should get |
| --- | --- | --- |
| 1 | `Know the price` | The offer price, from the flow. |
| 2 | `What is included?` | An answer about the same offer. The flow is still listening. |
| 3 | `menu` | The bot closes the chat with **Okay, I've closed this conversation. Send a keyword any time to start again.** |
| 4 | `Hi` | An answer from the number's AI agent. |
| 5 | `I want to talk to a person` | The chat moves to **Requesting** in the **Inbox**. |

Then check the flow: click its row in **Flows** and open **Recent runs**. A run is listed once its chat has ended. Click **View details** to see the AI step.

![A finished run with a green tick, and the AI reply step with the note Answered in the WhatsApp chat that started this run](../assets/screenshots/whatsapp-ai-ad-leads-6-run.png)

!!! note "The red note is not an error"
    **Answered in the WhatsApp chat that started this run, so the questions were not sent again.** means the customer already got the answer in the chat. The green tick at the top shows that the run succeeded.

## What happens in special cases

| Case | What Ohanvi does |
| --- | --- |
| The customer comes back after the session timeout (20 minutes unless you change it) | The old chat with the bot is closed. The new message starts fresh: a keyword starts the flow, anything else goes to the number's AI agent. Nobody on your team has to do anything. |
| The customer types another flow's keyword | The chat moves to that flow. |
| The customer sends `cancel`, `exit`, `quit` or `menu` | The bot closes the chat and says so. |
| The customer sends a photo, file or location without any text | The AI cannot read it, so the chat goes to your team. |
| The AI gives no answer | Ohanvi asks it again after about 10 seconds. If there is still no answer and the AI step is the last one, the chat goes to your team with a note. |
| The customer asks for a person | The chat goes to your team. The bot stays quiet until someone resolves the chat. |

## More examples

| Business and ad | Keywords | Guidance for the AI step |
| --- | --- | --- |
| Gym: 3 months for ₹2,999 | `know the price, 3 month plan, 2999` | `The offer is 3 months for Rs 2,999, for new members only. Share the timings. Ask if they want a free trial visit.` |
| Coaching class: free demo | `book a demo, free demo, demo class` | `The customer wants the free demo class. Ask which class and subject. The demo runs on Saturdays at 11 am.` |
| Real estate: 2 BHK site visit | `site visit, 2 bhk, floor plan` | `The customer saw the 2 BHK ad. The price starts at Rs 48 lakh. Ask their budget and which day they can visit.` |
| Boutique: festive sale | `festive sale, 20% off, see the collection` | `The sale is 20% off until Sunday. It does not cover bridal wear. Ask which size and colour they want.` |

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| The bot does not answer the ad's question | The tapped text is not a keyword of any published flow. | Add the exact text as a keyword, then publish the flow. |
| `Hi` gets no answer | The number is set to **Team Inbox only**, **Chatbot flows** or **Automation flows only**. | Choose **AI replies** under **Who answers incoming messages**. |
| One customer gets no answer, others do | A teammate has that chat, or the bot handed it over. | Answer from the **Inbox**, or resolve the chat to give it back to the bot. |
| The inbox says **The AI could not answer this customer, so the chat was passed to your team.** | The agent is not published, AI replies are off, or your credits ran out. | Reply by hand. Then publish the agent, turn AI replies on and check your credits. |
| The AI talks about the wrong offer or price | The guidance does not name the offer. | Write the price, the last date and what is included in **Guidance for this reply (optional)**. |
| The agent is listed as **not published** | Only published agents can answer. | Publish it under **AI Hub** → **AI Agents**, then choose it again. |

If an answer is still missing, send Ohanvi support the customer's number, the time of the message and the name of the flow.

## Related

- [Run Click-to-WhatsApp ads](click-to-whatsapp-ads.md)
- [Choose how a flow starts](chatbot-flow-start-and-triggers.md)
- [Add action blocks to a chatbot flow](chatbot-action-blocks.md#let-ai-reply)
- [Set up the WhatsApp AI agent](set-up-ai-agent.md)
- [Use the WhatsApp inbox](use-whatsapp-inbox.md)
- [Manage ad leads](ads-manager/manage-ad-leads.md)
