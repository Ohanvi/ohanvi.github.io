---
title: WhatsApp tasks सेट करें
description: वह WhatsApp नंबर चुनें जिस पर स्टाफ़ लिखता है, स्टाफ़ जोड़ें, टास्क के मैसेज टेम्पलेट मंज़ूर करवाएँ, और तय करें कि स्टाफ़ को फ़्लो जवाब दें या नहीं।
---

# WhatsApp tasks सेट करें { #set-up-whatsapp-tasks }

एक WhatsApp नंबर को Tasks से जोड़ें, ताकि आपका स्टाफ़ उस पर चैट करके अपने टास्क पा सके, शुरू कर सके और पूरे कर सके। आख़िर में, आपकी लिस्ट के स्टाफ़ को नए टास्क WhatsApp पर मिलते हैं, और उनके जवाब **WhatsApp Tasks** बोर्ड को अपडेट करते हैं।

## शुरू करने से पहले { #before-you-start }

- आप अकाउंट के मालिक, Super Admin या System Admin हैं। बाकी सबको सेटिंग सिर्फ़ पढ़ने के लिए दिखती हैं, साथ में **Only a Super Admin or System Admin can change these settings.** लिखा होता है।
- आपका रोल WhatsApp tasks खोल सकता है। ऐसा न हो, तो **WhatsApp tasks** की रो नहीं दिखती। देखें [टीम मेंबर, रोल और अनुमतियाँ संभालें](../settings/roles-and-permissions.md)।
- एक WhatsApp नंबर जुड़ा है। देखें [अपना WhatsApp नंबर जोड़ें](../whatsapp/connect-whatsapp-number.md)।
- आपको स्टाफ़ के हर व्यक्ति का WhatsApp नंबर पता है। आप उन्हें **Settings → App User** में जोड़ते हैं। देखें [स्टाफ़ जोड़ें](../hr/add-staff.md)।

## तय करें कि स्टाफ़ के मैसेज कहाँ आएँ { #choose-how-staff-messages-arrive }

स्टाफ़ Tasks तक 2 तरीक़ों से पहुँच सकता है। आप **More settings → Number options** में इनमें से एक चुनते हैं।

| विकल्प | यह कैसे काम करता है | इसे कब चुनें |
| --- | --- | --- |
| **Use a separate number only for staff** | स्टाफ़ ऐसे नंबर पर लिखता है जो सिर्फ़ टास्क के लिए है। बने-बनाए टास्क फ़्लो हर मैसेज पढ़कर जवाब देते हैं। सेटअप यहीं से शुरू होता है। | आपके पास एक ख़ाली नंबर है। |
| **Staff message this number** | स्टाफ़ आपके आम बिज़नेस नंबर पर लिखता है। Tasks आपकी स्टाफ़ लिस्ट के लोगों को जवाब देता है। बाकी सबको आपका चैटबॉट मिलता रहता है। | आप ग्राहकों और स्टाफ़ के लिए एक ही नंबर चाहते हैं। |

सीधे शब्दों में फ़र्क:

- **अलग नंबर:** उस पर आया हर मैसेज टास्क कमांड माना जाता है, इसलिए ग्राहक उसे इस्तेमाल न करें। नंबर पर **Automation flows only** सेट होना चाहिए। टास्क फ़्लो एक बार पब्लिश करने होते हैं, और आप उन्हें किसी भी दूसरे फ़्लो की तरह बदल सकते हैं। स्टाफ़ लिस्ट से बाहर के व्यक्ति को एक छोटा जवाब जाता है, दिन में ज़्यादा से ज़्यादा एक बार।
- **आपका बिज़नेस नंबर:** ग्राहक और स्टाफ़ एक ही नंबर इस्तेमाल करते हैं। **Staff messages through flows** बंद हो तो Tasks ख़ुद स्टाफ़ को जवाब देता है, उस एडमिन के लॉगिन से जिसने इसे चालू किया। चालू हो, जो डिफ़ॉल्ट है, तो फ़्लो जवाब देते हैं, जैसा अगले हिस्से में है। अगर वह एडमिन बंद कर दिया जाए, तो जवाब तब तक रुके रहते हैं जब तक कोई दूसरा एडमिन **Use my login** पर क्लिक न करे।

