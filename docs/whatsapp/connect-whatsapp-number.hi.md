---
title: अपना WhatsApp नंबर कनेक्ट करें
description: अपना WhatsApp Business नंबर Ohanvi से जोड़ें - उसे WhatsApp Business ऐप पर रखें, पूरी तरह लाएँ, नया नंबर जोड़ें या Cloud API क्रेडेंशियल इस्तेमाल करें - फिर उसे चालू, वेरिफ़ाई और मैनेज करें।
---

# अपना WhatsApp नंबर कनेक्ट करें { #connect-your-whatsapp-number }

अपना WhatsApp Business नंबर Ohanvi से जोड़ें, ताकि आप ऐप से ही ग्राहकों को मैसेज भेज सकें। आखिर में आपका नंबर कनेक्टेड दिखेगा, WhatsApp का **Dashboard** खुलेगा, और आप **Configuration** से एक से ज़्यादा नंबर भी चला पाएँगे।

## शुरू करने से पहले { #before-you-start }

- लेफ़्ट रेल में आपको **WhatsApp** दिखे। न दिखे, तो अपने एडमिन से कहें कि वे आपके रोल को WhatsApp का एक्सेस दें। देखें [टीम, रोल और अनुमतियाँ](../settings/roles-and-permissions.md)।
- आप Meta Business Manager में अपने बिज़नेस के एडमिन हों, या उस एडमिन के नाम से Facebook में साइन इन कर सकते हों।
- आपके पास ऐसा फ़ोन नंबर हो जिस पर टेक्स्ट मैसेज या कॉल आ सके। नया नंबर है, तो वह किसी भी WhatsApp ऐप (पर्सनल या बिज़नेस) से जुड़ा नहीं होना चाहिए।
- आप वेब ऐप इस्तेमाल कर रहे हों। Facebook का पॉपअप मोबाइल पर नहीं चलता। मोबाइल पर Cloud API क्रेडेंशियल इस्तेमाल करें।

## स्टेप { #steps }

### कनेक्ट करने का तरीका चुनें { #choose-how-to-connect }

1. लेफ़्ट रेल में **WhatsApp** खोलें, फिर **Dashboard** चुनें। नंबर कनेक्ट होने तक यहाँ **Connect your WhatsApp number** स्क्रीन खुलती है। ऊपर के स्टेज **Connect**, **Verify** और **Go live** हैं।
2. **Is this number on WhatsApp today?** का जवाब दें। एक कार्ड चुनें:

    | जवाब | क्या होता है | आपको चाहिए |
    | --- | --- | --- |
    | **Yes — on the WhatsApp Business app** (Recommended) | अपने फ़ोन से चैट करते रहें। Ohanvi उसी नंबर को कैंपेन, बॉट और शेयर्ड इनबॉक्स के लिए इस्तेमाल करता है। | WhatsApp Business खुला हुआ आपका फ़ोन। |
    | **Yes — and I'll move it fully to Ohanvi** | नंबर फ़ोन ऐप से हटकर सिर्फ़ यहाँ चलता है। ज़्यादा मैसेज वाली टीमों के लिए सबसे अच्छा। | पहले WhatsApp ऐप से नंबर डिलीट करना। |
    | **No — it's a new number** | ऐसा नंबर जो कभी WhatsApp पर नहीं रहा। Meta उस पर 6 अंकों का कोड भेजेगा। | वह फ़ोन जिस पर इस नंबर के SMS या कॉल आते हैं। |
    | **I have Cloud API credentials** (डेवलपर के लिए) | Meta ऐप पहले से है? अपना access token, WABA ID और Phone Number ID पेस्ट करें और तुरंत लाइव हों। | Meta का स्थायी System User token। |

3. **Continue** पर क्लिक करें। ऊपर की लाइन में आपका जवाब दिखता है, जैसे **New number · Change**। दोबारा चुनने के लिए उस पर क्लिक करें।

