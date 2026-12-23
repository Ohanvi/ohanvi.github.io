---
title: IVR के जवाब और कॉल लॉग पढ़ें
description: IVR कॉल पर लोगों ने क्या दबाया, टाइप किया या बोला, यह Replies में देखें, हर कॉल का नतीजा और बात का समय Call log में जाँचें, कैंपेन से फ़िल्टर करें और दोनों एक्सपोर्ट करें।
---

# IVR के जवाब और कॉल लॉग पढ़ें { #read-ivr-replies-and-the-call-log }

देखें कि आपकी IVR कॉल किसने उठाई और उन्होंने क्या किया। अंत में आपको पता होगा कि किसने कौन-सा बटन दबाया, किससे बात नहीं हो पाई, और दोनों लिस्ट एक्सपोर्ट हो चुकी होंगी।

## शुरू करने से पहले { #before-you-start }

- आपने कम से कम एक IVR कैंपेन भेजा हो। देखें [IVR कॉल भेजें](send-ivr-calls.md)।
- आपका रोल **Replies** और **Call log** देख सके। हर एक सिर्फ़ अपनी परमिशन से दिखता है।

## स्टेप { #steps }

### जवाब पढ़ें { #read-the-replies }

कॉल फ़्लो चलाने वाला कैंपेन लोगों से बटन दबाने, नंबर टाइप करने या बोलने को कह सकता है। वे जो करते हैं, वह **Replies** में दिखता है।

1. लेफ़्ट रेल में **IVR Calls** खोलें (पिन न हो तो **More** में), फिर **Replies** चुनें।
2. **One campaign**, **Any reply** और **Any day** से फ़िल्टर करें। **Person, number or reply** से खोजें।
3. हर पंक्ति में **Replied by**, **Campaign** और जवाब दिखता है: **Pressed [key]**, टाइप किया नंबर, या लंबाई के साथ **Voice**। वॉइस जवाब सुनने के लिए उस पर क्लिक करें।
4. जवाब डाउनलोड करने के लिए **Export** पर क्लिक करें। **Replies saved.** मैसेज दिखता है।

### कॉल लॉग पढ़ें { #read-the-call-log }

1. **IVR Calls** खोलें, फिर **Call log** चुनें।
2. **One campaign**, **Any result** और **Any day** से फ़िल्टर करें। **Person, number or campaign** से खोजें।
3. हर कॉल में **Result**, **Called from**, कितने **Seconds** चली और, गड़बड़ी होने पर, **Problem** दिखता है।
4. लॉग डाउनलोड करने के लिए **Export** पर क्लिक करें। **Call log saved.** मैसेज दिखता है।

किसी कैंपेन के पैनल में **See every reply** या **See every call** पर क्लिक करके ये स्क्रीन सिर्फ़ उसी कैंपेन के लिए खोलें।

### नतीजों का मतलब { #what-the-results-mean }

| नतीजा | मतलब |
| --- | --- |
| **Heard it all** | उन्होंने पूरा मैसेज सुना। |
| **Pressed a key** | उन्होंने कॉल फ़्लो में बटन दबाया। |
| **Typed a number** | उन्होंने तारीख या नंबर टाइप किया। |
| **Spoke** | उन्होंने वॉइस मैसेज छोड़ा। |
| **Put through** | उन्हें आपकी टीम से जोड़ा गया। |
| **Hung up early** | मैसेज खत्म होने से पहले उन्होंने कॉल काट दी। |
| **No answer** | किसी ने कॉल नहीं उठाई। |
| **Answering machine** | मशीन ने जवाब दिया। |
| **Not reached** | किसी भी कोशिश में उनसे बात नहीं हुई। |
| **Not called** | उन्हें छोड़ दिया गया, जैसे do-not-call लिस्ट में होने पर। |

### Overview पढ़ें { #read-the-overview }

**IVR Calls** → **Overview** में **Calls today**, **Replies today**, **Talk time today**, **Calling now**, **Last 14 days** में **How calls ended**, और **Newest campaigns** दिखते हैं। हर कैंपेन देखने के लिए **See all** पर क्लिक करें।

## समस्या का समाधान { #troubleshooting }

| समस्या | कारण | समाधान |
| --- | --- | --- |
| **No replies yet** | किसी कैंपेन ने कुछ पूछने वाला कॉल फ़्लो नहीं चलाया। | **Ask for a key** या **Ask for a number** वाला कॉल फ़्लो इस्तेमाल करें। **Open Flows** पर क्लिक करें। |
| **No calls match** / **No replies match** | खोज या फ़िल्टर से कुछ नहीं मिलता। | खोज या फ़िल्टर बदलें। |
| बहुत सारे **No answer** नतीजे | लोग व्यस्त थे या दूर थे। | **New call** में **If not answered** के नीचे दोबारा कोशिश जोड़ें। |

## संबंधित गाइड { #related }

- [IVR कॉल भेजें](send-ivr-calls.md)
- [IVR कॉल फ़्लो बनाएँ](build-an-ivr-call-flow.md)
- [IVR कॉल सेट करें](set-up-ivr-calling.md)
