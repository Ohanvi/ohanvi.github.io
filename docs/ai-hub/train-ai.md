---
title: Train how the AI answers
description: Use AI Hub Train AI to turn AI replies on for a WhatsApp number, set the greeting, tone and reply length, choose when the AI hands over to your team, rate answers and manage what it remembers.
---

# Train how the AI answers

**Train AI** shapes how an agent answers your customers, on **WhatsApp** and on **Phone calls**. At the end, AI replies are on for your WhatsApp number, the agent greets and sounds the way you want, and it hands the chat to your team when it is not sure.

## Before you start

- You have at least one AI agent. If not, **Train AI** shows **No AI agents yet** with **Open AI Agents**. See [Make and publish an AI agent](make-an-ai-agent.md).
- Your WhatsApp number is connected, to turn on AI replies for it. See [Connect your WhatsApp number](../whatsapp/connect-whatsapp-number.md).
- Your Knowledge Base has your business information. See [Add to the Knowledge Base](knowledge-base.md).

## Who answers your customer

1. A teammate is already chatting: the AI stays quiet.
2. A chatbot flow is running: the flow owns the conversation until it finishes or times out.
3. Otherwise the agent with AI replies on for that number answers.
4. When the agent is not sure enough, or the customer asks for a person, the chat goes to your team in the inbox.

## Steps

### Open Train AI

1. Open **AI Hub** in the left rail, then select **Train AI**.
2. Pick the agent at the top.
3. Pick the channel: **WhatsApp** or **Phone calls**. Settings on the left apply to that channel. The test chat on the right answers as that agent.

![Train AI with the agent picker, the WhatsApp and Phone calls tabs, the AI replies switch, the Style settings and the test chat](../assets/screenshots/ai-hub-train-1-overview.png)

| Callout | What it shows |
| --- | --- |
| 1 | **Train AI** in the **AI Hub** menu. |
| 2 | The agent you are training. |
| 3 | The channel: **WhatsApp** or **Phone calls**. |
| 4 | The **AI replies** switch for a WhatsApp number. |
| 5 | The **Style**, **Handoff**, **Learning** and **Memory** tabs. |
| 6 | The test chat. Write as a customer would; nothing is sent. |
| 7 | **Publish changes**, which puts your edits live. |

### Turn on AI replies for a WhatsApp number

1. With **WhatsApp** selected, find **AI replies on [number]**. If you have several numbers, pick one.
2. Turn the switch on. The window **Turn on AI replies for [number]?** opens.
3. Read the line: customers get these replies from now on, on WhatsApp and in every flow that uses this agent. Click **Turn on**.

The agent answers customers while it is at least as confident as your minimum, then hands the chat to your team. Off, customers get no AI reply; their messages wait in the Team Inbox.

For phone calls, the switch reads **AI answers phone calls**. Off, Ohanvi's automatic Phone assistant takes the calls, answering from your Knowledge.

### Set the style

Select **Style**.

1. **Greeting** — opens every new conversation. `{{name}}` becomes the customer's name. For example: `Hi {{name}}! Welcome to our store. How can I help you today?` Leave it empty to answer straight away.
2. **Tone** — pick **Friendly**, **Professional**, **Warm & playful** or **Straight to the point**. Add anything else in the box, for example `reply in Hindi when asked in Hindi`.
3. **Reply length** — **Short** (1–2 lines), **Medium** (a few lines) or **Detailed** (full answer). Short suits a phone call.
4. **Voice notes** — turn on **Reply to voice notes with a voice note** to answer a voice note with one. It is charged from your wallet per character read aloud.

Changes are saved to the draft. Customers get the published version until you click **Publish changes**.

### Choose when it hands over

Select **Handoff**.

1. Under **Answer only when confidence is at least**, pick:
    - **Low** — always answers. Fewer handoffs, more risk of a weak answer.
    - **Medium** — balanced. Answers when your knowledge covers the question well enough.
    - **High** — only sure answers. Everything else goes to your team.
2. Under **What the customer is told** (or **What the caller hears** on calls), type the message sent instead of an unsure answer, for example `Let me get someone from our team.`

A customer who asks for a person ("agent", "human", "talk to someone") always gets one. On WhatsApp, your team sees what the agent would have said, as a suggestion.

### Test and rate replies

1. In the test chat on the right, type or speak as a customer would, in any language. Nothing is sent; each reply uses 1 AI message.
2. Under each reply, see **Knowledge used**, or **Handed to your team** with the reason.
3. When a reply is wrong, rate it low. Under **What should it have said? Type or speak (optional)**, type the better reply. The line **Got it. The agent answers like this next time.** shows.
4. To make an answer permanent, click **Add to this agent's** FAQ.

Select **Learning** to see **Your ratings**, **What the agent has learned** and **Learned answers**. Click **Forget this lesson** or **Remove this answer** to undo one. A new answer can take a minute before the agent uses it.

### Train the agent from real chats

1. Click **Train this agent**.
2. In **Train "[agent]"?**, click **Train now**. The agent re-reads its websites and looks at what customers asked that it could not answer well.
3. Review the drafted answers, then click **Add answers to the FAQ**. The agent uses them once they are indexed.

### Let the agent remember customers

1. Select **Memory**.
2. Turn on **Remember past chats with each customer** (or **Remember past calls with each caller**). Every few replies the agent writes a short note about the customer: what they bought, what they asked.
3. Under **Customers it remembers**, click **Forget** next to a customer to delete their notes.

### Publish your changes

Click **Publish changes**, then confirm **Publish "[agent]"?**. Customers get the new replies from now on.

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| Customers get no AI reply | AI replies are off for that number. | Turn on **AI replies on [number]**. |
| **This number is set to [mode]** | The number uses another reply mode. | Turning AI on switches it to AI replies. |
| Changes do not reach customers | They are saved to the draft. | Click **Publish changes**. |
| Too many chats go to your team | The confidence minimum is high, or the knowledge is thin. | Pick **Medium**, and add the missing facts to the Knowledge Base. |
| **Learning these answers failed** | The learned answers could not be saved. | Click **Try again**. |

## Related

- [Make and publish an AI agent](make-an-ai-agent.md)
- [Add to the Knowledge Base](knowledge-base.md)
- [Use the WhatsApp inbox](../whatsapp/use-whatsapp-inbox.md)
- [Answer ad leads with AI](../whatsapp/answer-ad-leads-with-ai.md)