![Connect your WhatsApp number, जिसमें सवाल Is this number on WhatsApp today और उसके चार जवाब हैं](../assets/screenshots/whatsapp-connect-1-question.png)

| कॉलआउट | क्या दिखाता है |
| --- | --- |
| 1 | स्टेज: **Connect**, **Verify** और **Go live**। |
| 2 | **Is this number on WhatsApp today?** के चार जवाब। |
| 3 | **Continue**। |

बाद में दूसरा या तीसरा नंबर जोड़ने के लिए **Configuration** में **Add number** पर क्लिक करें। वही स्क्रीन **Add a WhatsApp number** के रूप में खुलती है — **Connect another number. Your existing numbers stay as they are.** देखें [कई WhatsApp नंबर चलाएँ](run-multiple-whatsapp-numbers.md)।

!!! note "कंप्यूटर इस्तेमाल करें"
    Facebook से कनेक्ट करना वेब ऐप पर काम करता है। मोबाइल पर स्क्रीन **Connecting with Facebook works on the web app** दिखाती है। अपने कंप्यूटर के ब्राउज़र में Ohanvi खोलें, या Cloud API क्रेडेंशियल इस्तेमाल करें।

### WhatsApp Business ऐप वाला नंबर कनेक्ट करें { #connect-a-number-on-the-whatsapp-business-app }

आपका नंबर फ़ोन पर ही रहता है, और Ohanvi आपकी चैट और कॉन्टैक्ट ले आता है।

1. **Yes — on the WhatsApp Business app** चुनें और **Continue** पर क्लिक करें।
2. **You need** जाँचें: WhatsApp Business ऐप पर आपका नंबर, वर्ज़न 2.24.17 या नया, और वह फ़ोन आपके हाथ में। उस पर एक कोड स्कैन करना होगा।
3. **Continue with Facebook** पर क्लिक करें। Facebook विंडो खुलती है। उसमें लॉग इन करें और अपना बिज़नेस चुनें, फिर **Connect your existing WhatsApp Business app** चुनें और अपना नंबर डालें।
4. फ़ोन पर WhatsApp का मैसेज खोलें और QR कोड स्कैन करें।
5. पूछे जाने पर **Share chat history** चुनें, ताकि पिछले 6 महीने की चैट Ohanvi में आ जाएँ।
6. **Number connected** का इंतज़ार करें। फिर स्क्रीन पर **Importing your chats…** और **Importing your phone contacts…** प्रोग्रेस के साथ दिखते हैं। पूरा होने पर आपकी चैट Team Inbox में और फ़ोन के कॉन्टैक्ट Ohanvi में होते हैं।

ध्यान रखें:

- फ़ोन से भेजे मैसेज मुफ़्त रहते हैं।
- ग्रुप चैट और कॉल सिर्फ़ फ़ोन पर रहते हैं।
- फ़ोन पर ब्रॉडकास्ट लिस्ट सिर्फ़ पढ़ने लायक हो जाती हैं।
- लिंक्ड डिवाइस (WhatsApp Web, डेस्कटॉप) एक बार साइन आउट होते हैं। उन्हें फिर से लिंक करें।
- हर 14 दिन में कम से कम एक बार फ़ोन पर ऐप खोलें, वरना लिंक बंद हो जाता है।
- Ohanvi इस नंबर से एक सेकंड में 20 मैसेज तक भेजता है।

अगर नंबर पर्सनल WhatsApp पर है, तो पहले फ़ोन पर उसे Business ऐप में ले जाएँ।

### नया नंबर कनेक्ट करें, या नंबर पूरी तरह Ohanvi पर लाएँ { #connect-a-new-number-or-move-a-number-fully-to-ohanvi }

