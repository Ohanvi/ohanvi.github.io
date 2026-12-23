---
title: IVR कॉल सेट करें
description: अपना Plivo अकाउंट पाँच स्टेप में Ohanvi IVR से जोड़ें - Plivo अकाउंट तैयार करें, उसका Auth ID और token जोड़ें, नंबर चुनें, लिमिट और कॉलिंग नियम सेट करें, और टेस्ट कॉल पास करें।
---

# IVR कॉल सेट करें { #set-up-ivr-calls }

अपना Plivo नंबर एक बार जोड़ें, ताकि IVR कैंपेन उससे कॉल कर सकें। अंत में कम से कम एक नंबर टेस्ट कॉल पास कर चुका होगा, और IVR **Overview** पर **New call** खुल जाएगा। अगर आपका Plivo अकाउंट तैयार है, तो इसमें लगभग 10 मिनट लगते हैं।

## शुरू करने से पहले { #before-you-start }

- आप एडमिन हों। बाकी लोगों को **Ask your admin to fix it on this page.** दिखता है।
- आपके कंप्यूटर पर वेब ऐप खुला हो।
- टेस्ट कॉल के लिए आपका मोबाइल फ़ोन आपके पास हो।

## स्टेप { #steps }

लेफ़्ट रेल में **IVR Calls** खोलें (पिन न हो तो **More** में), फिर **Overview** चुनें। जब तक कोई नंबर तैयार न हो, यहाँ **Set up your calling number** पाँच स्टेप के साथ दिखता है:

1. **Plivo account** — Account, KYC, number, credits
2. **Connect it** — Auth ID and token
3. **Your numbers** — Pick which ones IVR calls from
4. **Limits and rules** — How many calls at once
5. **Test call** — We call you; you press 1

![IVR Overview पर Set up your calling number, पाँच स्टेप के साथ](../assets/screenshots/ivr-setup-1-steps.png)

| कॉलआउट | क्या दिखाता है |
| --- | --- |
| 1 | लेफ़्ट रेल में **IVR CALLS**, पिन न हो तो **More** में। |
| 2 | सेटअप के पाँच स्टेप। |
| 3 | **I have these, continue**, जब Plivo में चारों चीज़ें तैयार हों। |

### स्टेप 1: अपना Plivo अकाउंट तैयार करें { #step-1-get-your-plivo-account-ready }

कॉल आपके अपने Plivo नंबर से जाती हैं और उनका पैसा आपके Plivo अकाउंट से कटता है। Plivo में ये चार काम एक बार करें। पहले से हो चुके हैं? **I have these, continue** पर क्लिक करें।

1. **Plivo के India रीजन में अकाउंट।** साइन अप करते समय India चुनें। रीजन बाद में नहीं बदलता। **Open Plivo** पर क्लिक करें।
2. **KYC मंज़ूर।** Business KYC चुनें: एक साथ 50 कॉल। Individual KYC में एक साथ सिर्फ़ 5 कॉल और महीने में ₹2,500 तक। **Open KYC** पर क्लिक करें।
3. **कॉल करने के लिए नंबर।** रिमाइंडर और अपडेट के लिए 080 या 022 जैसा लैंडलाइन। ऑफ़र के लिए 140 नंबर चाहिए, जिसमें ज़्यादा समय लगता है। **Open guide** पर क्लिक करें।
4. **क्रेडिट जोड़ें।** भारतीय कार्ड से ₹2,000 या ज़्यादा। ऑटो-रिचार्ज चालू करें ताकि कैंपेन बीच में न रुके।

Plivo आपके Plivo अकाउंट से लगभग ₹0.38 प्रति मिनट और नंबर के ₹200 प्रति महीना लेता है। Plivo में आपको कोई application बनाने या वेब एड्रेस पेस्ट करने की ज़रूरत नहीं। Ohanvi ये हर कॉल के साथ भेजता है।

### स्टेप 2: जोड़ें { #step-2-connect-it }

1. अपने Plivo कंसोल का होम पेज खोलें।
2. **Plivo Auth ID** और **Plivo Auth token** कॉपी करके Ohanvi में डालें। ये एन्क्रिप्ट करके रखे जाते हैं।
3. **Connect** पर क्लिक करें। स्टेप में **Reading your numbers from Plivo…**, फिर **Connected** दिखता है।

अगर आपने AI कॉलिंग के लिए पहले ही Plivo जोड़ा है, तो स्टेप में **We found your Plivo number in AI Hub** दिखता है। उसे इस्तेमाल करें, या **Use another key** पर क्लिक करें।

