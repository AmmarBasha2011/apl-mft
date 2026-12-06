"""مولّد تلقائياً — مكتبة mft لـ APL.

مكتبة mft للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mft، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MFT_FUNCS = {
    "مفت_بي_مفت_X_20_ينتريس_تكرار": "mft.PyMftX20EntriesIter",
    "مفت_بي_مفت_اتريبوت": "mft.PyMftAttribute",
    "مفت_بي_مفت_اتريبوت_XC_0": "mft.PyMftAttributeXC0",
    "مفت_بي_مفت_اتريبوت_XD_0": "mft.PyMftAttributeXD0",
    "مفت_بي_مفت_اتريبوت_XE_0": "mft.PyMftAttributeXE0",
    "مفت_بي_مفت_اتريبوت_XE_0_ينتريس": "mft.PyMftAttributeXE0.entries",
    "مفت_بي_مفت_اتريبوت_X_10": "mft.PyMftAttributeX10",
    "مفت_بي_مفت_اتريبوت_X_20": "mft.PyMftAttributeX20",
    "مفت_بي_مفت_اتريبوت_X_20_ينتري": "mft.PyMftAttributeX20Entry",
    "مفت_بي_مفت_اتريبوت_X_20_ينتريس": "mft.PyMftAttributeX20.entries",
    "مفت_بي_مفت_اتريبوت_X_30": "mft.PyMftAttributeX30",
    "مفت_بي_مفت_اتريبوت_X_40": "mft.PyMftAttributeX40",
    "مفت_بي_مفت_اتريبوت_X_50": "mft.PyMftAttributeX50",
    "مفت_بي_مفت_اتريبوت_X_60": "mft.PyMftAttributeX60",
    "مفت_بي_مفت_اتريبوت_X_70": "mft.PyMftAttributeX70",
    "مفت_بي_مفت_اتريبوت_X_80": "mft.PyMftAttributeX80",
    "مفت_بي_مفت_اتريبوت_X_90": "mft.PyMftAttributeX90",
    "مفت_بي_مفت_اتريبوت_X_90_عرض_ينتريس": "mft.PyMftAttributeX90.view_entries",
    "مفت_بي_مفت_اتريبوت_X_90_فهرس_ينتريس": "mft.PyMftAttributeX90.index_entries",
    "مفت_بي_مفت_اتريبوت_نون_ريسيدينت": "mft.PyMftAttributeNonResident",
    "مفت_بي_مفت_اتريبوت_نون_ريسيدينت_بيانات_رونس": "mft.PyMftAttributeNonResident.data_runs",
    "مفت_بي_مفت_اتريبوت_وثير": "mft.PyMftAttributeOther",
    "مفت_بي_مفت_اتريبوتيس_تكرار": "mft.PyMftAttributesIter",
    "مفت_بي_مفت_اك": "mft.PyMftAce",
    "مفت_بي_مفت_اكل": "mft.PyMftAcl",
    "مفت_بي_مفت_اكل_ينتريس": "mft.PyMftAcl.entries",
    "مفت_بي_مفت_بارسير": "mft.PyMftParser",
    "مفت_بي_مفت_بارسير_بيانات_ستريمس": "mft.PyMftParser.data_streams",
    "مفت_بي_مفت_بارسير_جلب_ينتري": "mft.PyMftParser.get_entry",
    "مفت_بي_مفت_بارسير_رقم_من_ينتريس": "mft.PyMftParser.number_of_entries",
    "مفت_بي_مفت_بارسير_ينتريس": "mft.PyMftParser.entries",
    "مفت_بي_مفت_بارسير_ينتريس_بوديفيل": "mft.PyMftParser.entries_bodyfile",
    "مفت_بي_مفت_بارسير_ينتريس_جسون": "mft.PyMftParser.entries_json",
    "مفت_بي_مفت_بارسير_ينتريس_كسف": "mft.PyMftParser.entries_csv",
    "مفت_بي_مفت_بيانات_تدفق": "mft.PyMftDataStream",
    "مفت_بي_مفت_بيانات_شغّل": "mft.PyMftDataRun",
    "مفت_بي_مفت_عرض_فهرس_ينتري": "mft.PyMftViewIndexEntry",
    "مفت_بي_مفت_فهرس_ينتري": "mft.PyMftIndexEntry",
    "مفت_بي_مفت_ي_ينتري": "mft.PyMftEaEntry",
    "مفت_بي_مفت_ينتري": "mft.PyMftEntry",
    "مفت_بي_مفت_ينتري_اتريبوتيس": "mft.PyMftEntry.attributes",
    "مفت_بي_مفت_ينتريس_مكرر": "mft.PyMftEntriesIterator",
}

MFT_CONSTS = {
}

IMPORT_MODULES = ['mft']
IMPORT_CHECK = r"(?<![\w.])(?:mft)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MFT_HELP = [
    "# mft - مكتبة mft للغة APL",
]

_MFT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mft_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MFT_CONSTS:
        return MFT_CONSTS[word]
    if word in MFT_FUNCS:
        return MFT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MFT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MFT_TOKEN.sub(_mft_replace, text)
