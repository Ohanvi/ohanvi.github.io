---
title: Add to the Knowledge Base
description: Add your website, a sitemap, files, text, FAQs, YouTube videos or a Google Sheet to the AI Hub Knowledge Base, test a question, and re-crawl sources so AI replies and calls stay up to date.
---

# Add to the Knowledge Base

The Knowledge Base is what your AI reads before it answers. AI replies on WhatsApp, AI phone calls and AI steps in flows use only what you add here. At the end, your sources are read, and a test question gets the right answer.

## Before you start

- You can see **AI Hub** → **Knowledge Base**. If not, ask your admin.
- Have your website address, or your files and policies, ready.

## Source types

| Type | What to add | Notes |
| --- | --- | --- |
| **FAQ** | Questions and answers you type. | Up to 2,000 questions in one source. |
| **Website** | A public page address starting with `https://`. | Set a **Page limit** between 1 and 500 pages. |
| **Sitemap** | Your sitemap address. | Reads every page listed in it. |
| **File** | PDF (read page by page), DOCX, XLSX (sheet by sheet, row by row), TXT, MD, CSV or HTML. | Up to 25 MB. Save old .doc, .xls or .ppt files as DOCX, XLSX or PDF first. |
| **Text** | Paste your policies, scripts or price list. | Up to 200,000 characters. |
| **YouTube** | A public video with captions. | Watch, youtu.be, Shorts and embed links work. Pick the **Caption language**. |
| **Google Sheet** | A sheet of your products, prices or FAQs. | Syncing a Google Sheet is free. Connect Google first. |

Each source costs one AI message each time it is read.

## Steps

### Add a source

1. Open **AI Hub** in the left rail, then select **Knowledge Base**.
2. Click **New source**. The **Add knowledge source** window opens.
3. Pick the **Source type**.
4. Type a name. It is shown in your list and in the sources an answer cites.
5. Fill in the source:
    - **FAQ**: under **Questions & answers**, type the **Question** the way a customer would ask it, and the **Answer** your AI should give. Click **Add question** for more. The button shows how many are left, for example **Add question (1,998 left)**.
    - **Website** or **Sitemap**: paste the address.
    - **File**: click **Choose a file to upload**.
    - **Text**: paste the text under **Paste some text**.
    - **YouTube**: paste the video link.
    - **Google Sheet**: pick the sheet and its columns.
6. Click **Save source**. The message **Saved. Reading runs in the background; the status updates by itself.** appears.

![The Add knowledge source window with Source type, Name, Questions and answers, Save source and Ask your AI](../assets/screenshots/ai-hub-knowledge-2-add.png)

| Callout | What it shows |
| --- | --- |
| 3 | **Source type**: **FAQ**, **Website**, **Sitemap**, **File**, **Text**, **YouTube** or **Google Sheet**. |
| 4 | **Name** of the source. |
| 5 | **Questions & answers**, each with a **Question** and an **Answer**, and **Add question**. |
| 6 | **Save source**. |
| 7 | **Ask your AI**: try a customer question against your Knowledge Base before you save. |

When the source is read, it shows **Ready** in the list. Click it to see what your AI reads from it.

![Knowledge Base with the list of sources and one source open on the right](../assets/screenshots/ai-hub-knowledge-1-list.png)

| Callout | What it shows |
| --- | --- |
| 1 | **Knowledge Base** in the **AI Hub** menu. |
| 2 | **New source**. |
| 3 | A source in the list, with its type and size. |
| 4 | The tabs of the open source: **Overview**, **Questions**, **Reading history** and **Test**. |
| 5 | **Test a question**, which asks your whole Knowledge Base. |

### Test a question

1. Click **Test a question**, or open a source and use **Ask your AI**.
2. Type a question a customer would ask, for example `Do you deliver to Pune?`.
3. Read the answer and the sources it came from. If the answer reads **Not in your knowledge yet.**, add the fact as a source or an FAQ.

Inside one source, answers come from that source only, as it was last read. From the list, answers come from your whole Knowledge Base. Each question is billed like any AI use.

### Keep sources up to date

- To read every website and sitemap source again, click **Re-crawl all**. Only content that changed is read again.
- To edit a source, open it and click **Save changes**.
- To delete a source, open it and click **Delete**. Its content stops being used in AI answers immediately.

Use the tabs to find sources by type, and **Needs attention** for sources that could not be read. Sort by **Newest first**, **Oldest first**, **Name A to Z** or **Name Z to A**.

## Troubleshooting

| Issue | Cause | Fix |
| --- | --- | --- |
| A source shows **Needs attention** | It could not be read. | Open it, check the address or file, then save it again. |
| **Enter a full address starting with https://** | The address has no `https://`. | Type the full address. |
| **The file is larger than 25 MB.** | The file is too big. | Split it, or upload a smaller version. |
| **Add at least one question and answer.** | An FAQ source is empty. | Add a question and its answer. |
| The AI gives an old price | The page changed after it was read. | Click **Re-crawl all**, or edit the FAQ. |

## Related

- [Train how the AI answers](train-ai.md)
- [Make and publish an AI agent](make-an-ai-agent.md)
- [Answer from a Google Sheet](../flows/answer-from-a-google-sheet.md)
