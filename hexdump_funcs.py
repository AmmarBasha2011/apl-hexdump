"""مولّد تلقائياً — مكتبة hexdump لـ APL.

مكتبة hexdump للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hexdump، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HEXDUMP_FUNCS = {
    "هيكسدومب_تشونكريد": "hexdump.chunkread",
    "هيكسدومب_تشونكس": "hexdump.chunks",
    "هيكسدومب_جينتشونكس": "hexdump.genchunks",
    "هيكسدومب_دومبجين": "hexdump.dumpgen",
    "هيكسدومب_ديهيكس": "hexdump.dehex",
    "هيكسدومب_رونتيست": "hexdump.runtest",
    "هيكسدومب_ريستور": "hexdump.restore",
    "هيكسدومب_فرّغ": "hexdump.dump",
    "هيكسدومب_مين": "hexdump.main",
    "هيكسدومب_نورماليز_بي": "hexdump.normalize_py",
    "هيكسدومب_هيكسدومب": "hexdump.hexdump",
}

HEXDUMP_CONSTS = {
    "هيكسدومب_PY3K": "hexdump.PY3K",
}

IMPORT_MODULES = ['hexdump']
IMPORT_CHECK = r"(?<![\w.])(?:hexdump)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HEXDUMP_HELP = [
    "# hexdump - مكتبة hexdump للغة APL",
]

_HEXDUMP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hexdump_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HEXDUMP_CONSTS:
        return HEXDUMP_CONSTS[word]
    if word in HEXDUMP_FUNCS:
        return HEXDUMP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HEXDUMP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HEXDUMP_TOKEN.sub(_hexdump_replace, text)
