---
title: अपनी या Ohanvi की मैनेज्ड सर्विस चुनें
description: WhatsApp, AI और ईमेल के लिए अपना प्रोवाइडर अकाउंट चुनें या Ohanvi की मैनेज्ड सर्विस, और जानें कि दोनों में बिल कैसे बनता है।
---

# अपनी या Ohanvi की मैनेज्ड सर्विस चुनें { #choose-your-own-or-ohanvis-managed-services }

WhatsApp, AI और ईमेल के लिए आप तय कर सकते हैं कि Ohanvi आपका अपना प्रोवाइडर अकाउंट इस्तेमाल करे या अपनी मैनेज्ड सर्विस। आखिर में हर चैनल पर दिखेगा कि कौन-सा विकल्प चालू है और उसका बिल कैसे बनता है।

## शुरू करने से पहले { #before-you-start }

- **Settings** में आपके नाम के नीचे **Connectors** दिखना चाहिए। न दिखे, तो अपने वर्कस्पेस ओनर से पूछें।
- WhatsApp का विकल्प चुनने से पहले आपका WhatsApp नंबर कनेक्ट होना चाहिए। न हो, तो **WhatsApp (Meta)** कार्ड पर **Set up WhatsApp** पर क्लिक करें।
- अपना AI या ईमेल प्रोवाइडर लगाना है, तो उस प्रोवाइडर की API key या लॉगिन आपके पास होना चाहिए।

## बिलिंग में क्या फ़र्क है { #how-billing-differs }

मैनेज्ड सर्विस का बिल आपके क्रेडिट से कटता है। अपने अकाउंट का बिल प्रोवाइडर खुद बनाता है। ज़्यादा जानकारी के लिए [Ohanvi में क्रेडिट और बिलिंग](../credits-and-billing.md) देखें।

| चैनल | Ohanvi मैनेज्ड | आपका अपना |
| --- | --- | --- |
| **WhatsApp (Meta)** | **Pay through Ohanvi** — आपके क्रेडिट से Meta की दर और Ohanvi का कमीशन दोनों कटते हैं। | **Pay Meta directly** — आप Meta को सीधे पेमेंट करते हैं। आपके क्रेडिट से सिर्फ़ Ohanvi का इस्तेमाल कमीशन कटता है। |
| **AI** | **Ohanvi’s AI key** — Ohanvi की अपनी AI key, जो सबके लिए साझा है। | **Your key · connected** — आपकी अपनी Gemini, OpenAI या Anthropic key। |
| **Email** | **Ohanvi’s shared sender** | **Your provider · connected** — आपका अपना ईमेल प्रोवाइडर। |

## स्टेप { #steps }

### Connectors खोलें { #open-connectors }

1. नीचे बाएँ कोने में अपने नाम के पहले अक्षरों पर क्लिक करें, फिर **Settings** पर क्लिक करें।
2. Settings की लिस्ट में सबसे ऊपर अपने नाम पर क्लिक करें।
3. **Billing & credits** के नीचे **Connectors** पर क्लिक करें। **Connectors** पेज खुलेगा और उसमें 3 कार्ड दिखेंगे।

### चुनें कि WhatsApp का बिल कैसे बने { #choose-how-whatsapp-is-billed }

1. **WhatsApp (Meta)** कार्ड पर **Pay through Ohanvi** या **Pay Meta directly** पर क्लिक करें।
2. **WhatsApp billing updated.** मैसेज आता है।

अगर कार्ड पर **Not set up** दिखे, तो पहले **Set up WhatsApp** पर क्लिक करें और अपना नंबर कनेक्ट करें।

### अपनी AI key इस्तेमाल करें { #use-your-own-ai-key }

1. **Settings** खोलें, फिर **Integrations**, फिर **Your AI Key**। **Connect** पर क्लिक करें।
2. **OpenAI**, **Gemini** या **Anthropic** चुनें। **API key** पेस्ट करें, **Model** चुनें, फिर **Test connection** और **Connect** पर क्लिक करें।
3. कार्ड पर आपका provider **Connected** के साथ दिखता है और **4 features** की सूची खुल जाती है। हर switch शुरू में **बंद** होता है, इसलिए आपके चुनने तक कुछ भी आपकी key पर नहीं जाता।
4. जो features आपकी key पर चलने चाहिए, उनके switch चालू करें:

