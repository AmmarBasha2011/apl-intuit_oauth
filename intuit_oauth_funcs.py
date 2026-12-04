"""مولّد تلقائياً — مكتبة intuit_oauth لـ APL.

مكتبة intuitlib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية intuitlib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INTUIT_OAUTH_FUNCS = {
    "ينتويتليب_كلينت_اوث_كلينت": "intuitlib.client.AuthClient",
    "ينتويتليب_كلينت_اوث_كلينت_جلب_اوثوريزاتيون_ورل": "intuitlib.client.AuthClient.get_authorization_url",
    "ينتويتليب_كلينت_اوث_كلينت_جلب_بيرير_توكين": "intuitlib.client.AuthClient.get_bearer_token",
    "ينتويتليب_كلينت_اوث_كلينت_جلب_وسير_معلومات": "intuitlib.client.AuthClient.get_user_info",
    "ينتويتليب_كلينت_اوث_كلينت_ريفريش": "intuitlib.client.AuthClient.refresh",
    "ينتويتليب_كلينت_اوث_كلينت_ريفوك": "intuitlib.client.AuthClient.revoke",
    "ينتويتليب_كلينت_اوث_كلينت_ضبط_اوثوريز_UR_لس": "intuitlib.client.AuthClient.setAuthorizeURLs",
    "ينتويتليب_ميجراتيون_ميجرات": "intuitlib.migration.migrate",
    "ينتويتليب_وتيلس_جلب_اوث_هيدير": "intuitlib.utils.get_auth_header",
    "ينتويتليب_وتيلس_جلب_جوك": "intuitlib.utils.get_jwk",
    "ينتويتليب_وتيلس_جلب_ديسكوفيري_دوك": "intuitlib.utils.get_discovery_doc",
    "ينتويتليب_وتيلس_جينيرات_توكين": "intuitlib.utils.generate_token",
    "ينتويتليب_وتيلس_سكوبيس_إلى_نص": "intuitlib.utils.scopes_to_string",
    "ينتويتليب_وتيلس_سيند_ريكويست": "intuitlib.utils.send_request",
    "ينتويتليب_وتيلس_ضبط_اتريبوتيس": "intuitlib.utils.set_attributes",
    "ينتويتليب_وتيلس_فاليدات_يد_توكين": "intuitlib.utils.validate_id_token",
    "ينتويتليب_يكسيبتيونس_اوث_كلينت_خطأ": "intuitlib.exceptions.AuthClientError",
    "ينتويتليب_ينومس_سكوبيس": "intuitlib.enums.Scopes",
}

INTUIT_OAUTH_CONSTS = {
    "ينتويتليب_إعداد_OS_ريليس_VER": "intuitlib.config.OS_RELEASE_VER",
    "ينتويتليب_إعداد_OS_سيستيم": "intuitlib.config.OS_SYSTEM",
    "ينتويتليب_إعداد_OS_ماتشين": "intuitlib.config.OS_MACHINE",
    "ينتويتليب_إعداد_X_ريفريش_TOKEN_HARD_ينتهي_IN": "intuitlib.config.X_REFRESH_TOKEN_HARD_EXPIRES_IN",
    "ينتويتليب_إعداد_بيثون_فيرسيون": "intuitlib.config.PYTHON_VERSION",
    "ينتويتليب_إعداد_تضمين_ريفريش_TOKEN_HARD_ينتهي_IN_هيدير": "intuitlib.config.INCLUDE_REFRESH_TOKEN_HARD_EXPIRES_IN_HEADER",
    "ينتويتليب_كلينت_تضمين_ريفريش_TOKEN_HARD_ينتهي_IN_هيدير": "intuitlib.client.INCLUDE_REFRESH_TOKEN_HARD_EXPIRES_IN_HEADER",
}

IMPORT_MODULES = ['intuitlib', 'intuitlib.client', 'intuitlib.config', 'intuitlib.enums', 'intuitlib.exceptions', 'intuitlib.migration', 'intuitlib.utils']
IMPORT_CHECK = r"(?<![\w.])(?:intuitlib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INTUIT_OAUTH_HELP = [
    "# intuit_oauth - مكتبة intuitlib للغة APL",
]

_INTUIT_OAUTH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _intuit_oauth_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INTUIT_OAUTH_CONSTS:
        return INTUIT_OAUTH_CONSTS[word]
    if word in INTUIT_OAUTH_FUNCS:
        return INTUIT_OAUTH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INTUIT_OAUTH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INTUIT_OAUTH_TOKEN.sub(_intuit_oauth_replace, text)
