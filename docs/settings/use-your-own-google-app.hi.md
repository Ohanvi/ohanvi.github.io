---
title: अपने Google ऐप से Gmail कनेक्ट करें
description: Google Cloud प्रोजेक्ट और OAuth क्लाइंट बनाएँ, खुद को टेस्ट यूज़र जोड़ें, और Client ID व Secret Ohanvi में पेस्ट करें ताकि Flow आपका Gmail पढ़ सके।
---

# अपने Google ऐप से Gmail कनेक्ट करें { #use-your-own-google-app }

Google Cloud में अपने बनाए OAuth ऐप के ज़रिए Google अकाउंट को Ohanvi से कनेक्ट करें। आखिर में **A new email arrives in Gmail** जैसा Flow स्टेप आपके इनबॉक्स में साइन इन होगा, और शेयर्ड यूज़र कैप नहीं लगेगा। इसमें करीब 15 मिनट लगते हैं।

## शुरू करने से पहले { #before-you-start }

- आप बिल्डर में Flow खोलकर Google स्टेप जोड़ सकते हैं। देखें [Automation Flow बनाएँ](../flows/build-automation-flow.md)।
- आपके पास ऐसा Google अकाउंट है जो [Google Cloud Console](https://console.cloud.google.com/) खोल सकता है। कंसोल इस्तेमाल करने से पहले Google 2-step verification चालू करवाता है।
- आपको पता है कि Flow को कौन-सा Gmail इनबॉक्स पढ़ना है। आखिर में इसी अकाउंट से साइन इन करेंगे।
- आपके ब्राउज़र में Ohanvi के लिए पॉप-अप की अनुमति है। Google साइन-इन नई विंडो में खुलता है।

## अपना ऐप कब इस्तेमाल करें { #when-to-use-your-own-app }

**Connect Google account** विंडो कनेक्ट करने के तीन तरीके देती है।

| विकल्प | यह क्या है |
| --- | --- |
| **Sign in with Google** | Ohanvi का शेयर्ड Google ऐप। Gmail पढ़ने जैसी प्रतिबंधित अनुमति के लिए यह तब तक उपलब्ध नहीं है जब तक Google ऐप की समीक्षा पूरी नहीं करता। विकल्प पर **After Google's review** दिखता है। |
| **Use your own Google app** | आपका अपना Google Cloud OAuth क्लाइंट। यह आज चलता है और शेयर्ड ऐप की 100-यूज़र कैप का हिस्सा नहीं है। Ohanvi Client ID और Secret एन्क्रिप्ट करके रखता है। |
| **Service account** | अभी उपलब्ध नहीं है। इस पर **later** दिखता है। |

जब आपको Gmail की पहुँच अभी चाहिए, या आपका संगठन चाहता है कि Google की सहमति स्क्रीन पर उसका अपना नाम दिखे, तब अपना ऐप इस्तेमाल करें।

## स्टेप { #steps }

### Google Cloud प्रोजेक्ट बनाएँ { #create-the-google-cloud-project }

1. **Connect Google account** विंडो खोलें। Flow में Google ट्रिगर या स्टेप पर क्लिक करें, फिर **Connect a new Google account** पर क्लिक करें।
2. **Use your own Google app** पर क्लिक करें। विंडो में **Authorized redirect URI** और Google Cloud में किए जाने वाले स्टेप दिखते हैं।
3. **Open Google Cloud Credentials** पर क्लिक करें। Google Cloud Console नए टैब में खुलता है।
4. Google Cloud Console में ऊपर प्रोजेक्ट लिस्ट खोलें और **New project** पर क्लिक करें।
5. **Project name** में `Ohanvi Gmail flow` जैसा नाम लिखें, फिर **Create** पर क्लिक करें।
6. बनाया हुआ प्रोजेक्ट खोलें। देख लें कि कंसोल के ऊपर उसका नाम दिख रहा है।

### Gmail API चालू करें { #turn-on-the-gmail-api }

1. Google Cloud Console में **APIs & Services** खोलें, फिर **Library**।
2. **Gmail API** खोजें और उसे खोलें।
3. **Enable** पर क्लिक करें। पेज पर फिर **API Enabled** दिखता है।

आपके Flow जो भी Google सर्विस इस्तेमाल करते हैं, उसकी API चालू करें। जैसे Google Sheets स्टेप के लिए **Google Sheets API** चालू करें।

### सहमति स्क्रीन सेट करें और टेस्ट यूज़र जोड़ें { #set-up-the-consent-screen-and-add-test-users }

1. **Google Auth Platform** खोलें, फिर **Audience**।
2. **Publishing status** पढ़ें। नए प्रोजेक्ट में **Testing** और **User type** **External** दिखता है।
3. **Test users** के नीचे **Add users** पर क्लिक करें।
4. जिस Gmail पते से साइन इन करेंगे, उसे लिखें, **Enter** दबाएँ और **Save** पर क्लिक करें। लिस्ट में पता दिखता है और यूज़र की गिनती 1 बढ़ जाती है।

!!! warning "साइन इन करने से पहले टेस्ट यूज़र जोड़ें"
    स्टेटस **Testing** रहने तक Google सिर्फ़ लिस्ट में जुड़े टेस्ट यूज़र को साइन इन करने देता है। बाकी सभी को **Access blocked** और **Error 403: access_denied** दिखता है।

तय करें कि ऐप कितने समय तक उपलब्ध रहे:

| विकल्प | क्या होता है |
| --- | --- |
| **Testing** में रखें | ट्रायल के लिए ठीक है। सिर्फ़ आपके टेस्ट यूज़र (100 तक) साइन इन कर सकते हैं, और उनकी पहुँच 7 दिन बाद खत्म हो जाती है। |
| **Publish app** | कोई भी Google यूज़र साइन इन कर सकता है, और पहुँच 7 दिन बाद खत्म नहीं होती। Google पहले **Branding** पूरा करवाता है। जब तक Google ऐप को वेरिफ़ाई नहीं करता, यूज़र को अनवेरिफ़ाइड चेतावनी दिखती रहती है। |
| **Make internal** | सिर्फ़ आपके Google Workspace संगठन के लोग साइन इन कर सकते हैं। पर्सनल Gmail अकाउंट के लिए यह बटन बंद रहता है। |

### OAuth क्लाइंट बनाएँ { #create-the-oauth-client }

1. **Google Auth Platform** में **Clients** खोलें, फिर **Create client** पर क्लिक करें।
2. **Application type** में **Web application** चुनें।
3. **Name** में क्लाइंट का नाम लिखें, जैसे `Ohanvi Gmail flow`।
4. **Authorized redirect URIs** के नीचे **Add URI** पर क्लिक करें।
5. Ohanvi वाले टैब पर लौटें और **Authorized redirect URI** के पास **Copy** पर क्लिक करें। संदेश **Redirect URI copied.** दिखता है।
6. उस पते को Google Cloud के नए URI फ़ील्ड में पेस्ट करें। इसमें कुछ बदलें नहीं और स्पेस न जोड़ें।
7. **Create** पर क्लिक करें। **OAuth client created** विंडो खुलती है, जिसमें **Client ID** और **Client secret** होते हैं।
8. **Client ID** के पास कॉपी आइकन पर क्लिक करें और विंडो खुली रखें।

!!! warning "Google Client secret सिर्फ़ एक बार दिखाता है"
    **OAuth client created** विंडो बंद करने के बाद आप secret दोबारा नहीं देख सकते। अभी कॉपी कर लें, या **Download JSON** पर क्लिक करें। खो जाए, तो Google Cloud में क्लाइंट खोलकर नया secret जोड़ें और उसे इस्तेमाल करें।

### Client ID और Secret Ohanvi में पेस्ट करें { #paste-the-client-id-and-secret-into-ohanvi }

1. Ohanvi वाले टैब पर लौटें। **Client ID** में वैल्यू पेस्ट करें। यह `.apps.googleusercontent.com` पर खत्म होती है।
2. Google Cloud टैब पर जाकर **Client secret** कॉपी करें और Ohanvi के **Client Secret** में पेस्ट करें। जो पेस्ट किया है, उसे देखने के लिए आँख वाले आइकन पर क्लिक करें।
3. देख लें कि फ़ुटर में अब **Fill the Client ID and Client Secret to continue.** नहीं दिखता। फ़ॉर्म के ऊपर की मदद वाली पट्टी, **Need help filling out these fields?**, भी हट जाती है।
4. **Save and sign in with Google** पर क्लिक करें। Google नई विंडो में खुलता है।
5. वह Gmail अकाउंट चुनें जिसे आपने टेस्ट यूज़र जोड़ा था।
6. अगर Google **Google hasn't verified this app** दिखाए, तो **Advanced** पर क्लिक करें, फिर ऐप पर आगे बढ़ें। **Testing** वाले हर ऐप पर Google यह दिखाता है।
7. अपना Gmail पढ़ने की अनुमति दें।
8. Ohanvi पर लौटें। ट्रिगर अब **Which inbox** के नीचे आपका इनबॉक्स और टैग **Your own app** दिखाता है।

Ohanvi secret एन्क्रिप्ट करके रखता है। फ़ॉर्म पर **Stored encrypted and never shown again.** लिखा होता है, और उसे कोई वापस नहीं पढ़ सकता।

### कनेक्शन जाँचें { #check-the-connection }

1. Flow में Google स्टेप पर क्लिक करें और **Which inbox** पढ़ें। आपका Gmail पता लिस्ट में है।
2. किसी दूसरे अकाउंट से उस इनबॉक्स में ईमेल भेजें।
3. अगली जाँच का इंतज़ार करें। **Poll times** के नीचे **Schedule** तय करता है कि Ohanvi कितनी बार देखे, जैसे **Every 5 Minutes**।
4. Flow के लॉग में रन खोलें। देखें [Flow टेस्ट करें और फ़ेल रन ठीक करें](../flows/test-and-monitor-flows.md)।

### पहुँच खत्म होने पर दोबारा कनेक्ट करें { #reconnect-after-access-expires }

1. प्रोजेक्ट **Testing** में है, तो हर 7 दिन में **Save and sign in with Google** दोहराएँ। या ऐप पब्लिश करें।
2. Google स्टेप खोलें, **Connect a new Google account** पर क्लिक करें और फिर साइन इन करें।

## वीडियो वॉकथ्रू { #video-walkthrough }

[VIDEO]

## समस्या का समाधान { #troubleshooting }

| समस्या | कारण | समाधान |
| --- | --- | --- |
| **Access blocked: … has not completed the Google verification process**, **Error 403: access_denied** | ऐप **Testing** में है और आपका Gmail टेस्ट यूज़र नहीं है। | Google Cloud में **Google Auth Platform**, **Audience**, **Add users** खोलें और जिस अकाउंट से साइन इन करते हैं उसे जोड़ें। फिर दोबारा साइन इन करें। |
| **Error 400: redirect_uri_mismatch** | Google Cloud में दिया redirect URI Ohanvi के दिखाए URI से अलग है। | Google Cloud में क्लाइंट खोलें। **Authorized redirect URIs** के नीचे का URI बदलकर Ohanvi से कॉपी किया URI डालें, कुछ मिनट रुकें और फिर कोशिश करें। |
| **Must end with .apps.googleusercontent.com (no spaces)** | Client ID में अतिरिक्त टेक्स्ट या स्पेस है। | Google Cloud से **Client ID** आसपास के टेक्स्ट के बिना दोबारा कॉपी करें। |
| **Google rejected that Client ID or Client Secret (invalid_client).** | secret या ID गलत है, या secret बदल दिया गया था। | Google Cloud में क्लाइंट पर नया secret जोड़ें, उसे कॉपी करें और **Client Secret** में पेस्ट करें। |
| **Google hasn't verified this app** | ऐप **Testing** में है या Google ने अभी उसकी समीक्षा नहीं की। | **Advanced** पर क्लिक करके आगे बढ़ें। अपने यूज़र के लिए चेतावनी हटाने को ऐप पब्लिश करें और **Branding** पूरा करें। |
| करीब एक हफ़्ते बाद इनबॉक्स काम करना बंद कर देता है। | **Testing** ऐप की पहुँच 7 दिन बाद खत्म हो जाती है। | **Connect a new Google account** से फिर साइन इन करें, या ऐप पब्लिश करें। |
| **The Google account this step uses was removed.** | अकाउंट हटा दिया गया था, या इस स्टेप के लिए कभी कनेक्ट नहीं हुआ। | **Connect a new Google account** पर क्लिक करें और फिर साइन इन करें। |
| Google विंडो नहीं खुली। | आपके ब्राउज़र ने पॉप-अप रोक दिया। | Ohanvi के लिए पॉप-अप की अनुमति दें, फिर **Save and sign in with Google** पर दोबारा क्लिक करें। |

## संबंधित गाइड { #related }

- [Google Workspace कनेक्ट करें](connect-google-workspace.md)
- [किसी ऐप को कनेक्ट करें और Flow में इस्तेमाल करें](../flows/connect-apps-for-flows.md)
- [ऐप इवेंट से Flow शुरू करें](../flows/start-a-flow-from-an-app-event.md)
- [Automation Flow बनाएँ](../flows/build-automation-flow.md)
