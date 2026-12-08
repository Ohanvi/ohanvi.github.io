---
title: अपने Google ऐप से Gmail कनेक्ट करें
description: अपने मुफ़्त Google ऐप से Gmail को Ohanvi Flow से जोड़ने की स्टेप-बाय-स्टेप गाइड। किसी तकनीकी जानकारी की ज़रूरत नहीं। करीब 15 मिनट लगते हैं।
---

# अपने Google ऐप से Gmail कनेक्ट करें { #use-your-own-google-app }

Flow आपका Gmail पढ़ सके, इसके लिए Google को पता होना चाहिए कि आपने इसकी अनुमति दी है। इसके लिए आप अपने Google अकाउंट में एक छोटा, मुफ़्त "ऐप" बनाते हैं और उसे Ohanvi से जोड़ते हैं। यह गाइड हर क्लिक बताती है। किसी तकनीकी जानकारी की ज़रूरत नहीं है। इसमें करीब 15 मिनट लगते हैं, और यह सिर्फ़ एक बार करना होता है।

## आपको क्या करना है { #what-you-will-do }

| भाग | आप क्या करते हैं | समय |
| --- | --- | --- |
| **1** | Google Cloud में एक मुफ़्त प्रोजेक्ट बनाएँ | 2 मिनट |
| **2** | उस प्रोजेक्ट के लिए Gmail चालू करें | 1 मिनट |
| **3** | अपना Gmail "अनुमति वाले यूज़र" में जोड़ें | 2 मिनट |
| **4** | Google से दो कोड लें: **Client ID** और **Client secret** | 5 मिनट |
| **5** | दोनों कोड Ohanvi में पेस्ट करें और साइन इन करें | 3 मिनट |

## शुरू करने से पहले { #before-you-start }

- आपके पास वह Gmail पता है जिसे Flow को पढ़ना है। आखिर में इसी से साइन इन करेंगे।
- आप अपने ब्राउज़र में उसी Gmail में साइन इन हैं।
- आपके ब्राउज़र में Ohanvi के लिए पॉप-अप की अनुमति है। Google नई विंडो में खुलता है।
- **दो ब्राउज़र टैब** साथ-साथ खुले रखें: एक में Ohanvi और एक में Google Cloud। आप एक से कॉपी करेंगे और दूसरे में पेस्ट करेंगे।

!!! tip "पहली बार Google Cloud इस्तेमाल कर रहे हैं?"
    Google Cloud खोलने से पहले Google आपसे अपने अकाउंट में **2-step verification** चालू करने को कह सकता है। Google जो स्टेप दिखाए उन्हें पूरा करें, फिर इस गाइड पर लौटें।

## स्टेप { #steps }

### भाग 1: Google Cloud प्रोजेक्ट बनाएँ { #part-1-create-a-google-cloud-project }

प्रोजेक्ट Google में एक फ़ोल्डर जैसा है जिसमें आपका ऐप रहता है। यह मुफ़्त है।

1. Ohanvi में अपना Flow खोलें और Google स्टेप पर क्लिक करें, जैसे **A new email arrives in Gmail**।
2. **Connect a new Google account** पर क्लिक करें। **Connect Google account** विंडो खुलती है।
3. **Use your own Google app** पर क्लिक करें। विंडो में अब **Authorized redirect URI** और एक छोटी चेकलिस्ट दिखती है। इस विंडो को खुला रखें।
4. **Open Google Cloud Credentials** पर क्लिक करें। Google Cloud नए टैब में खुलता है।
5. Google Cloud में सबसे ऊपर प्रोजेक्ट के नाम पर क्लिक करें, फिर **New project** पर क्लिक करें।
6. **Project name** में `Ohanvi Gmail flow` लिखें, फिर **Create** पर क्लिक करें।
7. कुछ सेकंड रुकें। फिर देखें कि पेज के ऊपर `Ohanvi Gmail flow` दिख रहा है। न दिखे, तो प्रोजेक्ट के नाम पर क्लिक करके उसे चुनें।

### भाग 2: प्रोजेक्ट के लिए Gmail चालू करें { #part-2-turn-on-gmail-for-the-project }

1. Google Cloud में **APIs & Services** खोलें, फिर **Library**।
2. सर्च बॉक्स में `Gmail API` लिखें और **Gmail API** पर क्लिक करें।
3. **Enable** पर क्लिक करें। हो जाने पर पेज पर **API Enabled** दिखता है।