1. **No — it's a new number** चुनें (या WhatsApp ऐप से नंबर डिलीट करने के बाद **Yes — and I'll move it fully to Ohanvi**) और **Continue** पर क्लिक करें।
2. **Your business details** में **WhatsApp number**, **Business name** (WhatsApp पर ग्राहकों को दिखता है), **Business category** और **Website (recommended)** भरें। वेबसाइट से Meta बिना दस्तावेज़ माँगे मंज़ूरी दे पाता है। हम ये Meta के पॉपअप में भर देते हैं, ताकि आपको दोबारा न लिखना पड़े।
3. **HAVE THESE READY** जाँचें: आपके Meta बिज़नेस का एडमिन Facebook लॉगिन, और कोड पाने के लिए इस नंबर वाला फ़ोन।
4. **Continue with Facebook** पर क्लिक करें। पॉपअप खुलता है (लगभग 2 मिनट)। उसमें:
    1. लॉग इन करें और Meta जो परमिशन माँगे, दें।
    2. अपना मौजूदा बिज़नेस पोर्टफ़ोलियो चुनें — आपकी जानकारी पहले से भरी होती है।
    3. नया WhatsApp Business अकाउंट और प्रोफ़ाइल बनाएँ — अगर आपने पहले कोई और WhatsApp टूल इस्तेमाल किया हो तो यही सबसे अच्छा है।
    4. **Add a new number** चुनें और Meta का भेजा कोड डालें।
5. पॉपअप पूरा करें। Ohanvi कनेक्शन सेव करके आपका **Dashboard** खोलता है।

![नए नंबर के लिए Your business details, जिसमें WhatsApp number, Business name, Website, Business category और Continue with Facebook हैं](../assets/screenshots/whatsapp-connect-2-new-number.png)

| कॉलआउट | क्या दिखाता है |
| --- | --- |
| 1 | आपका जवाब, जैसे **New number · Change**। दोबारा चुनने के लिए इस पर क्लिक करें। |
| 2 | **Your business details**: **WhatsApp number**, **Business name**, **Website (recommended)** और **Business category**। |
| 3 | **HAVE THESE READY**। |
| 4 | **Continue with Facebook**। |

!!! tip ""Get a free WhatsApp number" न चुनें"
    इससे Click-to-WhatsApp विज्ञापन नहीं चलते, और Meta बाद में दस्तावेज़ माँगता है। इसकी जगह **Add a new number** चुनें।

### Meta पर पहले से वेरिफ़ाइड नंबर कनेक्ट करें { #connect-a-number-already-verified-on-meta }

अगर आपका नंबर पहले से WhatsApp Business Platform पर है, जैसे किसी दूसरे प्रोवाइडर के पास, तो token Meta से अपने-आप आ जाता है।

1. **Continue with Facebook** पर क्लिक करें और अपना मौजूदा बिज़नेस पोर्टफ़ोलियो, WhatsApp Business अकाउंट और फ़ोन नंबर चुनें। कोड की ज़रूरत नहीं।
2. जानकारी हाथ से डालने के लिए **Enter API credentials manually** पर क्लिक करें। **Phone Number ID**, **WABA ID**, **Meta Business Manager ID** और **Access Token** भरें, फिर **Save & Connect** पर क्लिक करें।

किसी दूसरे प्रोवाइडर से नंबर लाने के लिए देखें [अपना नंबर Ohanvi पर लाएँ](migrate-to-ohanvi.md)।

### Cloud API क्रेडेंशियल से कनेक्ट करें { #connect-with-cloud-api-credentials }

1. **I have Cloud API credentials** चुनें और **Continue** पर क्लिक करें।
2. अपना **Permanent access token** पेस्ट करें।
3. **WhatsApp Business Account ID (WABA ID)**, **Phone Number ID** और, चाहें तो, **Meta Business Manager ID** भरें।
4. **Configuration name** रहने दें या बदलें। डिफ़ॉल्ट **Cloud API** है।
5. **Webhook verify token** कॉपी करें। वही token Meta → App Dashboard → WhatsApp → Configuration → Webhooks में पेस्ट करें।
6. **Verify & Connect WhatsApp** पर क्लिक करें। Meta token मान ले, तो **Opening your dashboard…** दिखता है।

