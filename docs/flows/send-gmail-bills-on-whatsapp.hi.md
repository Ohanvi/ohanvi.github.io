---
title: मेल के बिल WhatsApp पर भेजें
description: PDF वाला मेल आने पर फ़्लो शुरू करें, सब्जेक्ट में लिखी पार्टी को WhatsApp पर ढूँढें, उसे PDF एक बार भेजें, और रन फ़ेल होने पर अलर्ट पाएँ।
---

# मेल के बिल WhatsApp पर भेजें { #send-mail-bills-on-whatsapp }

मेल का PDF उस पार्टी को भेजें जिसका नाम सब्जेक्ट में है। आख़िर में `B601570 - IDEAL PHARMA` जैसा मेल उस पार्टी के WhatsApp पर डॉक्यूमेंट की तरह, एक बार पहुँचता है, और बिल न जा सके तो आपकी टीम को अलर्ट मिलता है।

## शुरू करने से पहले { #before-you-start }

- आप एडमिन हैं और आपने **Custom Auth** में अपनी Google ऐप सेव की है। फ़्लो में Gmail के लिए यह चाहिए। देखें [Custom Auth](../settings/custom-auth.md) और [Gmail कनेक्ट करने के लिए अपनी Google ऐप इस्तेमाल करें](../settings/use-your-own-google-app.md)।
- फ़्लो के ट्रिगर से एक Gmail इनबॉक्स कनेक्ट है, जिसमें मेलबॉक्स पढ़ने की अनुमति है। देखें [Gmail कनेक्ट करने के लिए अपनी Google ऐप इस्तेमाल करें](../settings/use-your-own-google-app.md)।
- आपकी पार्टियाँ WhatsApp कॉन्टैक्ट हैं, उसी नाम से सेव जो मेल के सब्जेक्ट में आता है।
- WhatsApp नंबर कनेक्ट है, और **डॉक्यूमेंट** हेडर वाला टेम्प्लेट Meta से अप्रूव है। देखें [अपना WhatsApp नंबर कनेक्ट करें](../whatsapp/connect-whatsapp-number.md)।
- मेल के सब्जेक्ट में बिल नंबर और पार्टी का नाम एक तय शक्ल में हैं, जैसे `B601570 - IDEAL PHARMA`।

## फ़्लो कैसे काम करता है { #how-the-flow-works }

रेसिपी **Mail with a PDF → WhatsApp** में 7 स्टेप हैं:

| # | स्टेप | क्या करता है |
| --- | --- | --- |
| ट्रिगर | Gmail, **new email** [VERIFY: trigger name in What starts this flow?] | हर 5 मिनट में जाँचता है। इनबॉक्स के हर नए मेल पर एक रन। |
| 1 | **Only the mails to send** | सब्जेक्ट आपके पैटर्न से न मिले तो रन रोक देता है। |
| 2 | **Read the bill number and party** | सब्जेक्ट से `billNo` और `party` निकालता है। |
| 3 | **Find the party on WhatsApp** | उस नाम का एक ही कॉन्टैक्ट ढूँढता है। |
| 4 | **Only once per bill** | एक बिल और पार्टी को एक बार आगे जाने देता है। |
| 5 | **Skip a bill already sent** | स्टेप 4 कहे कि बिल पहले जा चुका है तो रन रोक देता है। |
| 6 | **Get the PDF from the mail** | मेल का पहला PDF अटैचमेंट लेता है। |
| 7 | **Send the PDF on WhatsApp** | आपका टेम्प्लेट भेजता है, PDF हेडर डॉक्यूमेंट की तरह। |

