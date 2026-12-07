"""مولّد تلقائياً — مكتبة espnet_tts_frontend لـ APL.

مكتبة tacotron_cleaner للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tacotron_cleaner، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ESPNET_TTS_FRONTEND_FUNCS = {
    "تاكوترون_كلينير_أرقام_نورماليز_أرقام": "tacotron_cleaner.numbers.normalize_numbers",
    "تاكوترون_كلينير_تسلسل_إلى_نص": "tacotron_cleaner.sequence_to_text",
    "تاكوترون_كلينير_كلينيرس_احذف_ونيسيساري_سيمبولس": "tacotron_cleaner.cleaners.remove_unnecessary_symbols",
    "تاكوترون_كلينير_كلينيرس_اطوِ_وهيتيسباك": "tacotron_cleaner.cleaners.collapse_whitespace",
    "تاكوترون_كلينير_كلينيرس_باسيك_كلينيرس": "tacotron_cleaner.cleaners.basic_cleaners",
    "تاكوترون_كلينير_كلينيرس_ترانسليتيراتيون_كلينيرس": "tacotron_cleaner.cleaners.transliteration_cleaners",
    "تاكوترون_كلينير_كلينيرس_كوستوم_ينجليش_كلينيرس": "tacotron_cleaner.cleaners.custom_english_cleaners",
    "تاكوترون_كلينير_كلينيرس_كونفيرت_إلى_اسي": "tacotron_cleaner.cleaners.convert_to_ascii",
    "تاكوترون_كلينير_كلينيرس_لويركاس": "tacotron_cleaner.cleaners.lowercase",
    "تاكوترون_كلينير_كلينيرس_وبيركاس": "tacotron_cleaner.cleaners.uppercase",
    "تاكوترون_كلينير_كلينيرس_يكسباند_أرقام": "tacotron_cleaner.cleaners.expand_numbers",
    "تاكوترون_كلينير_كلينيرس_يكسباند_ابريفياتيونس": "tacotron_cleaner.cleaners.expand_abbreviations",
    "تاكوترون_كلينير_كلينيرس_يكسباند_سيمبولس": "tacotron_cleaner.cleaners.expand_symbols",
    "تاكوترون_كلينير_كلينيرس_ينجليش_كلينيرس": "tacotron_cleaner.cleaners.english_cleaners",
    "تاكوترون_كلينير_كموديكت_CMU_قاموس": "tacotron_cleaner.cmudict.CMUDict",
    "تاكوترون_كلينير_كموديكت_CMU_قاموس_لوكوب": "tacotron_cleaner.cmudict.CMUDict.lookup",
    "تاكوترون_كلينير_نص_إلى_تسلسل": "tacotron_cleaner.text_to_sequence",
}

ESPNET_TTS_FRONTEND_CONSTS = {
}

IMPORT_MODULES = ['tacotron_cleaner', 'tacotron_cleaner.cleaners', 'tacotron_cleaner.cmudict', 'tacotron_cleaner.numbers']
IMPORT_CHECK = r"(?<![\w.])(?:tacotron_cleaner)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ESPNET_TTS_FRONTEND_HELP = [
    "# espnet_tts_frontend - مكتبة tacotron_cleaner للغة APL",
]

_ESPNET_TTS_FRONTEND_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _espnet_tts_frontend_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ESPNET_TTS_FRONTEND_CONSTS:
        return ESPNET_TTS_FRONTEND_CONSTS[word]
    if word in ESPNET_TTS_FRONTEND_FUNCS:
        return ESPNET_TTS_FRONTEND_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ESPNET_TTS_FRONTEND_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ESPNET_TTS_FRONTEND_TOKEN.sub(_espnet_tts_frontend_replace, text)
