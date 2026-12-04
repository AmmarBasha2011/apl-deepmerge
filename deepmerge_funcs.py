"""مولّد تلقائياً — مكتبة deepmerge لـ APL.

مكتبة deepmerge للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية deepmerge، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DEEPMERGE_FUNCS = {
    "ديبميرج_استثناء_ديب_ميرج_استثناء": "deepmerge.exception.DeepMergeException",
    "ديبميرج_استثناء_ستراتيجي_نوت_فاوند": "deepmerge.exception.StrategyNotFound",
    "ديبميرج_استثناء_ينفاليد_ميرج": "deepmerge.exception.InvalidMerge",
    "ديبميرج_ستراتيجي_ضبط_ضبط_ستراتيجيس": "deepmerge.strategy.set.SetStrategies",
    "ديبميرج_ستراتيجي_ضبط_ضبط_ستراتيجيس_ستراتيجي_اتحاد": "deepmerge.strategy.set.SetStrategies.strategy_union",
    "ديبميرج_ستراتيجي_ضبط_ضبط_ستراتيجيس_ستراتيجي_وفيريد": "deepmerge.strategy.set.SetStrategies.strategy_override",
    "ديبميرج_ستراتيجي_ضبط_ضبط_ستراتيجيس_ستراتيجي_ينتيرسيكت": "deepmerge.strategy.set.SetStrategies.strategy_intersect",
    "ديبميرج_ستراتيجي_فالباك_فالباك_ستراتيجيس": "deepmerge.strategy.fallback.FallbackStrategies",
    "ديبميرج_ستراتيجي_فالباك_فالباك_ستراتيجيس_ستراتيجي_وس_يكسيستينج": "deepmerge.strategy.fallback.FallbackStrategies.strategy_use_existing",
    "ديبميرج_ستراتيجي_فالباك_فالباك_ستراتيجيس_ستراتيجي_وفيريد": "deepmerge.strategy.fallback.FallbackStrategies.strategy_override",
    "ديبميرج_ستراتيجي_قائمة_قائمة_ستراتيجيس": "deepmerge.strategy.list.ListStrategies",
    "ديبميرج_ستراتيجي_قائمة_قائمة_ستراتيجيس_ستراتيجي_ألحق": "deepmerge.strategy.list.ListStrategies.strategy_append",
    "ديبميرج_ستراتيجي_قائمة_قائمة_ستراتيجيس_ستراتيجي_ألحق_فريد": "deepmerge.strategy.list.ListStrategies.strategy_append_unique",
    "ديبميرج_ستراتيجي_قائمة_قائمة_ستراتيجيس_ستراتيجي_بريبيند": "deepmerge.strategy.list.ListStrategies.strategy_prepend",
    "ديبميرج_ستراتيجي_قائمة_قائمة_ستراتيجيس_ستراتيجي_وفيريد": "deepmerge.strategy.list.ListStrategies.strategy_override",
    "ديبميرج_ستراتيجي_قاموس_قاموس_ستراتيجيس": "deepmerge.strategy.dict.DictStrategies",
    "ديبميرج_ستراتيجي_قاموس_قاموس_ستراتيجيس_ستراتيجي_ميرج": "deepmerge.strategy.dict.DictStrategies.strategy_merge",
    "ديبميرج_ستراتيجي_قاموس_قاموس_ستراتيجيس_ستراتيجي_وفيريد": "deepmerge.strategy.dict.DictStrategies.strategy_override",
    "ديبميرج_ستراتيجي_كور_ستراتيجي_قائمة": "deepmerge.strategy.core.StrategyList",
    "ديبميرج_ستراتيجي_نوع_كونفليكت_نوع_كونفليكت_ستراتيجيس": "deepmerge.strategy.type_conflict.TypeConflictStrategies",
    "ديبميرج_ستراتيجي_نوع_كونفليكت_نوع_كونفليكت_ستراتيجيس_ستراتيجي_وس_يكسيستينج": "deepmerge.strategy.type_conflict.TypeConflictStrategies.strategy_use_existing",
    "ديبميرج_ستراتيجي_نوع_كونفليكت_نوع_كونفليكت_ستراتيجيس_ستراتيجي_وفيريد": "deepmerge.strategy.type_conflict.TypeConflictStrategies.strategy_override",
    "ديبميرج_ستراتيجي_نوع_كونفليكت_نوع_كونفليكت_ستراتيجيس_ستراتيجي_وفيريد_يف_نوت_يمبتي": "deepmerge.strategy.type_conflict.TypeConflictStrategies.strategy_override_if_not_empty",
    "ديبميرج_ميرجير_ميرجير": "deepmerge.merger.Merger",
    "ديبميرج_ميرجير_ميرجير_قيمة_ستراتيجي": "deepmerge.merger.Merger.value_strategy",
    "ديبميرج_ميرجير_ميرجير_ميرج": "deepmerge.merger.Merger.merge",
    "ديبميرج_ميرجير_ميرجير_نوع_كونفليكت_ستراتيجي": "deepmerge.merger.Merger.type_conflict_strategy",
    "ديبميرج_يكستينديد_ضبط_يكستينديد_ضبط": "deepmerge.extended_set.ExtendedSet",
}

DEEPMERGE_CONSTS = {
    "ديبميرج_ستراتيجي_ضبط_ضبط_ستراتيجيس_NAME": "deepmerge.strategy.set.SetStrategies.NAME",
    "ديبميرج_ستراتيجي_فالباك_فالباك_ستراتيجيس_NAME": "deepmerge.strategy.fallback.FallbackStrategies.NAME",
    "ديبميرج_ستراتيجي_قائمة_قائمة_ستراتيجيس_NAME": "deepmerge.strategy.list.ListStrategies.NAME",
    "ديبميرج_ستراتيجي_قاموس_قاموس_ستراتيجيس_NAME": "deepmerge.strategy.dict.DictStrategies.NAME",
    "ديبميرج_ستراتيجي_نوع_كونفليكت_نوع_كونفليكت_ستراتيجيس_NAME": "deepmerge.strategy.type_conflict.TypeConflictStrategies.NAME",
}

IMPORT_MODULES = ['deepmerge', 'deepmerge.exception', 'deepmerge.extended_set', 'deepmerge.merger', 'deepmerge.strategy.core', 'deepmerge.strategy.dict', 'deepmerge.strategy.fallback', 'deepmerge.strategy.list', 'deepmerge.strategy.set', 'deepmerge.strategy.type_conflict']
IMPORT_CHECK = r"(?<![\w.])(?:deepmerge)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DEEPMERGE_HELP = [
    "# deepmerge - مكتبة deepmerge للغة APL",
]

_DEEPMERGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _deepmerge_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DEEPMERGE_CONSTS:
        return DEEPMERGE_CONSTS[word]
    if word in DEEPMERGE_FUNCS:
        return DEEPMERGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DEEPMERGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DEEPMERGE_TOKEN.sub(_deepmerge_replace, text)
