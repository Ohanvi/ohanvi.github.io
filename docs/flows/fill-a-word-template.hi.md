---
title: Word टेम्प्लेट भरें और उसे PDF में भेजें
description: Flow में Microsoft Word के स्टेप से Word (.docx) टेम्प्लेट और शीट की एक पंक्ति को तैयार दस्तावेज़ या PDF बनाएँ, फिर उसे WhatsApp पर भेजें।
---

# Word टेम्प्लेट भरें और उसे PDF में भेजें { #fill-a-word-template-and-send-it-as-a-pdf }

टेम्प्लेट से कॉन्ट्रैक्ट, कोटेशन या पत्र बनाएँ। टेम्प्लेट Word में एक बार लिखें, जिसमें `{{customer_name}}` जैसी खाली जगहें हों। Flow इन जगहों को शीट की एक पंक्ति से भरता है, नई Word फ़ाइल OneDrive में सेव करता है, उसे PDF बनाता है और WhatsApp पर भेज देता है।

## शुरू करने से पहले { #before-you-start }

- आपके ऑर्गनाइज़ेशन ने अपना Microsoft ऐप सेट कर लिया है और आप साइन इन कर सकते हैं। देखें [अपने Microsoft ऐप से कनेक्ट करें](../settings/use-your-own-microsoft-app.md)।
- टेम्प्लेट OneDrive में सेव की हुई `.docx` फ़ाइल है।
- WhatsApp वाले हिस्से के लिए आपका नंबर कनेक्ट है और आपके पास मंज़ूर किया हुआ टेम्प्लेट मैसेज है, जिसके हेडर में दस्तावेज़ लग सकता है।
- आपकी भूमिका Flow बना और बदल सकती है। देखें [Flow और Flows लिस्ट को समझें](flows-overview-and-list.md)।

## टेम्प्लेट लिखें { #write-the-template }

1. Word में दस्तावेज़ खोलें और हर खाली जगह दोहरे curly brackets में एक नाम की तरह लिखें, जैसे `Dear {{customer_name}}, your order {{order_no}} is ready.`
2. बाद में Flow में यही नाम इस्तेमाल करें। brackets के अंदर के स्पेस नज़रअंदाज़ होते हैं, इसलिए `{{ customer_name }}` वही खाली जगह है।
3. खाली जगहें पैराग्राफ़, तालिका, हेडर और फ़ुटर में काम करती हैं। खाली जगह के अंदर की फ़ॉर्मैटिंग, जैसे एक अक्षर बोल्ड, उसे नहीं तोड़ती।
4. फ़ाइल OneDrive में सेव करें, जैसे `/Templates/Quote.docx`।

!!! note "नाम सरल रखें"
    अक्षर, अंक और `_` इस्तेमाल करें। खाली जगह के नाम में `{` या `}` नहीं हो सकता।

## स्टेप { #steps }

### Flow बनाएँ { #build-the-flow }

1. ऐसा Flow बनाएँ जो Google Sheet में नई पंक्ति जुड़ने पर शुरू हो। देखें [Google Sheet से जवाब दें](answer-from-a-google-sheet.md)। या किसी दूसरे ट्रिगर से शुरू करें जिसमें ग्राहक की जानकारी हो।
2. एक स्टेप जोड़ें: **Apps**, **Microsoft Word**, **Create document from template**। देखें [ऐप स्टेप जोड़ें](add-an-app-step.md)।
3. **1 · Account** में अपना Microsoft अकाउंट चुनें या **Sign in with Microsoft** पर क्लिक करें।
4. स्टेप भरें:

| फ़ील्ड | क्या लिखें |
| --- | --- |
| **Template (.docx)** | OneDrive का पाथ, जैसे `/Templates/Quote.docx`, या OneDrive लिंक। |
| **Placeholder values** | हर खाली जगह के लिए एक लाइन, जैसे `{"customer_name": "{{trigger.Name}}", "order_no": "{{trigger.Order}}"}`। बाईं तरफ़ खाली जगह का नाम है। दाईं तरफ़ उसकी वैल्यू। |
| **Destination folder (optional)** | टेम्प्लेट के पास ही सेव करने के लिए खाली छोड़ें। |
| **New file name** | जैसे `Quote-{{trigger.Order}}.docx`। `.docx` छूट जाए तो अपने आप जुड़ जाता है। |
| **If the name is taken** | **Keep both (rename the new one)**, **Replace the old file** या **Fail the step**। |
| **When a {{key}} is missing** | **Replace with blank**, या **Keep {{key}} as text** ताकि दिखे कि कौन सी खाली जगह नहीं भरी। |