सब्जेक्ट न मिले, पार्टी न मिले या दो बार मिले, या मेल में PDF न हो, तो फ़्लो चुपचाप नहीं, एरर के साथ रुकता है। इसी से फ़ेल्योर फ़्लो किसी को बता पाता है। देखें [फ़्लो फ़ेल होने पर अलर्ट पाएँ](#get-an-alert-when-a-flow-fails)।

जो मेल इनबॉक्स चुनने से पहले आए, और जो मेल इनबॉक्स ख़ुद भेजता है, उनसे कुछ शुरू नहीं होता।

## स्टेप { #steps }

### रेसिपी से शुरू करें { #start-from-the-recipe }

1. फ़्लो बनाएँ। देखें [ऑटोमेशन फ़्लो बनाएँ](build-automation-flow.md#create-the-flow-and-choose-a-trigger)।
2. ख़ाली कैनवास पर **Add first step…** पर क्लिक करें, फिर **Start from a recipe** पर।
3. **Mail with a PDF → WhatsApp** पर क्लिक करें। ट्रिगर और 7 स्टेप आ जाते हैं।
4. नीचे के वे हिस्से भरें जो रेसिपी ख़ाली छोड़ती है: इनबॉक्स, सब्जेक्ट का पैटर्न, टेम्प्लेट और नंबर।

    [SCREENSHOT: the Mail with a PDF → WhatsApp recipe on the canvas with its trigger and 7 steps]

### इनबॉक्स और कौन से मेल गिने जाएँ चुनें { #choose-the-inbox-and-which-mails-count }

1. ट्रिगर पर क्लिक करें। **Which inbox** में अपना Gmail अकाउंट चुनें। कोई न दिखे तो उसे यहीं कनेक्ट करें। देखें [Gmail कनेक्ट करने के लिए अपनी Google ऐप इस्तेमाल करें](../settings/use-your-own-google-app.md)।
2. वैकल्पिक: ट्रिगर जो मेल पढ़ता है उन्हें सीमित करें। ये विकल्प ट्रिगर पैनल में हैं:
    - **Search**, जैसे `has:attachment subject:invoice`।
    - **Sender**, जैसे `billing@acme.com` या `@stripe.com`।
    - **Read status**, सिर्फ़ अनपढ़े मेल के लिए।
    - **Labels**, सिर्फ़ किसी Gmail लेबल वाले मेल के लिए।
3. **Simplify output** चालू रहने दें। यह भेजने वाला, सब्जेक्ट और तारीख़ देता है, जो रेसिपी को चाहिए। बॉडी टेक्स्ट, प्राप्तकर्ता या लेबल इस्तेमाल करने हों तभी इसे बंद करें।
4. **Max emails per poll** तय करता है कि एक जाँच में कितने मेल लिए जाएँ।

### बिल नंबर और पार्टी पढ़ें { #read-the-bill-number-and-party }

1. **Only the mails to send** पर क्लिक करें। उसकी शर्त `{{trigger.subject}}` **matches regex** है। ख़ाली वैल्यू बॉक्स में अपने सब्जेक्ट से मिलता पैटर्न लिखें, जैसे `^B\d+ - .+$`।
2. **Read the bill number and party** पर क्लिक करें। **Text** `{{trigger.subject}}` है।
3. **Fields** के नीचे हर वैल्यू को पैटर्न दें। (ब्रैकेट) वाला हिस्सा रखा जाता है। `B601570 - IDEAL PHARMA` के लिए:
    - `billNo`: `^(B\d+)`
    - `party`: `-\s*(.+)$`
4. **Must find** को `billNo, party` रहने दें। कोई एक न मिले तो स्टेप फ़ेल होता है।

### WhatsApp पर पार्टी ढूँढें { #find-the-party-on-whatsapp }

1. **Find the party on WhatsApp** पर क्लिक करें। यह **Find a WhatsApp contact** स्टेप है।
2. **Contact name** `{{2.value[0].party}}` है। यह पिछले स्टेप से पार्टी लेता है।
3. **If it is not exactly one contact** में **Fail the flow** रहने दें। रेसिपी यही रखती है। **Carry on (branch on the count)** बिना फ़ोन के आगे बढ़ता है, इसलिए उसे तभी चुनें जब आप उसके लिए अलग पाथ जोड़ें।

स्टेप पूरा नाम, पहला नाम या WhatsApp नाम हू-ब-हू मिलाता है, अक्षरों का केस कोई भी हो। यह नाम का हिस्सा कभी नहीं मिलाता, क्योंकि ग़लत पार्टी को गया बिल वापस नहीं हो सकता। यह सिर्फ़ वे कॉन्टैक्ट ढूँढता है जो आपको WhatsApp में दिखते हैं।

यह अगले स्टेप को ये आउटपुट देता है:

| आउटपुट | उसमें क्या है |
| --- | --- |
| `{{N.found}}` | कॉन्टैक्ट मिला हो तो `true` |
| `{{N.count}}` | कितने कॉन्टैक्ट मिले |
| `{{N.phone}}` | देश कोड के साथ WhatsApp नंबर। एक से ज़्यादा कॉन्टैक्ट मिलें तो ख़ाली। |
| `{{N.name}}` | कॉन्टैक्ट का नाम |
| `{{N.contactId}}` | Ohanvi में कॉन्टैक्ट की ID |
| `{{N.optedIn}}` | कॉन्टैक्ट ने ऑप्ट-इन किया है या नहीं |

### हर बिल सिर्फ़ एक बार भेजें { #send-each-bill-only-once }

1. **Only once per bill** पर क्लिक करें। यह **Only once** स्टेप है।
2. **What must happen only once** `{{2.value[0].billNo}}|{{3.contactId}}` है: बिल और पार्टी साथ में।
3. वैकल्पिक: **Allow again after (days)** में संख्या लिखें। ख़ाली रहे तो वही बिल दोबारा कभी नहीं जाता।
4. **Skip a bill already sent** पर क्लिक करें। यह **Continue only if…** स्टेप है, जो `{{4.first}}` के `true` होने पर रन आगे जाने देता है।

`{{N.first}}` पहली बार `true` और दोहराने पर `false` होता है। टेस्ट रन कभी key इस्तेमाल नहीं करता। इस स्टेप के बाद रन फ़ेल हो तो key लौट जाती है, ताकि रीट्राई बिल भेज सके। इस स्टेप को भेजने से ठीक पहले रखें।

### PDF भेजें { #send-the-pdf }

1. **Get the PDF from the mail** पर क्लिक करें। यह Gmail ऐप का **Download attachment** है। **Mail ID** `{{trigger.messageId}}` है।
2. **Attachment type** को `application/pdf` रहने दें। स्टेप मेल का पहला PDF लेता है।
3. **Google account (optional)** ख़ाली रखें तो डिफ़ॉल्ट अकाउंट इस्तेमाल होता है।
4. **Send the PDF on WhatsApp** पर क्लिक करें। जिस WhatsApp नंबर से भेजना है वह और आपका अप्रूव्ड टेम्प्लेट चुनें। उसमें डॉक्यूमेंट हेडर होना चाहिए।
5. **To** `{{3.phone}}` है। **Header document** के नीचे **File** `{{6.value[0].fileKey}}` और **File name shown** `{{6.value[0].fileName}}` है।
6. टेम्प्लेट के वेरिएबल भरें। रेसिपी वेरिएबल 1 के लिए `{{2.value[0].billNo}}` और वेरिएबल 2 के लिए `{{3.name}}` इस्तेमाल करती है।

    [SCREENSHOT: the Send the PDF on WhatsApp step with To, the header document and the 2 variables]

7. **Save** पर क्लिक करें, फिर **Publish** पर।

### फ़्लो फ़ेल होने पर अलर्ट पाएँ { #get-an-alert-when-a-flow-fails }

यह फ़ेल्योर फ़्लो इस फ़्लो के फ़ेल होने पर चलता है। यह एक बार शुरू होता है और आपकी टीम को बताता है कि कौन सा स्टेप क्यों फ़ेल हुआ।

1. रेसिपी **Alert when a flow fails** से फ़्लो बनाएँ। उसमें एक ही स्टेप है, **Send the alert**।
2. उस स्टेप में चुनें कि अलर्ट किसे जाए, कौन से WhatsApp नंबर से जाए और 3 वेरिएबल वाला अप्रूव्ड टेम्प्लेट। वेरिएबल हैं: फ़्लो का नाम, फ़ेल हुआ स्टेप और वजह। फ़्लो पब्लिश करें।
3. जिस फ़्लो पर नज़र रखनी है, यहाँ बिल वाला फ़्लो, उसे खोलें। उसके ट्रिगर पैनल में **If this flow fails** ढूँढें।
4. **Run this flow** में अलर्ट वाला फ़्लो चुनें। सिर्फ़ पब्लिश किए फ़्लो दिखते हैं।

अलर्ट फ़्लो `{{trigger.flowName}}`, `{{trigger.failedStepLabel}}`, `{{trigger.failedStep}}` और `{{trigger.error}}` इस्तेमाल कर सकता है। जो फ़ेल्योर फ़्लो ख़ुद फ़ेल हो, वह दूसरा फ़्लो शुरू नहीं करता। इसे हटाने के लिए **Don't run a flow** पर क्लिक करें।

## समस्या समाधान { #troubleshooting }

| समस्या | कारण | समाधान |
| --- | --- | --- |
| **No WhatsApp contact is named 'IDEAL PHARMA'.** | किसी कॉन्टैक्ट का नाम हू-ब-हू यह नहीं है, या वह आपको WhatsApp में नहीं दिखता। | कॉन्टैक्ट का नाम ठीक करें, या पार्टी पढ़ने वाला पैटर्न। फिर **Test and fix runs** से बिल दोबारा चलाएँ। |
| **More than one WhatsApp contact is named 'IDEAL PHARMA'; the name must match exactly one.** | दो कॉन्टैक्ट का नाम एक है। | उनमें से एक का नाम बदलें। |
| रन **Skip a bill already sent** पर रुकता है | बिल पहले जा चुका है। | यह जानबूझकर है। दोबारा भेजना हो तो **Allow again after (days)** तक रुकें, या बिल की key बदलें। |
| रन **Read the bill number and party** पर फ़ेल होता है | सब्जेक्ट आपके पैटर्न से नहीं मिलता। | रन खोलकर सब्जेक्ट पढ़ें और पैटर्न बदलें। |
| रन **Get the PDF from the mail** पर फ़ेल होता है | मेल में PDF अटैचमेंट नहीं है। | भेजने वाले से PDF मँगवाएँ। रन जानबूझकर फ़ेल होता है, ताकि आपका अलर्ट फ़्लो बताए। |
| किसी मेल पर रन शुरू नहीं होता | मेल इनबॉक्स चुनने से पहले आया, इनबॉक्स ने ख़ुद भेजा, या वह आपके **Search**, **Sender**, **Read status** या **Labels** से नहीं मिलता। | ट्रिगर के विकल्प जाँचें। Gmail हर 5 मिनट में जाँचा जाता है। |
| इनबॉक्स पर **Connect again** दिखता है | Google ने एक्सेस ख़त्म कर दिया। आपकी Google ऐप **Testing** में हो तो हर 7 दिन में ऐसा होता है। | अपनी Google ऐप को **In production** करें, फिर इनबॉक्स दोबारा कनेक्ट करें। देखें [Gmail कनेक्ट करने के लिए अपनी Google ऐप इस्तेमाल करें](../settings/use-your-own-google-app.md#reconnect-after-7-days)। |

## संबंधित { #related }

- [फ़्लो में PDF पढ़ें](read-a-pdf.md)
- [Drive की फ़ाइलें WhatsApp पर भेजें](send-drive-files-on-whatsapp.md)
- [फ़ेल हुए स्टेप को संभालें](choose-what-happens-when-a-step-fails.md)
- [Custom Auth](../settings/custom-auth.md)
- [ऑटोमेशन फ़्लो बनाएँ](build-automation-flow.md)
