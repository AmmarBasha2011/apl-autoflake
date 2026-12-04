# مكتبة autoflake للغة APL

مكتبة autoflake للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `autoflake`.

## التثبيت

```
عمار مكتبة تحميل autoflake
```

أو من داخل مشروعك:

```apl
استورد autoflake
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `autoflake`، فلازم تكون متسطبة:

```
pip install autoflake
```

## الكلمات اللي بتضيفها

**51 عنصراً عربياً** (الدوال: 50، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اوتوفلاك_إنشاء_مفتاح_إلى_ميساجيس_قاموس` | `autoflake.create_key_to_messages_dict` | دالة |
| `اوتوفلاك_افتح_ويث_ينكودينج` | `autoflake.open_with_encoding` | دالة |
| `اوتوفلاك_بروسيس_إعداد_ملف` | `autoflake.process_config_file` | دالة |
| `اوتوفلاك_بروسيس_بيبروجيكت_تومل` | `autoflake.process_pyproject_toml` | دالة |
| `اوتوفلاك_بريك_وب_يمبورت` | `autoflake.break_up_import` | دالة |
| `اوتوفلاك_بيندينج_فيكس` | `autoflake.PendingFix` | دالة |
| `اوتوفلاك_تشيك` | `autoflake.check` | دالة |
| `اوتوفلاك_جد_اند_بروسيس_إعداد` | `autoflake.find_and_process_config` | دالة |
| `اوتوفلاك_جد_فيليس` | `autoflake.find_files` | دالة |
| `اوتوفلاك_جلب_ديف_نص` | `autoflake.get_diff_text` | دالة |
| `اوتوفلاك_جلب_سطر_يندينج` | `autoflake.get_line_ending` | دالة |
| `اوتوفلاك_جلب_ميساجيس_حسب_سطر` | `autoflake.get_messages_by_line` | دالة |
| `اوتوفلاك_جلب_يندينتاتيون` | `autoflake.get_indentation` | دالة |
| `اوتوفلاك_دوبليكات_مفتاح_سطر_أرقام` | `autoflake.duplicate_key_line_numbers` | دالة |
| `اوتوفلاك_ديتيكت_ينكودينج` | `autoflake.detect_encoding` | دالة |
| `اوتوفلاك_ستار_يمبورت_وساج_ونديفينيد_اسم` | `autoflake.star_import_usage_undefined_name` | دالة |
| `اوتوفلاك_ستار_يمبورت_وسيد_سطر_أرقام` | `autoflake.star_import_used_line_numbers` | دالة |
| `اوتوفلاك_ستاندارد_باثس` | `autoflake.standard_paths` | دالة |
| `اوتوفلاك_ستاندارد_باكاج_ناميس` | `autoflake.standard_package_names` | دالة |
| `اوتوفلاك_ستوب_ملف` | `autoflake.StubFile` | دالة |
| `اوتوفلاك_ستوب_ملف_اكتب` | `autoflake.StubFile.write` | دالة |
| `اوتوفلاك_صفّي_دوبليكات_مفتاح` | `autoflake.filter_duplicate_key` | دالة |
| `اوتوفلاك_صفّي_ستار_يمبورت` | `autoflake.filter_star_import` | دالة |
| `اوتوفلاك_صفّي_فروم_يمبورت` | `autoflake.filter_from_import` | دالة |
| `اوتوفلاك_صفّي_كود` | `autoflake.filter_code` | دالة |
| `اوتوفلاك_صفّي_مولتيلين_يمبورت` | `autoflake.FilterMultilineImport` | دالة |
| `اوتوفلاك_صفّي_مولتيلين_يمبورت_اناليز` | `autoflake.FilterMultilineImport.analyze` | دالة |
| `اوتوفلاك_صفّي_مولتيلين_يمبورت_فيكس` | `autoflake.FilterMultilineImport.fix` | دالة |
| `اوتوفلاك_صفّي_مولتيلين_يمبورت_هل_وفير` | `autoflake.FilterMultilineImport.is_over` | دالة |
| `اوتوفلاك_صفّي_وسيليس_باس` | `autoflake.filter_useless_pass` | دالة |
| `اوتوفلاك_صفّي_ونوسيد_فاريابل` | `autoflake.filter_unused_variable` | دالة |
| `اوتوفلاك_صفّي_ونوسيد_يمبورت` | `autoflake.filter_unused_import` | دالة |
| `اوتوفلاك_طابق_ملف` | `autoflake.match_file` | دالة |
| `اوتوفلاك_فيكس_كود` | `autoflake.fix_code` | دالة |
| `اوتوفلاك_فيكس_ملف` | `autoflake.fix_file` | دالة |
| `اوتوفلاك_قائمة_ريبورتير` | `autoflake.ListReporter` | دالة |
| `اوتوفلاك_قائمة_ريبورتير_فلاك` | `autoflake.ListReporter.flake` | دالة |
| `اوتوفلاك_قاموس_ينتري_يملك_مفتاح` | `autoflake.dict_entry_has_key` | دالة |
| `اوتوفلاك_مولتيلين_ستاتيمينت` | `autoflake.multiline_statement` | دالة |
| `اوتوفلاك_مولتيلين_يمبورت` | `autoflake.multiline_import` | دالة |
| `اوتوفلاك_ميرج_كونفيجوراتيون_ملف` | `autoflake.merge_configuration_file` | دالة |
| `اوتوفلاك_مين` | `autoflake.main` | دالة |
| `اوتوفلاك_هل_استثناء_ملف` | `autoflake.is_exclude_file` | دالة |
| `اوتوفلاك_هل_بيثون_ملف` | `autoflake.is_python_file` | دالة |
| `اوتوفلاك_هل_ليتيرال_ور_اسم` | `autoflake.is_literal_or_name` | دالة |
| `اوتوفلاك_وسيليس_باس_سطر_أرقام` | `autoflake.useless_pass_line_numbers` | دالة |
| `اوتوفلاك_ونوسيد_فاريابل_سطر_أرقام` | `autoflake.unused_variable_line_numbers` | دالة |
| `اوتوفلاك_ونوسيد_يمبورت_سطر_أرقام` | `autoflake.unused_import_line_numbers` | دالة |
| `اوتوفلاك_ونوسيد_يمبورت_مودول_اسم` | `autoflake.unused_import_module_name` | دالة |
| `اوتوفلاك_يكستراكت_باكاج_اسم` | `autoflake.extract_package_name` | دالة |
| `اوتوفلاك_MAX_بيثون_FILE_ديتيكتيون_BYTES` | `autoflake.MAX_PYTHON_FILE_DETECTION_BYTES` | ثابت |
