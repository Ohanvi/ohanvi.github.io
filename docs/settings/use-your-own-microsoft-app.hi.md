---
title: अपने Microsoft ऐप से OneDrive, Excel, Outlook, Teams और Word कनेक्ट करें
description: अपने मुफ़्त Microsoft Entra ऐप से Microsoft 365 को Ohanvi Flow से जोड़ने की स्टेप-बाय-स्टेप गाइड। एडमिन इसे एक बार करता है, फिर सब लोग एक क्लिक में साइन इन करते हैं। करीब 20 मिनट लगते हैं।
---

# अपने Microsoft ऐप से Microsoft 365 कनेक्ट करें { #use-your-own-microsoft-app-to-connect-microsoft-365 }

Flow आपकी OneDrive फ़ाइलें पढ़ सके या आपके Outlook से भेज सके, इसके लिए Microsoft को पता होना चाहिए कि आपने इसकी अनुमति दी है। इसके लिए आप Microsoft Entra (जहाँ Microsoft आपकी साइन-इन सेटिंग रखता है) में एक छोटा, मुफ़्त "ऐप" रजिस्टर करते हैं और उसे Ohanvi से जोड़ते हैं। एक ही ऐप OneDrive, Excel, Outlook, Teams और Word, सबके काम आता है।

यह गाइड हर क्लिक बताती है। किसी तकनीकी जानकारी की ज़रूरत नहीं है। इसमें करीब 20 मिनट लगते हैं। इसे **आपके Ohanvi ऑर्गनाइज़ेशन का एडमिन** एक बार करता है। इसके बाद हर टीममेट एक क्लिक में कनेक्ट हो जाता है: **Sign in with Microsoft**।

## आपको क्या करना है { #what-you-will-do }

| भाग | आप क्या करते हैं | समय |
| --- | --- | --- |
| **1** | Ohanvi में **Your Microsoft app** खोलें और **Redirect URI** कॉपी करें | 2 मिनट |
| **2** | Microsoft Entra में एक मुफ़्त ऐप रजिस्टर करें | 3 मिनट |
| **3** | उस ऐप में Redirect URI जोड़ें | 2 मिनट |
| **4** | ऐप को उसकी permissions दें और उन्हें मंज़ूर करें | 5 मिनट |
| **5** | Client secret बनाएँ और उसका **Value** कॉपी करें | 3 मिनट |
| **6** | कोड Ohanvi में पेस्ट करें और साइन इन करें | 3 मिनट |

## शुरू करने से पहले { #before-you-start }