!!! warning "स्थायी token इस्तेमाल करें"
    Meta Developer Console → API Setup से कॉपी किए token 24 घंटे में खत्म हो जाते हैं, और मैसेज जाना बंद हो जाता है। Meta Business Settings का स्थायी System User token इस्तेमाल करें। Meta के स्टेप के लिए **Meta: create a System User token** पर क्लिक करें।

Meta अकाउंट अभी नहीं है? **No credentials? Get Cloud API access →** पर क्लिक करें। **Cloud API Access** पेज खुलता है। Ohanvi टीम से Meta सेट करवाने के लिए **Apply for Assisted Setup** चुनें, या **How to apply on Meta yourself** फ़ॉलो करें।

### नंबर चालू करें { #activate-the-number }

Meta ने नंबर अभी चालू नहीं किया है, तो Dashboard में 4 स्टेप वाला **Connect Account** दिखता है।

1. **Connect WhatsApp** के नीचे अपना WhatsApp Business अकाउंट कनेक्ट करें।
2. **Request verification code from Meta** के नीचे **Text message** या **Voice Call** चुनें। फिर **Send Verification Code** पर क्लिक करें।
3. **Enter the verification code** के नीचे 6 अंकों का कोड लिखें और **Verify** पर क्लिक करें। कोड 10 मिनट में एक्सपायर हो जाता है। कोड न आए, तो **Resend code** पर क्लिक करें।
4. **Register & activate your number** के नीचे 6 अंकों का PIN सेट करें। यह Meta की टू-स्टेप वेरिफ़िकेशन का PIN है। फिर **Register & Activate** पर क्लिक करें।

PIN संभालकर रखें। आगे कभी नंबर दोबारा रजिस्टर करना पड़े, तो यह PIN चाहिए होगा।

### Meta जिस नंबर के बारे में पूछे, उसे वेरिफ़ाई करें { #verify-a-number-meta-asks-about }

कभी-कभी Meta किसी कनेक्टेड नंबर को दोबारा वेरिफ़ाई करवाना चाहता है। तब तक उससे मैसेज रुके रहते हैं। **Configuration** में उस नंबर पर **Meta wants this number verified** दिखता है।

1. नीचे-बाएँ कोने में अपने नाम के अक्षरों पर क्लिक करें, फिर **Settings** → **WhatsApp** → **Configuration**।
2. नंबर पर **Verify number** पर क्लिक करें।
3. **SMS** या **Voice call** चुनें, फिर **Send code** पर क्लिक करें। **Code sent by SMS to [नंबर].** या **Meta is calling [नंबर] with the code.** लाइन दिखती है। Meta का कोड पहले से है? उसे सीधे डालें। कोड लगभग 10 मिनट चलता है।
4. Meta का 6 अंकों का कोड लिखें। नंबर पर **Number verified.** दिखता है।
5. अगर **Verified. Register to start sending** दिखे, तो **Two-step verification PIN** लिखें। अगर इस नंबर का पहले से two-step PIN है, तो वही PIN डालें। वरना नया चुनें और संभालकर रखें। **Register** पर क्लिक करें। **Number registered. It can send messages now.** मैसेज दिखता है।

सिर्फ़ एडमिन नंबर वेरिफ़ाई और रजिस्टर कर सकते हैं। बाकी लोगों को **Ask an admin to verify this number.** दिखता है।

### Cloud API में मदद लें { #get-help-with-the-cloud-api }

**WhatsApp** → **Manage** → **API Key** खोलें। **Cloud API Access** में अपना नंबर ऑफ़िशियल Meta Cloud API पर लाने के 2 तरीके मिलते हैं:

