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

### New call खोलें { #open-new-call }

1. लेफ़्ट रेल में **IVR Calls** खोलें (पिन न हो तो **More** में), फिर **Overview** या **Campaigns** चुनें।
2. ऊपर दाईं ओर **New call** पर क्लिक करें। **New call** विंडो 4 में से पहले स्टेप पर खुलती है: **What for**, **What it says**, **Who to call** और **When**।

अगले स्टेप के लिए **Next**, और पिछला स्टेप बदलने के लिए **Back** पर क्लिक करें। आखिरी स्टेप पर **Start calling** या **Schedule** क्लिक करने तक किसी को कॉल नहीं जाती।

### स्टेप 1: What for { #step-1-what-for }

एक कार्ड चुनें, फिर **Next** पर क्लिक करें।

| कार्ड | किसके लिए |
| --- | --- |
| **Payment collection** | पहले से बकाया पैसा। हर व्यक्ति को एक कॉल, या आपके paid मार्क करने तक दिन भर दोबारा। |
| **Invoice reminder** | जल्द ड्यू होने वाला बिल। आपके चुने दिनों पर कॉल, चाहें तो हर महीने। |
| **Notice** | हर व्यक्ति को एक कॉल: इनवॉइस भेजा, अपॉइंटमेंट, ऑर्डर, छुट्टी। |
| **Marketing** | ऑफ़र और शुभकामनाएँ। सिर्फ़ 140 नंबर से जाती है। |
| **Own recording** | आपकी अपनी आवाज़ या जिंगल, लिस्ट में सबको सुनाई जाती है। |

![New call विंडो का स्टेप 1 What for, जिसमें Payment collection, Invoice reminder, Notice, Marketing और Own recording हैं](../assets/screenshots/ivr-new-call-1-what-for.png)

| कॉलआउट | क्या दिखाता है |
| --- | --- |
| 1 | चार स्टेप: **What for**, **What it says**, **Who to call** और **When**। |
| 2 | कॉल के पाँच प्रकार। एक चुनें। |
| 3 | **Next**। |

### स्टेप 2: What it says { #step-2-what-it-says }

1. ऊपर चुनें कि कॉल कैसे बोलेगी:
    - **Ready message** — Ohanvi की आवाज़ इस तरह की कॉल का तैयार मैसेज पढ़ती है।
    - **Call flow** — लोग बटन दबाते हैं, नंबर टाइप करते हैं या आपसे बात करते हैं। **IVR call** से शुरू होने वाला पब्लिश फ़्लो चुनें। कोई न हो तो स्टेप में **No published call flows** और **Open Flows** दिखता है। देखें [IVR कॉल फ़्लो बनाएँ](build-an-ivr-call-flow.md)।
    - **Own recording** — अपनी कोई रिकॉर्डिंग चुनें, या **Add recording** पर क्लिक करें।
2. तैयार मैसेज के लिए **Message** चुनें, जैसे **EMI or bill due** (नाम, रकम, ड्यू डेट बोलता है)।
3. **Voice and name** में **Language**, **Voice**, **Your business name** (जैसा कॉल में बोला जाए) और **Greeting** चुनें, जैसे **Usual**।
4. **What they hear** में पूरा मैसेज पढ़ें। ब्रैकेट वाले शब्द, जैसे **[Name]** या **[Amount]**, हर व्यक्ति के लिए भरते हैं। सुनने के लिए **Listen** पर क्लिक करें।
5. रिकॉर्डिंग में भी हर व्यक्ति की अपनी रकम, तारीख या इनवॉइस नंबर बोला जा सकता है: **Say something different to each person (optional)** में **Add a value** पर क्लिक करें। हर वैल्यू आपकी लिस्ट से आती है। **What people hear, in order** में पूरी कॉल दिखती है। सुनने के लिए **Listen with an example** पर क्लिक करें।
6. **Own recording** में अगर कुछ प्रचार है तो **It has an offer or a promotion** चालू करें। ऐसी कॉल 140 नंबर से ही जानी चाहिए। सिर्फ़ सादी जानकारी हो तभी इसे बंद रखें।
7. **Next** पर क्लिक करें।

![स्टेप 2 What it says, जिसमें Ready message, Message, Voice and name और What they hear हैं](../assets/screenshots/ivr-new-call-2-what-it-says.png)

| कॉलआउट | क्या दिखाता है |
| --- | --- |
| 1 | **Ready message**, **Call flow** या **Own recording**। |
| 2 | **Message**: वह तैयार मैसेज जो यह कॉल पढ़ती है। |
| 3 | **Voice and name**: **Language**, **Voice**, **Your business name** और **Greeting**। |
| 4 | **What they hear**, साथ में **Listen**। |

