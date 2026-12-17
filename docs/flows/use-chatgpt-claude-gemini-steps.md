---
title: Use ChatGPT, Claude and Gemini in a flow
description: Add an OpenAI, Anthropic Claude or Google Gemini step to a flow with your own API key, to write a reply, read an image or a document, or make an image, audio or video.
---

# Use ChatGPT, Claude and Gemini in a flow

Add a step that asks an AI model, using your own API key from OpenAI, Anthropic or Google. At the end, a flow can write a reply, summarise a document, read the total on a bill photo, or create an image, and pass the result to the next step.

## Before you start

- The flow is an automation. See [Build an automation flow](build-automation-flow.md).
- You have an API key from the vendor: OpenAI (`sk-…`), Anthropic or Google AI Studio. Ohanvi stores it encrypted. The vendor bills your account for each call, not Ohanvi.
- Your role can connect apps in flows. See [Add an app step to a flow](add-an-app-step.md#connect-an-api-key-app).
- For a step that reads a file: an earlier step gives the file, such as **Download attachment** or **Download file**. See [Read a PDF in a flow](read-a-pdf.md).

## The three apps

Each vendor is an app under **Apps** in the **Add a step after** panel.

| App in the picker | Key you need |
| --- | --- |
| **OpenAI** | An OpenAI API key |
| **Anthropic Claude** | An Anthropic API key |
| **Google Gemini** | A Google AI Studio API key |

Search by the vendor's name, for example `openai`, `claude` or `gemini`. [VERIFY: search also finds "chatgpt", "gpt" and "gemini" as keywords]

## Which steps each app has

| Step | OpenAI | Anthropic Claude | Google Gemini |
| --- | --- | --- | --- |
| **Message a model** | Yes | Yes | Yes |
| **Analyze image** | Yes | Yes | Yes |
| **Analyze document** | | Yes | Yes |
| **Analyze audio** | | | Yes |
| **Analyze video** | | | Yes |
| **Transcribe a recording** | Yes | | Yes |
| **Translate a recording** | Yes | | |
| **Generate image** and **Edit an image** | Yes | | Yes |
| **Generate audio** | Yes | | |
| **Generate video** and **Download a video** | Yes | | Yes |
| **Classify text for violations** | Yes | | |
| **Generate a prompt**, **Improve a prompt**, **Templatize a prompt** | | Yes | |
| **Upload a file** and **Delete a file** | Yes | Yes | |
| **Upload a media file** | | | Yes |
| **Create a File Search store**, **Upload a file to a File Search store**, **Delete a File Search store** | | | Yes |
| **Create a conversation**, **Update a conversation**, **Remove a conversation** | Yes | | |

[VERIFY: Gemini has Analyze document and Analyze audio, and Anthropic has no Transcribe. Check against the picker on UAT.]

## Steps

### Connect your API key

1. Click **+** after a step, scroll to **Apps** and open **OpenAI**, **Anthropic Claude** or **Google Gemini**. Click a step, for example **Message a model**.
2. In the step panel, open the account list and click to add a new connection. The **Connect** window opens with the app's name.
3. Keep or change the **Label**. It must be unique for the app.
4. Paste your **API key**. The vendor's page for API keys shows it.
5. Click **Connect**.

Other flows in your workspace can use the same connection. See [Add an app step to a flow](add-an-app-step.md#connect-an-api-key-app).

### Write a reply with Message a model

1. Add **Message a model** from the app you connected.
2. In **Model**, pick a model from the list your key can use, or type another model ID your key can use.
3. Keep **System prompt** filled in. It sets the role and tone. Some vendors refuse an empty one. The default is `You are a helpful assistant.`
4. In **Prompt**, type what to ask. Use the braces icon to add values from earlier steps, for example `Reply to this customer in 2 lines: {{trigger.text}}`. This field is required.
5. Optional: set **Temperature**. 0 gives steady, repeatable answers. 2 gives the most varied ones. The default is 1.
6. Optional: set **Max reply tokens**, the longest reply the model may write. It is roughly 0.75 words per token. The default is 1024.
7. Click **Test** to see one real answer.

    [SCREENSHOT: the Message a model step with Model, System prompt and Prompt filled in]

The step gives later steps:

| Output | What it holds |
| --- | --- |
| `{{N.value[0].text}}` | The model's answer |
| `{{N.value[0].model}}` | The model that answered |
| `{{N.value[0].finishReason}}` | Why it stopped, for example `stop` |
| `{{N.value[0].inputTokens}}` and `{{N.value[0].outputTokens}}` | The tokens the call used |

`N` is the step's number in its path. It can differ from the number on its card. Pick values with the braces icon.

### Read an image, a document or audio

1. Add **Analyze image**, **Analyze document** or **Analyze audio** from the vendor that has it.
2. In **File**, pick the `fileKey` of an earlier step that gives the file, for example `{{1.value[0].fileKey}}`.
3. Leave **File type (optional)** empty. The step works it out. Type it, for example `application/pdf`, only if the step cannot.
4. In **Prompt**, say what to read, for example `Give the invoice total as a number only.`
5. Fill **Model**, **System prompt**, **Temperature** and **Max reply tokens** as in **Message a model**.

The answer comes as `{{N.value[0].text}}`. To pull several values from it into fields, add **Extract from text** after it, or ask the model for JSON and read it with a **Code** step. See [Run Python in a Code step](run-python-in-a-code-step.md).

### Make an image, audio or video

1. Add **Generate image**, **Generate audio** or **Generate video** from **OpenAI** or **Google Gemini**.
2. Fill the fields the step shows:
    - **Generate image**: **Model**, **Prompt**, and for OpenAI **Size** and **Quality (gpt-image only)**.
    - **Generate audio** (OpenAI): **Text to read**, **Voice** and **Format**.
    - **Generate video** (OpenAI): **Prompt**, **Size** and **Length (seconds)**.
3. The result is a file. Map it into a later step, for example the header of a WhatsApp template. See [Send Drive files on WhatsApp](send-drive-files-on-whatsapp.md#choose-the-whatsapp-template).

| Output | What it holds |
| --- | --- |
| `{{N.value[0].fileKey}}` and `{{N.value[0].fileName}}` | The file, ready to send in a later step |
| `{{N.value[0].mimeType}}` and `{{N.value[0].size}}` | Its type and size |
| `{{N.value[0].url}}` | A link to the file |

A video takes time to make. **Download a video** fetches it by its **Video ID** once it is ready. [VERIFY: Generate video waits for the video, or gives a Video ID to download later]

### Turn a recording into text

1. Add **Transcribe a recording**. In **Audio (staged key)**, pick the `fileKey` of an earlier step, or paste a link in **Audio link**.
2. Optional: choose **Language (optional)**, and add a **Hint (optional)** such as names the recording uses.
3. The text comes as `{{N.value[0].text}}`.

**Translate a recording** works the same and gives the text in English.

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| The step stops with an authorisation error | The key is wrong, expired or has no credit. | Open the connection, paste a current key, and check the vendor's billing page. |
| **Model** is empty | The list could not load, or the key cannot see any model. | Type a model ID your key can use. |
| The answer is cut off | **Max reply tokens** is too small. | Raise it. |
| The step fails when the file is large or of another type | The vendor refuses the file. | Use a smaller file, or one of the types the vendor lists. |
| The model answers in a different language or style each time | **Temperature** is high, or the **System prompt** is empty. | Lower **Temperature** and keep a clear **System prompt**. |
| A refusal or a rate-limit message from the vendor | The vendor's own limit on your key. | Wait, or raise the limit in the vendor's console. The run retries by itself where the vendor says a retry is safe. |

## Related

- [Add an app step to a flow](add-an-app-step.md)
- [Run Python in a Code step](run-python-in-a-code-step.md)
- [Read a PDF in a flow](read-a-pdf.md)
