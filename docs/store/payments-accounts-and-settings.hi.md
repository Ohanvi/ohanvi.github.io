---
title: पेमेंट, अकाउंट और स्टोर सेटिंग
description: WhatsApp चेकआउट के लिए पेमेंट गेटवे जोड़ें, Store Payments और Accounts पढ़ें, Needs attention निपटाएँ, और Store Settings में चेकआउट नियम, रिफ़ंड लिमिट, GST इनवॉइस और स्टोर मैसेज सेट करें।
---

# पेमेंट, अकाउंट और स्टोर सेटिंग { #payments-accounts-and-store-settings }

अपने WhatsApp ऑर्डर का पैसा देखें, जो हिसाब न मिले उसे ठीक करें, और हर बिल पर लगने वाले नियम सेट करें। अंत में आपका गेटवे जुड़ा होगा, चेकआउट नियम और रिफ़ंड लिमिट सेट होंगी, और आपके अकाउंट आपके गेटवे से मेल खाएँगे।

## शुरू करने से पहले { #before-you-start }

- आपका स्टोर सेट हो। देखें [अपना WhatsApp Store सेट करें](set-up-whatsapp-store.md)।
- आपका पेमेंट गेटवे (Razorpay, PayU या Zaakpay) और डिलीवरी पार्टनर **Integrations** → **Payment partners** और **Delivery partners** में जुड़े हों।

## स्टेप { #steps }

### Payments पढ़ें { #read-payments }

1. लेफ़्ट रेल में **Store** खोलें (पिन न हो तो **More** में), फिर **Payments** चुनें। इसमें वे बिल दिखते हैं जो ग्राहक WhatsApp के अंदर चुकाते हैं, और जिस गेटवे से चुकाते हैं।
2. ऊपर पिछले दिनों के **Bills paid**, **Collected** और रिफ़ंड दिखते हैं।
3. **Checkout in WhatsApp** में फ़्लो देखें: पते के बाद ग्राहक **Pay now** या **Cash on delivery** चुनते हैं।
4. गेटवे जोड़ने के लिए **Connect a payment gateway** पर, फिर **Connect gateway** पर क्लिक करें। नए टैब में जोड़ना पूरा करें, फिर **Refresh** पर क्लिक करें।
5. **Create orders in** में वह स्टोर चुनें जिसमें हर पेमेंट वाला या कैश-ऑन-डिलीवरी ऑर्डर बने।

बिल तभी paid मार्क होता है जब Ohanvi Meta से पेमेंट जाँच ले। फ़ेल कोशिश पर बिल खुला रहता है।

### Accounts पढ़ें { #read-accounts }

1. **Store** खोलें, फिर **Accounts** चुनें। WhatsApp में चुकाए गए या कैश ऑन डिलीवरी पर दिए गए ऑर्डर उनके पेमेंट और रिफ़ंड के साथ यहाँ दिखते हैं।
2. **Total sales**, **Money received**, **Paid online**, **Cash collected on delivery**, **Refunds sent** और **Cash to collect now** पढ़ें।
3. कैश में देखें कि आपके कूरियर या डिलीवरी टीम के पास अभी क्या है: **Cash couriers paid in**।
4. रिफ़ंड के लिए **Credit notes** देखें।
5. तारीखें चुनें (एक बार में एक साल या कम), फिर **Download these entries as a CSV file** पर क्लिक करें।

कोई एंट्री कभी बदली या डिलीट नहीं होती: रिफ़ंड या कैंसल ऑर्डर एक नई एंट्री है। Shopify या WooCommerce में बने ऑर्डर का पैसा उसी स्टोर में रहता है।

### Needs attention निपटाएँ { #sort-out-what-needs-attention }

1. **Store** खोलें, फिर **Needs attention** चुनें। इसमें वे ऑर्डर हैं जिनमें पेमेंट, रिफ़ंड या पार्सल का हिसाब नहीं मिलता, हर रात आपके गेटवे से जाँचे हुए।
2. किसी पंक्ति पर, फिर **Open order** पर क्लिक करके जाँचें।
3. उसे ठीक करें: जैसे गेटवे के डैशबोर्ड में किए रिफ़ंड के लिए **Add refund** पर क्लिक करें।
4. **Mark as sorted out** पर क्लिक करें और **What was done** लिखें, जैसे `Refunded ₹700 from the Razorpay dashboard`।

