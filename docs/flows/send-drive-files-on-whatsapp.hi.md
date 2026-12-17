---
title: Drive की फ़ाइलें WhatsApp पर भेजें
description: Google Drive फ़ोल्डर में PDF आने पर फ़्लो शुरू करें, उसमें से पार्टी का फ़ोन पढ़ें, और टेम्प्लेट से फ़ाइल WhatsApp पर भेजें।
---

# Drive की फ़ाइलें WhatsApp पर भेजें { #send-drive-files-on-whatsapp }

Google Drive फ़ोल्डर पर नज़र रखें, हर नए PDF पर लिखा फ़ोन नंबर पढ़ें, और फ़ाइल उसी नंबर पर भेजें। आख़िर में फ़ोल्डर में डाला गया PDF लगभग 5 मिनट बाद पार्टी के WhatsApp पर डॉक्यूमेंट की तरह पहुँचता है।

## शुरू करने से पहले { #before-you-start }

- आप एडमिन हैं और आपने **Custom Auth** में अपनी Google ऐप सेव की है। देखें [Custom Auth](../settings/custom-auth.md)। फ़ोल्डर पढ़ने के लिए Google Drive की read-only अनुमति चाहिए, और वह Ohanvi की साझा ऐप से नहीं, आपकी अपनी ऐप से माँगी जाती है।
- आपके Google Cloud प्रोजेक्ट में **Google Drive API** चालू है और आपकी ऐप **Internal** है, या **External** और Publishing status **In production**।
- **Settings → Integrations → Google Workspace** में एक Google अकाउंट कनेक्ट है, और उसमें Drive की अनुमति है। देखें [Google Workspace कनेक्ट करें](../settings/connect-google-workspace.md)।
- उस अकाउंट के पास उस Drive फ़ोल्डर का एक्सेस है जिस पर आप नज़र रखते हैं।
- [VERIFY: Drive folder steps with your own Google app. At release/14-12-26 the server asks for the Drive read-only permission only when `integrations.connector-google-drive.full-read-enabled` is on, and it is off on UAT and prod. Until the code asks for it per workspace, the trigger refuses to publish with "This server only has Drive access to files created through Ohanvi". Remove this line once a workspace with its own app can publish.]
- WhatsApp नंबर कनेक्ट है और **डॉक्यूमेंट** हेडर वाला टेम्प्लेट Meta से अप्रूव है। देखें [अपना WhatsApp नंबर कनेक्ट करें](../whatsapp/connect-whatsapp-number.md)।
- पढ़ने के लिए टेक्स्ट: PDF में `Mobile : 98xxxxxxxx` की तरह लिखा फ़ोन या कोई भी 10 अंक का मोबाइल नंबर हो।
- नीचे के Vision रास्ते के लिए: एक Google Cloud API key, जिसमें Cloud Vision API चालू हो।

## फ़्लो कैसे काम करता है { #how-the-flow-works }

रेसिपी में 5 स्टेप हैं, एक के बाद एक:

| # | स्टेप | क्या करता है |
| --- | --- | --- |
| ट्रिगर | **New file in folder** (Google Drive) | हर 5 मिनट में जाँचता है। फ़ोल्डर की हर नई PDF, JPG या PNG पर एक रन शुरू करता है। |
| 1 | **Download file** | Drive की फ़ाइल को Ohanvi के अस्थायी स्टोरेज में कॉपी करता है, 40 MB तक। |
| 2 | **File to Base64** | फ़ाइल को ऐसे टेक्स्ट में बदलता है जिसे Google Vision लेता है। |
| 3 | **HTTP Request (with API Key)** | फ़ाइल Google Vision को भेजता है, जो उसका टेक्स्ट पढ़ता है। |
| 4 | **Extract name, email & phone** | उस टेक्स्ट से नाम, ईमेल और फ़ोन निकालता है। |
| 5 | **Send the file on WhatsApp** | फ़ोन पर आपका टेम्प्लेट भेजता है, फ़ाइल हेडर डॉक्यूमेंट की तरह। |

Google Vision का बिल आपके अपने Google Cloud प्रोजेक्ट में जाता है, Ohanvi को नहीं।

टाइप किए PDF के लिए, जैसे BUSY इनवॉइस, आप स्टेप 2 से 4 छोड़कर **Download file** के बाद **Read PDF** इस्तेमाल कर सकते हैं। देखें [फ़्लो में PDF पढ़ें](read-a-pdf.md)।

