"""مولّد تلقائياً — مكتبة json_numpy لـ APL.

مكتبة json_numpy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية json_numpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSON_NUMPY_FUNCS = {
    "جسون_نومبي_افتراضي": "json_numpy.default",
    "جسون_نومبي_باتش": "json_numpy.patch",
    "جسون_نومبي_حمّل": "json_numpy.load",
    "جسون_نومبي_دومبس": "json_numpy.dumps",
    "جسون_نومبي_فرّغ": "json_numpy.dump",
    "جسون_نومبي_لودس": "json_numpy.loads",
    "جسون_نومبي_وبجيكت_هوك": "json_numpy.object_hook",
}

JSON_NUMPY_CONSTS = {
    "جسون_نومبي_TYPE_تشيكينج": "json_numpy.TYPE_CHECKING",
}

IMPORT_MODULES = ['json_numpy']
IMPORT_CHECK = r"(?<![\w.])(?:json_numpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSON_NUMPY_HELP = [
    "# json_numpy - مكتبة json_numpy للغة APL",
]

_JSON_NUMPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _json_numpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSON_NUMPY_CONSTS:
        return JSON_NUMPY_CONSTS[word]
    if word in JSON_NUMPY_FUNCS:
        return JSON_NUMPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSON_NUMPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSON_NUMPY_TOKEN.sub(_json_numpy_replace, text)
