---
title: Blue Dart से पार्सल ट्रैक करें
description: अपना Blue Dart अकाउंट कनेक्ट करें, Blue Dart से बुक किए डॉकेट Store → Shipping में देखें, और डॉकेट आगे बढ़ने पर फ़्लो से पार्टी को मैसेज भेजें।
---

# Blue Dart से पार्सल ट्रैक करें { #track-parcels-with-blue-dart }

वे Blue Dart डॉकेट ट्रैक करें जो आप ख़ुद बुक करते हैं, जैसे डिस्पैच शीट में लिखे डॉकेट। आख़िर में हर डॉकेट **Store → Shipping → Tracked dockets** में दिखता है, और पार्सल डिलीवरी के लिए निकलने, डिलीवर होने या डिलीवरी फ़ेल होने पर एक फ़्लो पार्टी को मैसेज भेजता है।

## शुरू करने से पहले { #before-you-start }

- आपके पास API एक्सेस वाला Blue Dart अकाउंट हो। **Login ID** और ट्रैकिंग लाइसेंस key आपका Blue Dart अकाउंट मैनेजर देता है।
- developer.dhl.com पर Blue Dart APIs वाला आपका एक ऐप हो। उसके पेज पर API key (Client ID) और API secret दिखते हैं।
- आप मैनेजर हों। दूसरे रोल डिलीवरी पार्टनर देख सकते हैं, पर कनेक्ट नहीं कर सकते।
- शीट वाले फ़्लो के लिए: एक Google अकाउंट कनेक्ट हो और उसमें Google Sheets की अनुमति दी गई हो। देखें [Google Workspace कनेक्ट करें](../settings/connect-google-workspace.md)।
- WhatsApp अपडेट के लिए: डिलीवरी के लिए निकलने, डिलीवर होने और डिलीवरी फ़ेल होने के आपके WhatsApp टेम्प्लेट Meta से अप्रूव हों।
- [VERIFY: the Blue Dart card shows under Delivery Partners on app.ohanvi.com. At release/28-11-26 it is switched off on production.]

## Blue Dart ट्रैकिंग कैसे काम करती है { #how-blue-dart-tracking-works }

- Blue Dart **Tracking only** है। Ohanvi वे डॉकेट ट्रैक करता है जो आपने Blue Dart से बुक किए। यह **Store → Shipping** से Blue Dart पार्सल बुक नहीं करता।
- फ़्लो का **Track a parcel** स्टेप डॉकेट जोड़ता है। वही डॉकेट दोबारा जोड़ने पर भी एक ही पार्सल रहता है।
- Blue Dart ख़ुद अपडेट नहीं भेजता। Ohanvi हर दो घंटे में आपके डॉकेट जाँचता है। **Update tracking** उन्हें अभी जाँचता है।
- Ohanvi किसी डॉकेट के लिए पार्टी को ख़ुद कुछ नहीं भेजता। मैसेज आपका अपना फ़्लो **A parcel's status changes** ट्रिगर से भेजता है।
- जोड़े जाने के 3 दिन बाद भी Blue Dart को डॉकेट का पता न हो, तो ट्रैकिंग रुक जाती है। डॉकेट पर **Not found at the courier** दिखता है।

## स्टेप { #steps }

### Blue Dart कनेक्ट करें { #connect-blue-dart }

1. नीचे बाएँ कोने में अपने नाम के शुरुआती अक्षरों पर क्लिक करें, फिर **Settings** पर क्लिक करें।
2. बाईं लिस्ट में **Workspace** के नीचे **Integrations** चुनें।
3. **Connectors** के नीचे **Delivery Partners** पर क्लिक करें। **Delivery Partners** पेज खुलता है।
4. **Blue Dart** कार्ड पर **Connect Blue Dart** पर क्लिक करें। तब तक कार्ड पर **Not connected** और **Tracking only** दिखते हैं।
5. 3 नंबर वाले निर्देश पढ़ें। developer.dhl.com खोलने के लिए **Open Blue Dart** पर क्लिक करें।
6. **Client ID (API key)**, **Client secret (API secret)**, **Login ID** और **Tracking licence key** भरें।
7. **Check and connect** पर क्लिक करें। जब तक Ohanvi Blue Dart से आपकी keys जाँचता है, बटन पर **Checking with Blue Dart…** लिखा रहता है।

    [SCREENSHOT: Delivery Partners पर खुला Blue Dart कार्ड, जिसमें 4 फ़ील्ड और Check and connect दिख रहे हों]

**Blue Dart connected. Its dockets are tracked every two hours.** मैसेज दिखता है। कार्ड पर **Connected** और **Account** के बाद आपकी Login ID दिखती है।

