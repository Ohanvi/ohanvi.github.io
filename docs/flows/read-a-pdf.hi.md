---
title: फ़्लो में PDF पढ़ें
description: Read PDF स्टेप से PDF में से पार्टी का नाम, फ़ोन, इनवॉइस नंबर, तारीख़ और रकम निकालें, या सैंपल PDF से अपना टेम्प्लेट सेव करें।
---

# फ़्लो में PDF पढ़ें { #read-a-pdf-in-a-flow }

PDF देने वाले स्टेप के बाद **Read PDF** स्टेप जोड़ें, जैसे मेल का अटैचमेंट या Drive की फ़ाइल। आख़िर में अगले स्टेप को फ़ाइल से नाम वाली वैल्यू मिलती हैं, जैसे मैसेज भेजने का फ़ोन और टेक्स्ट में लगाने वाला इनवॉइस नंबर।

## शुरू करने से पहले { #before-you-start }

- फ़्लो ऑटोमेशन हो। देखें [ऑटोमेशन फ़्लो बनाएँ](build-automation-flow.md)।
- पहले का कोई स्टेप PDF को फ़ाइल की तरह देता हो, जैसे Gmail का **Download attachment** या Google Drive का **Download file**। देखें [मेल के बिल WhatsApp पर भेजें](send-gmail-bills-on-whatsapp.md)।
- PDF 10 MB या उससे छोटा हो।
- अपना लेआउट पढ़वाने के लिए: उसका सैंपल PDF, आपके कंप्यूटर पर सेव।

## स्टेप PDF कैसे पढ़ता है { #how-the-step-reads-a-pdf }

- **Read PDF** बिल्ट-इन **Formatter** ऐप का हिस्सा है। इसे अकाउंट नहीं चाहिए।
- यह टाइप किया हुआ PDF भी पढ़ता है और स्कैन किया हुआ भी। स्कैन के लिए OCR चलता है और `scanned` की वैल्यू `true` होती है। OCR कोई भी अंक ग़लत पढ़ सकता है, फ़ोन नंबर भी। शुरू के रन असली फ़ाइल से मिलाकर देखें।
- यह हर वैल्यू एक नियम से ढूँढता है। नियम `Party Mobile No :` जैसे लेबल को पेज के बाएँ हिस्से, दाएँ हिस्से या पूरे पेज में ढूँढता है और उसके बाद का टेक्स्ट रखता है।
- यह PDF का पूरा टेक्स्ट अगले स्टेप को कभी नहीं देता। इनवॉइस में बैंक और टैक्स की जानकारी होती है।
- हर पेज जाँचा जाता है। एक ही फ़ील्ड के लिए 2 पेज अलग वैल्यू दें, तो फ़ाइल में एक से ज़्यादा इनवॉइस हो सकते हैं। फ़ील्ड ख़ाली रहता है, ताकि फ़ाइल ग़लत पार्टी को न जाए।
- फ़ोन तभी माना जाता है जब फ़ाइल में ठीक एक मोबाइल नंबर हो। 10 अंक का नंबर आगे **Default country code** लेता है।

## स्टेप { #steps }

### स्टेप जोड़ें { #add-the-step }

1. बिल्डर में फ़्लो खोलें। PDF देने वाले स्टेप के बाद **+** पर क्लिक करें। **Add a step after** पैनल खुलता है।
2. **Apps** तक स्क्रॉल करें और **Formatter** पर क्लिक करें। **Read PDF** पर क्लिक करें। स्टेप कैनवास पर आता है और उसका **Step** पैनल खुलता है।
3. **PDF file** में ब्रेसेस वाले आइकन पर क्लिक करें और पिछले स्टेप की file key चुनें, जैसे `{{1.value[0].fileKey}}`। यह फ़ील्ड ज़रूरी है।
4. **Template** में चुनें कि फ़ाइल कैसे पढ़ी जाए। अगले हिस्से देखें।
5. असली फ़ाइल पर स्टेप चलाने के लिए **Test** पर क्लिक करें। [VERIFY: Test button label and that Read PDF can be tested with a pinned file]

    [SCREENSHOT: the Read PDF step panel with PDF file, Template and Must find]

### BUSY GST इनवॉइस पढ़ें { #read-a-busy-gst-invoice }

1. **Template** में **BUSY GST Invoice** रहने दें। यही डिफ़ॉल्ट है।
2. **Must find** को `name,phone` रहने दें। नाम या फ़ोन न मिले तो स्टेप फ़ेल होता है।
3. **Default country code** को `91` रहने दें, या अपने अंक लिखें।

