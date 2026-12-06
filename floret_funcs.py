"""مولّد تلقائياً — مكتبة floret لـ APL.

مكتبة floret للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية floret، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLORET_FUNCS = {
    "فلوريت_فلوريت_اقرأ_ارجس": "floret.floret.read_args",
    "فلوريت_فلوريت_ترين_سوبيرفيسيد": "floret.floret.train_supervised",
    "فلوريت_فلوريت_ترين_ونسوبيرفيسيد": "floret.floret.train_unsupervised",
    "فلوريت_فلوريت_توكينيز": "floret.floret.tokenize",
    "فلوريت_فلوريت_حمّل_موديل": "floret.floret.load_model",
    "فلوريت_فلوريت_سكيبجرام": "floret.floret.skipgram",
    "فلوريت_فلوريت_سوبيرفيسيد": "floret.floret.supervised",
    "فلوريت_فلوريت_كبو": "floret.floret.cbow",
    "فلوريت_وتيل_وتيل_تيست": "floret.util.util.test",
    "فلوريت_وتيل_وتيل_جد_نيريست_نيغبور": "floret.util.util.find_nearest_neighbor",
    "فلوريت_وتيل_وتيل_دونلود_موديل": "floret.util.util.download_model",
    "فلوريت_وتيل_وتيل_ريدوك_موديل": "floret.util.util.reduce_model",
}

FLORET_CONSTS = {
    "فلوريت_BOW": "floret.BOW",
    "فلوريت_EOS": "floret.EOS",
    "فلوريت_EOW": "floret.EOW",
    "فلوريت_فلوريت_BOW": "floret.floret.BOW",
    "فلوريت_فلوريت_EOS": "floret.floret.EOS",
    "فلوريت_فلوريت_EOW": "floret.floret.EOW",
}

IMPORT_MODULES = ['floret', 'floret.floret', 'floret.util.util']
IMPORT_CHECK = r"(?<![\w.])(?:floret)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLORET_HELP = [
    "# floret - مكتبة floret للغة APL",
]

_FLORET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _floret_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLORET_CONSTS:
        return FLORET_CONSTS[word]
    if word in FLORET_FUNCS:
        return FLORET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLORET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLORET_TOKEN.sub(_floret_replace, text)
