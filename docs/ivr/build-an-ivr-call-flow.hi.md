---
title: IVR कॉल फ़्लो बनाएँ
description: Flows बिल्डर में IVR call स्टार्ट और On the call कार्ड से IVR कॉल फ़्लो बनाएँ - कुछ बोलें, बटन पूछें, नंबर पूछें, उनकी आवाज़ रिकॉर्ड करें, किसी व्यक्ति से जोड़ें, कॉल खत्म करें - फिर टेस्ट और पब्लिश करें।
---

# IVR कॉल फ़्लो बनाएँ { #build-an-ivr-call-flow }

कॉल फ़्लो यह है कि IVR कॉल क्या बोलती है, और लोगों के बटन दबाने, नंबर टाइप करने या बोलने पर क्या होता है। इसे आप उसी **Flows** बिल्डर में बनाते हैं जिसमें WhatsApp फ़्लो बनते हैं। अंत में फ़्लो पब्लिश होगा और आप उसे **New call** में चुन सकेंगे।

## शुरू करने से पहले { #before-you-start }

- IVR सेट हो। देखें [IVR कॉल सेट करें](set-up-ivr-calling.md)।
- आप **Flows** खोल सकें और फ़्लो पब्लिश कर सकें। देखें [फ़्लो और फ़्लो की लिस्ट को समझें](../flows/flows-overview-and-list.md)।

## कॉल के कार्ड { #the-cards-on-a-call }

कॉल फ़्लो **IVR call** से शुरू होते हैं — "A campaign calls people, and this flow is what the call says"। **On the call** के कार्ड ये हैं:

| कार्ड | क्या करता है |
| --- | --- |
| **Say something** | शब्द या आपकी अपनी रिकॉर्डिंग। |
| **Ask for a key** | 1 दबाएँ, 2 दबाएँ: हर बटन का अपना रास्ता। |
| **Ask for a number** | कीपैड पर तारीख, ऑर्डर नंबर या पिन कोड। |
| **Record their voice** | बीप के बाद वे बोलते हैं। |
| **Connect to a person** | आपका फ़ोन बजाकर दोनों कॉल जोड़ता है। बात का समय दूसरी कॉल के रूप में चार्ज होता है। |
| **End the call** | अलविदा कहकर कॉल काटता है। |

कॉल के बाद **WhatsApp**, **CRM**, **Logic**, **Email** और **Forms** स्टेप इस्तेमाल करें, जैसे WhatsApp मैसेज भेजने या कॉन्टैक्ट अपडेट करने के लिए।

## स्टेप { #steps }

### फ़्लो शुरू करें { #start-the-flow }

1. लेफ़्ट रेल में **Flows** खोलें और नया फ़्लो बनाएँ।
2. स्टार्ट के लिए **IVR call** चुनें।
3. स्टार्ट कार्ड में **Language** चुनें। कार्ड इसी भाषा में लिखें: शब्द वैसे ही पढ़े जाते हैं जैसे आपने लिखे।
4. चाहें तो **Paid or not**, **Confirm the order** या **Coming or not** जैसी तैयार रेसिपी से शुरू करें।

<!-- SCREENSHOT TODO: add the image, then restore this line: ![Flows बिल्डर में कॉल फ़्लो, जिसमें IVR call स्टार्ट, Ask for a key कार्ड और उसके रास्ते हैं](../assets/screenshots/ivr-flow-1-builder.png) -->

### कार्ड जोड़ें { #add-the-cards }