टेम्प्लेट ये फ़ील्ड पढ़ता है:

| फ़ील्ड | कहाँ से पढ़ता है | कौन सा लेबल ढूँढता है |
| --- | --- | --- |
| `name` | बायाँ हिस्सा | `Party Details :` के नीचे की लाइन |
| `phone` | बायाँ हिस्सा | `Party Mobile No :` |
| `invoiceNo` | दायाँ हिस्सा | `Invoice No.` |
| `date` | दायाँ हिस्सा | `Dated :`, जैसे `05-12-2026` |
| `amount` | पूरा पेज | `Grand Total` के बाद की रकम, जैसे `12,500.00` |

सिर्फ़ लेबल वाली लाइन पढ़ी जाती है। ख़ाली वैल्यू कभी अगली लाइन का टेक्स्ट नहीं लेती।

### अपना फ़ील्ड जोड़ें या बदलें { #add-or-change-a-field-of-your-own }

1. **Fields** के नीचे **Add field** पर क्लिक करें। **Output field** और **Regex pattern** वाली एक पंक्ति आती है।
2. **Output field** में वह नाम लिखें जो अगले स्टेप इस्तेमाल करेंगे, जैसे `gstin`।
3. **Regex pattern** में पैटर्न लिखें। (ब्रैकेट) वाला हिस्सा रखा जाता है। जैसे `GSTIN[ \t]*:[ \t]*(\w+)`।
4. टेम्प्लेट का कोई फ़ील्ड बदलने के लिए पंक्ति को वही नाम दें। आपका नियम टेम्प्लेट के नियम की जगह ले लेता है।
5. सिर्फ़ अपने फ़ील्ड पढ़ाने के लिए **Template** में **Custom** चुनें। Custom स्टेप में कम से कम एक फ़ील्ड चाहिए।

### सैंपल PDF से टेम्प्लेट सेव करें { #save-a-template-from-a-sample-pdf }

जब आपके बिल BUSY इनवॉइस जैसे न दिखें तब यह इस्तेमाल करें। टेम्प्लेट एक बार सेव करें, फिर हर फ़्लो उसे चुन सकता है।

1. स्टेप में **Template** खोलें और **+ Upload sample PDF** चुनें। अपने कंप्यूटर से PDF चुनें।
2. **New PDF template** विंडो खुलती है, जिसमें पहले पेज पर मिली वैल्यू होती हैं। हर `Label : value` जोड़ी बग़ल में वैल्यू के साथ दिखती है।
3. **Template name** में नाम लिखें, जैसे `Sharma Traders bill`।
4. पढ़ने वाली हर वैल्यू पर टिक करें। **Field name** में उसका नाम दें। ग्राहक के नंबर वाले फ़ील्ड का नाम `phone` रखें, अगर आगे का कोई स्टेप उसे WhatsApp भेजता है।
5. **Save template** पर क्लिक करें। अब स्टेप के **Template** में टेम्प्लेट दिखता है।

    [SCREENSHOT: the New PDF template window with 3 ticked values and their field names]

ध्यान रखें:

- Ohanvi सिर्फ़ `Label : value` की शक्ल की वैल्यू दिखाता है, उसी लाइन में या वैल्यू अगली लाइन में। टेबल के अंदर का टोटल इस शक्ल में नहीं होता। उसके लिए **Custom** स्टेप की **Fields** पंक्ति इस्तेमाल करें।
- सैंपल स्कैन हो तो विंडो चेतावनी देती है: **This PDF is a scan, so numbers are read by OCR and sent as read. Check them against the original.**
- सैंपल PDF सेव नहीं होता।
- आपके वर्कस्पेस में हर टेम्प्लेट का अपना नाम होता है। दो चालू टेम्प्लेट एक नाम नहीं रख सकते।

### टेम्प्लेट एडिट करें { #edit-a-template }

1. स्टेप में **Template** में टेम्प्लेट चुनें, फिर **Edit template** पर क्लिक करें।
2. नाम या टिक की हुई वैल्यू बदलें। विंडो कहती है **Every flow that uses this template changes with it.**
3. **Save template** पर क्लिक करें।

बदलाव तुरंत लागू होता है। फ़्लो दोबारा पब्लिश नहीं करने पड़ते।