जो आप sorted out मार्क करते हैं, वह किसने किया और क्यों, इसके साथ रखा जाता है। वापस करने के लिए **Put back on the list** पर क्लिक करें। कुछ गलत न हो तो **Everything adds up** दिखता है।

### स्टोर सेटिंग बदलें { #change-store-settings }

**Store** खोलें, फिर **Settings** चुनें। इसमें आपके स्टोर का सेटअप, Ohanvi आपकी ओर से ग्राहकों को जो मैसेज भेजता है, और आपके चेकआउट नियम दिखते हैं।

- **Store setup** — सेटअप स्टेप फिर से खोलें। देखें [अपना WhatsApp Store सेट करें](set-up-whatsapp-store.md)।
- **Connections** — आपका **Online store**, **Payment partners** और **Delivery partner**, जो **Integrations** में जुड़े हैं। **Manage in Integrations** पर क्लिक करें।
- **Delivery and COD rules** — **Delivery charge**, **Free delivery above**, **Cash on delivery** और उसकी फ़ीस, और जिन पिन कोड पर आप डिलीवर करते हैं। उनसे बाहर के ग्राहक से WhatsApp पते के फ़ॉर्म में दूसरा पता माँगा जाता है। **Set rules** पर क्लिक करें, फिर सेव करें।
- **Bills are paid by** — WhatsApp का अपना पेमेंट, या WhatsApp न ले सके तो Razorpay या PayU पेमेंट लिंक।
- **Refund limit** — **A manager refunds alone up to (₹)**। इससे ऊपर, पहले एडमिन रिफ़ंड मंज़ूर करता है। 0 का मतलब हर रिफ़ंड के लिए एडमिन चाहिए।
- **GST invoices** — विक्रेता का कानूनी नाम (GST सर्टिफ़िकेट या PAN के अनुसार), GSTIN, राज्य, **Business address** और इनवॉइस नंबर की शुरुआत जोड़ें। तब हर WhatsApp ऑर्डर को GST इनवॉइस मिलता है।
- **Messages Ohanvi sends for you** — हर स्टोर मैसेज, कब जाता है, और उसका फ़्लो चालू है या नहीं। सब ग्राहक की 24 घंटे वाली WhatsApp विंडो में उनके जवाब के रूप में जाते हैं। किसी को चालू या बंद करने के लिए **Open Flows** पर क्लिक करें।

## समस्या का समाधान { #troubleshooting }

| समस्या | कारण | समाधान |
| --- | --- | --- |
| **Connect WhatsApp first** | कोई WhatsApp नंबर कनेक्ट नहीं है। | अपना नंबर कनेक्ट करें। |
| **Connect [gateway] in Integrations → Payment partners first.** | गेटवे जुड़ा नहीं है। | **Integrations** में जोड़ें, फिर दोबारा सेव करें। |
| **These figures may be old** / **Still adding older orders** | पुराने ऑर्डर अभी जोड़े जा रहे हैं। | कुछ मिनट में रिफ़्रेश करें। |
| Needs attention में **This list may be old** | रात की जाँच अभी नहीं चली। | अगली रात की जाँच का इंतज़ार करें। |
| **Enter the 15-character GSTIN, like 27ABCDE1234F1Z5.** | GSTIN गलत लिखा है। | अपने सर्टिफ़िकेट से दोबारा लिखें। |
| **The refund limit can't be below ₹0.** | रिफ़ंड लिमिट नेगेटिव है। | हर रिफ़ंड एडमिन से मंज़ूर करवाने के लिए 0 रखें। |

## संबंधित गाइड { #related }

- [स्टोर के ऑर्डर संभालें](manage-store-orders.md)
- [फ़्लो से स्टोर के मैसेज ऑटोमेट करें](../flows/store-journeys.md)
- [अपना स्टोर कनेक्ट करें](../settings/connect-your-store.md)