### स्टेप 3: Who to call { #step-3-who-to-call }

1. ऊपर चुनें कि लोग कैसे जोड़ें। एक से ज़्यादा तरीके इस्तेमाल कर सकते हैं:
    - **Upload a list** — अपनी Excel (.xlsx) या CSV फ़ाइल डालें। कॉलम देखने के लिए **Get a sample file** पर क्लिक करें। पहली पंक्ति में `phone` कॉलम ज़रूरी है। बाकी कॉलम, जैसे `amount` या `due_date`, कॉल में बोले जा सकते हैं।
    - **Add people** — हर **Number**, **Name** (optional), और कलेक्शन व रिमाइंडर के लिए **Amount** और **Due date** लिखें। अगली पंक्ति के लिए **Next person** पर क्लिक करें। Excel से कॉपी किया है? उसे किसी **Number** फ़ील्ड में पेस्ट करें, हर लाइन भर जाती है।
    - **Contact groups** — Contacts से ग्रुप चुनें।
    - **Pick contacts** — **Name or number** से खोजें और लोग जोड़ें।
2. अगर सबका बकाया एक जैसा है, तो **Same amount and due date for everyone** पर टिक करें और एक बार लिखें।
3. नीचे बाईं ओर गिनती देखें, जैसे **1 person ready**। दोहराए गए नंबर और आपकी do-not-call लिस्ट वाले लोग छोड़ दिए जाते हैं।
4. **Next** पर क्लिक करें।

![स्टेप 3 Who to call, जिसमें Upload a list, Add people, Contact groups और Pick contacts हैं](../assets/screenshots/ivr-new-call-3-who.png)

| कॉलआउट | क्या दिखाता है |
| --- | --- |
| 1 | **Upload a list**, **Add people**, **Contact groups** और **Pick contacts**। |
| 2 | एक व्यक्ति: **Number**, **Name**, **Amount** और **Due date**। |
| 3 | **Next person**। |
| 4 | **Same amount and due date for everyone**। |
| 5 | कितने लोग कॉल के लिए तैयार हैं। |

### स्टेप 4: When { #step-4-when }

1. चुनें कि कॉल कब शुरू हों। इनवॉइस रिमाइंडर के लिए **First day** चुनें। बाकी कॉल के लिए **Start now** या **Pick a day** चुनें, फिर दिन।
2. **Calling** में तय करें कि कितनी बार:
    - **Payment collection**: **Calls** में **Once to each person**, या paid मार्क करने तक **Again every hour** चुनें।
    - **Invoice reminder**: **Remind on** में **1 day** या लगातार कई दिन चुनें।
    - **If not answered** में **Don't try again**, **Try once more**, **Try [n] more times** या, रिमाइंडर के लिए, **Keep trying all day** चुनें।
3. **Call from** में अपना Plivo नंबर चुनें, जैसे **+91 80456 78900 · Main line**।
4. चाहें तो **Campaign name** लिखें, जैसे `December dues`। यह सिर्फ़ आपकी टीम को दिखता है।
5. इनवॉइस रिमाइंडर के लिए, अगले महीने उन्हीं दिनों पर फिर कॉल करने को **Repeat every month** पर टिक करें।
6. उसके नीचे की लाइन पढ़ें, जैसे **Calls go out from 9 AM to 9 PM on each day. Nobody is called again that day once they hear it.**
7. **Check before you start** में **Will be called**, **Left out**, **First call** और **Last call by** देखें।
8. Payment collection और invoice reminder के लिए **These are genuine business dues, and not a personal matter or harassment.** पर टिक करें।
9. **Start calling**, या बाद के दिन के लिए **Schedule** पर क्लिक करें। कैंपेन **Campaigns** में खुलता है।

![स्टेप 4 When, जिसमें First day, Remind on, If not answered, Call from, Campaign name, Repeat every month और Schedule हैं](../assets/screenshots/ivr-new-call-4-when.png)

| कॉलआउट | क्या दिखाता है |
| --- | --- |
| 1 | **First day**। |
| 2 | **Remind on** और **If not answered**। |
| 3 | **Call from**: वह Plivo नंबर जिससे कॉल जाती हैं। |
| 4 | **Campaign name (optional)**। |
| 5 | **Repeat every month**। |
| 6 | बकाये के लिए ज़रूरी टिक। |
| 7 | **Schedule**। सारे ज़रूरी फ़ील्ड भरने पर चालू होता है। |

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