1. स्टार्ट के नीचे **+** पर क्लिक करके **Say something** चुनें। कॉल क्या बोले, वह लिखें, या **Add a recording…** पर क्लिक करें।
2. **Ask for a key** जोड़ें। सवाल लिखें, जैसे `Press 1 to confirm, 2 to cancel.`। हर बटन जोड़ें और उसके जवाब को नाम दें, जैसे **Confirmed** और **Cancelled**। हर बटन का अपना रास्ता बनता है। **Press nothing** पर क्या हो, वह सेट करें।
3. तारीख या नंबर लेने के लिए **Ask for a number** जोड़ें, जैसे `Type the day and month. For 15 December, press 1 5 1 2.`। जवाब को नाम देने के लिए **Save it as** सेट करें।
4. वॉइस मैसेज लेने के लिए **Record their voice** जोड़ें, जैसे `After the beep, tell us what you need.`। **Record for up to** में सेकंड सेट करें।
5. किसी से जोड़ने के लिए **Connect to a person** जोड़ें। जोड़ने के लिए भारतीय फ़ोन नंबर दें, और कितनी देर **Ring for**।
6. हर रास्ते को **End the call** से खत्म करें, जैसे `Thank you. Goodbye.`।
7. किसी रास्ते पर **Stop calling** चुनें, ताकि कॉल न करने को कहने वाला व्यक्ति आपकी do-not-call लिस्ट में चला जाए।

### कॉल टेस्ट करें { #test-the-call }

1. **Test call** पर क्लिक करें।
2. ग्राहक की तरह बटन दबाएँ। किसी को कॉल नहीं जाती।
3. कॉल जिस रास्ते पर चलती है, उसे देखें। दूसरा रास्ता आज़माने के लिए **Start again** पर क्लिक करें।

### पब्लिश करें और इस्तेमाल करें { #publish-and-use-it }

1. फ़्लो पब्लिश करें।
2. **IVR Calls** → **New call** में **What it says** के नीचे **Call flow** चुनें, फिर यह फ़्लो चुनें। देखें [IVR कॉल भेजें](send-ivr-calls.md)।

लोग जो दबाते, टाइप करते या बोलते हैं, वह **IVR Calls** → **Replies** में दिखता है।

### किसी भी IVR कॉल के बाद काम करें { #act-after-any-ivr-call }

IVR कॉल खत्म होने के बाद कुछ करने के लिए, जैसे 1 दबाने वालों को WhatsApp मैसेज भेजना, ऐप इवेंट **An IVR call ends** से फ़्लो शुरू करें।

1. **Which calls** में **Every IVR call** या **The chosen call flow** चुनें।
2. किसी शर्त में `result` या `pressed` जाँचें, फिर स्टेप जोड़ें।

यह हर खत्म हुई कॉल के लिए एक बार चलता है, तब भी जब किसी ने कॉल नहीं उठाई।

## समस्या का समाधान { #troubleshooting }

| समस्या | कारण | समाधान |
| --- | --- | --- |
| **Start the flow with a card under "On the call".** | स्टार्ट के बाद पहला कार्ड कॉल कार्ड नहीं है। | पहले **Say something** या **Ask for a key** जोड़ें। |
| **Add at least one key.** | **Ask for a key** में कोई बटन नहीं है। | एक बटन और उसका रास्ता जोड़ें। |
| **Give an Indian phone number to connect to.** | **Connect to a person** में नंबर नहीं है। | बजाने वाला नंबर लिखें। |
| New call में **No published call flows** | फ़्लो अभी ड्राफ़्ट है, या **IVR call** से शुरू नहीं होता। | **IVR call** से शुरू होने वाला फ़्लो पब्लिश करें। |
| **This call flow was deleted or is not published.** | ट्रिगर वाला फ़्लो हट गया है। | दूसरा कॉल फ़्लो चुनें। |

## संबंधित गाइड { #related }

- [IVR कॉल भेजें](send-ivr-calls.md)
- [जवाब और कॉल लॉग पढ़ें](read-ivr-replies-and-call-log.md)
- [ऐप इवेंट से फ़्लो शुरू करें](../flows/start-a-flow-from-an-app-event.md)
- [फ़्लो और फ़्लो की लिस्ट को समझें](../flows/flows-overview-and-list.md)
