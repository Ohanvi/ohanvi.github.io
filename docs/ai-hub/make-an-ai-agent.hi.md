---
title: AI एजेंट बनाएँ और पब्लिश करें
description: AI हब में तैयार एजेंट से या शुरू से AI एजेंट बनाएँ, फ़ोन कॉल के लिए उसे आवाज़ दें, टेस्ट करें, पब्लिश करें और वर्ज़न की तुलना करें।
---

# AI एजेंट बनाएँ और पब्लिश करें { #make-and-publish-an-ai-agent }

AI एजेंट आपके दिए टूल से कोई काम करता है, जैसे ऑर्डर के सवाल का जवाब देना या लीड की जाँच करना। एक ही एजेंट WhatsApp चैट का जवाब दे सकता है, फ़्लो में चल सकता है और फ़ोन कॉल पर बात कर सकता है। आखिर में आपका एजेंट पब्लिश हो जाता है, और ग्राहक व फ़्लो उसे इस्तेमाल करते हैं।

## शुरू करने से पहले { #before-you-start }

- आपको **AI Hub** → **AI Agents** दिखता हो। न दिखे तो अपने एडमिन से पूछें। देखें [टीम मेंबर, रोल और परमिशन मैनेज करें](../settings/roles-and-permissions.md)।
- आपके नॉलेज बेस में बिज़नेस की जानकारी हो। देखें [नॉलेज बेस में जोड़ें](knowledge-base.md)।
- आपके पास क्रेडिट हों। हर AI जवाब और हर टेस्ट रन में AI मैसेज लगते हैं।

## स्टेप { #steps }

### AI Agents खोलें { #open-ai-agents }

1. लेफ़्ट रेल में **AI Hub** खोलें, फिर **AI Agents** चुनें।
2. लिस्ट में तीन टैब हैं: **Agents**, **Skills** और **Runs**। स्किल दोबारा इस्तेमाल होने वाली जानकारी है, जैसे "लीड की जाँच", जिसे कई एजेंट शेयर कर सकते हैं। **Runs** में सभी एजेंट के ताज़ा रन दिखते हैं, टेस्ट से और फ़्लो के **Run an AI agent** स्टेप से।

![AI Agents, जिसमें Agents, Skills और Runs टैब हैं और दाईं ओर एक एजेंट खुला है](../assets/screenshots/ai-hub-agents-1-list.png)

| कॉलआउट | क्या दिखाता है |
| --- | --- |
| 1 | **AI Hub** मेन्यू में **AI Agents**। |
| 2 | **Agents**, **Skills** और **Runs** टैब, साथ में **All** और **Draft** फ़िल्टर। |
| 3 | **New agent**, जो **Add AI agent** विंडो खोलता है। |
| 4 | लिस्ट में एक एजेंट। उस पर क्लिक करें, उसकी जानकारी दाईं ओर खुलती है। |
| 5 | खुले एजेंट के टैब: **Overview**, **Phone calls**, **Runs**, **Versions** और **Test**। |
| 6 | ड्राफ़्ट का **Not published yet** बैनर, साथ में **Test the draft** और **Publish**। |

### एजेंट बनाएँ { #make-an-agent }

1. **New agent** पर क्लिक करें। **Add AI agent** विंडो खुलती है।
2. **Name** में नाम लिखें, जैसे `Order help`। यह लिस्ट में और फ़्लो के एजेंट पिकर में दिखता है।
3. चाहें तो **Description (optional)** में एक लाइन में लिखें कि एजेंट क्या करता है।
4. **Agent** में Ohanvi की लाइब्रेरी से एक तैयार एजेंट चुनें, जैसे **Order status and returns** (**E-commerce and D2C**)। सब कुछ खुद लिखना हो तो **Custom agent** चुनें।
5. **Knowledge sources** में वे सोर्स चुनें जिनसे एजेंट जवाब दे सकता है। सिर्फ़ आपके अपने सोर्स दिखते हैं। कोई न चुनें तो एजेंट नॉलेज बेस में नहीं खोजता।
6. **Instructions** में **Generate** पर क्लिक करें। Ohanvi नाम, चुने गए एजेंट और आपकी जानकारी से निर्देश लिखता है। **Generated from the details above. Edit it as you like.** लाइन दिखती है। जो गलत लगे, बदलें। नया ड्राफ़्ट चाहिए तो **Regenerate** पर क्लिक करें। आप निर्देश खुद भी लिख सकते हैं, 20,000 अक्षरों तक।
7. **Guardrails** में लिखें कि एजेंट को क्या नहीं करना है, जैसे `Never promise a refund date.`
8. पहले टेस्ट के लिए **Save draft**, या तुरंत लाइव करने के लिए **Save & publish** पर क्लिक करें। ड्राफ़्ट के बाद **Draft saved. Test it, then publish to use it.** मैसेज दिखता है, और एजेंट पर **Not published yet** दिखता है।

