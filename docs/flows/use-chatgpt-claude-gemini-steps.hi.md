---
title: फ़्लो में ChatGPT, Claude और Gemini इस्तेमाल करें
description: अपनी API key से फ़्लो में OpenAI, Anthropic Claude या Google Gemini का स्टेप जोड़ें, ताकि जवाब लिखा जाए, इमेज या डॉक्यूमेंट पढ़ा जाए, या इमेज, ऑडियो और वीडियो बने।
---

# फ़्लो में ChatGPT, Claude और Gemini इस्तेमाल करें { #use-chatgpt-claude-and-gemini-in-a-flow }

ऐसा स्टेप जोड़ें जो OpenAI, Anthropic या Google की आपकी अपनी API key से AI मॉडल से पूछे। आख़िर में फ़्लो जवाब लिख सकता है, डॉक्यूमेंट का सार बना सकता है, बिल की फ़ोटो से कुल रकम पढ़ सकता है, या इमेज बना सकता है, और नतीजा अगले स्टेप को दे सकता है।

## शुरू करने से पहले { #before-you-start }

- फ़्लो ऑटोमेशन हो। देखें [ऑटोमेशन फ़्लो बनाएँ](build-automation-flow.md)।
- आपके पास वेंडर की API key है: OpenAI (`sk-…`), Anthropic या Google AI Studio। Ohanvi उसे एन्क्रिप्टेड रखता है। हर कॉल का बिल वेंडर आपके अकाउंट में लगाता है, Ohanvi नहीं।
- आपका रोल फ़्लो में ऐप कनेक्ट कर सकता है। देखें [फ़्लो में ऐप का स्टेप जोड़ें](add-an-app-step.md#connect-an-api-key-app)।
- फ़ाइल पढ़ने वाले स्टेप के लिए: पहले का कोई स्टेप फ़ाइल देता हो, जैसे **Download attachment** या **Download file**। देखें [फ़्लो में PDF पढ़ें](read-a-pdf.md)।

## तीन ऐप { #the-three-apps }

हर वेंडर **Add a step after** पैनल में **Apps** के नीचे एक ऐप है।

| पिकर में ऐप | कौन सी key चाहिए |
| --- | --- |
| **OpenAI** | OpenAI API key |
| **Anthropic Claude** | Anthropic API key |
| **Google Gemini** | Google AI Studio API key |

वेंडर का नाम खोजें, जैसे `openai`, `claude` या `gemini`। [VERIFY: search also finds "chatgpt", "gpt" and "gemini" as keywords]

## किस ऐप में कौन से स्टेप हैं { #which-steps-each-app-has }

| स्टेप | OpenAI | Anthropic Claude | Google Gemini |
| --- | --- | --- | --- |
| **Message a model** | हाँ | हाँ | हाँ |
| **Analyze image** | हाँ | हाँ | हाँ |
| **Analyze document** | | हाँ | हाँ |
| **Analyze audio** | | | हाँ |
| **Analyze video** | | | हाँ |
| **Transcribe a recording** | हाँ | | हाँ |
| **Translate a recording** | हाँ | | |
| **Generate image** और **Edit an image** | हाँ | | हाँ |
| **Generate audio** | हाँ | | |
| **Generate video** और **Download a video** | हाँ | | हाँ |
| **Classify text for violations** | हाँ | | |
| **Generate a prompt**, **Improve a prompt**, **Templatize a prompt** | | हाँ | |
| **Upload a file** और **Delete a file** | हाँ | हाँ | |
| **Upload a media file** | | | हाँ |
| **Create a File Search store**, **Upload a file to a File Search store**, **Delete a File Search store** | | | हाँ |
| **Create a conversation**, **Update a conversation**, **Remove a conversation** | हाँ | | |

[VERIFY: Gemini has Analyze document and Analyze audio, and Anthropic has no Transcribe. Check against the picker on UAT.]

## स्टेप { #steps }

### अपनी API key कनेक्ट करें { #connect-your-api-key }

1. किसी स्टेप के बाद **+** पर क्लिक करें, **Apps** तक स्क्रॉल करें और **OpenAI**, **Anthropic Claude** या **Google Gemini** खोलें। कोई स्टेप चुनें, जैसे **Message a model**।
2. स्टेप पैनल में अकाउंट की लिस्ट खोलें और नया कनेक्शन जोड़ने के लिए क्लिक करें। ऐप के नाम वाली **Connect** विंडो खुलती है।
3. **Label** रखें या बदलें। वह ऐप के लिए अनोखा होना चाहिए।
4. अपनी **API key** चिपकाएँ। वेंडर के API keys वाले पेज पर वह दिखती है।
5. **Connect** पर क्लिक करें।

आपके वर्कस्पेस के दूसरे फ़्लो वही कनेक्शन इस्तेमाल कर सकते हैं। देखें [फ़्लो में ऐप का स्टेप जोड़ें](add-an-app-step.md#connect-an-api-key-app)।

### Message a model से जवाब लिखें { #write-a-reply-with-message-a-model }

1. जो ऐप आपने कनेक्ट किया उससे **Message a model** जोड़ें।
2. **Model** में अपनी key के काम आने वाली लिस्ट से मॉडल चुनें, या कोई और मॉडल ID लिखें जो आपकी key इस्तेमाल कर सके।
3. **System prompt** भरा रखें। वह भूमिका और लहजा तय करता है। कुछ वेंडर ख़ाली prompt नहीं मानते। डिफ़ॉल्ट `You are a helpful assistant.` है।
4. **Prompt** में लिखें कि क्या पूछना है। पिछले स्टेप की वैल्यू जोड़ने के लिए ब्रेसेस वाला आइकन इस्तेमाल करें, जैसे `Reply to this customer in 2 lines: {{trigger.text}}`। यह फ़ील्ड ज़रूरी है।
5. वैकल्पिक: **Temperature** तय करें। 0 स्थिर, दोहराने लायक़ जवाब देता है। 2 सबसे ज़्यादा बदलते जवाब देता है। डिफ़ॉल्ट 1 है।
6. वैकल्पिक: **Max reply tokens** तय करें, यानी मॉडल जितना लंबा जवाब लिख सकता है। लगभग 0.75 शब्द प्रति टोकन। डिफ़ॉल्ट 1024 है।
7. एक असली जवाब देखने के लिए **Test** पर क्लिक करें।

    [SCREENSHOT: the Message a model step with Model, System prompt and Prompt filled in]

स्टेप अगले स्टेप को देता है:

| आउटपुट | उसमें क्या है |
| --- | --- |
| `{{N.value[0].text}}` | मॉडल का जवाब |
| `{{N.value[0].model}}` | जिस मॉडल ने जवाब दिया |
| `{{N.value[0].finishReason}}` | क्यों रुका, जैसे `stop` |
| `{{N.value[0].inputTokens}}` और `{{N.value[0].outputTokens}}` | कॉल में लगे टोकन |

`N` उस स्टेप का अपने पाथ में नंबर है। वह कार्ड के नंबर से अलग हो सकता है। वैल्यू ब्रेसेस वाले आइकन से चुनें।

### इमेज, डॉक्यूमेंट या ऑडियो पढ़ें { #read-an-image-a-document-or-audio }

1. जिस वेंडर में हो उससे **Analyze image**, **Analyze document** या **Analyze audio** जोड़ें।
2. **File** में फ़ाइल देने वाले पिछले स्टेप का `fileKey` चुनें, जैसे `{{1.value[0].fileKey}}`।
3. **File type (optional)** ख़ाली रखें। स्टेप ख़ुद पता लगा लेता है। स्टेप न लगा सके तभी लिखें, जैसे `application/pdf`।
4. **Prompt** में लिखें क्या पढ़ना है, जैसे `Give the invoice total as a number only.`
5. **Model**, **System prompt**, **Temperature** और **Max reply tokens** वैसे ही भरें जैसे **Message a model** में।

जवाब `{{N.value[0].text}}` में आता है। उसमें से कई वैल्यू अलग फ़ील्ड में निकालनी हों, तो उसके बाद **Extract from text** जोड़ें, या मॉडल से JSON माँगें और **Code** स्टेप से पढ़ें। देखें [Code स्टेप में Python चलाएँ](run-python-in-a-code-step.md)।

### इमेज, ऑडियो या वीडियो बनाएँ { #make-an-image-audio-or-video }

1. **OpenAI** या **Google Gemini** से **Generate image**, **Generate audio** या **Generate video** जोड़ें।
2. स्टेप जो फ़ील्ड दिखाता है उन्हें भरें:
    - **Generate image**: **Model**, **Prompt**, और OpenAI के लिए **Size** और **Quality (gpt-image only)**।
    - **Generate audio** (OpenAI): **Text to read**, **Voice** और **Format**।
    - **Generate video** (OpenAI): **Prompt**, **Size** और **Length (seconds)**।
3. नतीजा एक फ़ाइल है। उसे अगले स्टेप में डालें, जैसे WhatsApp टेम्प्लेट के हेडर में। देखें [Drive की फ़ाइलें WhatsApp पर भेजें](send-drive-files-on-whatsapp.md#choose-the-whatsapp-template)।

| आउटपुट | उसमें क्या है |
| --- | --- |
| `{{N.value[0].fileKey}}` और `{{N.value[0].fileName}}` | फ़ाइल, अगले स्टेप में भेजने के लिए तैयार |
| `{{N.value[0].mimeType}}` और `{{N.value[0].size}}` | उसका प्रकार और साइज़ |
| `{{N.value[0].url}}` | फ़ाइल का लिंक |

वीडियो बनने में समय लगता है। तैयार होने पर **Download a video** उसे **Video ID** से लाता है। [VERIFY: Generate video waits for the video, or gives a Video ID to download later]

### रिकॉर्डिंग को टेक्स्ट बनाएँ { #turn-a-recording-into-text }

1. **Transcribe a recording** जोड़ें। **Audio (staged key)** में पिछले स्टेप का `fileKey` चुनें, या **Audio link** में लिंक चिपकाएँ।
2. वैकल्पिक: **Language (optional)** चुनें, और **Hint (optional)** में वे नाम लिखें जो रिकॉर्डिंग में आते हैं।
3. टेक्स्ट `{{N.value[0].text}}` में आता है।

**Translate a recording** भी वैसे ही काम करता है और टेक्स्ट अंग्रेज़ी में देता है।

## समस्या समाधान { #troubleshooting }

| समस्या | कारण | समाधान |
| --- | --- | --- |
| स्टेप अनुमति के एरर से रुकता है | key ग़लत है, एक्सपायर हो गई है, या उसमें क्रेडिट नहीं है। | कनेक्शन खोलकर नई key चिपकाएँ, और वेंडर का बिलिंग पेज देखें। |
| **Model** ख़ाली है | लिस्ट लोड नहीं हुई, या आपकी key को कोई मॉडल नहीं दिखता। | कोई मॉडल ID लिखें जो आपकी key इस्तेमाल कर सके। |
| जवाब बीच में कट जाता है | **Max reply tokens** बहुत कम है। | उसे बढ़ाएँ। |
| बड़ी या दूसरे प्रकार की फ़ाइल पर स्टेप फ़ेल होता है | वेंडर फ़ाइल नहीं मानता। | छोटी फ़ाइल इस्तेमाल करें, या वह प्रकार जो वेंडर की लिस्ट में हो। |
| मॉडल हर बार दूसरी भाषा या शैली में जवाब देता है | **Temperature** ज़्यादा है, या **System prompt** ख़ाली है। | **Temperature** घटाएँ और साफ़ **System prompt** रखें। |
| वेंडर से मना करने या रेट-लिमिट का मैसेज | आपकी key पर वेंडर की अपनी सीमा। | रुकें, या वेंडर के कंसोल में सीमा बढ़ाएँ। जहाँ वेंडर कहता है कि दोबारा कोशिश सुरक्षित है, वहाँ रन अपने आप दोबारा कोशिश करता है। |

## संबंधित { #related }

- [फ़्लो में ऐप का स्टेप जोड़ें](add-an-app-step.md)
- [Code स्टेप में Python चलाएँ](run-python-in-a-code-step.md)
- [फ़्लो में PDF पढ़ें](read-a-pdf.md)