- **Ohanvi Assisted Setup** (हम यही सुझाते हैं): Ohanvi आपका Meta Business Portfolio और डेवलपर ऐप बनाता है। वह आपका नंबर रजिस्टर करता है और एक्सेस टोकन व वेबहुक सेट करता है। आपका पहला Template भी Approved करवा देता है। आमतौर पर यह 2–3 कार्य दिवस में लाइव हो जाता है। इसकी एक बार की फ़ीस कार्ड पर दिखती है। **Apply for Assisted Setup** पर क्लिक करें।
- **Do It Yourself**: सेटअप का कोई चार्ज नहीं। **Continue with Facebook** पर क्लिक करें। परमानेंट टोकन पहले से हो, तो **I have an Access Token** पर क्लिक करें। कार्ड के नीचे **How to apply on Meta yourself** के स्टेप फ़ॉलो करें। ये 7 स्टेप हैं। बिज़नेस दस्तावेज़ तैयार हों, तो करीब 30–45 मिनट लगते हैं।

Meta बातचीत का चार्ज अलग से लेता है। Ohanvi प्लेटफ़ॉर्म फ़ीस दोनों तरीकों में लगती है।

![Cloud API Access, जिसमें Ohanvi Assisted Setup और Do It Yourself दिख रहे हैं](../assets/screenshots/whatsapp-connect-3-cloud-api-access.png)

### अपने नंबर संभालें { #manage-your-numbers }

1. नीचे बाएँ कोने में अपने नाम के पहले अक्षरों पर क्लिक करें, फिर **Settings** पर क्लिक करें।
2. **WhatsApp** चुनें, फिर **Configuration**। बाईं ओर आपके नंबरों की लिस्ट होती है, ऊपर **All** और **Not connected** के साथ। हर नंबर की एक लाइन है। उसमें बैज, नंबर का लेबल, फ़ोन नंबर और उसकी क्वालिटी रेटिंग दिखती है। किसी एक नंबर पर **Default** टैग लगा होता है।

    ![WhatsApp Configuration, जिसमें बाईं ओर नंबरों की लिस्ट, Default टैग, क्वालिटी रेटिंग और दाईं ओर खुला नंबर है](../assets/screenshots/whatsapp-numbers-1-list.png)

    | कॉलआउट | क्या दिखाता है |
    | --- | --- |
    | 2 | **SETTINGS** में **Configuration**। |
    | 3 | आपके जुड़े नंबर: बैज, लेबल, **Default** टैग, फ़ोन नंबर और क्वालिटी रेटिंग। |
    | 4 | **Search label or number**। |
    | 5 | खुला हुआ नंबर, **Edit** और **Disconnect** के साथ। |
    | 6 | **Add number**। |

3. किसी नंबर पर क्लिक करें। उसकी डिटेल दाईं ओर दिखेगी। पैनल के ऊपर ये बटन मिलते हैं:
    - **Make default**: कैंपेन, ब्रॉडकास्ट और पहले मैसेज इसी नंबर से भेजें। डिफ़ॉल्ट नंबर पर **Default** दिखता है।
    - **Edit**: लेबल, बैज का रंग, नाम, ID या टोकन बदलें। फिर **Save** पर क्लिक करें।
    - **Disconnect**: Ohanvi में इस नंबर का इस्तेमाल बंद करें। उसकी चैट इनबॉक्स में बनी रहती हैं।
4. दूसरा नंबर जोड़ने के लिए ऊपर दाईं ओर **Add number** पर क्लिक करें। **Add a WhatsApp number** पेज खुलेगा, जिसमें ऊपर बताए सारे तरीके होंगे।
5. कोई नंबर आपके WhatsApp Business Account में है और ग्राहक उस पर मैसेज कर रहे हैं, पर वह कनेक्ट नहीं है। तब वह **In your WhatsApp account, not connected** के नीचे दिखता है। **Connect** पर क्लिक करें, **Label** लिखें और फिर **Connect** पर क्लिक करें। इसमें कोई कोड या टोकन नहीं चाहिए।

