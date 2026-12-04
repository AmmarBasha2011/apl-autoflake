"""مولّد تلقائياً — مكتبة autoflake لـ APL.

مكتبة autoflake للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية autoflake، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AUTOFLAKE_FUNCS = {
    "اوتوفلاك_إنشاء_مفتاح_إلى_ميساجيس_قاموس": "autoflake.create_key_to_messages_dict",
    "اوتوفلاك_افتح_ويث_ينكودينج": "autoflake.open_with_encoding",
    "اوتوفلاك_بروسيس_إعداد_ملف": "autoflake.process_config_file",
    "اوتوفلاك_بروسيس_بيبروجيكت_تومل": "autoflake.process_pyproject_toml",
    "اوتوفلاك_بريك_وب_يمبورت": "autoflake.break_up_import",
    "اوتوفلاك_بيندينج_فيكس": "autoflake.PendingFix",
    "اوتوفلاك_تشيك": "autoflake.check",
    "اوتوفلاك_جد_اند_بروسيس_إعداد": "autoflake.find_and_process_config",
    "اوتوفلاك_جد_فيليس": "autoflake.find_files",
    "اوتوفلاك_جلب_ديف_نص": "autoflake.get_diff_text",
    "اوتوفلاك_جلب_سطر_يندينج": "autoflake.get_line_ending",
    "اوتوفلاك_جلب_ميساجيس_حسب_سطر": "autoflake.get_messages_by_line",
    "اوتوفلاك_جلب_يندينتاتيون": "autoflake.get_indentation",
    "اوتوفلاك_دوبليكات_مفتاح_سطر_أرقام": "autoflake.duplicate_key_line_numbers",
    "اوتوفلاك_ديتيكت_ينكودينج": "autoflake.detect_encoding",
    "اوتوفلاك_ستار_يمبورت_وساج_ونديفينيد_اسم": "autoflake.star_import_usage_undefined_name",
    "اوتوفلاك_ستار_يمبورت_وسيد_سطر_أرقام": "autoflake.star_import_used_line_numbers",
    "اوتوفلاك_ستاندارد_باثس": "autoflake.standard_paths",
    "اوتوفلاك_ستاندارد_باكاج_ناميس": "autoflake.standard_package_names",
    "اوتوفلاك_ستوب_ملف": "autoflake.StubFile",
    "اوتوفلاك_ستوب_ملف_اكتب": "autoflake.StubFile.write",
    "اوتوفلاك_صفّي_دوبليكات_مفتاح": "autoflake.filter_duplicate_key",
    "اوتوفلاك_صفّي_ستار_يمبورت": "autoflake.filter_star_import",
    "اوتوفلاك_صفّي_فروم_يمبورت": "autoflake.filter_from_import",
    "اوتوفلاك_صفّي_كود": "autoflake.filter_code",
    "اوتوفلاك_صفّي_مولتيلين_يمبورت": "autoflake.FilterMultilineImport",
    "اوتوفلاك_صفّي_مولتيلين_يمبورت_اناليز": "autoflake.FilterMultilineImport.analyze",
    "اوتوفلاك_صفّي_مولتيلين_يمبورت_فيكس": "autoflake.FilterMultilineImport.fix",
    "اوتوفلاك_صفّي_مولتيلين_يمبورت_هل_وفير": "autoflake.FilterMultilineImport.is_over",
    "اوتوفلاك_صفّي_وسيليس_باس": "autoflake.filter_useless_pass",
    "اوتوفلاك_صفّي_ونوسيد_فاريابل": "autoflake.filter_unused_variable",
    "اوتوفلاك_صفّي_ونوسيد_يمبورت": "autoflake.filter_unused_import",
    "اوتوفلاك_طابق_ملف": "autoflake.match_file",
    "اوتوفلاك_فيكس_كود": "autoflake.fix_code",
    "اوتوفلاك_فيكس_ملف": "autoflake.fix_file",
    "اوتوفلاك_قائمة_ريبورتير": "autoflake.ListReporter",
    "اوتوفلاك_قائمة_ريبورتير_فلاك": "autoflake.ListReporter.flake",
    "اوتوفلاك_قاموس_ينتري_يملك_مفتاح": "autoflake.dict_entry_has_key",
    "اوتوفلاك_مولتيلين_ستاتيمينت": "autoflake.multiline_statement",
    "اوتوفلاك_مولتيلين_يمبورت": "autoflake.multiline_import",
    "اوتوفلاك_ميرج_كونفيجوراتيون_ملف": "autoflake.merge_configuration_file",
    "اوتوفلاك_مين": "autoflake.main",
    "اوتوفلاك_هل_استثناء_ملف": "autoflake.is_exclude_file",
    "اوتوفلاك_هل_بيثون_ملف": "autoflake.is_python_file",
    "اوتوفلاك_هل_ليتيرال_ور_اسم": "autoflake.is_literal_or_name",
    "اوتوفلاك_وسيليس_باس_سطر_أرقام": "autoflake.useless_pass_line_numbers",
    "اوتوفلاك_ونوسيد_فاريابل_سطر_أرقام": "autoflake.unused_variable_line_numbers",
    "اوتوفلاك_ونوسيد_يمبورت_سطر_أرقام": "autoflake.unused_import_line_numbers",
    "اوتوفلاك_ونوسيد_يمبورت_مودول_اسم": "autoflake.unused_import_module_name",
    "اوتوفلاك_يكستراكت_باكاج_اسم": "autoflake.extract_package_name",
}

AUTOFLAKE_CONSTS = {
    "اوتوفلاك_MAX_بيثون_FILE_ديتيكتيون_BYTES": "autoflake.MAX_PYTHON_FILE_DETECTION_BYTES",
}

IMPORT_MODULES = ['autoflake']
IMPORT_CHECK = r"(?<![\w.])(?:autoflake)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AUTOFLAKE_HELP = [
    "# autoflake - مكتبة autoflake للغة APL",
]

_AUTOFLAKE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _autoflake_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AUTOFLAKE_CONSTS:
        return AUTOFLAKE_CONSTS[word]
    if word in AUTOFLAKE_FUNCS:
        return AUTOFLAKE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AUTOFLAKE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AUTOFLAKE_TOKEN.sub(_autoflake_replace, text)
