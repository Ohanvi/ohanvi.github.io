---
title: AI कॉल करें और कॉल लॉग देखें
description: AI से एक कॉन्टैक्ट को कॉल करवाएँ, कॉल टेम्पलेट बनाएँ, लिस्ट के लिए कॉलिंग कैंपेन चलाएँ, और AI हब के कॉल लॉग में कॉल पढ़ें, सुनें या खुद संभालें।
---

# AI कॉल करें और कॉल लॉग देखें { #make-ai-calls-and-read-the-call-log }

AI कॉलिंग सेट होने के बाद आपका AI एक व्यक्ति को, या कैंपेन में पूरी लिस्ट को कॉल कर सकता है। आखिर में कॉल जा चुकी होती हैं और हर कॉल **Call log** में सारांश, नतीजे, ट्रांसक्रिप्ट और रिकॉर्डिंग के साथ होती है।

## शुरू करने से पहले { #before-you-start }

- AI कॉलिंग सेट और चालू हो। देखें [AI कॉलिंग सेट करें](set-up-ai-calling.md)।
- जिन्हें कॉल करना है, उनका फ़ोन नंबर **Contacts** में हो, और उन्हें कॉल किया जा सके: उनकी सहमति हो और वे do-not-call लिस्ट में न हों।
- बाहर जाने वाली कॉल सिर्फ़ आपके कॉलिंग समय (**Settings** → **Voice Calling** → **Rules & options**) में जाती हैं, और कभी सुबह 9 से रात 9 के बाहर नहीं।

## स्टेप { #steps }

### एक कॉन्टैक्ट को कॉल करें { #call-one-contact }

1. लेफ़्ट रेल में **Contacts** खोलें, फिर कॉन्टैक्ट खोलें।
2. **AI Call** पर क्लिक करें। **AI call to [नाम]** विंडो खुलती है।
3. **Which AI speaks** में **Your phone AI (Train AI)** रहने दें, या अपने नॉलेज वाला कोई AI एजेंट चुनें।
4. **Ready to call** लाइन जाँचें। कॉलिंग समय के बाहर यह **Outside calling hours** दिखाती है और **Schedule call** का विकल्प देती है।
5. **Call now** पर क्लिक करें। विंडो में कॉल चलती दिखती है। खत्म होने पर **Result**, **Length** और **Summary** दिखते हैं।

अगर कॉन्टैक्ट ने कॉल न करने को कहा है, तो बटन पर **AI Call — contact asked not to be called** लिखा होता है और उस पर क्लिक नहीं होता।

### कॉल टेम्पलेट बनाएँ { #make-a-call-template }

टेम्पलेट बार-बार चलने वाली कॉल है: कौन कॉल करता है, और वह कौन सी स्क्रिप्ट बोलता है। कैंपेन टेम्पलेट इस्तेमाल करते हैं।

1. **AI Hub** खोलें, फिर **Call templates** चुनें।
2. **New template** पर क्लिक करें। **New call template** विंडो खुलती है।
3. **Template name** लिखें, जैसे `COD order confirmation`।
4. **Who calls** में वह एजेंट चुनें जो इन कॉल पर बोलेगा। **Your phone assistant · default** आपका **Train AI** वाला फ़ोन AI है। आप अपना कोई AI एजेंट, या **Pick from the library…** भी चुन सकते हैं। हर कॉल पर एजेंट की आवाज़ और उसकी नॉलेज इस्तेमाल होती है।
5. **Script: what the agent says on the call** में स्क्रिप्ट लिखें, एक बार में एक-दो लाइन, जैसे आप बोलते। या **Write it for me** पर क्लिक करें, **What is this call for? One line is enough.** में लिखें, और AI को स्क्रिप्ट लिखने दें।
6. हर व्यक्ति की अपनी जानकारी बोलने के लिए **Insert:** के पास **Name** या **Company** पर क्लिक करें। इससे `{{name}}` या `{{company}}` जुड़ता है, जो हर व्यक्ति के लिए भरता है। उदाहरण: `Namaste {{name}}, {{company}} se call hai. Aapke order ke baare mein…`
7. स्क्रिप्ट के नीचे की चेकलिस्ट पढ़ें। स्क्रिप्ट जो करती है उस लाइन पर टिक लगता है: **Greets the person by name**, **Says who is calling**, **Says why you are calling**, **Asks one clear question**, **Short sentences, easy to follow by ear**, और बोलने में कितना समय लगता है।
8. चाहें तो **Test on my mobile** में 10 अंकों का भारतीय मोबाइल नंबर लिखें और **Test on my mobile** पर क्लिक करें। आपका फ़ोन बजता है और एजेंट अभी वाली स्क्रिप्ट बोलता है; पहले सेव करने की ज़रूरत नहीं। टेस्ट कॉल सामान्य कॉल की तरह चार्ज होती है।
9. **Save template** पर क्लिक करें।