हर नंबर में **Call settings** सेक्शन होता है। इससे ग्राहक उस नंबर पर कॉल कर पाते हैं। इसके लिए पहले Meta से Calling API का एक्सेस मंज़ूर होना चाहिए। देखें [WhatsApp कॉलिंग का इस्तेमाल करें](whatsapp-calling.md)।

एक से ज़्यादा नंबर चलाने के लिए [कई WhatsApp नंबर चलाएँ](run-multiple-whatsapp-numbers.md) देखें।

## वीडियो वॉकथ्रू { #video-walkthrough }

[VIDEO]

## समस्या का समाधान { #troubleshooting }

| समस्या | कारण | समाधान |
| --- | --- | --- |
| WhatsApp Business ऐप पॉपअप के बाद **Number not found yet** | Facebook पूरा हुआ, पर Meta ने अभी Ohanvi में आपका नंबर नहीं दिखाया। | **Check again** पर क्लिक करें। 24 घंटे में सेटअप पूरा करें ताकि आपकी चैट आ सकें। |
| **The popup closed before you finished** | Facebook विंडो जल्दी बंद हो गई। कुछ सेव नहीं हुआ। | **Continue with Facebook** फिर से क्लिक करें और हर स्टेप पूरा करें। |
| **Meta wants this number verified** | Meta ने नंबर रोक दिया है। | [Meta जिस नंबर के बारे में पूछे, उसे वेरिफ़ाई करें](#verify-a-number-meta-asks-about) देखें। |
| **Facebook sign-up did not complete. Please try again.** | Meta का पॉपअप बीच में बंद हो गया, या परमिशन नहीं दी गईं। | **Continue with Facebook** पर फिर से क्लिक करें और पॉपअप के सारे स्टेप पूरे करें। app.ohanvi.com के लिए पॉपअप की परमिशन दें। |
| **Access token is required. Connect with Facebook or paste your Meta token.** | Facebook से टोकन नहीं आया, और आपने भी कोई टोकन पेस्ट नहीं किया। | Facebook पॉपअप पूरा करें, या परमानेंट टोकन पेस्ट करें। |
| किसी नंबर पर **Access token expired or revoked** | टोकन कुछ समय वाला था, या Meta में हटा दिया गया। मैसेज और कॉल फ़ेल हो जाते हैं। | **Fix now** पर क्लिक करें। फिर नया परमानेंट टोकन पेस्ट करें, या Facebook से दोबारा कनेक्ट करें। |
| **Meta keeps rejecting this request** | सेव किया हुआ फ़ोन नंबर उस WhatsApp Business अकाउंट में नहीं है, या गलत ID सेव हो गई है। | **Edit phone number** पर क्लिक करें और नंबर व ID जाँच लें। |
| **WhatsApp broadcasting is restricted** | Meta ने इस नंबर पर रोक लगा दी है। | Meta WhatsApp Manager में इसे ठीक करें, फिर **Check status again** पर क्लिक करें। |
| **Connecting via Facebook is available on the web app.** | आप मोबाइल पर हैं। | वेब ऐप इस्तेमाल करें, या अपने API क्रेडेंशियल खुद डालें। |

## संबंधित गाइड { #related }

- [कई WhatsApp नंबर चलाएँ](run-multiple-whatsapp-numbers.md)
- [अपनी WhatsApp बिज़नेस प्रोफ़ाइल सेट करें](whatsapp-business-profile.md)
- [अपना नंबर Ohanvi पर लाएँ](migrate-to-ohanvi.md)
- [WhatsApp डैशबोर्ड पढ़ें](whatsapp-dashboard.md)
- [अपनी या मैनेज्ड सेवाएँ चुनें](../settings/choose-connectors.md)
- [सेटिंग्स का ओवरव्यू](../settings/index.md)