- आप Ohanvi में **एडमिन** हैं। दूसरे सदस्यों को **Ask your admin to set up your Microsoft app.** दिखता है।
- आप किसी ऑफ़िस या स्कूल अकाउंट से [Microsoft Entra](https://entra.microsoft.com) में साइन इन कर सकते हैं। अगर आपके पास सिर्फ़ निजी Microsoft अकाउंट है, तब भी आप OneDrive, Outlook और Word इस्तेमाल कर सकते हैं। Excel और Teams के लिए ऑफ़िस या स्कूल अकाउंट चाहिए।
- भाग 4 के लिए कोई ऐसा व्यक्ति मौजूद है जो आपके Microsoft 365 में **admin consent दे** सकता है। अक्सर यह आप ही होते हैं। Teams में हमेशा इसकी ज़रूरत पड़ती है।
- आपके ब्राउज़र में Ohanvi के लिए पॉप-अप की अनुमति है। Microsoft नई विंडो में खुलता है।
- **दो ब्राउज़र टैब** साथ-साथ खुले रखें: एक में Ohanvi और एक में Microsoft Entra।

## स्टेप { #steps }

### भाग 1: Ohanvi में Your Microsoft app खोलें { #part-1-open-your-microsoft-app-in-ohanvi }

1. Ohanvi में कोई Flow खोलें और Microsoft का कोई स्टेप जोड़ें या उस पर क्लिक करें, जैसे OneDrive का **New file**। देखें [Flow में Microsoft 365 ऐप इस्तेमाल करें](../flows/use-microsoft-365-apps-in-flows.md)।
2. **Sign in with Microsoft** पर क्लिक करें। अगर आपके ऑर्गनाइज़ेशन में अभी कोई Microsoft ऐप नहीं है, तो **Your Microsoft app** विंडो खुलती है। इसे खुला रखें।
3. **Connection** टैब पर **Redirect URI** ढूँढें और **Copy** पर क्लिक करें। **Redirect URI copied.** दिखता है।

**Services** और **Details** टैब बाद में काम आते हैं। **Services** में वे permissions हैं जो आपके ऐप को देनी हैं। **Details** में वह दिखता है जो आपने सेव किया है।

### भाग 2: Microsoft Entra में ऐप रजिस्टर करें { #part-2-register-an-app-in-microsoft-entra }

1. **Open Microsoft Entra** पर क्लिक करें। Microsoft Entra नए टैब में खुलता है।
2. **App registrations** खोलें, फिर **New registration** पर क्लिक करें।
3. **Name** में `Ohanvi flows` लिखें।
4. **Supported account types** के नीचे **Accounts in any organizational directory and personal Microsoft accounts** चुनें। अगर सिर्फ़ आपकी अपनी कंपनी के लोग कनेक्ट करेंगे, तो सिर्फ़ अपना ऑर्गनाइज़ेशन चुनें। Teams और Excel के लिए दोनों हालात में ऑफ़िस या स्कूल अकाउंट चाहिए।
5. **Redirect URI** अभी खाली छोड़ें। **Register** पर क्लिक करें।
6. ऐप का **Overview** पेज खुलता है। इसे खुला रखें। भाग 6 में आपको इससे दो कोड चाहिए: **Application (client) ID** और **Directory (tenant) ID**।

### भाग 3: Redirect URI जोड़ें { #part-3-add-the-redirect-uri }

1. अपने ऐप में **Authentication** खोलें, फिर **Add a platform** पर क्लिक करें।
2. **Web** चुनें।
3. **Ohanvi** टैब पर जाएँ, **Redirect URI** के पास **Copy** पर क्लिक करें, वापस आकर उसे **Redirect URIs** में पेस्ट करें। इसमें कुछ बदलें नहीं और स्पेस न जोड़ें।
4. **Configure** पर क्लिक करें।

!!! warning "Web चुनें, Single-page application नहीं"
    अगर पता किसी दूसरे platform के नीचे जुड़ता है, तो Microsoft साइन-इन रोक देता है और **Redirect URL is not added in your Microsoft Entra app (Authentication → Web)** दिखाता है।

### भाग 4: ऐप को permissions दें { #part-4-give-the-app-its-permissions }

1. Ohanvi में **Services** टैब खोलें। इसमें हर Microsoft सर्विस और उसके लिए ज़रूरी permissions की लिस्ट है। लिस्ट के ऊपर लिखा है: **Add these Microsoft Graph Delegated permissions in Entra API permissions.** कुछ सर्विस पर **Admin consent needed** या **Work accounts only** दिखता है।
2. Microsoft Entra में **API permissions** खोलें, फिर **Add a permission**, फिर **Microsoft Graph**, फिर **Delegated permissions**।
3. जिन सर्विस का आप इस्तेमाल करने वाले हैं, उनकी permissions जोड़ें। पक्का न हो, तो सब जोड़ दें।
4. **Grant admin consent** पर क्लिक करें और पुष्टि करें। अब हर permission के आगे हरा टिक दिखता है।

हर सर्विस की permissions ये हैं:

| सर्विस | Microsoft Graph permissions (Delegated) |
| --- | --- |
| **OneDrive, Excel और Word** | `Files.ReadWrite.All` |
| **Outlook** | `Mail.ReadWrite`, `Mail.ReadWrite.Shared`, `Mail.Send`, `Mail.Send.Shared`, `Calendars.ReadWrite`, `Calendars.ReadWrite.Shared`, `Contacts.ReadWrite`, `Contacts.ReadWrite.Shared`, `MailboxSettings.Read` |
| **Teams** | `User.ReadBasic.All`, `Team.ReadBasic.All`, `Channel.ReadBasic.All`, `Channel.Create`, `ChannelSettings.ReadWrite.All`, `ChannelMessage.Send`, `ChannelMessage.Read.All`, `ChannelMessage.ReadWrite`, `Channel.Delete.All`, `Chat.ReadWrite`, `OnlineMeetings.ReadWrite`, `Tasks.ReadWrite`, `TeamMember.Read.All` |
| **सभी सर्विस** | `User.Read`, `openid`, `email`, `offline_access` (Microsoft अपने आप जोड़ देता है) |

!!! note "Services टैब ही सही स्रोत है"
    अगर यह तालिका और **Services** टैब कभी अलग हों, तो **Services** टैब की बात मानें।

### भाग 5: Client secret बनाएँ { #part-5-make-a-client-secret }

1. Microsoft Entra में **Certificates & secrets** खोलें, फिर **New client secret**।
2. **Description** में `Ohanvi flows` लिखें। चुनें कि secret कितने समय तक चलेगा।
3. **Add** पर क्लिक करें।
4. **Value** कॉलम अभी कॉपी कर लें, उसके पास के कॉपी आइकन से। **Secret ID** कॉपी **न** करें।
5. **Expires** की तारीख लिख लें। उस दिन से पहले आपको नया secret बनाना होगा (देखें [secret की मियाद खत्म होने से पहले उसे बदलें](#change-the-secret-before-it-expires))।

!!! warning "Microsoft Value सिर्फ़ एक बार दिखाता है"
    पेज छोड़ने के बाद Value हमेशा के लिए छिप जाता है। खो जाए तो नया secret बनाएँ।

### भाग 6: कोड Ohanvi में पेस्ट करें और साइन इन करें { #part-6-paste-the-codes-into-ohanvi-and-sign-in }

1. Microsoft Entra में अपने ऐप का **Overview** पेज खोलकर **Application (client) ID** कॉपी करें। Ohanvi में इसे **Application (client) ID** में पेस्ट करें। यह ऐसा दिखता है: `11111111-2222-3333-4444-555555555555`।
2. secret का **Value** **Client secret (Value)** में पेस्ट करें। फ़ॉर्म पर लिखा होता है **Stored encrypted and never shown again.**
3. किसी भी अकाउंट को साइन इन करने देने के लिए **Directory (tenant) ID** खाली छोड़ें। या सिर्फ़ अपने ऑर्गनाइज़ेशन को अनुमति देने के लिए **Overview** पेज से अपना **Directory (tenant) ID** पेस्ट करें। आप `organizations` (ऑफ़िस और स्कूल अकाउंट) या `consumers` (निजी अकाउंट) भी लिख सकते हैं।
4. **Save and sign in with Microsoft** पर क्लिक करें। Microsoft नई विंडो में खुलता है।
5. अपना अकाउंट चुनें और **Accept** पर क्लिक करें। अगर Microsoft कहे **Admin approval is needed**, तो देखें [कुछ गड़बड़ हो जाए तो](#if-something-goes-wrong)।
6. अगर आपके ब्राउज़र ने Microsoft को टैब में खोला और Ohanvi में **Approve access in the Microsoft tab, then click "I finished signing in".** दिखे, तो मंज़ूरी देने के बाद **I finished signing in** पर क्लिक करें।

आप Ohanvi में लौट आते हैं। स्टेप में अब आपका Microsoft अकाउंट दिखता है। हो गया।

आपका एडमिन भाग 1 से 6 सिर्फ़ एक बार करता है। इसके बाद कोई भी टीममेट किसी भी Microsoft स्टेप को खोलकर **Sign in with Microsoft** पर क्लिक करता है।

## जाँचें कि चल रहा है { #check-that-it-works }

1. कोई Microsoft स्टेप खोलें, जैसे OneDrive का **List drives**।
2. **Test this step** पर क्लिक करें। जवाब में आपको अपना OneDrive दिखना चाहिए। देखें [स्टेप टेस्ट करें और सैंपल डेटा पिन करें](../flows/test-a-step-and-pin-sample-data.md)।

## secret की मियाद खत्म होने से पहले उसे बदलें { #change-the-secret-before-it-expires }

secret अपनी **Expires** तारीख पर काम करना बंद कर देता है। उसे बदलने के लिए:

1. Microsoft Entra में **Certificates & secrets** खोलें, नया secret बनाएँ और उसका **Value** कॉपी करें (भाग 5)।
2. Ohanvi में कोई Microsoft स्टेप खोलें, **Sign in with Microsoft** पर क्लिक करें और **Your Microsoft app** खोलें।
3. नया **Value** **Client secret (Value)** में पेस्ट करें। **Application (client) ID** जैसा है वैसा रहने दें।
4. सेव करें। मौजूदा कनेक्शन चलते रहते हैं। किसी को दोबारा साइन इन नहीं करना पड़ता।

!!! note "नया Client ID अलग बात है"
    अगर आप कोई दूसरा ऐप रजिस्टर करके नया **Application (client) ID** पेस्ट करते हैं, तो सबको दोबारा साइन इन करना पड़ता है।

## अपना Microsoft ऐप हटाएँ { #remove-your-microsoft-app }

**Details** टैब खोलें और **Remove app** पर क्लिक करें। Ohanvi पूछता है **Remove your Microsoft app?** आपके ऑर्गनाइज़ेशन के सभी Microsoft कनेक्शन (OneDrive, Outlook, Excel, Word, Teams) तब तक बंद रहते हैं जब तक कोई नया ऐप सेव करके दोबारा साइन इन न करे।

## कुछ गड़बड़ हो जाए तो { #if-something-goes-wrong }

| आपको क्या दिखता है | इसका मतलब | क्या करें |
| --- | --- | --- |
| **Client secret is wrong. Copy the secret Value (not the Secret ID)…** (Microsoft कोड 7000215) | आपने **Secret ID** पेस्ट कर दिया, या secret में टाइपिंग की गलती है। | Microsoft Entra में नया secret बनाएँ। उसका **Value** कॉपी करके **Client secret (Value)** में पेस्ट करें। |
| **Your Microsoft app's client secret expired.** (7000222) | secret अपनी **Expires** तारीख पार कर चुका है। | नया secret बनाएँ और उसका **Value** पेस्ट करें। देखें [secret की मियाद खत्म होने से पहले उसे बदलें](#change-the-secret-before-it-expires)। |
| **Redirect URL is not added in your Microsoft Entra app (Authentication → Web)** (50011) | Redirect URI जुड़ा नहीं है, या किसी दूसरे platform के नीचे जुड़ा है। | [भाग 3](#part-3-add-the-redirect-uri) दोबारा करें। **Web** चुनें और पता वैसा ही पेस्ट करें जैसा कॉपी किया था। |
| **Directory or Client ID is wrong.** (700016) | दोनों कोड में से एक गलत है। | ऐप के **Overview** पेज से **Application (client) ID** और **Directory (tenant) ID** दोबारा कॉपी करें। |
| **Admin approval is needed in Microsoft 365.** (90094, 90095, 65001) | आपके ऑर्गनाइज़ेशन में इन permissions को किसी एडमिन को मंज़ूर करना होगा। | अपने IT एडमिन से कहें कि **API permissions** खोलकर **Grant admin consent** पर क्लिक करें, फिर दोबारा साइन इन करें। |
| **Must be a GUID (xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx)** | Client ID में अतिरिक्त टेक्स्ट या स्पेस है। | **Application (client) ID** दोबारा कॉपी करें और सिर्फ़ वही पेस्ट करें। |
| **Must be blank, a GUID, common, organizations, or consumers** | **Directory (tenant) ID** सही रूप में नहीं है। | इसे खाली छोड़ें, या **Overview** से GUID पेस्ट करें। |
| Teams या Excel का स्टेप निजी अकाउंट को मना करता है। | इन सर्विस के लिए ऑफ़िस या स्कूल अकाउंट चाहिए। | ऑफ़िस या स्कूल अकाउंट से साइन इन करें। भाग 2 में ऐसा **Supported account types** विकल्प चुनें जिसमें ये शामिल हों। |
| **Ask your admin to set up your Microsoft app.** | आपके ऑर्गनाइज़ेशन में अभी कोई Microsoft ऐप नहीं है और आप एडमिन नहीं हैं। | किसी एडमिन से कहें कि वह यह गाइड फ़ॉलो करे। |
| **No sign-in has arrived from Microsoft yet.** | आपने **I finished signing in** पर बहुत जल्दी क्लिक कर दिया। | Microsoft टैब में मंज़ूरी पूरी करें, फिर दोबारा क्लिक करें। |
| Microsoft विंडो नहीं खुली। | आपके ब्राउज़र ने पॉप-अप रोक दिया। | Ohanvi के लिए पॉप-अप की अनुमति दें, फिर **Save and sign in with Microsoft** पर दोबारा क्लिक करें। |

## संबंधित गाइड { #related }

- [Flow में Microsoft 365 ऐप इस्तेमाल करें](../flows/use-microsoft-365-apps-in-flows.md)
- [Word टेम्प्लेट भरें](../flows/fill-a-word-template.md)
- [अपने Google ऐप से Gmail कनेक्ट करें](use-your-own-google-app.md)
- [किसी ऐप को कनेक्ट करें और Flow में इस्तेमाल करें](../flows/connect-apps-for-flows.md)