हर कॉल पर एजेंट व्यक्ति को नाम से नमस्ते करता है, बताता है कि कौन और क्यों कॉल कर रहा है, फिर आपकी स्क्रिप्ट क्रम से, एक-दो लाइन करके बोलता है। अगर व्यक्ति बीच में सवाल पूछे, तो वह आपके नॉलेज से जवाब देता है। फिर धन्यवाद कहकर, अलविदा बोलकर खुद कॉल काट देता है।

![New call template विंडो, जिसमें Template name, Who calls, स्क्रिप्ट, Insert, चेकलिस्ट और Test on my mobile हैं](../assets/screenshots/ai-calling-templates-2-new.png)

| कॉलआउट | क्या दिखाता है |
| --- | --- |
| 3 | **Template name**। |
| 4 | **Who calls**: जो एजेंट बोलता है। |
| 5 | **Script: what the agent says on the call**, साथ में **Write it for me** और **Insert:** **Name** या **Company**। |
| 6 | **Test on my mobile**: सेव करने से पहले असली कॉल पर स्क्रिप्ट सुनें। |
| 7 | **Save template**। |

### कॉलिंग कैंपेन चलाएँ { #run-a-calling-campaign }

कैंपेन में आपका AI Contacts के कुछ लोगों को कॉल टेम्पलेट के साथ, कुछ-कुछ करके कॉल करता है।

1. **AI Hub** खोलें, फिर **Campaigns** चुनें।
2. **New campaign** पर क्लिक करें।
3. **Campaign name** लिखें। यह सिर्फ़ आपकी टीम को दिखता है।
4. **Template** में कॉल टेम्पलेट चुनें। कोई न हो तो विंडो में **Make a call template first** दिखता है।
5. **Who to call** में **Contact groups** या **Pick contacts** चुनें। CSV फ़ाइल अपलोड कर सकते हैं या नंबर पेस्ट कर सकते हैं, एक लाइन में एक, जैसे `9876543210,Asha`।
6. **Schedule** में **Start now** चुनें, या अभी से कम से कम 5 मिनट बाद की तारीख और समय।
7. **I confirm these people may be called: the consent and do-not-call rules for them are respected.** पर टिक करें।
8. **Start calling now** या **Schedule campaign** पर क्लिक करें।

लॉन्च से पहले और सेटिंग के लिए लिस्ट से कैंपेन खोलें:

- **Sequence** — **Attempts per person**, **Gap between attempts**, **Double dial** और **Auto-schedule callbacks**।
- **Numbers** — किन नंबरों से कॉल होगी और **Calls at once**। ये लॉन्च के बाद भी बदल सकते हैं।
- **WhatsApp follow-up template** — आखिरी कोशिश के बाद भी जिनसे बात न हो, उन्हें भेजा जाता है।
- **Test call** — किसी और से पहले Conversation 1 को अपने फ़ोन पर सुनने के लिए **Call me** पर क्लिक करें। टेस्ट कॉल गिनी नहीं जातीं।

कॉन्टैक्ट, स्क्रीनिंग और सीक्वेंस लॉन्च पर लॉक हो जाते हैं। इन्हें बदलने के लिए कैंपेन डुप्लिकेट करें।

**Analytics** टैब में **Dialed**, **Connected**, **Converted**, **Conversion rate**, **Dials over time** और **Disposition mix** दिखते हैं।

![खुला हुआ कैंपेन, उसके सेटअप, सीक्वेंस और एनालिटिक्स के साथ](../assets/screenshots/ai-calling-campaigns-1-pane.png)

