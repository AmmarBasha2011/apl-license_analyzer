Last updated: 2026-12-08

# مكتبة license_analyzer للغة APL

مكتبة license_analyzer للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `license_analyzer`.

## التثبيت

```
عمار مكتبة تحميل license_analyzer
```

أو من داخل مشروعك:

```apl
استورد license_analyzer
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `license_analyzer`، فلازم تكون متسطبة:

```
pip install license-analyzer
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 19، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليسينس_اناليزير_كلي_فورمات_جسون_اوتبوت` | `license_analyzer.cli.format_json_output` | دالة |
| `ليسينس_اناليزير_كلي_فورمات_كسف_اوتبوت` | `license_analyzer.cli.format_csv_output` | دالة |
| `ليسينس_اناليزير_كلي_فورمات_نص_اوتبوت` | `license_analyzer.cli.format_text_output` | دالة |
| `ليسينس_اناليزير_كلي_مين` | `license_analyzer.cli.main` | دالة |
| `ليسينس_اناليزير_كور_اناليز_ليسينس_ملف` | `license_analyzer.core.analyze_license_file` | دالة |
| `ليسينس_اناليزير_كور_اناليز_ليسينس_نص` | `license_analyzer.core.analyze_license_text` | دالة |
| `ليسينس_اناليزير_كور_داتاباس_ينتري` | `license_analyzer.core.DatabaseEntry` | دالة |
| `ليسينس_اناليزير_كور_طابق_ميثود` | `license_analyzer.core.MatchMethod` | دالة |
| `ليسينس_اناليزير_كور_ليسينس_اناليزير` | `license_analyzer.core.LicenseAnalyzer` | دالة |
| `ليسينس_اناليزير_كور_ليسينس_اناليزير_اناليز_ملف` | `license_analyzer.core.LicenseAnalyzer.analyze_file` | دالة |
| `ليسينس_اناليزير_كور_ليسينس_اناليزير_اناليز_مولتيبل_فيليس` | `license_analyzer.core.LicenseAnalyzer.analyze_multiple_files` | دالة |
| `ليسينس_اناليزير_كور_ليسينس_اناليزير_اناليز_نص` | `license_analyzer.core.LicenseAnalyzer.analyze_text` | دالة |
| `ليسينس_اناليزير_كور_ليسينس_اناليزير_جلب_داتاباس_إحصاءات` | `license_analyzer.core.LicenseAnalyzer.get_database_stats` | دالة |
| `ليسينس_اناليزير_كور_ليسينس_داتاباس` | `license_analyzer.core.LicenseDatabase` | دالة |
| `ليسينس_اناليزير_كور_ليسينس_داتاباس_جلب_كل_ينتريس` | `license_analyzer.core.LicenseDatabase.get_all_entries` | دالة |
| `ليسينس_اناليزير_كور_ليسينس_طابق` | `license_analyzer.core.LicenseMatch` | دالة |
| `ليسينس_اناليزير_وبداتير_ليسينس_وبداتير` | `license_analyzer.updater.LicenseUpdater` | دالة |
| `ليسينس_اناليزير_وبداتير_ليسينس_وبداتير_تشيك_فور_وبداتيس` | `license_analyzer.updater.LicenseUpdater.check_for_updates` | دالة |
| `ليسينس_اناليزير_وبداتير_ليسينس_وبداتير_جلب_سبدكس_بيانات_مسار` | `license_analyzer.updater.LicenseUpdater.get_spdx_data_path` | دالة |
| `ليسينس_اناليزير_كلي_APP_NAME` | `license_analyzer.cli.APP_NAME` | ثابت |
| `ليسينس_اناليزير_كلي_APP_اوثور` | `license_analyzer.cli.APP_AUTHOR` | ثابت |
| `ليسينس_اناليزير_وبداتير_APP_NAME` | `license_analyzer.updater.APP_NAME` | ثابت |
| `ليسينس_اناليزير_وبداتير_APP_اوثور` | `license_analyzer.updater.APP_AUTHOR` | ثابت |
| `ليسينس_اناليزير_وبداتير_SPDX_MAIN_برانتش` | `license_analyzer.updater.SPDX_MAIN_BRANCH` | ثابت |
| `ليسينس_اناليزير_وبداتير_SPDX_جيثوب_API_ريليسيس` | `license_analyzer.updater.SPDX_GITHUB_API_RELEASES` | ثابت |
| `ليسينس_اناليزير_وبداتير_SPDX_جيثوب_REPO_URL` | `license_analyzer.updater.SPDX_GITHUB_REPO_URL` | ثابت |
