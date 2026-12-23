---
title: IVR कॉल भेजें
description: New call से IVR कैंपेन शुरू करें - कॉल किस लिए है, तैयार मैसेज, कॉल फ़्लो या अपनी रिकॉर्डिंग, किसे कॉल करना है, दोबारा कोशिश और समय चुनें, फिर उसके नतीजे देखें।
---

# IVR कॉल भेजें { #send-ivr-calls }

पूरी लिस्ट को एक बार में तैयार मैसेज, अपनी रिकॉर्डिंग या कॉल फ़्लो से कॉल करें। अंत में कैंपेन चल रहा होगा, लोगों को आपके Plivo नंबर से कॉल जा रही होगी, और हर कॉल का नतीजा कैंपेन में दिखेगा।

## शुरू करने से पहले { #before-you-start }

- आपका कॉलिंग नंबर सेट और टेस्ट हो चुका हो। देखें [IVR कॉल सेट करें](set-up-ivr-calling.md)। इसके बिना **New call** में **Set up your calling number first** दिखता है।
- आपकी लिस्ट तैयार हो: कॉन्टैक्ट ग्रुप, आपके चुने कॉन्टैक्ट, या `phone` कॉलम वाली Excel (.xlsx) या CSV फ़ाइल।
- कॉल फ़्लो के लिए, फ़्लो पब्लिश हो। देखें [IVR कॉल फ़्लो बनाएँ](build-an-ivr-call-flow.md)।
- अपनी रिकॉर्डिंग के लिए, वह अपलोड हो। देखें [रिकॉर्डिंग जोड़ें](#add-a-recording)।

## स्टेप { #steps }

### नई कॉल शुरू करें { #start-a-new-call }

1. लेफ़्ट रेल में **IVR Calls** खोलें (पिन न हो तो **More** में), फिर **Overview** या **Campaigns** चुनें।
2. **New call** पर क्लिक करें। **New call** विंडो खुलती है।
3. **Campaign name** लिखें, जैसे `December dues`। इसे सिर्फ़ आपकी टीम देखती है।

<!-- SCREENSHOT TODO: add the image, then restore this line: ![What for, What it says, Who to call और समय के साथ New call विंडो](../assets/screenshots/ivr-new-call-1-dialog.png) -->

### कॉल किस लिए है, चुनें { #choose-what-the-call-is-for }

**What for** में एक चुनें:

| टाइप | किसके लिए |
| --- | --- |
| **Payment collection** | पहले से बकाया पैसा। हर व्यक्ति को एक कॉल, या जब तक आप paid मार्क न करें, दिन भर फिर से। |
| **Invoice reminder** | जल्द देय होने वाला बिल। आपके चुने दिनों पर कॉल, चाहें तो हर महीने। |
| **Notice** | हर व्यक्ति को एक कॉल: इनवॉइस भेजा, अपॉइंटमेंट, ऑर्डर, छुट्टी। |
| **Marketing** | ऑफ़र और शुभकामनाएँ। सिर्फ़ 140 नंबर से जाती है। |
| **Own recording** | आपकी अपनी आवाज़ या जिंगल, लिस्ट में सबको सुनाई जाती है। |

अगर मैसेज में ऑफ़र या प्रमोशन है, तो **It has an offer or a promotion** चालू करें। ऐसी कॉल 140 नंबर से ही जानी चाहिए। सिर्फ़ सामान्य जानकारी के लिए इसे बंद रखें।

**Payment collection** के लिए **These are genuine business dues, and not a personal matter or harassment.** टिक करें।

### कॉल में क्या बोला जाए, चुनें { #choose-what-it-says }

**What it says** में एक चुनें:

- **Ready message** — Ohanvi की आवाज़ इस टाइप का तैयार मैसेज पढ़ती है। **Language**, **Female voice** या **Male voice**, और **Your business name** चुनें — कॉल बताती है कि वह किसकी ओर से है। सुनने के लिए **Listen with an example** पर क्लिक करें।
- **Call flow** — लोग बटन दबाते हैं, नंबर टाइप करते हैं या आपसे बात करते हैं। ऐसा पब्लिश किया फ़्लो चुनें जो **IVR call** से शुरू होता हो। कोई न हो तो विंडो में **No published call flows** और **Open Flows** दिखता है।
- **Recording** — अपनी कोई रिकॉर्डिंग चुनें, या **New recording…**।

हर व्यक्ति की अपनी रकम, तारीख या इनवॉइस नंबर बोलने के लिए **Say something different to each person (optional)** चालू करें, फिर **Add a value** पर क्लिक करें। हर वैल्यू आपकी लिस्ट के किसी कॉलम से आती है। **What people hear, in order** में पूरा मैसेज जाँचें।

### किसे कॉल करना है, चुनें { #choose-who-to-call }

**Who to call** में एक या ज़्यादा इस्तेमाल करें:

- **Contact groups** — Contacts से ग्रुप चुनें।
- **Pick contacts** — **Name or number** से खोजकर लोग जोड़ें।
- **Upload a list** — अपनी Excel या CSV फ़ाइल डालें। कॉलम देखने के लिए **Get a sample file** पर क्लिक करें। पहली पंक्ति में `phone` कॉलम होना ज़रूरी है। बाकी कॉलम वैल्यू के रूप में बोले जा सकते हैं।

दोहराए नंबर और आपकी do-not-call लिस्ट वाले लोग हटा दिए जाते हैं। **Check before you start** में **Will be called** और **Left out** देखें।

### समय सेट करें { #set-the-timetable }

1. **Calling** में **Start now** चुनें, या **Schedule for** में दिन और समय।
2. **If not answered** में **Nobody** (दोबारा नहीं), **Try once more** या **Try [n] more times** चुनें, और कितने अंतर पर: जैसे **Again every hour**, या **Keep trying all day**।
3. **Last call by** सेट करें। कॉल सिर्फ़ आपके कॉलिंग घंटों में जाती हैं। बची हुई कॉल अगले दिन जाती हैं।
4. **Invoice reminder** के लिए **Remind on** में दिन चुनें, और ज़रूरत हो तो **Repeat every month** चालू करें।
5. **Start calling** पर क्लिक करें।

### कैंपेन देखें { #follow-a-campaign }

1. **IVR Calls** खोलें, फिर **Campaigns** चुनें। **Any status** या **Any type** से फ़िल्टर करें, या **Name or code** से खोजें।
2. किसी कैंपेन पर क्लिक करें। उसके पैनल में **Results**, **People**, **What people pressed** और **Timetable** दिखते हैं।
3. **People** में हर व्यक्ति का **Last result** और **Next call** दिखता है। कलेक्शन में किसी के पैसे देने पर **Mark paid** पर क्लिक करें। **Marked paid. No more calls.** मैसेज दिखता है।
4. लिस्ट डाउनलोड करने के लिए **Export** पर क्लिक करें।
5. रोकने के लिए pause पर क्लिक करें; **Paused. Nobody is called until you resume.** दिखता है। आगे चलाने के लिए **Resume** पर क्लिक करें।
6. हमेशा के लिए बंद करने को stop पर क्लिक करें और **Stop this campaign?** कन्फ़र्म करें। इस लिस्ट में किसी को आगे कॉल नहीं जाती।

### रिकॉर्डिंग जोड़ें { #add-a-recording }

1. **IVR Calls** खोलें, फिर **Recordings** चुनें।
2. **Add recording** पर क्लिक करें। **Add a recording** विंडो खुलती है।
3. नाम लिखें, जैसे `Diwali offer`।
4. **Choose the file** पर क्लिक करके एक मिनट तक की, 12 MB से छोटी MP3 या WAV चुनें। यह ठीक वैसे ही चलती है जैसे आपने रिकॉर्ड की।
5. **Save recording** पर क्लिक करें।

सबको एक ही रिकॉर्डिंग सुनाई देती है। हर व्यक्ति की अपनी जानकारी बोलने के लिए वैल्यू के साथ तैयार मैसेज या कॉल फ़्लो इस्तेमाल करें।

## समस्या का समाधान { #troubleshooting }

| समस्या | कारण | समाधान |
| --- | --- | --- |
| **No number can make these calls yet** | कोई टेस्ट किया नंबर सेट नहीं है। | **Open Overview** पर क्लिक करके सेटअप पूरा करें। |
| **You need a 140 number for this** | कॉल में ऑफ़र है, और आपका नंबर लैंडलाइन है। | DLT header के साथ 140 नंबर जोड़ें, या सामान्य जानकारी के लिए **It has an offer or a promotion** बंद करें। |
| **No phone numbers found in this file.** | फ़ाइल में `phone` कॉलम नहीं है, या वह खाली है। | फ़ाइल की पहली पंक्ति में `phone` नाम का कॉलम जोड़ें। |
| **No ready message for this yet.** | इस टाइप और भाषा का तैयार मैसेज नहीं है। | कॉल फ़्लो या अपनी रिकॉर्डिंग इस्तेमाल करें। |
| **This amount is too big to be said.** | कोई वैल्यू आवाज़ के बोल पाने से बड़ी है। | अपनी लिस्ट में रकम वाला कॉलम जाँचें। |
| **Keep the recording under 12 MB.** | ऑडियो फ़ाइल बहुत बड़ी है। | इसे छोटा करें, या कम क्वालिटी पर सेव करें। |

## संबंधित गाइड { #related }

- [IVR कॉल सेट करें](set-up-ivr-calling.md)
- [IVR कॉल फ़्लो बनाएँ](build-an-ivr-call-flow.md)
- [जवाब और कॉल लॉग पढ़ें](read-ivr-replies-and-call-log.md)
- [कॉन्टैक्ट ग्रुप](../crm/contact-groups.md)
