"""مولّد تلقائياً — مكتبة parameterizable لـ APL.

مكتبة parameterizable للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية parameterizable، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PARAMETERIZABLE_FUNCS = {
    "باراميتيريزابل_باراميتيريزابل_باراميتيريزابل_كلاس": "parameterizable.parameterizable.ParameterizableClass",
    "باراميتيريزابل_باراميتيريزابل_باراميتيريزابل_كلاس_جلب_افتراضي_بارامس": "parameterizable.parameterizable.ParameterizableClass.get_default_params",
    "باراميتيريزابل_باراميتيريزابل_باراميتيريزابل_كلاس_جلب_افتراضي_جسبارامس": "parameterizable.parameterizable.ParameterizableClass.get_default_jsparams",
    "باراميتيريزابل_باراميتيريزابل_باراميتيريزابل_كلاس_جلب_اوكسيلياري_بارامس": "parameterizable.parameterizable.ParameterizableClass.get_auxiliary_params",
    "باراميتيريزابل_باراميتيريزابل_باراميتيريزابل_كلاس_جلب_اوكسيلياري_جسبارامس": "parameterizable.parameterizable.ParameterizableClass.get_auxiliary_jsparams",
    "باراميتيريزابل_باراميتيريزابل_باراميتيريزابل_كلاس_جلب_بارامس": "parameterizable.parameterizable.ParameterizableClass.get_params",
    "باراميتيريزابل_باراميتيريزابل_باراميتيريزابل_كلاس_جلب_جسبارامس": "parameterizable.parameterizable.ParameterizableClass.get_jsparams",
    "باراميتيريزابل_باراميتيريزابل_باراميتيريزابل_كلاس_جلب_يسينتيال_بارامس": "parameterizable.parameterizable.ParameterizableClass.get_essential_params",
    "باراميتيريزابل_باراميتيريزابل_باراميتيريزابل_كلاس_جلب_يسينتيال_جسبارامس": "parameterizable.parameterizable.ParameterizableClass.get_essential_jsparams",
    "باراميتيريزابل_جسون_بروسيسور_اكسيس_جسبارامس": "parameterizable.json_processor.access_jsparams",
    "باراميتيريزابل_جسون_بروسيسور_حدّث_جسبارامس": "parameterizable.json_processor.update_jsparams",
    "باراميتيريزابل_جسون_بروسيسور_دومبجس": "parameterizable.json_processor.dumpjs",
    "باراميتيريزابل_جسون_بروسيسور_لودجس": "parameterizable.json_processor.loadjs",
    "باراميتيريزابل_قاموس_سورتير_رتّب_قاموس_حسب_مفاتيح": "parameterizable.dict_sorter.sort_dict_by_keys",
    "باراميتيريزابل_نوت_بيكلابل_نوت_بيكلابل_كلاس": "parameterizable.not_picklable.NotPicklableClass",
}

PARAMETERIZABLE_CONSTS = {
}

IMPORT_MODULES = ['parameterizable', 'parameterizable.dict_sorter', 'parameterizable.json_processor', 'parameterizable.not_picklable', 'parameterizable.parameterizable']
IMPORT_CHECK = r"(?<![\w.])(?:parameterizable)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PARAMETERIZABLE_HELP = [
    "# parameterizable - مكتبة parameterizable للغة APL",
]

_PARAMETERIZABLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _parameterizable_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PARAMETERIZABLE_CONSTS:
        return PARAMETERIZABLE_CONSTS[word]
    if word in PARAMETERIZABLE_FUNCS:
        return PARAMETERIZABLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PARAMETERIZABLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PARAMETERIZABLE_TOKEN.sub(_parameterizable_replace, text)
