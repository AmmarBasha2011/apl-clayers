"""مولّد تلقائياً — مكتبة clayers لـ APL.

مكتبة clayers للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية clayers، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLAYERS_FUNCS = {
    "كليرس_بروتوكولس_كويريابل": "clayers.protocols.Queryable",
    "كليرس_بروتوكولس_كويريابل_كويري": "clayers.protocols.Queryable.query",
    "كليرس_كومبليانك_ترانساكتيون": "clayers.compliance.Transaction",
    "كليرس_كومبليانك_ترانساكتيون_بوت": "clayers.compliance.Transaction.put",
    "كليرس_كومبليانك_ترانساكتيون_رولباك": "clayers.compliance.Transaction.rollback",
    "كليرس_كومبليانك_ترانساكتيون_كوميت": "clayers.compliance.Transaction.commit",
    "كليرس_كومبليانك_ريف_ستور": "clayers.compliance.RefStore",
    "كليرس_كومبليانك_ريف_ستور_احذف_ريف": "clayers.compliance.RefStore.delete_ref",
    "كليرس_كومبليانك_ريف_ستور_جلب_ريف": "clayers.compliance.RefStore.get_ref",
    "كليرس_كومبليانك_ريف_ستور_ضبط_ريف": "clayers.compliance.RefStore.set_ref",
    "كليرس_كومبليانك_ريف_ستور_قائمة_ريفس": "clayers.compliance.RefStore.list_refs",
    "كليرس_كومبليانك_ريف_ستور_كاس_ريف": "clayers.compliance.RefStore.cas_ref",
    "كليرس_كومبليانك_ستور": "clayers.compliance.Store",
    "كليرس_كومبليانك_شغّل_كومبليانك": "clayers.compliance.run_compliance",
    "كليرس_كومبليانك_كومبليانك_تيستس": "clayers.compliance.compliance_tests",
    "كليرس_كومبليانك_كويري_ستور": "clayers.compliance.QueryStore",
    "كليرس_كومبليانك_كويري_ستور_كويري_دوكومينت": "clayers.compliance.QueryStore.query_document",
    "كليرس_كومبليانك_وبجيكت_ستور": "clayers.compliance.ObjectStore",
    "كليرس_كومبليانك_وبجيكت_ستور_ترانساكتيون": "clayers.compliance.ObjectStore.transaction",
    "كليرس_كومبليانك_وبجيكت_ستور_جلب": "clayers.compliance.ObjectStore.get",
    "كليرس_كومبليانك_وبجيكت_ستور_جلب_حسب_ينكلوسيف_هاش": "clayers.compliance.ObjectStore.get_by_inclusive_hash",
    "كليرس_كومبليانك_وبجيكت_ستور_يحتوي": "clayers.compliance.ObjectStore.contains",
}

CLAYERS_CONSTS = {
}

IMPORT_MODULES = ['clayers', 'clayers.compliance', 'clayers.protocols']
IMPORT_CHECK = r"(?<![\w.])(?:clayers)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLAYERS_HELP = [
    "# clayers - مكتبة clayers للغة APL",
]

_CLAYERS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _clayers_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLAYERS_CONSTS:
        return CLAYERS_CONSTS[word]
    if word in CLAYERS_FUNCS:
        return CLAYERS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLAYERS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLAYERS_TOKEN.sub(_clayers_replace, text)