### बिज़नेस नंबर पर फ़्लो से स्टाफ़ को जवाब दिलवाएँ { #let-flows-answer-staff-on-your-business-number }

बिज़नेस नंबर पर आप यही बने-बनाए फ़्लो से स्टाफ़ को जवाब दिलवा सकते हैं। स्टाफ़ को वही जवाब मिलते हैं, और आप हर स्टेप **Flows** में देख और बदल सकते हैं। आपके अपने कमांड के लिए भी यह ज़रूरी है। देखें [अपना कमांड बनाएँ](set-your-own-command-words.md#make-your-own-command)।

1. **Settings → Features** खोलें और देखें कि **Staff messages through flows** चालू है। जब तक किसी एडमिन ने बंद न किया हो, यह चालू रहता है। **Features** पेज के लिए देखें [AI फ़ीचर चालू या बंद करें](../settings/turn-ai-features-on-or-off.md#open-features)।
2. **WhatsApp tasks → Settings** पर लौटें, **More settings → Number options** खोलें और **Repair setup** पर क्लिक करें। Ohanvi आपके बिज़नेस नंबर के लिए टास्क फ़्लो के ड्राफ़्ट बनाता है।
3. **Flows** खोलें, फिर हर **WhatsApp tasks: …** फ़्लो जाँचकर पब्लिश करें।

फ़्लो तभी जवाब देते हैं जब उस नंबर पर **WhatsApp tasks: staff assistant** लाइव हो। टास्क की सूचना, रिमाइंडर और रिपोर्ट अपने फ़्लो के लाइव रहने पर उसी से जाती हैं। अगर कोई फ़्लो रुका है या अभी ड्राफ़्ट है, तो वह मैसेज Tasks ख़ुद भेजता है। वापस जाने के लिए **Staff messages through flows** बंद करें।

[VERIFY: switching to **Staff message this number** pauses **WhatsApp tasks: staff assistant**. With **Staff messages through flows** on, check whether you must publish or resume it again after the switch]

दोनों तरीक़ों में, जिसने पिछले 24 घंटे में नहीं लिखा, उसे टास्क के मैसेज मंज़ूर WhatsApp टेम्पलेट के रूप में जाते हैं। देखें [24 घंटे की विंडो और टेम्पलेट](whatsapp-task-reminders-and-summary.md#the-24-hour-window-and-templates)।

## स्टेप { #steps }

### सेटिंग खोलें { #open-the-settings }

1. बाएँ पैनल में **Task** के नीचे **WhatsApp tasks** पर क्लिक करें। **WhatsApp tasks** पेज **Today**, **Analytics**, **Recurring** और **Settings** टैब के साथ खुलता है।
2. **Settings** पर क्लिक करें। सबसे ऊपर एक स्टेटस कार्ड है। उसकी पहली लाइन, जैसे, **Needs action · 2 of 5 ready** या **Working · 5 of 5 ready** होती है।
3. हर जाँच और उसका बटन देखने के लिए **Details** पर क्लिक करें। कुछ करना बाकी हो, तो कार्ड अपने-आप खुल जाता है।

इस टैब का हर फ़ील्ड अपने-आप सेव होता है। ऊपर की बार में पहले **Saving…**, फिर **Saved** दिखता है।

### सेटअप चलाएँ { #run-setup }

1. स्टेटस कार्ड पर **Pick the WhatsApp number your staff will message** के बगल में **Set up** पर क्लिक करें। **Set up WhatsApp tasks** विंडो खुलती है।
2. **Staff WhatsApp number** में नंबर चुनें।
3. **Set up** पर क्लिक करें। Ohanvi टास्क असिस्टेंट, **WhatsApp Tasks** बोर्ड और मैसेज टेम्पलेट बनाता है। मैसेज आता है: **WhatsApp tasks are set up. Finish under More settings → Number options.**

    [SCREENSHOT: Set up WhatsApp tasks विंडो, जिसमें Staff WhatsApp number की लिस्ट खुली हो]

अगर आप बिज़नेस नंबर इस्तेमाल करना चाहते हैं, तब भी पहले सेटअप चलाएँ। तब तक **Staff message this number** पर **Set up WhatsApp tasks first.** लिखा रहता है और वह नहीं चुना जा सकता। [VERIFY: which number to pick in the setup window when the team will switch to the business number right after]

### अलग स्टाफ़ नंबर का सेटअप पूरा करें { #finish-a-separate-staff-number }

1. **WhatsApp → Configuration** खोलें, स्टाफ़ नंबर खोलें और **Who answers** में **Automation flows only** चुनें। ऐसा होने तक स्टेटस कार्ड पर **Staff messages don't reach Tasks yet** दिखता है।
2. **Settings** टैब पर लौटें और **More settings** खोलें। **Number options** की रो खोलें।
3. **Task automations** के नीचे **Publish all** पर क्लिक करें। ब्रैकेट की गिनती बताती है कि कितने फ़्लो अभी पब्लिश नहीं हुए, जैसे **Publish all (6)**। मैसेज आता है: **Published 6 task automations**।
4. जाँचें कि हर फ़्लो पर **Live** लिखा है।

सेटअप ये फ़्लो बनाता है:

| फ़्लो | यह क्या भेजता है |
| --- | --- |
| **WhatsApp tasks: staff assistant** | स्टाफ़ के हर मैसेज का जवाब: कमांड, बटन, फ़ोटो, हाज़िरी के शब्द और आम टेक्स्ट। |
| **WhatsApp tasks: reminders** | टास्क की तय तारीख़ से पहले के रिमाइंडर, फ़ॉलो-अप और सुबह की लिस्ट। |
| **WhatsApp tasks: daily summary for owners** | शाम की रिपोर्ट, हाज़िरी चालू हो तो उसके साथ। |
| **WhatsApp tasks: tell the assignee** | नए टास्क का कार्ड, **Begin** और **Done** बटन के साथ। |
| **WhatsApp tasks: tell the creator when it's done** | टास्क देने वाले को सूचना। |
| **WhatsApp tasks: change notice** | टास्क बदलने पर जिसे टास्क मिला है, उसे सूचना। |

WhatsApp पर हाज़िरी चालू हो, तो सेटअप **WhatsApp attendance: check-in reminder** भी जोड़ता है। देखें [WhatsApp पर हाज़िरी लगाएँ](../hr/whatsapp-attendance.md)।

अगर आप बाद में कोई फ़्लो बदलते हैं, तो उस पर **Changes waiting** दिखता है। जब तक आप फिर से पब्लिश न करें, लाइव वर्ज़न चलता रहता है। फ़्लो खोलने के लिए **Open Automations** पर क्लिक करें। देखें [फ़्लो में Tasks और HR के स्टेप इस्तेमाल करें](../flows/use-tasks-and-hr-steps-in-flows.md)।

!!! warning "सेटअप दोबारा चलाने पर"
    जब तक **WhatsApp tasks: staff assistant** ड्राफ़्ट है, सेटअप उसे दोबारा लिख देता है। अगर वह लाइव है, तो सेटअप एक नया ड्राफ़्ट वर्ज़न जोड़ता है, और लाइव वर्ज़न चलता रहता है। उस ड्राफ़्ट को पब्लिश करने से पहले जाँचें, वरना फ़्लो में आपके अपने बदलाव हट जाएँगे।

### या अपने बिज़नेस नंबर पर जाएँ { #or-switch-to-your-business-number }

1. **More settings → Number options** खोलें।
2. **Staff message this number** पर क्लिक करें।
3. **Business number staff write to** में नंबर चुनें। **Automation flows only** वाले नंबर इसमें नहीं आते।
4. पुष्टि **Staff message …?** पढ़ें और **Switch** पर क्लिक करें। टास्क टेम्पलेट इस नंबर के लिए फिर से Meta को भेजे जाते हैं।
5. **Replies use …'s login** लाइन जाँचें। अगर उसमें किसी ऐसे व्यक्ति का नाम है जो जा चुका है, तो **Use my login** पर क्लिक करें।

वापस जाने के लिए **Use a separate number only for staff** पर क्लिक करें। **Pick the separate staff number** में नंबर चुनें, **Next** पर क्लिक करें, फिर **Switch** पर। जब तक अलग नंबर के फ़्लो लाइव न हों, वहाँ स्टाफ़ को कोई जवाब नहीं मिलता।

### स्टाफ़ जोड़ें { #add-staff }

1. **Staff on WhatsApp** कार्ड में **Add staff** पर क्लिक करें। **Settings → App User** खुलता है। हर व्यक्ति को उसके WhatsApp नंबर के साथ जोड़ें। देखें [स्टाफ़ जोड़ें](../hr/add-staff.md)।
2. **Settings** पर लौटें। हर व्यक्ति अपने नंबर के साथ **Staff on WhatsApp** के नीचे दिखता है। जिन्होंने अभी तक नहीं लिखा, उन पर **Waiting for hi** लिखा होता है और वे सबसे ऊपर होते हैं।
3. किसी व्यक्ति की टास्क सेटिंग खोलने के लिए उसकी रो पर क्लिक करें। हर बदलाव अपने-आप सेव होता है।
    - **Other names**: मैसेज में दूसरे उन्हें क्या बुलाते हैं, जैसे "Ravi ji"। हर नाम के बाद Enter दबाएँ।
    - **Reply language**: **Org default** चुनने पर **Daily messages** वाली भाषा इस्तेमाल होती है।
    - **Admin**: टीम की लिस्ट देख सकता है और किसी का भी टास्क रद्द कर सकता है।
    - **Gets the evening report**: टीम की शाम की रिपोर्ट पाता है।
4. हर व्यक्ति से कहें कि नंबर पर एक बार `hi` भेजे। फिर उसकी रो पर **Active** दिखता है।

    [SCREENSHOT: Staff on WhatsApp कार्ड, जिसमें Admin, Manager और Evening report बैज हों और एक रो खुली हो]

जब HR में कोई किसी व्यक्ति को रिपोर्ट करता है, तो उस व्यक्ति पर **Manager** दिखता है। मैनेजर अपने नीचे के लोगों के लिए टीम कमांड इस्तेमाल कर सकते हैं। ज़्यादा स्टाफ़ हो, तो **Search staff** या **Show … more staff** इस्तेमाल करें।

**WhatsApp Tasks** बोर्ड इसी लिस्ट के हिसाब से चलता है। जो लोग बंद कर दिए जाते हैं या जिनका WhatsApp नंबर हट जाता है, वे बोर्ड के मेंबर और असाइनी चुनने की लिस्ट से हट जाते हैं। उन्हें पहले दिए गए टास्क पर उनका नाम बना रहता है।

### मैसेज टेम्पलेट जाँचें { #check-the-message-templates }

1. स्टेटस कार्ड पर **… of … message templates approved** लाइन पढ़ें।
2. अगर कुछ इंतज़ार में हैं, तो Meta आमतौर पर कुछ घंटों में जवाब देता है। बाद में **Check again** पर क्लिक करें।
3. अगर किसी में सुधार चाहिए, तो **Fix** पर क्लिक करें। **WhatsApp → Templates** खुलता है। देखें [WhatsApp मैसेज टेम्पलेट बनाएँ](../whatsapp/create-message-template.md)।

**More settings → Number options** में **Repair setup** उन टेम्पलेट को फिर से भेजता है जो कभी भेजे नहीं गए। यह जो कुछ भी कम है, उसे भी फिर से बनाता है। आपके टास्क और सेटिंग बने रहते हैं।

## मैसेज आज़माएँ { #try-a-message }

स्टाफ़ के भेजने से पहले जाँचने के लिए कि कोई मैसेज कैसे पढ़ा जाएगा, **Try a message** कार्ड इस्तेमाल करें।

1. **Message to try** में मैसेज लिखें, जैसे `2 done`।
2. नतीजा पढ़ें: **Built-in command**, **Your own words → …** या **No match**।
3. **No match** हो, तो मैसेज को एक मतलब देने के लिए **Add as your own words** पर क्लिक करें। देखें [कमांड के लिए अपने शब्द रखें](set-your-own-command-words.md)।

## AI चालू या बंद { #ai-on-or-off }

छोटे कमांड, बटन, हाज़िरी के शब्द और फ़ोटो कभी AI इस्तेमाल नहीं करते। अपने शब्दों में लिखे मैसेज करते हैं।

| | AI चालू | AI बंद |
| --- | --- | --- |
| `2 done`, `my tasks`, बटन | चलते हैं | चलते हैं |
| `assign fix the printer to Rahul by 5 pm` | चलता है | चलता है |
| "Rahul, fix the printer by 5 pm" (आम टेक्स्ट) | टास्क असिस्टेंट पढ़ता है | स्टाफ़ को **AI is off. Type one of these:** और लिस्ट मिलती है |
| "Send the GST certificate" (एक डॉक्यूमेंट) | असिस्टेंट के साथ शेयर हो, तो भेजा जाता है | उपलब्ध नहीं |
| हिंदी या हिंग्लिश वाक्य | समझे जाते हैं | सिर्फ़ कमांड और आपके अपने शब्द |

AI बंद होने पर अगर कोई एडमिन अपने शब्दों में लिखता है, तो उसे **AI is off for WhatsApp tasks. Turn it on in Settings → Features → AI → WhatsApp tasks and attendance.** और लिस्ट मिलती है।

AI **Settings → Features** में चालू या बंद होता है: **AI** स्विच, और उसके नीचे **WhatsApp tasks and attendance**। स्टाफ़ के वॉइस नोट तभी टेक्स्ट में बदलते हैं जब **WhatsApp voice notes** चालू हो। इन्हें सिर्फ़ एडमिनिस्ट्रेटर बदल सकता है। देखें [AI फ़ीचर चालू या बंद करें](../settings/turn-ai-features-on-or-off.md)।

## WhatsApp पर हाज़िरी { #attendance-on-whatsapp }

स्टाफ़ इसी नंबर पर हाज़िरी भी लगा सकता है। आप इसे **HR → WhatsApp attendance** में चालू करते हैं। इसके लिए पहले WhatsApp Tasks सेट होना चाहिए। देखें [WhatsApp पर हाज़िरी लगाएँ](../hr/whatsapp-attendance.md)।

## दूसरी सेटिंग { #other-settings }

ये **More settings** में हैं। हर रो बताती है कि अभी क्या सेट है। बदलने के लिए उस पर क्लिक करें।

| रो | सेटिंग | डिफ़ॉल्ट | यह क्या करती है |
| --- | --- | --- | --- |
| **Rules** | **Confirm before assigning** | **Off: assign straight away** | **When assigning to someone else** या **Always** चुनने पर चैट से दिया गया टास्क पहले **Confirm**, **Edit** और **Cancel** बटन के साथ लौटता है। |
| **Rules** | **Who can give tasks** | **Everyone** | **Admins and managers** चुनने पर मैनेजर सिर्फ़ HR में अपने नीचे के लोगों को टास्क दे सकता है। अपने लिए टास्क हर कोई जोड़ सकता है। |
| **Rules** | **Photo proof to finish** | बंद | चैट से टास्क तभी पूरा होता है जब उसके लिए फ़ोटो या फ़ाइल भेजी गई हो। |
| **Documents staff can ask for** | — | **None shared** | Knowledge Base की वे फ़ाइलें जो स्टाफ़ चैट पर माँग सकता है। |
| **Times and replies** | **Timezone** | India (IST) | तय समय, "today" और रोज़ के मैसेज इसी घड़ी पर चलते हैं। |
| **Times and replies** | **Reply to unknown numbers** | डिफ़ॉल्ट टेक्स्ट | स्टाफ़ लिस्ट से बाहर के नंबर को दिन में ज़्यादा से ज़्यादा एक बार भेजा जाता है (सिर्फ़ अलग नंबर पर)। |
| **Times and replies** | **List numbers like "2 done" work for (hours)** | 12 | पिछली लिस्ट का नंबर कितनी देर तक चलता है। 1 से 48। |

रिमाइंडर, फ़ॉलो-अप, एक्स्ट्रा रिपोर्ट और **Daily messages** कार्ड के बारे में [रिमाइंडर और रोज़ का सारांश](whatsapp-task-reminders-and-summary.md) में लिखा है।

## समस्या का समाधान { #troubleshooting }

| समस्या | कारण | समाधान |
| --- | --- | --- |
| **Staff messages on the separate number get no reply until the automations are live** | टास्क फ़्लो अभी ड्राफ़्ट हैं। | स्टेटस कार्ड पर **Publish**, या **More settings → Number options** में **Publish all** पर क्लिक करें। |
| **Staff messages don't reach Tasks yet** | अलग नंबर अभी भी चैटबॉट या इनबॉक्स से जवाब देता है। | **WhatsApp → Configuration** में **Who answers** को **Automation flows only** पर सेट करें। |
| **Staff messages on this number don't reach Tasks** | स्टाफ़ बिज़नेस नंबर पर लिखता है, पर उस पर **Automation flows only** सेट है। | **WhatsApp → Configuration** में बदलें कि उसे कौन जवाब देता है, या दूसरा नंबर चुनें। |
| **The login Tasks replies with is switched off** | जिस एडमिन के लॉगिन से जवाब जाते हैं, वह बंद कर दिया गया। | कोई एक्टिव एडमिन **More settings → Number options** खोलकर **Use my login** पर क्लिक करे। |
| **… people have no WhatsApp number: …** | ये लोग **App User** में बिना WhatsApp नंबर के हैं। | **Add number** पर क्लिक करके नंबर जोड़ें। |
| स्टाफ़ को नए टास्क के मैसेज नहीं मिलते | टेम्पलेट अभी मंज़ूर नहीं हुए, और उन्होंने 24 घंटे में नहीं लिखा। | उनसे `hi` भिजवाएँ। मंज़ूरी का इंतज़ार करें, फिर **Check again** पर क्लिक करें। |
| बिज़नेस नंबर पर फ़्लो स्टाफ़ को जवाब नहीं देते | **Staff messages through flows** बंद है, या उस नंबर पर **WhatsApp tasks: staff assistant** लाइव नहीं है। | स्विच चालू करें, **Repair setup** पर क्लिक करें, और फ़्लो पब्लिश करें। |

## संबंधित गाइड { #related }

- [WhatsApp पर टास्क कमांड इस्तेमाल करें](use-whatsapp-task-commands.md)
- [कमांड के लिए अपने शब्द रखें](set-your-own-command-words.md)
- [रिमाइंडर और रोज़ का सारांश](whatsapp-task-reminders-and-summary.md)
- [स्टाफ़ जोड़ें](../hr/add-staff.md)
- [WhatsApp पर हाज़िरी लगाएँ](../hr/whatsapp-attendance.md)
