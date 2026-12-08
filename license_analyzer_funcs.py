"""مولّد تلقائياً — مكتبة license_analyzer لـ APL.

مكتبة license_analyzer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية license_analyzer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LICENSE_ANALYZER_FUNCS = {
    "ليسينس_اناليزير_كلي_فورمات_جسون_اوتبوت": "license_analyzer.cli.format_json_output",
    "ليسينس_اناليزير_كلي_فورمات_كسف_اوتبوت": "license_analyzer.cli.format_csv_output",
    "ليسينس_اناليزير_كلي_فورمات_نص_اوتبوت": "license_analyzer.cli.format_text_output",
    "ليسينس_اناليزير_كلي_مين": "license_analyzer.cli.main",
    "ليسينس_اناليزير_كور_اناليز_ليسينس_ملف": "license_analyzer.core.analyze_license_file",
    "ليسينس_اناليزير_كور_اناليز_ليسينس_نص": "license_analyzer.core.analyze_license_text",
    "ليسينس_اناليزير_كور_داتاباس_ينتري": "license_analyzer.core.DatabaseEntry",
    "ليسينس_اناليزير_كور_طابق_ميثود": "license_analyzer.core.MatchMethod",
    "ليسينس_اناليزير_كور_ليسينس_اناليزير": "license_analyzer.core.LicenseAnalyzer",
    "ليسينس_اناليزير_كور_ليسينس_اناليزير_اناليز_ملف": "license_analyzer.core.LicenseAnalyzer.analyze_file",
    "ليسينس_اناليزير_كور_ليسينس_اناليزير_اناليز_مولتيبل_فيليس": "license_analyzer.core.LicenseAnalyzer.analyze_multiple_files",
    "ليسينس_اناليزير_كور_ليسينس_اناليزير_اناليز_نص": "license_analyzer.core.LicenseAnalyzer.analyze_text",
    "ليسينس_اناليزير_كور_ليسينس_اناليزير_جلب_داتاباس_إحصاءات": "license_analyzer.core.LicenseAnalyzer.get_database_stats",
    "ليسينس_اناليزير_كور_ليسينس_داتاباس": "license_analyzer.core.LicenseDatabase",
    "ليسينس_اناليزير_كور_ليسينس_داتاباس_جلب_كل_ينتريس": "license_analyzer.core.LicenseDatabase.get_all_entries",
    "ليسينس_اناليزير_كور_ليسينس_طابق": "license_analyzer.core.LicenseMatch",
    "ليسينس_اناليزير_وبداتير_ليسينس_وبداتير": "license_analyzer.updater.LicenseUpdater",
    "ليسينس_اناليزير_وبداتير_ليسينس_وبداتير_تشيك_فور_وبداتيس": "license_analyzer.updater.LicenseUpdater.check_for_updates",
    "ليسينس_اناليزير_وبداتير_ليسينس_وبداتير_جلب_سبدكس_بيانات_مسار": "license_analyzer.updater.LicenseUpdater.get_spdx_data_path",
}

LICENSE_ANALYZER_CONSTS = {
    "ليسينس_اناليزير_كلي_APP_NAME": "license_analyzer.cli.APP_NAME",
    "ليسينس_اناليزير_كلي_APP_اوثور": "license_analyzer.cli.APP_AUTHOR",
    "ليسينس_اناليزير_وبداتير_APP_NAME": "license_analyzer.updater.APP_NAME",
    "ليسينس_اناليزير_وبداتير_APP_اوثور": "license_analyzer.updater.APP_AUTHOR",
    "ليسينس_اناليزير_وبداتير_SPDX_MAIN_برانتش": "license_analyzer.updater.SPDX_MAIN_BRANCH",
    "ليسينس_اناليزير_وبداتير_SPDX_جيثوب_API_ريليسيس": "license_analyzer.updater.SPDX_GITHUB_API_RELEASES",
    "ليسينس_اناليزير_وبداتير_SPDX_جيثوب_REPO_URL": "license_analyzer.updater.SPDX_GITHUB_REPO_URL",
}

IMPORT_MODULES = ['license_analyzer', 'license_analyzer.cli', 'license_analyzer.core', 'license_analyzer.updater']
IMPORT_CHECK = r"(?<![\w.])(?:license_analyzer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LICENSE_ANALYZER_HELP = [
    "# license_analyzer - مكتبة license_analyzer للغة APL",
]

_LICENSE_ANALYZER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _license_analyzer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LICENSE_ANALYZER_CONSTS:
        return LICENSE_ANALYZER_CONSTS[word]
    if word in LICENSE_ANALYZER_FUNCS:
        return LICENSE_ANALYZER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LICENSE_ANALYZER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LICENSE_ANALYZER_TOKEN.sub(_license_analyzer_replace, text)
