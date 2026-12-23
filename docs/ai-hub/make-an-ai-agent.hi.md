---
title: AI एजेंट बनाएँ और पब्लिश करें
description: AI हब में एजेंट लाइब्रेरी से या शुरू से AI एजेंट बनाएँ, फ़ोन कॉल के लिए उसे आवाज़ दें, टेस्ट करें, पब्लिश करें और वर्ज़न की तुलना करें।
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

<!-- SCREENSHOT TODO: add the image, then restore this line: ![AI Agents, जिसमें Agents, Skills और Runs टैब हैं और दाईं ओर एक एजेंट खुला है](../assets/screenshots/ai-hub-agents-1-list.png) -->

### लाइब्रेरी से एजेंट बनाएँ { #make-an-agent-from-the-library }

1. **New agent** पर क्लिक करें, फिर **From library**। **Agent library** खुलती है।
2. सर्च करें या इंडस्ट्री चुनें, फिर किसी एजेंट पर क्लिक करें।
3. **Set up [एजेंट]** में **Agent name**, **Business name** और अपना **Website link** लिखें। Ohanvi साइट पढ़ता है ताकि एजेंट उससे जवाब दे सके। कुछ एजेंट के लिए वेबसाइट ज़रूरी है।
4. **Create draft agent** पर क्लिक करें। **Creating your agent and reading its knowledge…** लाइन दिखती है। पब्लिश करने तक कुछ भी लाइव नहीं होता।

### अपना एजेंट बनाएँ { #make-your-own-agent }

1. **New agent** पर क्लिक करें। **Add AI agent** विंडो खुलती है।
2. **Custom agent** चुनें, या शुरुआत के लिए लाइब्रेरी का कोई एजेंट।
3. **Give the agent a name** में नाम लिखें। यह लिस्ट में और फ़्लो के एजेंट पिकर में दिखता है।
4. चाहें तो **Description (optional)** लिखें।
5. निर्देश लिखें: यह क्या करता है, किसके लिए, और कैसे जवाब दे।
6. **Guardrails** में लिखें कि एजेंट को क्या नहीं करना है।
7. पहले टेस्ट के लिए **Save draft**, या तुरंत लाइव करने के लिए **Save & publish** पर क्लिक करें। ड्राफ़्ट के बाद **Draft saved. Test it, then publish to use it.** मैसेज दिखता है।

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

1. एजेंट खोलें। ड्राफ़्ट पर **Changes not published** दिखता है।
2. **Publish** पर क्लिक करें। अब फ़्लो और ग्राहक यही वर्ज़न इस्तेमाल करते हैं।
3. पीछे जाने के लिए **Versions** खोलें, वर्ज़न चुनें और रीस्टोर करें। **Draft restored from version [n]. Test it, then publish.** मैसेज दिखता है।

फ़्लो सिर्फ़ पब्लिश किया गया एजेंट इस्तेमाल कर सकते हैं। WhatsApp ग्राहकों को यह तब मिलता है जब आप **Train AI** में किसी नंबर के लिए AI जवाब चालू करते हैं। देखें [AI के जवाब देने का तरीका सिखाएँ](train-ai.md)।

## समस्या और समाधान { #troubleshooting }

| समस्या | कारण | समाधान |
| --- | --- | --- |
| एजेंट के पास **Not published** | यह ड्राफ़्ट है। | टेस्ट करें, फिर **Publish** पर क्लिक करें। |
| **Flows can only use a published agent.** | फ़्लो ने ड्राफ़्ट एजेंट चुना है। | एजेंट पब्लिश करें। |
| **The library didn't load.** | एजेंट लाइब्रेरी नहीं खुली। | फ़ॉर्म बंद करके दोबारा खोलें। |
| **Allow the microphone for this site, then try again.** | ब्राउज़र ने माइक्रोफ़ोन रोक दिया। | ब्राउज़र के एड्रेस बार में माइक्रोफ़ोन की अनुमति दें। बात करना वेब ब्राउज़र में काम करता है। |
| **Left out tools your role cannot use** | एजेंट ने ऐसे टूल माँगे जिनका आपके रोल को एक्सेस नहीं। | एडमिन से एक्सेस माँगें, या वे टूल छोड़ दें। |

## संबंधित { #related }

- [AI के जवाब देने का तरीका सिखाएँ](train-ai.md)
- [नॉलेज बेस में जोड़ें](knowledge-base.md)
- [AI कॉलिंग सेट करें](set-up-ai-calling.md)
- [ChatGPT, Claude और Gemini स्टेप इस्तेमाल करें](../flows/use-chatgpt-claude-gemini-steps.md)