अगर Blue Dart कोई वैल्यू नहीं मानता, तो कार्ड में Blue Dart की वजह के साथ **Blue Dart did not connect** दिखता है। फ़ील्ड ठीक करें और **Check and connect** पर फिर से क्लिक करें।

आप Blue Dart को फ़्लो के स्टेप से भी कनेक्ट कर सकते हैं। देखें [फ़्लो में ऐप का स्टेप जोड़ें](add-an-app-step.md#connect-a-delivery-partner-shiprocket-or-blue-dart)।

### तैयार ट्रैकिंग फ़्लो जोड़ें { #add-the-ready-made-tracking-flows }

1. कनेक्ट हुए **Blue Dart** कार्ड पर **Used by** के नीचे **Set up tracking flows** पर क्लिक करें।
2. **2 tracking flow drafts added in Flows. Open Flows to choose your sheet and WhatsApp templates, then publish.** मैसेज दिखता है। **Open Flows** पर क्लिक करें।
3. आपकी फ़्लो लिस्ट में दो ड्राफ़्ट आ जाते हैं:
    - **Dispatch sheet → track parcel**: शीट की नई रो अपना डॉकेट जोड़ती है और रो में **Status** और **Tracking Link** वापस लिखती है।
    - **Parcel status → update sheet & WhatsApp**: डॉकेट आगे बढ़ने पर उसकी रो अपडेट होती है और आपका टेम्प्लेट जाता है।
4. दोनों ड्राफ़्ट अगले दो हिस्सों की तरह पूरे करें, फिर उन्हें पब्लिश करें।

**Set up tracking flows** पर दोबारा क्लिक करने से कुछ नया नहीं जुड़ता। मैसेज बताता है कि फ़्लो पहले से Flows में हैं।

ड्राफ़्ट आपकी शीट में ये कॉलम हेडर पढ़ते हैं: `Docket`, `Invoice`, `Party`, `Status`, `Tracking Link` और `Last Scan`। इन्हें जोड़ें, या स्टेप के फ़ील्ड में अपने हेडर डालें।

### शीट से डॉकेट ट्रैक करें { #track-dockets-from-a-sheet }

1. बिल्डर में **Dispatch sheet → track parcel** खोलें।
2. ट्रिगर पर क्लिक करें। Google अकाउंट चुनें, फिर **Choose from Google Drive** पर क्लिक करके डिस्पैच शीट चुनें। देखें [Google Sheet से जवाब दें](answer-from-a-google-sheet.md#start-a-flow-from-a-new-sheet-row)।
3. **Tab** चुनें। **Column that is different on every row** में `Docket` चुनें।
4. **Phone number column** चुनें, यानी वह कॉलम जिसमें पार्टी का मोबाइल नंबर है।
5. **Track a parcel** स्टेप पर क्लिक करें। देख लें कि **Docket (AWB) number** में `{{trigger.row.Docket}}` लिखा है। देखें [Track a parcel स्टेप](#the-track-a-parcel-step)।
6. **Save** पर क्लिक करें, फिर **Publish** पर।

अब डॉकेट वाली हर नई रो **Tracked dockets** में दिखती है। उसकी रो में स्टेटस और ट्रैकिंग लिंक लिख दिया जाता है।

### डॉकेट आगे बढ़ने पर पार्टी को मैसेज भेजें { #message-the-party-when-a-docket-moves }

1. बिल्डर में **Parcel status → update sheet & WhatsApp** खोलें। इसका ट्रिगर **A parcel's status changes** है, जो **What starts this flow?** में **Store** के नीचे मिलता है।
2. पहला स्टेप **Only dockets you track from the sheet** रहने दें। यह जाँचता है कि `{{trigger.sourceType}}` की वैल्यू `EXTERNAL` है।
3. **Update the dispatch sheet row** पर क्लिक करें और वही स्प्रेडशीट और टैब चुनें। यह `Docket` कॉलम से रो ढूँढता है।
4. भेजने वाले तीनों स्टेप में अपना अप्रूव्ड WhatsApp टेम्प्लेट और उसकी भाषा चुनें:
    - **Send out-for-delivery template**: वैरिएबल 1–3 पार्टी का नाम, डॉकेट और ट्रैकिंग लिंक हैं।
    - **Send delivered template**: वैरिएबल 1–2 पार्टी का नाम और डॉकेट हैं।
    - **Send delivery-failed template**: वैरिएबल 1–3 पार्टी का नाम, डॉकेट और आख़िरी स्कैन हैं।
5. **Save** पर क्लिक करें, फिर **Publish** पर।

    [SCREENSHOT: Parcel status → update sheet & WhatsApp फ़्लो, जिसमें Which parcel status? स्प्लिट और उसके 3 भेजने वाले स्टेप दिख रहे हों]

!!! warning "पहला स्टेप न हटाएँ"
    **A parcel's status changes** आपके Store ऑर्डर के पार्सल के लिए भी शुरू होता है। उन ग्राहकों को Ohanvi के अपने शिपिंग मैसेज पहले से मिलते हैं। पहले स्टेप के बिना उन्हें हर अपडेट दो बार मिलेगा।

### ट्रैक हो रहे डॉकेट देखें { #read-tracked-dockets }

1. बाएँ मेन्यू में **Store** → **Shipping** खोलें।
2. **Tracked dockets** टैब पर क्लिक करें। यह तब दिखता है जब कोई फ़्लो पहला डॉकेट जोड़ देता है, और इसके साथ गिनती दिखती है।
3. हर रो पढ़ें:
    - आपका रेफ़रेंस और पार्टी का नाम, उनके नीचे **Blue Dart**।
    - डॉकेट नंबर। कॉपी करने के लिए उस पर क्लिक करें।
    - स्टेटस, और उसके नीचे Blue Dart का आख़िरी स्कैन।
    - आगे क्या होगा, जैसे **Arrives** के बाद कोई दिन, या **Waiting for the first scan**।
4. Blue Dart के ट्रैकिंग पेज पर डॉकेट खोलने के लिए **Track** पर क्लिक करें।
5. सभी डॉकेट अभी जाँचने के लिए **Update tracking** पर क्लिक करें। मैसेज में **Tracking is up to date.** आता है, या यह कि कितने पार्सल आगे बढ़े।

डॉकेट पर **Cancel** नहीं होता। उसे कैंसल करना, दोबारा डिलीवर करवाना या वापस मँगवाना Blue Dart से ही करें। डिलीवरी फ़ेल होने पर रो में **Ask Blue Dart to deliver it again or return it.** लिखा आता है।

### Blue Dart डिसकनेक्ट करें { #disconnect-blue-dart }

1. **Blue Dart** कार्ड पर **Disconnect** पर क्लिक करें।
2. **Disconnect Blue Dart?** पढ़ें। ट्रैक हो रहे डॉकेट अपडेट होना बंद हो जाते हैं, और Blue Dart इस्तेमाल करने वाले फ़्लो काम करना बंद कर देते हैं। डॉकेट **Store → Shipping** में बने रहते हैं।
3. **Disconnect** पर क्लिक करें।

## स्टेटस का मतलब { #what-the-statuses-mean }

| स्टेटस | मतलब |
| --- | --- |
| **Ready for pickup** | डॉकेट जुड़ गया है। Blue Dart ने अभी उसे स्कैन नहीं किया। |
| **Picked up** | पार्सल Blue Dart के पास है। |
| **In transit** | पार्सल रास्ते में है। |
| **Out for delivery** | पार्सल डिलीवरी के लिए निकल चुका है। |
| **Delivered** | Blue Dart ने उसे डिलीवर कर दिया। ट्रैकिंग रुक जाती है। |
| **Delivery failed** | डिलीवरी की एक कोशिश फ़ेल हुई। Blue Dart फिर कोशिश करता है या उसे वापस भेजता है। |
| **Returning to you** | Blue Dart उसे वापस भेज रहा है। |
| **Not found at the courier** | 3 दिन तक Blue Dart को डॉकेट का पता नहीं चला। ट्रैकिंग रुक गई। |

## Track a parcel स्टेप { #the-track-a-parcel-step }

यह **Add a step after** पैनल में **Apps** → **Store** के नीचे मिलता है। यह ऑटोमेशन में मिलता है, WhatsApp चैटबॉट में नहीं।

| फ़ील्ड | क्या डालें |
| --- | --- |
| **Docket (AWB) number** | ज़रूरी। डॉकेट, जैसे `{{trigger.row.Docket}}`। स्पेस हटा दिए जाते हैं। |
| **Courier** | `Blue Dart`। अगर Blue Dart आपका अकेला कनेक्टेड डिलीवरी पार्टनर है, तो ख़ाली छोड़ें। |
| **Your reference** | वैकल्पिक। इनवॉइस या ऑर्डर नंबर, जैसे `{{trigger.row.Invoice}}`। |
| **Party phone** | वैकल्पिक। पार्टी का मोबाइल नंबर। 10 अंकों के नंबर के आगे `91` जुड़ जाता है। |
| **Party name** | वैकल्पिक। पार्टी का नाम, जैसे `{{trigger.row.Party}}`। |

स्टेप चलने पर Blue Dart से एक बार जाँचता है, इसलिए उसके आउटपुट बताते हैं कि डॉकेट अभी कहाँ है। स्टेप दोबारा चलाने पर डॉकेट दो बार नहीं जुड़ता।

`N` स्टेप का उसके पाथ में नंबर है। यह कार्ड पर दिखे नंबर से अलग हो सकता है, इसलिए वैल्यू ब्रेसेस वाले आइकन से चुनें।

| आउटपुट | इसमें क्या होता है |
| --- | --- |
| `{{N.state}}` | स्टेटस कोड, जैसे `IN_TRANSIT` या `NOT_FOUND` |
| `{{N.stateLabel}}` | शब्दों में स्टेटस, जैसे `In transit` |
| `{{N.statusLabel}}` | Blue Dart का अपना स्टेटस टेक्स्ट |
| `{{N.lastScan}}` | आख़िरी स्कैन और उसकी जगह |
| `{{N.at}}` | आख़िरी स्कैन कब हुआ |
| `{{N.trackingUrl}}` | डॉकेट का Blue Dart ट्रैकिंग पेज |
| `{{N.awb}}` | सेव किया गया डॉकेट नंबर, बिना स्पेस और बड़े अक्षरों में |
| `{{N.carrier}}` | `Blue Dart` |
| `{{N.reference}}` | आपका रेफ़रेंस |
| `{{N.shipmentId}}` | Ohanvi में पार्सल की ID |
| `{{N.created}}` | इस रन ने डॉकेट जोड़ा हो तो `true`, पहले से ट्रैक हो रहा हो तो `false` |
| `{{N.problem}}` | ट्रैकिंग क्यों रुकी, जैसे डॉकेट न मिलने पर |

**A parcel's status changes** ट्रिगर आगे के स्टेप को `{{trigger.awb}}`, `{{trigger.carrier}}`, `{{trigger.state}}`, `{{trigger.stateLabel}}`, `{{trigger.previousState}}`, `{{trigger.statusLabel}}`, `{{trigger.lastScan}}`, `{{trigger.at}}`, `{{trigger.trackingUrl}}`, `{{trigger.reference}}`, `{{trigger.phone}}`, `{{trigger.partyName}}`, `{{trigger.shipmentId}}` और `{{trigger.sourceType}}` देता है।

किसी डॉकेट को **Tracked dockets** में जोड़े बिना उसके स्कैन एक बार पढ़ने के लिए **Apps** → **Blue Dart** → **Track dockets** इस्तेमाल करें। [VERIFY: Blue Dart row and Track dockets show under Apps]

## समस्या का समाधान { #troubleshooting }

| समस्या | कारण | समाधान |
| --- | --- | --- |
| **Blue Dart did not accept this Client ID and Client secret (Blue Dart says: …).** | API key या API secret ग़लत है। | developer.dhl.com पर अपने ऐप से दोनों फिर से कॉपी करें। |
| **Blue Dart did not accept this Login ID and tracking licence key (Blue Dart says: …).** | Login ID या लाइसेंस key ग़लत है। | अपने Blue Dart अकाउंट मैनेजर से दोनों की जाँच करवाएँ। |
| कार्ड पर **Connect again** और **Blue Dart stopped accepting Ohanvi** दिखता है | Blue Dart ने ट्रैकिंग कॉल नहीं मानी, जैसे लाइसेंस key बदलने के बाद। | **Connect again** पर क्लिक करें और अभी की वैल्यू डालें। |
| **Connect Blue Dart in Integrations → Delivery partners first.** | **Track a parcel** स्टेप चला, पर Blue Dart कनेक्ट नहीं था। | Blue Dart कनेक्ट करें, फिर फ़्लो दोबारा चलाएँ। |
| **Say which courier this docket is with: …** | एक से ज़्यादा डिलीवरी पार्टनर कनेक्ट हैं और **Courier** ख़ाली है। | **Courier** में `Blue Dart` लिखें। |
| डॉकेट पर **Not found at the courier** दिखता है | 3 दिन तक Blue Dart को नंबर का पता नहीं चला। | नंबर जाँचें। ट्रैकिंग फिर से शुरू करने के लिए उसे **Track a parcel** से दोबारा जोड़ें। |

## संबंधित गाइड { #related }

- [फ़्लो में ऐप का स्टेप जोड़ें](add-an-app-step.md)
- [Google Sheet से जवाब दें](answer-from-a-google-sheet.md)
- [ऑटोमेशन फ़्लो बनाएँ](build-automation-flow.md)
- [फ़्लो से स्टोर के मैसेज ऑटोमेट करें](store-journeys.md)
