"""مولّد تلقائياً — مكتبة pylibjpeg_openjpeg لـ APL.

مكتبة openjpeg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية openjpeg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYLIBJPEG_OPENJPEG_FUNCS = {
    "وبينجبيج_ديبوج_لوجير": "openjpeg.debug_logger",
    "وبينجبيج_وتيلس_جلب_باراميتيرس": "openjpeg.utils.get_parameters",
    "وبينجبيج_وتيلس_جلب_وبينجبيج_فيرسيون": "openjpeg.utils.get_openjpeg_version",
    "وبينجبيج_وتيلس_ديكود": "openjpeg.utils.decode",
    "وبينجبيج_وتيلس_ديكود_بيكسيل_بيانات": "openjpeg.utils.decode_pixel_data",
    "وبينجبيج_وتيلس_فوتوميتريك_ينتيربريتاتيون": "openjpeg.utils.PhotometricInterpretation",
    "وبينجبيج_وتيلس_فيرسيون": "openjpeg.utils.Version",
    "وبينجبيج_وتيلس_ينكود_اري": "openjpeg.utils.encode_array",
    "وبينجبيج_وتيلس_ينكود_بوفير": "openjpeg.utils.encode_buffer",
    "وبينجبيج_وتيلس_ينكود_بيكسيل_بيانات": "openjpeg.utils.encode_pixel_data",
}

PYLIBJPEG_OPENJPEG_CONSTS = {
    "وبينجبيج_وتيلس_TYPE_تشيكينج": "openjpeg.utils.TYPE_CHECKING",
    "وبينجبيج_وتيلس_فوتوميتريك_ينتيربريتاتيون_RGB": "openjpeg.utils.PhotometricInterpretation.RGB",
    "وبينجبيج_وتيلس_فوتوميتريك_ينتيربريتاتيون_YBR_FULL": "openjpeg.utils.PhotometricInterpretation.YBR_FULL",
    "وبينجبيج_وتيلس_فوتوميتريك_ينتيربريتاتيون_YBR_FULL_422": "openjpeg.utils.PhotometricInterpretation.YBR_FULL_422",
    "وبينجبيج_وتيلس_فوتوميتريك_ينتيربريتاتيون_باليت_COLOR": "openjpeg.utils.PhotometricInterpretation.PALETTE_COLOR",
    "وبينجبيج_وتيلس_فوتوميتريك_ينتيربريتاتيون_مونوتشرومي1": "openjpeg.utils.PhotometricInterpretation.MONOCHROME1",
    "وبينجبيج_وتيلس_فوتوميتريك_ينتيربريتاتيون_مونوتشرومي2": "openjpeg.utils.PhotometricInterpretation.MONOCHROME2",
}

IMPORT_MODULES = ['openjpeg', 'openjpeg.utils']
IMPORT_CHECK = r"(?<![\w.])(?:openjpeg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYLIBJPEG_OPENJPEG_HELP = [
    "# pylibjpeg_openjpeg - مكتبة openjpeg للغة APL",
]

_PYLIBJPEG_OPENJPEG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pylibjpeg_openjpeg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYLIBJPEG_OPENJPEG_CONSTS:
        return PYLIBJPEG_OPENJPEG_CONSTS[word]
    if word in PYLIBJPEG_OPENJPEG_FUNCS:
        return PYLIBJPEG_OPENJPEG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYLIBJPEG_OPENJPEG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYLIBJPEG_OPENJPEG_TOKEN.sub(_pylibjpeg_openjpeg_replace, text)
