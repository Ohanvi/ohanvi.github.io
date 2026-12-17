---
title: विज्ञापन से आए ग्राहकों को AI से जवाब दें
description: पूरा उदाहरण, जिसमें Click-to-WhatsApp विज्ञापन से आए हर ग्राहक को AI जवाब देता है, विज्ञापन के ऑफ़र पर भी और आम सवालों पर भी। साथ में टेस्ट मैसेज और समाधान।
---

# विज्ञापन से आए ग्राहकों को AI से जवाब दें { #answer-ad-leads-with-ai }

WhatsApp को ऐसे सेट करें कि विज्ञापन पर टैप करने वाले ग्राहक को तुरंत जवाब मिले। एक फ़्लो विज्ञापन के ऑफ़र वाले सवालों का जवाब देता है। बाकी सब, जैसे सिर्फ़ "Hi", का जवाब नंबर का अपना AI एजेंट देता है। आखिर में आप 5 मैसेज भेजकर दोनों को टेस्ट करते हैं।

उदाहरण एक डेंटल क्लिनिक का है, जो ₹499 में दाँतों की सफ़ाई का विज्ञापन चलाता है। इसकी जगह अपना ऑफ़र और अपने शब्द लिखें।

## शुरू करने से पहले { #before-you-start }

- आपका WhatsApp नंबर कनेक्ट है। देखें [अपना WhatsApp नंबर कनेक्ट करें](connect-whatsapp-number.md)।
- आपके पास एक पब्लिश किया हुआ AI एजेंट है, जिसे आपके दाम, समय और पता मालूम है। यह **AI Hub** → **AI Agents** में मिलता है। देखें [WhatsApp AI एजेंट सेट करें](set-up-ai-agent.md)।
- आपके पास क्रेडिट हैं। AI के जवाबों का पैसा आपके क्रेडिट से कटता है।
- आपका विज्ञापन WhatsApp चैट खोलता है। देखें [Click-to-WhatsApp विज्ञापन चलाएँ](click-to-whatsapp-ads.md)।

## किस मैसेज का जवाब कौन देता है { #who-answers-which-message }

| ग्राहक क्या भेजता है | जवाब कौन देता है | क्यों |
| --- | --- | --- |
| `Know the price`, विज्ञापन में टैप करके | ऑफ़र वाला फ़्लो | यह टेक्स्ट फ़्लो का कीवर्ड है। |
| `Is the 499 offer still on?` | ऑफ़र वाला फ़्लो | मैसेज में `499 offer` कीवर्ड है। |
| उसके ठीक बाद `Where is your clinic?` | ऑफ़र वाला फ़्लो | फ़्लो का AI स्टेप सुनता रहता है और अगले सवाल का भी जवाब देता है। |
| किसी नए ग्राहक का `Hi` | नंबर का AI एजेंट | किसी फ़्लो में `hi` कीवर्ड नहीं है। |
| `Can I talk to a person?` | आपकी टीम | AI एजेंट चैट को इनबॉक्स में भेज देता है। |
| टीम के किसी सदस्य के चैट लेने के बाद कोई भी मैसेज | आपकी टीम | चैट रिज़ॉल्व होने तक बॉट और AI चुप रहते हैं। |

## स्टेप { #steps }

### आम मैसेज का जवाब AI एजेंट को देने दें { #let-the-ai-agent-answer-general-messages }

1. **WhatsApp** → **Configuration** खोलें और अपना नंबर खोलें।
2. **Who answers incoming messages** के नीचे **AI replies** चुनें।
3. **AI agent for this number** में अपना एजेंट चुनें।
4. **Save** पर क्लिक करें।

    ![Who answers incoming messages, जिसमें AI replies चुना है, और नीचे AI agent for this number की लिस्ट और Save बटन](../assets/screenshots/whatsapp-ai-ad-leads-1-who-answers.png)

इस सेटिंग में भी आपके चैटबॉट फ़्लो चलते रहते हैं। जो मैसेज किसी फ़्लो से मिलता है, वह फ़्लो के पास जाता है। बाकी मैसेज AI एजेंट को मिलते हैं।

### ऑफ़र वाला फ़्लो बनाएँ { #create-the-offer-flow }

1. **WhatsApp** → **Flows** खोलें और एक फ़्लो बनाएँ। देखें [WhatsApp चैटबॉट फ़्लो बनाएँ](../create-whatsapp-flow.md)।
2. खाली कैनवस पर **Add first step…** पर क्लिक करें। **What triggers this flow?** के नीचे **When a WhatsApp message matches** चुनें।

    ![What triggers this flow? पैनल, जिसकी लिस्ट में When a WhatsApp message matches है](../assets/screenshots/whatsapp-ai-ad-leads-2-trigger.png)

3. **Keywords** में वे शब्द लिखें जो लोग इस ऑफ़र के लिए लिखते हैं: `know the price, 499 offer, teeth cleaning, book my slot`।
4. **Match when the message** को **Has the keyword as a word** पर रहने दें।
5. **Start building** पर क्लिक करें।

    ![Start a WhatsApp flow विंडो, जिसमें कीवर्ड भरे हैं और Has the keyword as a word चुना है](../assets/screenshots/whatsapp-ai-ad-leads-3-keywords.png)

