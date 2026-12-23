---
title: Make and publish an AI agent
description: Make an AI agent in AI Hub from the agent library or from scratch, give it a voice for phone calls, test it, publish it and compare versions.
---

# Make and publish an AI agent

An AI agent does a task with the tools you allow, like answering an order question or qualifying a lead. The same agent can answer WhatsApp chats, run in a flow, and talk on phone calls. At the end, your agent is published, so customers and flows use it.

## Before you start

- You can see **AI Hub** → **AI Agents**. If not, ask your admin. See [Manage team members, roles and permissions](../settings/roles-and-permissions.md).
- Your Knowledge Base has your business information. See [Add to the Knowledge Base](knowledge-base.md).
- You have credits. Every AI reply and every test run uses AI messages.

## Steps

### Open AI Agents

1. Open **AI Hub** in the left rail, then select **AI Agents**.
2. The list has three tabs: **Agents**, **Skills** and **Runs**. A skill is reusable know-how, like "qualify a lead", that several agents can share. **Runs** shows the latest runs across every agent, from tests and from flows' **Run an AI agent** step.

<!-- SCREENSHOT TODO: add the image, then restore this line: ![AI Agents with the Agents, Skills and Runs tabs and one agent open on the right](../assets/screenshots/ai-hub-agents-1-list.png) -->

### Make an agent from the library

1. Click **New agent**, then **From library**. The **Agent library** opens.
2. Search, or pick an industry, then click an agent.
3. In **Set up [agent]**, type the **Agent name**, the **Business name** and your **Website link**. Ohanvi reads the site so the agent can answer from it. Some agents require the website.
4. Click **Create draft agent**. The line **Creating your agent and reading its knowledge…** shows. Nothing goes live until you publish.

### Make your own agent

1. Click **New agent**. The **Add AI agent** window opens.
2. Pick **Custom agent**, or an agent from the library to start from.
3. In **Give the agent a name**, type a name. It is shown in the list and in a flow's agent picker.
4. Optional: type a **Description (optional)**.
5. Write the instructions: what it does, for whom, and how it should answer.
6. Under **Guardrails**, write what the agent must not do.
7. Click **Save draft** to test first, or **Save & publish** to put it live at once. The message **Draft saved. Test it, then publish to use it.** appears after a draft.

### Read and edit an agent

Click an agent in the list. Its details open on the right with these tabs:

| Tab | What it shows |
| --- | --- |
| **Overview** | **Instructions**, **Knowledge it answers from**, **AI model**, **Limits per run**, **Cost cap**, the **Agent ID** and which flows use it. |
| **Phone calls** | How this agent sounds and what it does when it answers or makes a call. |
| **Runs** | Its runs, newest first. A run acts as the person or flow that started it. |
| **Versions** | Every published version. Each publish freezes the agent, skills included. Flows run the newest version. |
| **Test** | Describe a task the way a flow would, and run it. A test is a real run. |

Click **Copy agent ID** to copy the ID for a flow or the API.

### Give the agent a voice for phone calls

1. Open the agent, then select the **Phone calls** tab. Its instructions, knowledge and training stay the same as on WhatsApp.
2. Under **Describe the call**, write **Who calls, and what they want**, for example `Call customers whose EMI is due in 3 days, remind them of the amount, ask when they will pay.` Click **Fit to my business**. Your AI writes the greeting, goal, script, FAQs, results and test calls from this and your Knowledge.
3. Check each part and change anything that is off:
    - **Greeting and tone** — the **Greeting**, **Languages**, and **Always say the greeting in full**.
    - **Goal of a call** — one sentence. The first result counts as reaching it.
    - **Call script** — the steps of a call, in order. Click **Add a step**. Each step can **Branch on an answer**.
    - **FAQs on calls** — questions callers ask often, with the exact answer. Click **Add an FAQ**.
    - **What it can do on a call** — for example pass the call to a person, or send a **WhatsApp template to send**. Only approved, text-only templates show.
    - **Results a call ends with** — every call ends with exactly one.
    - **How it takes turns** — **Replies after the caller stops**, **When the caller talks over it** and **When the caller goes quiet**.
4. Click **Save**. The message **Phone settings saved. Publish to use them on calls.** appears.

The **Phone calls** tab for calling agents also opens from **AI Hub** → **AI Agents** → **New calling agent**.

### Test the agent

- On WhatsApp: open the **Test** tab, type a task under **Describe the task the way a flow would**, and run it. It acts on real data, as you.
- On a call: in the **Phone calls** tab, click **Talk to it in your browser** and allow the microphone. It answers with the saved draft, in its voice. No number is dialled and there is no charge for a call.
- With test callers: under **Test calls**, click **Add a test call**, describe the caller, then click **Run all tests**. An AI rings this agent as the caller you describe, then checks the call against your rules. Each test caller rings the draft and the live version, so you see if anything got worse.

### Publish the agent

1. Open the agent. A draft shows **Changes not published**.
2. Click **Publish**. Flows and customers now use this version.
3. To go back, open **Versions**, pick a version and restore it. The message **Draft restored from version [n]. Test it, then publish.** appears.

Flows can only use a published agent. WhatsApp customers get it once you turn on AI replies for a number in **Train AI**. See [Train how the AI answers](train-ai.md).

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| **Not published** next to an agent | It is a draft. | Test it, then click **Publish**. |
| **Flows can only use a published agent.** | A flow picked a draft agent. | Publish the agent. |
| **The library didn't load.** | The agent library did not open. | Close the form and open it again. |
| **Allow the microphone for this site, then try again.** | The browser blocked the microphone. | Allow the microphone in the browser's address bar. Talking to it works in a web browser. |
| **Left out tools your role cannot use** | The agent asked for tools your role has no access to. | Ask your admin for the access, or leave those tools out. |

## Related

- [Train how the AI answers](train-ai.md)
- [Add to the Knowledge Base](knowledge-base.md)
- [Set up AI calling](set-up-ai-calling.md)
- [Use ChatGPT, Claude and Gemini steps](../flows/use-chatgpt-claude-gemini-steps.md)