5. **Convert document to PDF** स्टेप जोड़ें। **Word file (.docx)** में नई फ़ाइल का `{{2.value[0].itemRef}}` मैप करें (स्टेप नंबर वही लें जो आपका Flow दिखाता है)। अगर OneDrive में भी एक कॉपी चाहिए, तो **Save PDF back to OneDrive** चालू करें।
6. **WhatsApp template** स्टेप जोड़ें। उसकी हेडर फ़ाइल में PDF स्टेप से `{{3.value[0].fileKey}}` मैप करें। PDF स्टेप एक **fileKey** लौटाता है जिसे टेम्प्लेट अटैच कर सकता है, 40 MB तक।

    [SCREENSHOT: the Create document from template step with Placeholder values filled]

7. Flow पब्लिश करें। देखें [Flow टेस्ट करें और फ़ेल रन ठीक करें](test-and-monitor-flows.md)।

!!! tip "पब्लिश करने से पहले टेस्ट करें"
    Word स्टेप खोलें और **Test this step** पर क्लिक करें। यह सच में OneDrive में फ़ाइल बना देता है, इसलिए पहले **New file name** जाँच लें। देखें [स्टेप टेस्ट करें और सैंपल डेटा पिन करें](test-a-step-and-pin-sample-data.md)।

### स्टेप क्या लौटाता है, यह पढ़ें { #read-what-the-step-returns }

स्टेप फ़ाइल का नाम, उसका पाथ और **placeholdersReplaced** लौटाता है, यानी उसने कितनी खाली जगहें भरीं। अगर यह `0` है, तो आपके टेम्प्लेट की कोई भी खाली जगह **Placeholder values** के किसी नाम से मेल नहीं खाई।

## Word के दूसरे स्टेप { #other-word-steps }

| स्टेप | किसलिए इस्तेमाल करें |
| --- | --- |
| **Create document from text** | बिना टेम्प्लेट के, टेक्स्ट और वैकल्पिक हेडिंग से सादी `.docx` बनाएँ। |
| **Get document text** | `.docx` का टेक्स्ट (पैराग्राफ़, तालिका, हेडर और फ़ुटर) पढ़ें और अगले स्टेप में इस्तेमाल करें। |
| **Convert document to PDF** | OneDrive की किसी भी `.docx` का PDF बनाएँ। |

## सीमाएँ { #limits }

- Word फ़ाइल 40 MB तक हो सकती है। जो फ़ाइल खुलने पर 100 MB से बड़ी हो जाए, वह मना कर दी जाती है।
- सिर्फ़ `.docx` चलती है। पुरानी `.doc` फ़ाइल को पहले `.docx` में सेव करना होगा।
- यह स्टेप दोहराने के लिए सुरक्षित नहीं है: दो बार चलाने पर दो फ़ाइलें बनती हैं, जब तक **If the name is taken** में **Replace the old file** न हो।

## समस्या हल करें { #troubleshooting }

| आपको क्या दिखता है | इसका मतलब | क्या करें |
| --- | --- | --- |
| **Choose the Word template (.docx) from OneDrive or a previous fileKey.** | **Template (.docx)** खाली है। | टेम्प्लेट का OneDrive पाथ लिखें। |
| **Enter the output file name, e.g. Contract.docx.** | **New file name** खाली है। | नई फ़ाइल का नाम लिखें। |
| **Values must be an object mapping placeholder names to text, e.g. {"name": "Asha"}.** | **Placeholder values** `"name": "value"` जोड़ियों की लिस्ट नहीं है। | इसे `{ }` के अंदर JSON में लिखें, हर नाम और वैल्यू के चारों तरफ़ quotes के साथ। |
| **placeholdersReplaced** `0` है। | Word और स्टेप में खाली जगहों के नाम मेल नहीं खाते। | स्पेलिंग और बड़े-छोटे अक्षर जाँचें। **When a {{key}} is missing** को **Keep {{key}} as text** पर रखें, ताकि दिखे कि कौन सी जगहें बची हैं। |
| नई फ़ाइल में कोई खाली जगह `{{name}}` की तरह दिखती है। | उस नाम की कोई वैल्यू नहीं है, और **Keep {{key}} as text** चालू है। | उस नाम को **Placeholder values** में जोड़ें। |
| साइन-इन या एक्सेस का मैसेज। | आपके Microsoft कनेक्शन पर ध्यान देना है। | देखें [कुछ गड़बड़ हो जाए तो](../settings/use-your-own-microsoft-app.md#if-something-goes-wrong)। |

## संबंधित गाइड { #related }

- [Flow में Microsoft 365 ऐप इस्तेमाल करें](use-microsoft-365-apps-in-flows.md)
- [अपने Microsoft ऐप से कनेक्ट करें](../settings/use-your-own-microsoft-app.md)
- [ऐप स्टेप जोड़ें](add-an-app-step.md)
- [वेबहुक से Flow शुरू करें](start-a-flow-from-a-webhook.md)