!!! warning "सेव किया टेम्प्लेट स्टेप की Fields की जगह ले लेता है"
    [VERIFY: with a saved template chosen, the step's own **Fields** rows are not used. Only the template's fields are read.]

## स्टेप अगले स्टेप को क्या देता है { #what-the-step-gives-later-steps }

`N` उस स्टेप का अपने पाथ में नंबर है, और वह कार्ड के नंबर से अलग हो सकता है। वैल्यू ब्रेसेस वाले आइकन से चुनें। Formatter स्टेप नतीजा `{{N.value[0].…}}` की शक्ल में रखता है।

| आउटपुट | उसमें क्या है |
| --- | --- |
| `{{N.value[0].name}}`, `{{N.value[0].phone}}`, `{{N.value[0].invoiceNo}}`, `{{N.value[0].date}}`, `{{N.value[0].amount}}` | BUSY GST Invoice के फ़ील्ड। सेव किया टेम्प्लेट अपने फ़ील्ड नाम देता है। |
| `{{N.value[0].missing}}` | जो फ़ील्ड स्टेप को नहीं मिले |
| `{{N.value[0].pages}}` | कितने पेज पढ़े गए |
| `{{N.value[0].scanned}}` | कोई भी पेज OCR से पढ़ा गया हो तो `true` |
| `{{N.value[0].fileKey}}`, `{{N.value[0].fileName}}`, `{{N.value[0].mimeType}}` | वही फ़ाइल, ताकि WhatsApp टेम्प्लेट स्टेप उसे अटैच कर सके |

फ़ोन देश के कोड के साथ अंकों में आता है, जैसे `919000000001`।

## समस्या समाधान { #troubleshooting }

| समस्या | कारण | समाधान |
| --- | --- | --- |
| **Map 'PDF file' to the fileKey of an earlier step, such as Download attachment.** | **PDF file** ख़ाली है, या उसमें सेव की गई फ़ाइल के अलावा कुछ और है। | फ़ाइल डाउनलोड करने वाले स्टेप का `fileKey` आउटपुट चुनें। |
| **Could not find phone in 'Invoice-1042.pdf'.** और साथ में **It must be one mobile number, written where the template looks.** | फ़ाइल में फ़ोन नहीं है, फ़ील्ड में 2 नंबर हैं, या ऐसा लेआउट है जो टेम्प्लेट नहीं पढ़ता। | फ़ाइल जाँचें। दूसरे लेआउट के लिए उसके सैंपल से टेम्प्लेट सेव करें। |
| **The pages show different values, so the file may hold more than one invoice.** | फ़ाइल के 2 पेज **Must find** वाले फ़ील्ड की अलग वैल्यू देते हैं। | फ़ाइल बाँटें, ताकि हर इनवॉइस अलग PDF हो। |
| **The PDF is larger than 10 MB.** | फ़ाइल सीमा से बड़ी है। | छोटी फ़ाइल भेजें। |
| **The file is empty or no longer available.** | सेव की हुई फ़ाइल हट गई है या उसमें कुछ नहीं है। | फ़ाइल डाउनलोड करने वाले स्टेप से फ़्लो दोबारा चलाएँ। |
| **The template chosen for this step no longer exists. Choose another one.** या **The template '…' was deleted. Choose another one.** | सेव किया हुआ टेम्प्लेट डिलीट हो गया। | **Template** में दूसरा टेम्प्लेट चुनें, फिर पब्लिश करें। |
| **No "Label : value" pairs found in this PDF. Try a clearer copy.** | सैंपल में कोई लेबल कोलन के साथ नहीं है, या वह पढ़ने लायक़ साफ़ नहीं है। | ज़्यादा साफ़ सैंपल अपलोड करें, या **Custom** स्टेप में अपनी **Fields** इस्तेमाल करें। |
| **The PDF reader could not be reached. It will be retried.** या **The PDF reader is busy (429). It will be retried.** | पढ़ने वाली सर्विस कुछ देर के लिए व्यस्त है। | इंतज़ार करें। रन अपने आप दोबारा कोशिश करता है। |

## संबंधित { #related }

- [ऑटोमेशन फ़्लो बनाएँ](build-automation-flow.md)
- [मेल के बिल WhatsApp पर भेजें](send-gmail-bills-on-whatsapp.md)
- [Drive की फ़ाइलें WhatsApp पर भेजें](send-drive-files-on-whatsapp.md)
- [CSV पार्स करें, CSV बनाएँ और JSON फ़्लैटन करें](parse-csv-build-csv-and-flatten-json.md)
