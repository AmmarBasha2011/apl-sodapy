"""مولّد تلقائياً — مكتبة sodapy لـ APL.

مكتبة sodapy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sodapy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SODAPY_FUNCS = {
    "سودابي_سوكراتا_سوكراتا": "sodapy.socrata.Socrata",
    "سودابي_سوكراتا_سوكراتا_أغلق": "sodapy.socrata.Socrata.close",
    "سودابي_سوكراتا_سوكراتا_إنشاء": "sodapy.socrata.Socrata.create",
    "سودابي_سوكراتا_سوكراتا_إنشاء_نون_بيانات_ملف": "sodapy.socrata.Socrata.create_non_data_file",
    "سودابي_سوكراتا_سوكراتا_احذف": "sodapy.socrata.Socrata.delete",
    "سودابي_سوكراتا_سوكراتا_بوبليش": "sodapy.socrata.Socrata.publish",
    "سودابي_سوكراتا_سوكراتا_جلب": "sodapy.socrata.Socrata.get",
    "سودابي_سوكراتا_سوكراتا_جلب_كل": "sodapy.socrata.Socrata.get_all",
    "سودابي_سوكراتا_سوكراتا_جلب_ميتاداتا": "sodapy.socrata.Socrata.get_metadata",
    "سودابي_سوكراتا_سوكراتا_حدّث_ميتاداتا": "sodapy.socrata.Socrata.update_metadata",
    "سودابي_سوكراتا_سوكراتا_داتاسيتس": "sodapy.socrata.Socrata.datasets",
    "سودابي_سوكراتا_سوكراتا_دونلود_اتاتشمينتس": "sodapy.socrata.Socrata.download_attachments",
    "سودابي_سوكراتا_سوكراتا_ريبلاك": "sodapy.socrata.Socrata.replace",
    "سودابي_سوكراتا_سوكراتا_ريبلاك_نون_بيانات_ملف": "sodapy.socrata.Socrata.replace_non_data_file",
    "سودابي_سوكراتا_سوكراتا_ضبط_بيرميسيون": "sodapy.socrata.Socrata.set_permission",
    "سودابي_سوكراتا_سوكراتا_وبسيرت": "sodapy.socrata.Socrata.upsert",
    "سودابي_وتيلس_امسح_يمبتي_قيم": "sodapy.utils.clear_empty_values",
    "سودابي_وتيلس_اوثينتيكاتيون_فاليداتيون": "sodapy.utils.authentication_validation",
    "سودابي_وتيلس_دونلود_ملف": "sodapy.utils.download_file",
    "سودابي_وتيلس_ريس_فور_ستاتوس": "sodapy.utils.raise_for_status",
    "سودابي_وتيلس_فورمات_جديد_ابي_ريكويست": "sodapy.utils.format_new_api_request",
    "سودابي_وتيلس_فورمات_ولد_ابي_ريكويست": "sodapy.utils.format_old_api_request",
}

SODAPY_CONSTS = {
    "سودابي_سوكراتا_داتاسيتس_PATH": "sodapy.socrata.DATASETS_PATH",
    "سودابي_سوكراتا_سوكراتا_افتراضي_LIMIT": "sodapy.socrata.Socrata.DEFAULT_LIMIT",
    "سودابي_كونستانتس_OLD_API_PATH": "sodapy.constants.OLD_API_PATH",
    "سودابي_كونستانتس_افتراضي_API_PATH": "sodapy.constants.DEFAULT_API_PATH",
    "سودابي_كونستانتس_داتاسيتس_PATH": "sodapy.constants.DATASETS_PATH",
    "سودابي_وتيلس_OLD_API_PATH": "sodapy.utils.OLD_API_PATH",
    "سودابي_وتيلس_افتراضي_API_PATH": "sodapy.utils.DEFAULT_API_PATH",
}

IMPORT_MODULES = ['sodapy', 'sodapy.constants', 'sodapy.socrata', 'sodapy.utils']
IMPORT_CHECK = r"(?<![\w.])(?:sodapy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SODAPY_HELP = [
    "# sodapy - مكتبة sodapy للغة APL",
]

_SODAPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sodapy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SODAPY_CONSTS:
        return SODAPY_CONSTS[word]
    if word in SODAPY_FUNCS:
        return SODAPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SODAPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SODAPY_TOKEN.sub(_sodapy_replace, text)