### स्टेप 3: आपके नंबर { #step-3-your-numbers }

1. **Which numbers will IVR call from?** में एक या ज़्यादा नंबर टिक करें। फ़ोन बजने पर ग्राहक को यही नंबर दिखता है।
2. **When a customer calls this number back** में चुनें:
    - **Leave it as it is in Plivo today** — Ohanvi आपके नंबर पर कुछ नहीं बदलता। अगर आज कोई दूसरा सिस्टम इसका जवाब देता है, तो वह चलता रहेगा।
    - **Let my Ohanvi AI calling agent answer** — वापस आई कॉल का जवाब आपका AI Hub एजेंट देता है।
3. ऑफ़र के लिए 140 नंबर का **DLT voice header** जोड़ें। इसके बिना स्टेप में **Add the DLT header first** दिखता है।
4. **Continue** पर क्लिक करें।

### स्टेप 4: लिमिट और नियम { #step-4-limits-and-rules }

1. **Which KYC does your Plivo account have?** में Business या Individual KYC चुनें। यह Plivo में **Phone Numbers** → **KYC** में दिखता है।
2. **Calls at once in your contract** में लिखें कि Plivo एक साथ कितनी कॉल की इजाज़त देता है।
3. **We will follow these calling rules** में हर नियम टिक करें:
    - **Only people who should hear from you** — रिमाइंडर और अपडेट के लिए आपके ग्राहक; ऑफ़र के लिए वे लोग जिन्होंने हामी भरी है।
    - **Between 9 am and 9 pm** — Ohanvi इन घंटों के बाहर कभी कॉल नहीं करता, और जिसने आपको रुकने को कहा उसे कभी कॉल नहीं करता।
    - **Answer complaints within 7 days** — कोई शिकायत करे तो Plivo सबूत माँगता है। सबूत न हो तो Plivo आपके नंबर बंद कर देता है।
4. **Continue** पर क्लिक करें।

### स्टेप 5: टेस्ट कॉल { #step-5-test-call }

1. **Your mobile number** में अपना मोबाइल नंबर लिखें।
2. **Call me** पर क्लिक करें। Ohanvi आपके नंबर से आपको कॉल करता है। यह आपके Plivo अकाउंट पर असली कॉल है।
3. कॉल उठाएँ और 1 दबाएँ। स्टेप में **You picked up and pressed 1. Sound, keypad and hang-up all work.** दिखता है।
4. **Finish setup** पर क्लिक करें। **Overview** पर **Setup is done** — **Your number is ready. Start with a small list of your own team.** दिखता है।

एक नंबर का टेस्ट पास होना ज़रूरी है। बाकी नंबर बाद में टेस्ट कर सकते हैं।

### सेटअप बाद में बदलें { #change-the-setup-later }

**Overview** पर **Manage numbers** पर क्लिक करके key बदलें, नंबर जोड़ें या किसी नंबर को फिर से टेस्ट करें।

## समस्या का समाधान { #troubleshooting }

| समस्या | कारण | समाधान |
| --- | --- | --- |
| **This account has no Indian number** | Plivo अकाउंट में अभी कोई भारतीय नंबर नहीं है। | Plivo में KYC पूरा करके नंबर खरीदें, फिर **Check again** पर क्लिक करें। |
| **Voice calls are off on this number in Plivo.** | Plivo ने इस नंबर पर वॉइस बंद कर दी है। | Plivo में इसके लिए वॉइस चालू करें, या दूसरा नंबर चुनें। |
| **Plivo stopped accepting your key, so calls are paused** | Plivo में Auth token बदल दिया गया। | **Add the new token** पर क्लिक करके Plivo होम पेज से नया token पेस्ट करें। रुकी हुई कॉल आगे चलेंगी। |
| **No tested number is left to call from** | किसी नंबर ने टेस्ट कॉल पास नहीं की। | **Add or test a number** पर क्लिक करके टेस्ट कॉल पास करें। |
| टेस्ट कॉल की घंटी नहीं बजती | मोबाइल नंबर गलत है, या Plivo में क्रेडिट नहीं है। | नंबर और Plivo बैलेंस जाँचें, फिर **Call again** पर क्लिक करें। |

## संबंधित गाइड { #related }

- [IVR कॉल भेजें](send-ivr-calls.md)
- [IVR कॉल फ़्लो बनाएँ](build-an-ivr-call-flow.md)
- [AI कॉलिंग सेट करें](../ai-hub/set-up-ai-calling.md)
