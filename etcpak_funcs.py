"""مولّد تلقائياً — مكتبة etcpak لـ APL.

مكتبة etcpak للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية etcpak، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ETCPAK_FUNCS = {
    "يتكباك_BC_7_كومبريس_بلوك_بارامس": "etcpak.BC7CompressBlockParams",
    "يتكباك_BC_7_كومبريس_بلوك_بارامس_ينيت_بيرسيبتوال_ويغتس": "etcpak.BC7CompressBlockParams.init_perceptual_weights",
    "يتكباك_BC_7_كومبريس_بلوك_بارامس_ينيت_لينير_ويغتس": "etcpak.BC7CompressBlockParams.init_linear_weights",
    "يتكباك_جلب_وس_مولتيثريدينج": "etcpak.get_use_multithreading",
    "يتكباك_ضبط_وس_هيوريستيكس": "etcpak.set_use_heuristics",
    "يتكباك_كومبريس_إلى_يتك_1_الفا": "etcpak.compress_to_etc1_alpha",
    "يتكباك_كومبريس_إلى_يتك_2_الفا": "etcpak.compress_to_etc2_alpha",
}

ETCPAK_CONSTS = {
}

IMPORT_MODULES = ['etcpak']
IMPORT_CHECK = r"(?<![\w.])(?:etcpak)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ETCPAK_HELP = [
    "# etcpak - مكتبة etcpak للغة APL",
]

_ETCPAK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _etcpak_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ETCPAK_CONSTS:
        return ETCPAK_CONSTS[word]
    if word in ETCPAK_FUNCS:
        return ETCPAK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ETCPAK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ETCPAK_TOKEN.sub(_etcpak_replace, text)
