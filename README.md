Last updated: 2026-12-04

# مكتبة deepmerge للغة APL

مكتبة deepmerge للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `deepmerge`.

## التثبيت

```
عمار مكتبة تحميل deepmerge
```

أو من داخل مشروعك:

```apl
استورد deepmerge
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `deepmerge`، فلازم تكون متسطبة:

```
pip install deepmerge
```

## الكلمات اللي بتضيفها

**33 عنصراً عربياً** (الدوال: 28، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديبميرج_استثناء_ديب_ميرج_استثناء` | `deepmerge.exception.DeepMergeException` | دالة |
| `ديبميرج_استثناء_ستراتيجي_نوت_فاوند` | `deepmerge.exception.StrategyNotFound` | دالة |
| `ديبميرج_استثناء_ينفاليد_ميرج` | `deepmerge.exception.InvalidMerge` | دالة |
| `ديبميرج_ستراتيجي_ضبط_ضبط_ستراتيجيس` | `deepmerge.strategy.set.SetStrategies` | دالة |
| `ديبميرج_ستراتيجي_ضبط_ضبط_ستراتيجيس_ستراتيجي_اتحاد` | `deepmerge.strategy.set.SetStrategies.strategy_union` | دالة |
| `ديبميرج_ستراتيجي_ضبط_ضبط_ستراتيجيس_ستراتيجي_وفيريد` | `deepmerge.strategy.set.SetStrategies.strategy_override` | دالة |
| `ديبميرج_ستراتيجي_ضبط_ضبط_ستراتيجيس_ستراتيجي_ينتيرسيكت` | `deepmerge.strategy.set.SetStrategies.strategy_intersect` | دالة |
| `ديبميرج_ستراتيجي_فالباك_فالباك_ستراتيجيس` | `deepmerge.strategy.fallback.FallbackStrategies` | دالة |
| `ديبميرج_ستراتيجي_فالباك_فالباك_ستراتيجيس_ستراتيجي_وس_يكسيستينج` | `deepmerge.strategy.fallback.FallbackStrategies.strategy_use_existing` | دالة |
| `ديبميرج_ستراتيجي_فالباك_فالباك_ستراتيجيس_ستراتيجي_وفيريد` | `deepmerge.strategy.fallback.FallbackStrategies.strategy_override` | دالة |
| `ديبميرج_ستراتيجي_قائمة_قائمة_ستراتيجيس` | `deepmerge.strategy.list.ListStrategies` | دالة |
| `ديبميرج_ستراتيجي_قائمة_قائمة_ستراتيجيس_ستراتيجي_ألحق` | `deepmerge.strategy.list.ListStrategies.strategy_append` | دالة |
| `ديبميرج_ستراتيجي_قائمة_قائمة_ستراتيجيس_ستراتيجي_ألحق_فريد` | `deepmerge.strategy.list.ListStrategies.strategy_append_unique` | دالة |
| `ديبميرج_ستراتيجي_قائمة_قائمة_ستراتيجيس_ستراتيجي_بريبيند` | `deepmerge.strategy.list.ListStrategies.strategy_prepend` | دالة |
| `ديبميرج_ستراتيجي_قائمة_قائمة_ستراتيجيس_ستراتيجي_وفيريد` | `deepmerge.strategy.list.ListStrategies.strategy_override` | دالة |
| `ديبميرج_ستراتيجي_قاموس_قاموس_ستراتيجيس` | `deepmerge.strategy.dict.DictStrategies` | دالة |
| `ديبميرج_ستراتيجي_قاموس_قاموس_ستراتيجيس_ستراتيجي_ميرج` | `deepmerge.strategy.dict.DictStrategies.strategy_merge` | دالة |
| `ديبميرج_ستراتيجي_قاموس_قاموس_ستراتيجيس_ستراتيجي_وفيريد` | `deepmerge.strategy.dict.DictStrategies.strategy_override` | دالة |
| `ديبميرج_ستراتيجي_كور_ستراتيجي_قائمة` | `deepmerge.strategy.core.StrategyList` | دالة |
| `ديبميرج_ستراتيجي_نوع_كونفليكت_نوع_كونفليكت_ستراتيجيس` | `deepmerge.strategy.type_conflict.TypeConflictStrategies` | دالة |
| `ديبميرج_ستراتيجي_نوع_كونفليكت_نوع_كونفليكت_ستراتيجيس_ستراتيجي_وس_يكسيستينج` | `deepmerge.strategy.type_conflict.TypeConflictStrategies.strategy_use_existing` | دالة |
| `ديبميرج_ستراتيجي_نوع_كونفليكت_نوع_كونفليكت_ستراتيجيس_ستراتيجي_وفيريد` | `deepmerge.strategy.type_conflict.TypeConflictStrategies.strategy_override` | دالة |
| `ديبميرج_ستراتيجي_نوع_كونفليكت_نوع_كونفليكت_ستراتيجيس_ستراتيجي_وفيريد_يف_نوت_يمبتي` | `deepmerge.strategy.type_conflict.TypeConflictStrategies.strategy_override_if_not_empty` | دالة |
| `ديبميرج_ميرجير_ميرجير` | `deepmerge.merger.Merger` | دالة |
| `ديبميرج_ميرجير_ميرجير_قيمة_ستراتيجي` | `deepmerge.merger.Merger.value_strategy` | دالة |
| `ديبميرج_ميرجير_ميرجير_ميرج` | `deepmerge.merger.Merger.merge` | دالة |
| `ديبميرج_ميرجير_ميرجير_نوع_كونفليكت_ستراتيجي` | `deepmerge.merger.Merger.type_conflict_strategy` | دالة |
| `ديبميرج_يكستينديد_ضبط_يكستينديد_ضبط` | `deepmerge.extended_set.ExtendedSet` | دالة |
| `ديبميرج_ستراتيجي_ضبط_ضبط_ستراتيجيس_NAME` | `deepmerge.strategy.set.SetStrategies.NAME` | ثابت |
| `ديبميرج_ستراتيجي_فالباك_فالباك_ستراتيجيس_NAME` | `deepmerge.strategy.fallback.FallbackStrategies.NAME` | ثابت |
| `ديبميرج_ستراتيجي_قائمة_قائمة_ستراتيجيس_NAME` | `deepmerge.strategy.list.ListStrategies.NAME` | ثابت |
| `ديبميرج_ستراتيجي_قاموس_قاموس_ستراتيجيس_NAME` | `deepmerge.strategy.dict.DictStrategies.NAME` | ثابت |
| `ديبميرج_ستراتيجي_نوع_كونفليكت_نوع_كونفليكت_ستراتيجيس_NAME` | `deepmerge.strategy.type_conflict.TypeConflictStrategies.NAME` | ثابت |
