"""مولّد تلقائياً — مكتبة contextily لـ APL.

مكتبة contextily للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية contextily، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONTEXTILY_FUNCS = {
    "كونتيكستيلي_بلاك_بلاك": "contextily.place.Place",
    "كونتيكستيلي_بلاك_بلاك_بلوت": "contextily.place.Place.plot",
    "كونتيكستيلي_بلوتينج_أضف_اتريبوتيون": "contextily.plotting.add_attribution",
    "كونتيكستيلي_بلوتينج_أضف_باسيماب": "contextily.plotting.add_basemap",
    "كونتيكستيلي_تيل_ب_2_ودو": "contextily.tile.bb2wdw",
    "كونتيكستيلي_تيل_باوندس_2_راستير": "contextily.tile.bounds2raster",
    "كونتيكستيلي_تيل_باوندس_2_يمج": "contextily.tile.bounds2img",
    "كونتيكستيلي_تيل_ضبط_ذاكرة_مؤقتة_دير": "contextily.tile.set_cache_dir",
    "كونتيكستيلي_تيل_هوماني": "contextily.tile.howmany",
    "كونتيكستيلي_تيل_وارب_تيليس": "contextily.tile.warp_tiles",
    "كونتيكستيلي_تيل_وارب_يمج_ترانسفورم": "contextily.tile.warp_img_transform",
}

CONTEXTILY_CONSTS = {
    "كونتيكستيلي_بلاك_ZOOM": "contextily.place.ZOOM",
    "كونتيكستيلي_بلاك_ينتيربولاتيون": "contextily.place.INTERPOLATION",
    "كونتيكستيلي_بلوتينج_ZOOM": "contextily.plotting.ZOOM",
    "كونتيكستيلي_بلوتينج_اتريبوتيون_SIZE": "contextily.plotting.ATTRIBUTION_SIZE",
    "كونتيكستيلي_بلوتينج_ينتيربولاتيون": "contextily.plotting.INTERPOLATION",
    "كونتيكستيلي_تيل_USER_AGENT": "contextily.tile.USER_AGENT",
}

IMPORT_MODULES = ['contextily', 'contextily.place', 'contextily.plotting', 'contextily.tile']
IMPORT_CHECK = r"(?<![\w.])(?:contextily)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONTEXTILY_HELP = [
    "# contextily - مكتبة contextily للغة APL",
]

_CONTEXTILY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _contextily_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONTEXTILY_CONSTS:
        return CONTEXTILY_CONSTS[word]
    if word in CONTEXTILY_FUNCS:
        return CONTEXTILY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONTEXTILY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONTEXTILY_TOKEN.sub(_contextily_replace, text)
