Last updated: 2026-12-07

# مكتبة espnet_tts_frontend للغة APL

مكتبة tacotron_cleaner للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tacotron_cleaner`.

## التثبيت

```
عمار مكتبة تحميل espnet_tts_frontend
```

أو من داخل مشروعك:

```apl
استورد tacotron_cleaner
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tacotron_cleaner`، فلازم تكون متسطبة:

```
pip install espnet_tts_frontend
```

## الكلمات اللي بتضيفها

**17 عنصراً عربياً** (الدوال: 17، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تاكوترون_كلينير_أرقام_نورماليز_أرقام` | `tacotron_cleaner.numbers.normalize_numbers` | دالة |
| `تاكوترون_كلينير_تسلسل_إلى_نص` | `tacotron_cleaner.sequence_to_text` | دالة |
| `تاكوترون_كلينير_كلينيرس_احذف_ونيسيساري_سيمبولس` | `tacotron_cleaner.cleaners.remove_unnecessary_symbols` | دالة |
| `تاكوترون_كلينير_كلينيرس_اطوِ_وهيتيسباك` | `tacotron_cleaner.cleaners.collapse_whitespace` | دالة |
| `تاكوترون_كلينير_كلينيرس_باسيك_كلينيرس` | `tacotron_cleaner.cleaners.basic_cleaners` | دالة |
| `تاكوترون_كلينير_كلينيرس_ترانسليتيراتيون_كلينيرس` | `tacotron_cleaner.cleaners.transliteration_cleaners` | دالة |
| `تاكوترون_كلينير_كلينيرس_كوستوم_ينجليش_كلينيرس` | `tacotron_cleaner.cleaners.custom_english_cleaners` | دالة |
| `تاكوترون_كلينير_كلينيرس_كونفيرت_إلى_اسي` | `tacotron_cleaner.cleaners.convert_to_ascii` | دالة |
| `تاكوترون_كلينير_كلينيرس_لويركاس` | `tacotron_cleaner.cleaners.lowercase` | دالة |
| `تاكوترون_كلينير_كلينيرس_وبيركاس` | `tacotron_cleaner.cleaners.uppercase` | دالة |
| `تاكوترون_كلينير_كلينيرس_يكسباند_أرقام` | `tacotron_cleaner.cleaners.expand_numbers` | دالة |
| `تاكوترون_كلينير_كلينيرس_يكسباند_ابريفياتيونس` | `tacotron_cleaner.cleaners.expand_abbreviations` | دالة |
| `تاكوترون_كلينير_كلينيرس_يكسباند_سيمبولس` | `tacotron_cleaner.cleaners.expand_symbols` | دالة |
| `تاكوترون_كلينير_كلينيرس_ينجليش_كلينيرس` | `tacotron_cleaner.cleaners.english_cleaners` | دالة |
| `تاكوترون_كلينير_كموديكت_CMU_قاموس` | `tacotron_cleaner.cmudict.CMUDict` | دالة |
| `تاكوترون_كلينير_كموديكت_CMU_قاموس_لوكوب` | `tacotron_cleaner.cmudict.CMUDict.lookup` | دالة |
| `تاكوترون_كلينير_نص_إلى_تسلسل` | `tacotron_cleaner.text_to_sequence` | دالة |
