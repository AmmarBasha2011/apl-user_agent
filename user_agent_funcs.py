"""مولّد تلقائياً — مكتبة user_agent لـ APL.

مكتبة user_agent للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية user_agent، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

USER_AGENT_FUNCS = {
    "وسير_اجينت_أساس_بويلد_اب_كومبونينتس": "user_agent.base.build_app_components",
    "وسير_اجينت_أساس_بويلد_سيستيم_كومبونينتس": "user_agent.base.build_system_components",
    "وسير_اجينت_أساس_بويلد_نافيجاتور_اب_فيرسيون": "user_agent.base.build_navigator_app_version",
    "وسير_اجينت_أساس_بيك_إعداد_يدس": "user_agent.base.pick_config_ids",
    "وسير_اجينت_أساس_تشوس_وا_تيمبلات": "user_agent.base.choose_ua_template",
    "وسير_اجينت_أساس_جلب_تشروم_بويلد": "user_agent.base.get_chrome_build",
    "وسير_اجينت_أساس_جلب_خيار_تشويسيس": "user_agent.base.get_option_choices",
    "وسير_اجينت_أساس_جلب_فيريفوكس_بويلد": "user_agent.base.get_firefox_build",
    "وسير_اجينت_أساس_جلب_ي_بويلد": "user_agent.base.get_ie_build",
    "وسير_اجينت_أساس_جينيرات_نافيجاتور": "user_agent.base.generate_navigator",
    "وسير_اجينت_أساس_جينيرات_نافيجاتور_جس": "user_agent.base.generate_navigator_js",
    "وسير_اجينت_أساس_جينيرات_وسير_اجينت": "user_agent.base.generate_user_agent",
    "وسير_اجينت_أساس_فيكس_تشروم_ماك_بلاتفورم": "user_agent.base.fix_chrome_mac_platform",
    "وسير_اجينت_خطأ_وسير_اجينت_خطأ": "user_agent.error.UserAgentError",
    "وسير_اجينت_خطأ_ينفاليد_خيار_خطأ": "user_agent.error.InvalidOptionError",
    "وسير_اجينت_ديفيك_حمّل_باكاج_جسون_بيانات": "user_agent.device.load_package_json_data",
    "وسير_اجينت_كلي_سكريبت_وا": "user_agent.cli.script_ua",
    "وسير_اجينت_وارنينج_وارن": "user_agent.warning.warn",
    "وسير_اجينت_وارنينج_وسير_اجينت_ديبريكاتيون_وارنينج": "user_agent.warning.UserAgentDeprecationWarning",
}

USER_AGENT_CONSTS = {
    "وسير_اجينت_أساس_IE_نيتسكاب_فيرسيون": "user_agent.base.IE_NETSCAPE_VERSION",
}

IMPORT_MODULES = ['user_agent', 'user_agent.base', 'user_agent.cli', 'user_agent.device', 'user_agent.error', 'user_agent.warning']
IMPORT_CHECK = r"(?<![\w.])(?:user_agent)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

USER_AGENT_HELP = [
    "# user_agent - مكتبة user_agent للغة APL",
]

_USER_AGENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _user_agent_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in USER_AGENT_CONSTS:
        return USER_AGENT_CONSTS[word]
    if word in USER_AGENT_FUNCS:
        return USER_AGENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def USER_AGENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _USER_AGENT_TOKEN.sub(_user_agent_replace, text)