| कॉलआउट | क्या दिखाता है |
| --- | --- |
| 1 | **AI Hub** मेन्यू में **Campaigns**। |
| 2 | **New campaign**। |
| 3 | खुले कैंपेन के **Analytics**, **Contacts** और **Setup** टैब। |
| 4 | **Dialed**, **Connected**, **Converted**, **Conversion rate**, **Spend**, **Waiting** और **Skipped**। |

### कॉल लॉग पढ़ें { #read-the-call-log }

1. **AI Hub** खोलें, फिर **Call log** चुनें। AI की हर कॉल, सबसे नई पहले, दिखती है।
2. ऊपर के बॉक्स से फ़िल्टर करें: **All calls**, **Callbacks owed**, **Complaints** और **Queries**।
3. **Incoming** या **Outgoing**, **Handled by** (**AI only**, **AI → teammate**, **A teammate took it**) और तारीख, जैसे **Last 7 days**, से फ़िल्टर करें।
4. **Search name, number or what was said** में नाम, नंबर या कॉल के शब्द लिखें।
5. किसी कॉल पर क्लिक करके **What happened**, सारांश, नतीजा और ट्रांसक्रिप्ट पढ़ें, और रिकॉर्डिंग चलाएँ।
6. उस व्यक्ति को दोबारा कॉल करने के लिए **Call again** पर क्लिक करें।

### चल रही कॉल सुनें या खुद संभालें { #listen-in-or-take-over-a-live-call }

जिन कॉल पर आपका AI अभी है, वे **Call log** में सबसे ऊपर **On call now** में दिखती हैं।

1. कॉल सुनने के लिए **Listen** पर क्लिक करें। रोकने के लिए **Stop listening**।
2. कॉलर से खुद बात करने के लिए **Take over** पर क्लिक करें। आपका फ़ोन बजता है; उठाते ही आप जुड़ जाते हैं। पहले स्क्रीन के ऊपर **My phone** से अपना फ़ोन जोड़ें।
3. कॉल खत्म करने के लिए **End call** पर क्लिक करें। AI कॉलर को अलविदा कहकर कॉल काट देता है।

**Pass callers to a person** चालू करें, ताकि व्यक्ति से बात माँगने वाले कॉलर लाइन पर रहें और आपकी टीम को रिंग जाए। बंद होने पर AI उन्हें बताता है कि टीम का कोई जल्द ही संपर्क करेगा।

## समस्या और समाधान { #troubleshooting }

| समस्या | कारण | समाधान |
| --- | --- | --- |
| **Outside calling hours** | अभी आपके कॉलिंग समय या सुबह 9 से रात 9 के बाहर है। | **Schedule call** पर क्लिक करें, या **Rules & options** में समय बदलें। |
| **Choose at least one contact.** | कैंपेन में कोई व्यक्ति नहीं चुना। | कॉन्टैक्ट, ग्रुप, फ़ाइल चुनें या नंबर पेस्ट करें। |
| **Pick a time at least 5 minutes from now.** | शुरू होने का समय बहुत पास है। | बाद का समय चुनें, या **Start now**। |
| **Confirm the consent and do-not-call rules.** | पुष्टि वाला बॉक्स टिक नहीं है। | टिक करें, फिर दोबारा शुरू करें। |
| **Add your phone first** | फ़ोन सेव किए बिना आपने कॉल संभाली या टेस्ट की। | **My phone** पर क्लिक करके अपना मोबाइल नंबर जोड़ें। |
| **No calls match** | सर्च या फ़िल्टर से कोई कॉल मेल नहीं खाती। | सर्च या फ़िल्टर हटाएँ, या दूसरा बॉक्स चुनें। |

## संबंधित { #related }

- [AI कॉलिंग सेट करें](set-up-ai-calling.md)
- [AI एजेंट बनाएँ और पब्लिश करें](make-an-ai-agent.md)
- [AI के जवाब देने का तरीका सिखाएँ](train-ai.md)
- [IVR कॉल भेजें](../ivr/send-ivr-calls.md)
- [कॉन्टैक्ट समूह](../crm/contact-groups.md)
