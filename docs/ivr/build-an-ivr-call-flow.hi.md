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

1. लेफ़्ट रेल में **Flows** खोलें और नया फ़्लो बनाएँ। बिल्डर खाली स्टार्ट के साथ खुलता है।
2. स्टार्ट पर क्लिक करें। स्टार्ट के विकल्पों में **IVR call** चुनें — "A campaign calls people, and this flow is what the call says"। अब स्टार्ट पर **A campaign calls someone** लिखा दिखता है।
3. स्टार्ट की सेटिंग में **Language** और **Voice** चुनें। कार्ड इसी भाषा में लिखें: शब्द वैसे ही पढ़े जाते हैं जैसे आपने लिखे।
4. चाहें तो **If this flow fails** में वह फ़्लो चुनें जो इस फ़्लो की कोई कॉल फ़ेल होने पर चले, जैसे टीम को अलर्ट भेजने वाला।

तैयार कॉल फ़्लो से शुरू करना हो तो स्टार्ट के विकल्पों में **Start from a recipe** चुनें, फिर **Payment follow-up call**, **Confirm a COD order by call**, **Confirm an appointment by call** या **Ask for a rating by call** चुनें। शब्द बदलें, फिर पब्लिश करें।

### कार्ड जोड़ें { #add-the-cards }

**What happens next?** खोलने के लिए स्टार्ट या किसी कार्ड के बाद **+** पर क्लिक करें। कॉल के कार्ड **On the call** में हैं:

![What happens next, जिसमें On the call के कार्ड हैं: Say something, Ask for a key, Ask for a number, Record their voice, Connect to a person और End the call](../assets/screenshots/ivr-flow-2-cards.png)

| कॉलआउट | क्या दिखाता है |
| --- | --- |
| 1 | स्टार्ट, **A campaign calls someone**। |
| 2 | **+**, जो **What happens next?** खोलता है। |
| 3 | **On the call** के कार्ड। **When the call is over** वाले स्टेप कॉल के बाद चलते हैं। |

1. **Say something** जोड़ें। **Words** में लिखें कि कॉल क्या बोले। या **Recording** चुनकर कोई रिकॉर्डिंग चुनें, या **Add a recording…** (MP3 या WAV)।
2. **Ask for a key** जोड़ें। सवाल लिखें, जैसे `Press 1 to confirm your order, 2 to cancel it.`। पहले से यह **Waits 5 seconds, asks 2 times** होता है; बदलने के लिए उस लाइन पर क्लिक करें।
3. हर बटन के आगे उसका मतलब लिखें, जैसे **1** `Confirmed` और **2** `Cancelled`। और बटन के लिए **+ Add a key** पर क्लिक करें। हर बटन का कार्ड से अपना रास्ता निकलता है, और **No answer** का भी, जब व्यक्ति कुछ न दबाए।
4. तारीख या नंबर लेने के लिए **Ask for a number** जोड़ें, जैसे `Type the day and month. For 15 December, press 1 5 1 2.`। जवाब को नाम देने के लिए **Save it as** सेट करें।
5. वॉइस मैसेज लेने के लिए **Record their voice** जोड़ें, जैसे `After the beep, tell us what you need.`। **Record for up to** में सेकंड सेट करें।
6. किसी से जोड़ने के लिए **Connect to a person** जोड़ें। जोड़ने के लिए भारतीय फ़ोन नंबर दें, और कितनी देर **Ring for**।
7. हर रास्ते को **End the call** से खत्म करें, जैसे `Thank you. Goodbye.`। जिस रास्ते पर व्यक्ति कॉल न करने को कहे, वहाँ **They asked not to be called** चालू करें। इससे वह आपकी do-not-call लिस्ट में चला जाता है।

![Flows बिल्डर में कॉल फ़्लो, जिसमें IVR call स्टार्ट, बटन के रास्तों वाला Ask for a key कार्ड और दाईं ओर कार्ड की सेटिंग है](../assets/screenshots/ivr-flow-1-builder.png)

| कॉलआउट | क्या दिखाता है |
| --- | --- |
| 1 | स्टार्ट, **A campaign calls someone**। |
| 2 | **Ask for a key**, हर बटन और **No answer** के रास्ते के साथ। |
| 3 | बटन 2 के रास्ते पर **End the call**। |
| 4 | कार्ड के शब्द। **Words** या **Recording**, और हर व्यक्ति की अपनी जानकारी बोलने के लिए **+ Add a value**। |
| 5 | बटन, हर बटन का **What it means**, **No answer** और **+ Add a key**। |
| 6 | **Test**, जो **Test call** विंडो खोलता है। |
| 7 | **Publish**। |

### कॉल टेस्ट करें { #test-the-call }

1. ऊपर दाईं ओर **Test** पर क्लिक करें। **Test call** विंडो खुलती है: **Press keys as the customer would. Nobody is called.**
2. हर लाइन सुनें या पढ़ें। कीपैड पर बटन दबाएँ, या **No answer** वाला रास्ता देखने के लिए **Press nothing** पर क्लिक करें। कॉल खत्म करने के लिए **Hang up** पर क्लिक करें।
3. कॉल जिस रास्ते पर चलती है, उसे देखें। हर दबाया बटन दिखता है, जैसे **Pressed 2: Cancelled**, और आखिर में **The call ends.** दिखता है।
4. दूसरा रास्ता आज़माने के लिए **Start again**, फिर **Done** पर क्लिक करें।

![Test call विंडो, जिसमें कॉल की लाइनें, दबाया गया बटन और कीपैड है](../assets/screenshots/ivr-flow-3-test.png)

| कॉलआउट | क्या दिखाता है |
| --- | --- |
| 1 | कॉल ने क्या बोला और क्या दबाया गया, जैसे **Pressed 2: Cancelled**। |
| 2 | कीपैड। |
| 3 | दूसरा रास्ता आज़माने के लिए **Start again**। |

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
