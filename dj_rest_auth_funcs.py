"""مولّد تلقائياً — مكتبة dj_rest_auth لـ APL.

مكتبة dj_rest_auth للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dj_rest_auth، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJ_REST_AUTH_FUNCS = {
    "دج_ريست_اوث_مفا_ابس_MFA_إعداد": "dj_rest_auth.mfa.apps.MFAConfig",
    "دج_ريست_اوث_مفا_اوديت_سجل_مفا_يفينت": "dj_rest_auth.mfa.audit.log_mfa_event",
    "دج_ريست_اوث_وتيلس_افتراضي_إنشاء_توكين": "dj_rest_auth.utils.default_create_token",
    "دج_ريست_اوث_وتيلس_جوت_ينكود": "dj_rest_auth.utils.jwt_encode",
    "دج_ريست_اوث_وتيلس_فورمات_كسول": "dj_rest_auth.utils.format_lazy",
}

DJ_REST_AUTH_CONSTS = {
}

IMPORT_MODULES = ['dj_rest_auth', 'dj_rest_auth.mfa.apps', 'dj_rest_auth.mfa.audit', 'dj_rest_auth.utils']
IMPORT_CHECK = r"(?<![\w.])(?:dj_rest_auth)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJ_REST_AUTH_HELP = [
    "# dj_rest_auth - مكتبة dj_rest_auth للغة APL",
]

_DJ_REST_AUTH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dj_rest_auth_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJ_REST_AUTH_CONSTS:
        return DJ_REST_AUTH_CONSTS[word]
    if word in DJ_REST_AUTH_FUNCS:
        return DJ_REST_AUTH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJ_REST_AUTH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJ_REST_AUTH_TOKEN.sub(_dj_rest_auth_replace, text)