कीवर्ड चुनते समय ये बातें ध्यान रखें:

- विज्ञापन के **Greeting & icebreakers** का हर सवाल हूबहू कीवर्ड में जोड़ें। ग्राहक जब उस पर टैप करता है, तो वही टेक्स्ट मैसेज बनकर आता है।
- `hi` और `hello` न जोड़ें। इससे हर नया ग्राहक इसी एक ऑफ़र में चला जाएगा।
- एक शब्द सिर्फ़ एक फ़्लो में रखें। एक कीवर्ड से एक ही बॉट शुरू हो सकता है।

### AI स्टेप जोड़ें { #add-the-ai-step }

1. शुरुआत के बाद **+** पर क्लिक करें, **Search nodes…** में `AI reply` लिखें और **AI reply** चुनें। यह फ़्लो का पहला और इकलौता स्टेप हो सकता है।

    ![What happens next? पैनल, जिसमें सर्च में AI reply लिखा है और सबसे ऊपर AI reply स्टेप है](../assets/screenshots/whatsapp-ai-ad-leads-4-add-ai-reply.png)

2. **AI agent** में अपना एजेंट चुनें, या **The one set in WhatsApp settings** रहने दें।
3. **Guidance for this reply (optional)** में लिखें कि विज्ञापन में क्या वादा किया गया है।
4. **Save** पर क्लिक करें, फिर **Publish** पर।

    ![कैनवस पर कीवर्ड वाली शुरुआत और AI reply स्टेप, और पैनल में AI agent और Guidance for this reply](../assets/screenshots/whatsapp-ai-ad-leads-5-ai-reply-step.png)

यह निर्देश कॉपी करके बदल सकते हैं:

```
The customer came from our teeth cleaning ad. The offer is Rs 499 for one
session, until 31 January. It includes a check-up. It does not include
fillings or whitening. Answer their question first, in 2 or 3 short lines.
Then ask which day suits them. If they ask for a person, hand the chat over.
```

| निर्देश | नतीजा |
| --- | --- |
| `Answer the customer helpfully.` | AI को पता नहीं होता कि ग्राहक ने कौन-सा ऑफ़र देखा, इसलिए वह आम दाम बता सकता है। |
| `The offer is Rs 499 for one session, until 31 January. Answer their question first, then ask which day suits them.` | AI विज्ञापन वाला दाम बताता है और ग्राहक को बुकिंग की तरफ़ ले जाता है। |

!!! tip "AI स्टेप को आखिर में रखें"
    जिस **AI reply** स्टेप के बाद कुछ न हो, वह जवाब देकर सुनता रहता है। ग्राहक दूसरा और तीसरा सवाल भी पूछ सकता है। उसके बाद कोई स्टेप जोड़ देंगे, तो AI एक बार जवाब देगा और फ़्लो आगे बढ़ जाएगा।

### 5 मैसेज भेजकर टेस्ट करें { #test-with-5-messages }

ऐसे फ़ोन से टेस्ट करें जिसकी चैट टीम में किसी ने नहीं ली है। ली हो, तो पहले वह चैट रिज़ॉल्व करें।

| # | भेजें | क्या मिलना चाहिए |
| --- | --- | --- |
| 1 | `Know the price` | ऑफ़र का दाम, फ़्लो की तरफ़ से। |
| 2 | `What is included?` | उसी ऑफ़र के बारे में जवाब। फ़्लो अब भी सुन रहा है। |
| 3 | `menu` | बॉट चैट बंद करता है और लिखता है **Okay, I've closed this conversation. Send a keyword any time to start again.** |
| 4 | `Hi` | नंबर के AI एजेंट का जवाब। |
| 5 | `I want to talk to a person` | चैट **Inbox** में **Requesting** में आ जाती है। |

फिर फ़्लो चेक करें: **Flows** में उसकी पंक्ति पर क्लिक करें और **Recent runs** खोलें। रन तब दिखता है जब उसकी चैट खत्म हो जाती है। AI स्टेप देखने के लिए **View details** पर क्लिक करें।

![हरे टिक वाला पूरा हुआ रन, और AI reply स्टेप पर Answered in the WhatsApp chat that started this run वाला नोट](../assets/screenshots/whatsapp-ai-ad-leads-6-run.png)

!!! note "लाल नोट कोई गड़बड़ी नहीं है"
    **Answered in the WhatsApp chat that started this run, so the questions were not sent again.** का मतलब है कि ग्राहक को जवाब चैट में मिल चुका है। ऊपर का हरा टिक बताता है कि रन सफल रहा।

## खास हालात में क्या होता है { #what-happens-in-special-cases }

