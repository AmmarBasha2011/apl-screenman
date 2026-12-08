"""مولّد تلقائياً — مكتبة screenman لـ APL.

مكتبة screenman للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية screenman، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCREENMAN_FUNCS = {
    "سكرينمان_إعداد_إعداد": "screenman.config.Config",
    "سكرينمان_إعداد_إعداد_حمّل_فروم_تومل": "screenman.config.Config.load_from_toml",
    "سكرينمان_سكرين_إنشاء_سكرين": "screenman.screen.create_screen",
    "سكرينمان_سكرين_ابلي_لياوت": "screenman.screen.apply_layout",
    "سكرينمان_سكرين_ابلي_ميرور": "screenman.screen.apply_mirror",
    "سكرينمان_سكرين_بارس_سكرين_كونيكتيون": "screenman.screen.parse_screen_connection",
    "سكرينمان_سكرين_بارس_سكرين_موديس": "screenman.screen.parse_screen_modes",
    "سكرينمان_سكرين_بارس_كسراندر": "screenman.screen.parse_xrandr",
    "سكرينمان_سكرين_بارس_يديد_بيانات": "screenman.screen.parse_edid_data",
    "سكرينمان_سكرين_جد_ينتيرنال_يكستيرنال": "screenman.screen.find_internal_external",
    "سكرينمان_سكرين_ديتيرمين_لياوت": "screenman.screen.determine_layout",
    "سكرينمان_سكرين_سكرين": "screenman.screen.Screen",
    "سكرينمان_سكرين_سكرين_افيلابل_ريسولوتيونس": "screenman.screen.Screen.available_resolutions",
    "سكرينمان_سكرين_سكرين_بويلد_كمد": "screenman.screen.Screen.build_cmd",
    "سكرينمان_سكرين_سكرين_تشيك_ريسولوتيون": "screenman.screen.Screen.check_resolution",
    "سكرينمان_سكرين_كونيكتيد_سكرينس": "screenman.screen.connected_screens",
    "سكرينمان_سكرين_نمط": "screenman.screen.Mode",
    "سكرينمان_سكرين_نمط_ريسولوتيون": "screenman.screen.Mode.resolution",
    "سكرينمان_سكرين_نمط_كمد_نص": "screenman.screen.Mode.cmd_str",
    "سكرينمان_كلي_كونفيجور_لوجير": "screenman.cli.configure_logger",
    "سكرينمان_وتيلس_دوّر_ديريكتيون": "screenman.utils.RotateDirection",
    "سكرينمان_وتيلس_روت_إلى_نص": "screenman.utils.rot_to_str",
    "سكرينمان_وتيلس_ريسكان_بسي": "screenman.utils.rescan_pci",
    "سكرينمان_وتيلس_سكرين_سيتينجس": "screenman.utils.ScreenSettings",
    "سكرينمان_وتيلس_نص_إلى_روت": "screenman.utils.str_to_rot",
    "سكرينمان_وتيلس_يكسيك_كمد": "screenman.utils.exec_cmd",
    "سكرينمان_يديد_يديد": "screenman.edid.Edid",
    "سكرينمان_يديد_يديد_جلب_فالباك_ويد": "screenman.edid.Edid.get_fallback_uid",
    "سكرينمان_يديد_يديد_فروم_يديد_هيكس": "screenman.edid.Edid.from_edid_hex",
}

SCREENMAN_CONSTS = {
}

IMPORT_MODULES = ['screenman', 'screenman.cli', 'screenman.config', 'screenman.edid', 'screenman.screen', 'screenman.utils']
IMPORT_CHECK = r"(?<![\w.])(?:screenman)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCREENMAN_HELP = [
    "# screenman - مكتبة screenman للغة APL",
]

_SCREENMAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _screenman_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCREENMAN_CONSTS:
        return SCREENMAN_CONSTS[word]
    if word in SCREENMAN_FUNCS:
        return SCREENMAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCREENMAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCREENMAN_TOKEN.sub(_screenman_replace, text)