![Add AI agent विंडो, जिसमें Name, Description, Agent, Knowledge sources, Instructions और सेव बटन हैं](../assets/screenshots/ai-hub-agents-2-new.png)

| कॉलआउट | क्या दिखाता है |
| --- | --- |
| 1 | एजेंट का **Name**। |
| 2 | **Description (optional)**। |
| 3 | **Agent**: लाइब्रेरी का तैयार एजेंट, जिससे यह एजेंट शुरू होता है। |
| 4 | **Knowledge sources**, जिनसे एजेंट जवाब दे सकता है। |
| 5 | **Instructions**, जो **Generate** लिखता है; दोबारा लिखवाने के लिए **Regenerate**। |
| 6 | **Save draft** और **Save & publish**। |

!!! note "ज़रूरी जानकारी भरने तक Generate बंद रहता है"
    **Generate** के लिए नाम और एजेंट चाहिए। तब तक लिखा रहता है **Add a name and choose an agent to enable Generate.**

### एजेंट देखें और बदलें { #read-and-edit-an-agent }

लिस्ट में किसी एजेंट पर क्लिक करें। दाईं ओर उसकी जानकारी इन टैब के साथ खुलती है:

| टैब | क्या दिखाता है |
| --- | --- |
| **Overview** | **Instructions**, **Knowledge it answers from**, **AI model**, **Limits per run**, **Cost cap**, **Agent ID** और कौन से फ़्लो इसे इस्तेमाल करते हैं। |
| **Phone calls** | कॉल का जवाब देते या कॉल करते समय यह एजेंट कैसा सुनाई देता है और क्या करता है। |
| **Runs** | इसके रन, सबसे नए पहले। रन उसी व्यक्ति या फ़्लो की तरह काम करता है जिसने उसे शुरू किया। |
| **Versions** | हर पब्लिश किया गया वर्ज़न। हर पब्लिश स्किल समेत एजेंट को फ़्रीज़ करता है। फ़्लो सबसे नया वर्ज़न चलाते हैं। |
| **Test** | कोई काम वैसे लिखें जैसे फ़्लो लिखता, और उसे चलाएँ। टेस्ट असली रन होता है। |

फ़्लो या API के लिए ID कॉपी करने को **Copy agent ID** पर क्लिक करें।

### फ़ोन कॉल के लिए एजेंट को आवाज़ दें { #give-the-agent-a-voice-for-phone-calls }

1. एजेंट खोलें, फिर **Phone calls** टैब चुनें। इसके निर्देश, नॉलेज और ट्रेनिंग वही रहते हैं जो WhatsApp पर हैं।
2. **Describe the call** में **Who calls, and what they want** लिखें, जैसे `Call customers whose EMI is due in 3 days, remind them of the amount, ask when they will pay.` **Fit to my business** पर क्लिक करें। आपका AI इससे और आपके नॉलेज से ग्रीटिंग, लक्ष्य, स्क्रिप्ट, FAQ, नतीजे और टेस्ट कॉल लिख देता है।
3. हर हिस्सा जाँचें और जो गलत हो उसे बदलें:
    - **Greeting and tone** — **Greeting**, **Languages**, और **Always say the greeting in full**।
    - **Goal of a call** — एक वाक्य। पहला नतीजा इसे पूरा होना गिना जाता है।
    - **Call script** — कॉल के स्टेप, क्रम से। **Add a step** पर क्लिक करें। हर स्टेप **Branch on an answer** कर सकता है।
    - **FAQs on calls** — कॉलर अक्सर जो पूछते हैं, उनके सटीक जवाब। **Add an FAQ** पर क्लिक करें।
    - **What it can do on a call** — जैसे कॉल किसी व्यक्ति को देना, या **WhatsApp template to send** भेजना। सिर्फ़ मंज़ूर, टेक्स्ट वाले टेम्पलेट दिखते हैं।
    - **Results a call ends with** — हर कॉल ठीक एक नतीजे के साथ खत्म होती है।
    - **How it takes turns** — **Replies after the caller stops**, **When the caller talks over it** और **When the caller goes quiet**।