### भाग 3: खुद को अनुमति वाले यूज़र में जोड़ें { #part-3-add-yourself-as-an-allowed-user }

नया Google ऐप "Testing" मोड में शुरू होता है। इस मोड में सिर्फ़ वही लोग साइन इन कर सकते हैं जिन्हें आप लिस्ट में जोड़ें। यहाँ आप खुद को जोड़ते हैं।

1. Google Cloud में **Google Auth Platform** खोलें, फिर **Audience**।
2. **Test users** के नीचे **Add users** पर क्लिक करें।
3. जिस Gmail पते से साइन इन करेंगे उसे लिखें और **Enter** दबाएँ।
4. **Save** पर क्लिक करें। आपका पता अब लिस्ट में दिखता है।

!!! warning "यह भाग न छोड़ें"
    अगर आपका Gmail इस लिस्ट में नहीं है, तो साइन इन करते समय Google **Access blocked** और **Error 403: access_denied** दिखाता है। पता जोड़ें, फिर दोबारा साइन इन करें।

!!! note "Testing मोड 7 दिन चलता है"
    Testing मोड में कनेक्शन 7 दिन बाद काम करना बंद कर देता है। तब आप एक क्लिक में फिर साइन इन करते हैं (देखें [7 दिन बाद दोबारा कनेक्ट करें](#reconnect-after-7-days))। अगर आप ऐसा नहीं चाहते, तो उसी **Audience** पेज पर **Publish app** पर क्लिक करें। Google पहले **Branding** भरने को कह सकता है।

### भाग 4: Client ID और Client secret लें { #part-4-get-your-client-id-and-client-secret }

ये दोनों कोड यूज़र नाम और पासवर्ड की तरह काम करते हैं, जिनसे Ohanvi आपका ऐप इस्तेमाल कर पाता है।

1. Google Cloud में **Google Auth Platform** खोलें, फिर **Clients**।
2. **Create client** पर क्लिक करें।
3. **Application type** में **Web application** चुनें।
4. **Name** में `Ohanvi Gmail flow` लिखें।
5. **Authorized redirect URIs** के नीचे **Add URI** पर क्लिक करें। एक खाली बॉक्स दिखता है।
6. **Ohanvi** टैब पर जाएँ। **Authorized redirect URI** के पास **Copy** पर क्लिक करें। **Redirect URI copied.** दिखता है।
7. वापस **Google Cloud** पर जाकर उस खाली बॉक्स में पेस्ट करें। इसमें कुछ बदलें नहीं और स्पेस न जोड़ें।
8. **Create** पर क्लिक करें। **OAuth client created** नाम की विंडो खुलती है। उसमें आपका **Client ID** और **Client secret** दिखता है।

!!! warning "यह विंडो अभी बंद न करें"
    Google **Client secret** सिर्फ़ एक बार दिखाता है। गलती से विंडो बंद हो जाए, तो Google Cloud में क्लाइंट खोलकर नया secret जोड़ें। आप कॉपी रखने के लिए **Download JSON** पर भी क्लिक कर सकते हैं।

### भाग 5: कोड Ohanvi में पेस्ट करें और साइन इन करें { #part-5-paste-the-codes-into-ohanvi-and-sign-in }

1. **OAuth client created** विंडो में **Client ID** के पास कॉपी आइकन पर क्लिक करें।
2. **Ohanvi** टैब पर जाएँ। **Client ID** बॉक्स पर क्लिक करके पेस्ट करें।
3. वापस Google Cloud पर जाकर **Client secret** के पास कॉपी आइकन पर क्लिक करें, Ohanvi में लौटें, **Client Secret** बॉक्स पर क्लिक करके पेस्ट करें। जो पेस्ट किया है उसे देखने के लिए आँख वाले आइकन पर क्लिक करें।
4. फ़ॉर्म के ऊपर देखें। दोनों बॉक्स भरते ही भूरी पट्टी **Need help filling out these fields?** गायब हो जाती है।
5. **Save and sign in with Google** पर क्लिक करें। Google नई विंडो में खुलता है।
6. वह Gmail अकाउंट चुनें जिसे आपने भाग 3 में जोड़ा था।
7. Google कह सकता है **Google hasn't verified this app**। अपने ऐप के लिए यह सामान्य है। **Advanced** पर क्लिक करें, फिर ऐप पर आगे बढ़ें।
8. Ohanvi को अपना Gmail पढ़ने देने के लिए **Allow** पर क्लिक करें।

आप Ohanvi में लौट आते हैं। Flow स्टेप में अब **Which inbox** के नीचे आपका Gmail पता और टैग **Your own app** दिखता है। हो गया।

Ohanvi आपका secret एन्क्रिप्ट करके रखता है, और उसे कोई वापस नहीं पढ़ सकता। फ़ॉर्म पर लिखा होता है **Stored encrypted and never shown again.**

### जाँचें कि चल रहा है { #check-that-it-works }

1. किसी दूसरे ईमेल अकाउंट से अपने कनेक्ट किए Gmail में मेल भेजें।
2. कुछ मिनट रुकें। Flow नई मेल एक तय समय पर देखता है, जैसे **Every 5 Minutes**। यह समय आप Flow स्टेप में **Poll times** के नीचे देख सकते हैं।
3. रन देखने के लिए Flow के रन लॉग खोलें। देखें [Flow टेस्ट करें और फ़ेल रन ठीक करें](../flows/test-and-monitor-flows.md)।

### 7 दिन बाद दोबारा कनेक्ट करें { #reconnect-after-7-days }

अगर आपका ऐप अब भी Testing मोड में है, तो कनेक्शन 7 दिन बाद बंद हो जाता है। ठीक करने के लिए:

1. अपना Flow खोलें और Google स्टेप पर क्लिक करें।
2. **Connect a new Google account** पर क्लिक करें, फिर **Save and sign in with Google**।
3. उसी Gmail से फिर साइन इन करें।

## कुछ गड़बड़ हो जाए तो { #if-something-goes-wrong }

| आपको क्या दिखता है | इसका मतलब | क्या करें |
| --- | --- | --- |
| **Access blocked** और **Error 403: access_denied** | आपका Gmail अनुमति वाली लिस्ट में नहीं है। | [भाग 3](#part-3-add-yourself-as-an-allowed-user) करें, फिर दोबारा साइन इन करें। |
| **Error 400: redirect_uri_mismatch** | Google Cloud का पता Ohanvi वाले पते से अलग है। | Google Cloud में **Clients** खोलें, अपना क्लाइंट खोलें और Ohanvi से (**Copy** बटन से) पता दोबारा पेस्ट करें। कुछ मिनट रुकें, फिर कोशिश करें। |
| **Must end with .apps.googleusercontent.com (no spaces)** | Client ID में अतिरिक्त टेक्स्ट या स्पेस है। | **Client ID** दोबारा कॉपी करें और सिर्फ़ वही पेस्ट करें। |
| **Google rejected that Client ID or Client Secret (invalid_client).** | Client ID या secret गलत है। | Google Cloud में अपना क्लाइंट खोलें, नया secret जोड़ें, उसे कॉपी करें और **Client Secret** में पेस्ट करें। |
| **Google hasn't verified this app** | अपने ऐप के लिए यह सामान्य है। | **Advanced** पर क्लिक करें, फिर आगे बढ़ें। |
| करीब एक हफ़्ते बाद कनेक्शन बंद हो गया। | Testing मोड 7 दिन चलता है। | [दोबारा कनेक्ट करें](#reconnect-after-7-days), या भाग 3 में **Publish app** पर क्लिक करें। |
| Google विंडो नहीं खुली। | आपके ब्राउज़र ने पॉप-अप रोक दिया। | Ohanvi के लिए पॉप-अप की अनुमति दें, फिर **Save and sign in with Google** पर दोबारा क्लिक करें। |
| **The Google account this step uses was removed.** | यह Gmail इस स्टेप से जुड़ा नहीं है। | **Connect a new Google account** पर क्लिक करें और साइन इन करें। |

## संबंधित गाइड { #related }

- [Google Workspace कनेक्ट करें](connect-google-workspace.md)
- [किसी ऐप को कनेक्ट करें और Flow में इस्तेमाल करें](../flows/connect-apps-for-flows.md)
- [ऐप इवेंट से Flow शुरू करें](../flows/start-a-flow-from-an-app-event.md)
- [Automation Flow बनाएँ](../flows/build-automation-flow.md)