## स्टेप { #steps }

### रेसिपी से शुरू करें { #start-from-the-recipe }

रेसिपी पूरा उदाहरण फ़्लो आपके लिए बना देती है।

1. फ़्लो बनाएँ। देखें [ऑटोमेशन फ़्लो बनाएँ](build-automation-flow.md#create-the-flow-and-choose-a-trigger)।
2. ख़ाली कैनवास पर **Add first step…** पर क्लिक करें, फिर **Start from a recipe** पर।
3. **Drive file → WhatsApp** पर क्लिक करें। ट्रिगर और 5 स्टेप आ जाते हैं।
4. नीचे के वे हिस्से भरें जो रेसिपी ख़ाली छोड़ती है: फ़ोल्डर, Vision की key, टेम्प्लेट और नंबर।

    [SCREENSHOT: the Drive file → WhatsApp recipe on the canvas with its trigger and 5 steps]

### देखने वाला फ़ोल्डर चुनें { #choose-the-folder-to-watch }

1. ट्रिगर **New file in folder** पर क्लिक करें।
2. **Drive folder** में फ़ोल्डर का लिंक या उसकी ID चिपकाएँ। यह फ़ील्ड ज़रूरी है।
3. **File types** में `pdf,jpg,png` रहने दें, या कॉमा लगाकर कम प्रकार लिखें।
4. डिफ़ॉल्ट Google अकाउंट के लिए **Google account (optional)** ख़ाली रखें। कई अकाउंट कनेक्ट हों तो एक चुनें।

सिर्फ़ पब्लिश करने के बाद जोड़ी गई फ़ाइलें रन शुरू करती हैं। [VERIFY: files already in the folder do not start runs when the flow is first published]

### Google Vision कनेक्ट करें { #connect-google-vision }

1. **Call Google Vision OCR** पर क्लिक करें। URL पहले से `https://vision.googleapis.com/v1/files:annotate` है।
2. **Connection** में अपनी API key चुनें, या नई जोड़ें। key एन्क्रिप्टेड रखी जाती है। [VERIFY: connection label and the key field names]
3. **Send API key in** को **Query parameter** रहने दें। पैरामीटर का नाम `key` है।
4. बॉडी वैसी ही रहने दें जैसी रेसिपी ने लिखी है। वह पेज 1 से 5 पढ़ती है।

!!! note "5 से ज़्यादा पेज पढ़ना"
    रेसिपी पहले 5 पेज पढ़ती है। ज़्यादा पढ़ने के लिए बॉडी में पेज नंबर बदलें।

### क्या पढ़ना है चुनें { #choose-what-to-read }

1. **Extract name, email & phone** पर क्लिक करें।
2. **Text** में Vision का जवाब पहले से भरा है। इसे न बदलें।
3. **Fields** के नीचे हर पंक्ति एक वैल्यू है जो निकालनी है। रेसिपी में `name`, `email` और `phone` हैं। पैटर्न बदलें, या अपना फ़ील्ड जोड़ने के लिए **Add field** पर क्लिक करें। (ब्रैकेट) वाला हिस्सा रखा जाता है।
4. **Must find** को `phone` रहने दें। फ़ोन न मिले तो स्टेप फ़ेल होता है।
5. **Default country code** को `91` रहने दें, या अपने अंक लिखें।

### WhatsApp टेम्प्लेट चुनें { #choose-the-whatsapp-template }

1. **Send the file on WhatsApp** पर क्लिक करें।
2. जिस WhatsApp नंबर से भेजना है वह और आपका अप्रूव्ड टेम्प्लेट चुनें। टेम्प्लेट में डॉक्यूमेंट हेडर होना चाहिए।
3. **To** `{{4.value[0].phone}}` है, यानी स्टेप 4 का फ़ोन। इसे न बदलें।
4. **Header document** के नीचे **File** पहले से `{{1.value[0].fileKey}}` और **File name shown** `{{1.value[0].fileName}}` है। ये Drive की फ़ाइल ही भेजते हैं।
5. टेम्प्लेट के वेरिएबल भरें, जैसे `{{4.value[0].name}}`।

    [SCREENSHOT: the WhatsApp step with To, the Header document File and File name shown]

### टेस्ट करें और पब्लिश करें { #test-and-publish }

1. फ़ोल्डर में एक सैंपल PDF डालें। 5 मिनट तक रुकें।
2. **Test and fix runs** खोलकर रन ढूँढें। देखें [रन टेस्ट करें और ठीक करें](test-and-monitor-flows.md)।
3. फ़ाइल आपके फ़ोन पर आ जाए तो **Save** पर क्लिक करें, फिर **Publish** पर।

इंतज़ार किए बिना टेस्ट करना हो तो फ़्लो की कॉपी इस्तेमाल करें, चालू फ़्लो नहीं।

## हर स्टेप अगले स्टेप को क्या देता है { #what-each-step-gives-later-steps }

`N` उस स्टेप का अपने पाथ में नंबर है। वैल्यू ब्रेसेस वाले आइकन से चुनें।

| स्टेप | आउटपुट |
| --- | --- |
| **New file in folder** | `{{trigger.id}}`, `{{trigger.name}}`, `{{trigger.mimeType}}`, `{{trigger.webViewLink}}`, `{{trigger.createdTime}}`, `{{trigger.size}}`, `{{trigger.folderId}}` |
| **Download file** | `{{N.value[0].fileKey}}`, `{{N.value[0].fileName}}`, `{{N.value[0].mimeType}}`, `{{N.value[0].size}}`, `{{N.value[0].fileId}}` |
| **File to Base64** | `{{N.value[0].base64}}` |
| **Extract from text** | हर फ़ील्ड का एक आउटपुट, जैसे `{{N.value[0].phone}}` |

## समस्या समाधान { #troubleshooting }

| समस्या | कारण | समाधान |
| --- | --- | --- |
| **No Google account is connected. Connect one in Integrations → Google Workspace.** | आपके वर्कस्पेस के लिए कोई Google अकाउंट कनेक्ट नहीं है। | एक कनेक्ट करें, फिर फ़्लो दोबारा चलाएँ। |
| **Several Google accounts are connected and none is marked default. Set a default in Integrations → Google Workspace.** | आपने एक से ज़्यादा अकाउंट कनेक्ट किए और **Google account (optional)** ख़ाली छोड़ा। | ट्रिगर और डाउनलोड स्टेप में अकाउंट चुनें, या डिफ़ॉल्ट सेट करें। |
| **The Google account … has not granted access to … Use "Grant access" in Integrations → Google Workspace.** | अकाउंट ने Drive की अनुमति नहीं दी। | Drive कार्ड पर **Grant access** पर क्लिक करें। वह न दिखे तो **शुरू करने से पहले** का नोट देखें। |
| **Google Drive is not enabled on this server** | आपके एनवायरनमेंट में Drive स्टेप बंद हैं। | अपने Ohanvi संपर्क से उन्हें चालू करवाएँ। |
| रन **Extract name, email & phone** पर फ़ोन न मिलने से फ़ेल होता है | Vision ने पेज पढ़ा पर फ़ोन नहीं मिला, या नंबर ऐसे लिखा है जो पैटर्न से छूट जाता है। | रन खोलकर Vision का दिया टेक्स्ट पढ़ें और **phone** पैटर्न बदलें। |
| WhatsApp स्टेप टेम्प्लेट के एरर से फ़ेल होता है | टेम्प्लेट में डॉक्यूमेंट हेडर नहीं है, या वह उस नंबर पर अप्रूव नहीं है। | डॉक्यूमेंट हेडर वाला टेम्प्लेट चुनें, जो भेजने वाले नंबर पर अप्रूव हो। |
| एक फ़ाइल दो बार जाती है | वही फ़ाइल फ़ोल्डर में दो बार डाली गई। | भेजने से पहले **Only once** स्टेप जोड़ें, key `{{trigger.id}}` रखें। देखें [मेल के बिल WhatsApp पर भेजें](send-gmail-bills-on-whatsapp.md#send-each-bill-only-once)। |

## संबंधित { #related }

- [फ़्लो में PDF पढ़ें](read-a-pdf.md)
- [मेल के बिल WhatsApp पर भेजें](send-gmail-bills-on-whatsapp.md)
- [Google Workspace कनेक्ट करें](../settings/connect-google-workspace.md)
- [ऑटोमेशन फ़्लो बनाएँ](build-automation-flow.md)