| Switch | आपकी key पर क्या चलता है |
| --- | --- |
| **WhatsApp voice notes** | WhatsApp पर आए voice notes का text बनना। इसके लिए **OpenAI** या **Gemini** key चाहिए; **Anthropic** के साथ Ohanvi की key इस्तेमाल होती है। |
| **WhatsApp tasks and attendance** | staff के खुले संदेश AI से पढ़ना। "2 done" या "in" जैसे छोटे commands में AI कभी नहीं लगता। |
| **WhatsApp replies** | AI agent, smart replies और chatbot flows के AI steps, जो ग्राहकों को जवाब देते हैं। |
| **Everything else** | Social posts, Google reviews, दूसरे AI agents, लिखने में मदद और images। |

बंद switch वाला feature Ohanvi की key पर चलता है और आपके credits लगते हैं। चालू switch वाला feature आपकी key पर चलता है, और हर इस्तेमाल एक own-key AI message के रूप में बिल होता है। हर switch के नीचे एक पंक्ति बताती है कि वह किस key पर चल रहा है।

अगर कोई feature **Settings › Features** में बंद है, तो उसकी पंक्ति धूसर दिखती है: इस सूची में चालू होने पर भी वह बिल्कुल नहीं चलता। अगर आपकी key काम करना बंद कर दे (balance नहीं, गलत key), तो ये features रुक जाते हैं और कारण बताते हैं। वे अपने आप Ohanvi की key पर नहीं जाते। Knowledge base search हमेशा Ohanvi के model से चलता है।

key को बाद में जाँचने या बदलने के लिए उसी कार्ड पर **Test key**, **Change key** या **Disconnect** इस्तेमाल करें। Disconnect पहले पूछता है और आपके switches अगली बार के लिए रखता है।

### अपना ईमेल प्रोवाइडर इस्तेमाल करें { #use-your-own-email-provider }

1. **Email** कार्ड पर **Connect your own provider** पर क्लिक करें। ईमेल प्रोवाइडर का पेज खुलता है।
2. अपने प्रोवाइडर की जानकारी भरें और सेव करें। प्रोवाइडर सेट करने का तरीका [ईमेल सेक्शन](../email/index.md) में देखें।
3. **Connectors** पर वापस जाएँ और **Refresh** पर क्लिक करें। कार्ड पर **Your provider · connected** दिखता है।

बाद में बदलाव करना हो, तो **Manage email providers** पर क्लिक करें।

## वीडियो वॉकथ्रू { #video-walkthrough }

[VIDEO]

## समस्या का समाधान { #troubleshooting }

| समस्या | कारण | समाधान |
| --- | --- | --- |
| **Could not update WhatsApp billing.** | बदलाव सेव नहीं हुआ। | दोबारा कोशिश करें। फिर भी न हो, तो सपोर्ट से संपर्क करें। |
| **WhatsApp (Meta)** पर **Not set up** दिख रहा है | कोई WhatsApp नंबर कनेक्ट नहीं है। | **Set up WhatsApp** पर क्लिक करें और अपनी WhatsApp सेटिंग्स जोड़ें। |
| AI या Email कार्ड पर अब भी Ohanvi की सर्विस दिख रही है | key जोड़ने के बाद पेज दोबारा लोड नहीं हुआ। | **Refresh** पर क्लिक करें। |
| अपने नाम के नीचे **Connectors** नहीं दिख रहा | आपके रोल को यह दिखता ही नहीं। | अपने वर्कस्पेस ओनर से पूछें। |

## संबंधित गाइड { #related }

- [सेटिंग्स खोलें और कोई सेटिंग ढूँढें](open-settings.md)
- [Ohanvi में क्रेडिट और बिलिंग](../credits-and-billing.md)
- [WhatsApp ब्रॉडकास्ट कैंपेन भेजें](../whatsapp/send-broadcast-campaign.md)
- [ईमेल सेक्शन](../email/index.md)