| हालात | Ohanvi क्या करता है |
| --- | --- |
| ग्राहक सेशन टाइमआउट के बाद लौटता है (आपने न बदला हो तो 20 मिनट) | बॉट की पुरानी चैट बंद हो जाती है। नया मैसेज नए सिरे से शुरू होता है: कीवर्ड हो तो फ़्लो चलता है, नहीं तो नंबर का AI एजेंट जवाब देता है। आपकी टीम को कुछ नहीं करना होता। |
| ग्राहक किसी दूसरे फ़्लो का कीवर्ड लिखता है | चैट उस फ़्लो में चली जाती है। |
| ग्राहक `cancel`, `exit`, `quit` या `menu` लिखता है | बॉट चैट बंद करता है और ग्राहक को बता देता है। |
| ग्राहक बिना टेक्स्ट के फ़ोटो, फ़ाइल या लोकेशन भेजता है | AI उसे पढ़ नहीं सकता, इसलिए चैट आपकी टीम के पास जाती है। |
| AI कोई जवाब नहीं देता | Ohanvi करीब 10 सेकंड बाद उससे दोबारा पूछता है। फिर भी जवाब न आए और AI स्टेप आखिरी हो, तो चैट एक नोट के साथ आपकी टीम को मिलती है। |
| ग्राहक किसी इंसान से बात करना चाहता है | चैट आपकी टीम को मिलती है। चैट रिज़ॉल्व होने तक बॉट चुप रहता है। |

## और उदाहरण { #more-examples }

| बिज़नेस और विज्ञापन | कीवर्ड | AI स्टेप के लिए निर्देश |
| --- | --- | --- |
| जिम: ₹2,999 में 3 महीने | `know the price, 3 month plan, 2999` | `The offer is 3 months for Rs 2,999, for new members only. Share the timings. Ask if they want a free trial visit.` |
| कोचिंग क्लास: फ़्री डेमो | `book a demo, free demo, demo class` | `The customer wants the free demo class. Ask which class and subject. The demo runs on Saturdays at 11 am.` |
| रियल एस्टेट: 2 BHK साइट विज़िट | `site visit, 2 bhk, floor plan` | `The customer saw the 2 BHK ad. The price starts at Rs 48 lakh. Ask their budget and which day they can visit.` |
| बुटीक: त्योहार की सेल | `festive sale, 20% off, see the collection` | `The sale is 20% off until Sunday. It does not cover bridal wear. Ask which size and colour they want.` |

## समस्या का समाधान { #troubleshooting }

| समस्या | कारण | समाधान |
| --- | --- | --- |
| बॉट विज्ञापन के सवाल का जवाब नहीं देता | टैप किया गया टेक्स्ट किसी पब्लिश फ़्लो का कीवर्ड नहीं है। | वही टेक्स्ट हूबहू कीवर्ड में जोड़ें, फिर फ़्लो पब्लिश करें। |
| `Hi` का जवाब नहीं आता | नंबर **Team Inbox only**, **Chatbot flows** या **Automation flows only** पर सेट है। | **Who answers incoming messages** के नीचे **AI replies** चुनें। |
| एक ग्राहक को जवाब नहीं मिलता, बाकी को मिलता है | वह चैट टीम के किसी सदस्य के पास है, या बॉट ने उसे टीम को दे दिया है। | **Inbox** से जवाब दें, या चैट रिज़ॉल्व करके बॉट को वापस दें। |
| इनबॉक्स में लिखा है **The AI could not answer this customer, so the chat was passed to your team.** | एजेंट पब्लिश नहीं है, AI के जवाब बंद हैं, या क्रेडिट खत्म हो गए हैं। | खुद जवाब दें। फिर एजेंट पब्लिश करें, AI के जवाब चालू करें और क्रेडिट देखें। |
| AI गलत ऑफ़र या दाम बताता है | निर्देश में ऑफ़र का नाम नहीं है। | **Guidance for this reply (optional)** में दाम, आखिरी तारीख और ऑफ़र में क्या शामिल है, यह लिखें। |
| एजेंट के आगे **not published** लिखा है | सिर्फ़ पब्लिश किए हुए एजेंट जवाब दे सकते हैं। | उसे **AI Hub** → **AI Agents** में पब्लिश करें, फिर दोबारा चुनें। |

फिर भी जवाब न आए, तो Ohanvi सपोर्ट को ग्राहक का नंबर, मैसेज का समय और फ़्लो का नाम भेजें।

## संबंधित गाइड { #related }

- [Click-to-WhatsApp विज्ञापन चलाएँ](click-to-whatsapp-ads.md)
- [चुनें कि फ़्लो कैसे शुरू हो](chatbot-flow-start-and-triggers.md)
- [चैटबॉट फ़्लो में एक्शन ब्लॉक जोड़ें](chatbot-action-blocks.md#let-ai-reply)
- [WhatsApp AI एजेंट सेट करें](set-up-ai-agent.md)
- [WhatsApp इनबॉक्स का इस्तेमाल करें](use-whatsapp-inbox.md)
- [विज्ञापन से आई लीड्स मैनेज करें](ads-manager/manage-ad-leads.md)