4. **Save** पर क्लिक करें। **Phone settings saved. Publish to use them on calls.** मैसेज दिखता है।

कॉलिंग एजेंट का **Phone calls** टैब **AI Hub** → **AI Agents** → **New calling agent** से भी खुलता है।

### एजेंट टेस्ट करें { #test-the-agent }

- WhatsApp पर: **Test** टैब खोलें, **Describe the task the way a flow would** में काम लिखें और चलाएँ। यह असली डेटा पर, आपकी तरह काम करता है।
- कॉल पर: **Phone calls** टैब में **Talk to it in your browser** पर क्लिक करें और माइक्रोफ़ोन की अनुमति दें। यह सेव ड्राफ़्ट से, अपनी आवाज़ में जवाब देता है। कोई नंबर डायल नहीं होता और कॉल का चार्ज नहीं लगता।
- टेस्ट कॉलर के साथ: **Test calls** में **Add a test call** पर क्लिक करें, कॉलर के बारे में लिखें, फिर **Run all tests** पर क्लिक करें। एक AI आपके बताए कॉलर बनकर एजेंट को कॉल करता है, फिर कॉल को आपके नियमों से जाँचता है। हर टेस्ट कॉलर ड्राफ़्ट और लाइव वर्ज़न दोनों को कॉल करता है, ताकि आप देख सकें कि कुछ बिगड़ा तो नहीं।

### एजेंट पब्लिश करें { #publish-the-agent }

1. एजेंट खोलें। ड्राफ़्ट पर **Not published yet** दिखता है, और जिस एजेंट में बिना पब्लिश किए बदलाव हैं उस पर **Changes not published**।
2. पहले आज़माने के लिए **Test the draft** पर क्लिक करें, फिर **Publish** पर क्लिक करें। अब फ़्लो और ग्राहक यही वर्ज़न इस्तेमाल करते हैं।
3. पीछे जाने के लिए **Versions** खोलें, वर्ज़न चुनें और रीस्टोर करें। **Draft restored from version [n]. Test it, then publish.** मैसेज दिखता है।

फ़्लो सिर्फ़ पब्लिश किया गया एजेंट इस्तेमाल कर सकते हैं। WhatsApp ग्राहकों को यह तब मिलता है जब आप **Train AI** में किसी नंबर के लिए AI जवाब चालू करते हैं। देखें [AI के जवाब देने का तरीका सिखाएँ](train-ai.md)।

## समस्या और समाधान { #troubleshooting }

| समस्या | कारण | समाधान |
| --- | --- | --- |
| एजेंट के पास **Not published** | यह ड्राफ़्ट है। | टेस्ट करें, फिर **Publish** पर क्लिक करें। |
| **Flows can only use a published agent.** | फ़्लो ने ड्राफ़्ट एजेंट चुना है। | एजेंट पब्लिश करें। |
| **The library didn't load. Close this form and open it again.** | तैयार एजेंट की लिस्ट लोड नहीं हुई। | **Add AI agent** विंडो बंद करके दोबारा खोलें। |
| **Generate** पर क्लिक नहीं होता | फ़ॉर्म में नाम नहीं है, या कोई एजेंट नहीं चुना। | **Name** लिखें और **Agent** चुनें, या निर्देश खुद लिखें। |
| **Allow the microphone for this site, then try again.** | ब्राउज़र ने माइक्रोफ़ोन रोक दिया। | ब्राउज़र के एड्रेस बार में माइक्रोफ़ोन की अनुमति दें। बात करना वेब ब्राउज़र में काम करता है। |
| **Left out tools your role cannot use** | एजेंट ने ऐसे टूल माँगे जिनका आपके रोल को एक्सेस नहीं। | एडमिन से एक्सेस माँगें, या वे टूल छोड़ दें। |

## संबंधित { #related }

- [AI के जवाब देने का तरीका सिखाएँ](train-ai.md)
- [नॉलेज बेस में जोड़ें](knowledge-base.md)
- [AI कॉलिंग सेट करें](set-up-ai-calling.md)
- [ChatGPT, Claude और Gemini स्टेप इस्तेमाल करें](../flows/use-chatgpt-claude-gemini-steps.md)
