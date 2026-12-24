"""مولّد تلقائياً — مكتبة acmc لـ APL.

مكتبة acmc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية acmc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ACMC_FUNCS = {
    "اكمك_بارس_اتك": "acmc.parse.Atc",
    "اكمك_بارس_اقرأ_2": "acmc.parse.Read2",
    "اكمك_بارس_اقرأ_3": "acmc.parse.Read3",
    "اكمك_بارس_بروتو": "acmc.parse.Proto",
    "اكمك_بارس_بروتو_بروسيس": "acmc.parse.Proto.process",
    "اكمك_بارس_بروتو_ريس_استثناء": "acmc.parse.Proto.raise_exception",
    "اكمك_بارس_بروتو_فيريفي": "acmc.parse.Proto.verify",
    "اكمك_بارس_بروتو_ين_داتاباس": "acmc.parse.Proto.in_database",
    "اكمك_بارس_سنوميد": "acmc.parse.Snomed",
    "اكمك_بارس_كبرد": "acmc.parse.Cprd",
    "اكمك_بارس_كود_نوع_بارسير": "acmc.parse.CodeTypeParser",
    "اكمك_بارس_كوديس_خطأ": "acmc.parse.CodesError",
    "اكمك_بارس_ميد": "acmc.parse.Med",
    "اكمك_بارس_وبكس_4": "acmc.parse.Opcs4",
    "اكمك_بارس_يكد_10": "acmc.parse.Icd10",
    "اكمك_بارس_ينفاليد_كوديس_استثناء": "acmc.parse.InvalidCodesException",
    "اكمك_ترود_إنشاء_طبّق_ديريكتوريس": "acmc.trud.create_map_directories",
    "اكمك_ترود_جلب_ريليسيس": "acmc.trud.get_releases",
    "اكمك_ترود_دونلود_ريليس_ملف": "acmc.trud.download_release_file",
    "اكمك_ترود_فاليدات_دونلود_هاش": "acmc.trud.validate_download_hash",
    "اكمك_ترود_فك_الضم_دونلود": "acmc.trud.unzip_download",
    "اكمك_ترود_يكستراكت_نهس_اقرأ_بروسير": "acmc.trud.extract_nhs_read_browser",
    "اكمك_ترود_يكستراكت_نهس_بيانات_ميجراتيونس": "acmc.trud.extract_nhs_data_migrations",
    "اكمك_ترود_يكستراكت_وبسك_4": "acmc.trud.extract_opsc4",
    "اكمك_ترود_يكستراكت_يكد_10": "acmc.trud.extract_icd10",
    "اكمك_ترود_ينستال": "acmc.trud.install",
    "اكمك_تسجيل_إعداد_سيتوب_لوجير": "acmc.logging_config.setup_logger",
    "اكمك_تسجيل_إعداد_ضبط_سجل_ليفيل": "acmc.logging_config.set_log_level",
    "اكمك_فين_أضف_ميتاداتا": "acmc.phen.add_metadata",
    "اكمك_فين_اكتب_فوكاب_فيرسيون": "acmc.phen.write_vocab_version",
    "اكمك_فين_انسخ": "acmc.phen.copy",
    "اكمك_فين_بوبليش": "acmc.phen.publish",
    "اكمك_فين_ترانسلات_كوديس": "acmc.phen.translate_codes",
    "اكمك_فين_ديف": "acmc.phen.diff",
    "اكمك_فين_ديف_إعداد": "acmc.phen.diff_config",
    "اكمك_فين_ديف_طبّق_فيليس": "acmc.phen.diff_map_files",
    "اكمك_فين_ديف_فين": "acmc.phen.diff_phen",
    "اكمك_فين_طبّق": "acmc.phen.map",
    "اكمك_فين_فاليدات": "acmc.phen.validate",
    "اكمك_فين_فورك": "acmc.phen.fork",
    "اكمك_فين_فين_فاليداتيون_استثناء": "acmc.phen.PhenValidationException",
    "اكمك_فين_يكسبورت": "acmc.phen.export",
    "اكمك_فين_يكستراكت_كونسيبتس": "acmc.phen.extract_concepts",
    "اكمك_فين_ينيت": "acmc.phen.init",
    "اكمك_مين_مين": "acmc.main.main",
    "اكمك_وتيل_كوتيد_دومبير": "acmc.util.QuotedDumper",
    "اكمك_وتيل_كوتيد_دومبير_ينكريس_يندينت": "acmc.util.QuotedDumper.increase_indent",
    "اكمك_وموب_احذف": "acmc.omop.delete",
    "اكمك_وموب_اكتب_فيرسيون_ملف": "acmc.omop.write_version_file",
    "اكمك_وموب_امسح": "acmc.omop.clear",
    "اكمك_وموب_تابل_يكسيستس": "acmc.omop.table_exists",
    "اكمك_وموب_فوكاب_يكسيستس": "acmc.omop.vocab_exists",
    "اكمك_وموب_كونسيبت_ضبط_يكسيست": "acmc.omop.concept_set_exist",
    "اكمك_وموب_يكسبورت": "acmc.omop.export",
    "اكمك_وموب_ينستال": "acmc.omop.install",
}

ACMC_CONSTS = {
    "اكمك_ترود_FQDN": "acmc.trud.FQDN",
    "اكمك_ترود_فيرسيون_FILE": "acmc.trud.VERSION_FILE",
    "اكمك_تسجيل_إعداد_افتراضي_LOG_FILE": "acmc.logging_config.DEFAULT_LOG_FILE",
    "اكمك_فين_CODES_COL_اكتيون": "acmc.phen.CODES_COL_ACTION",
    "اكمك_فين_MAP_DIR": "acmc.phen.MAP_DIR",
    "اكمك_فين_PHEN_DIR": "acmc.phen.PHEN_DIR",
    "اكمك_فين_SPLIT_COL_اكتيون": "acmc.phen.SPLIT_COL_ACTION",
    "اكمك_فين_VOCAB_فيرسيون_FILE": "acmc.phen.VOCAB_VERSION_FILE",
    "اكمك_فين_إعداد_FILE": "acmc.phen.CONFIG_FILE",
    "اكمك_فين_افتراضي_GIT_برانتش": "acmc.phen.DEFAULT_GIT_BRANCH",
    "اكمك_فين_افتراضي_فيرسيون_INC": "acmc.phen.DEFAULT_VERSION_INC",
    "اكمك_فين_ديفيد_COL_اكتيون": "acmc.phen.DIVIDE_COL_ACTION",
    "اكمك_فين_كونسيبت_SET_DIR": "acmc.phen.CONCEPT_SET_DIR",
    "اكمك_فين_كونسيبتس_DIR": "acmc.phen.CONCEPTS_DIR",
    "اكمك_وموب_OMOP_DB_فيلينام": "acmc.omop.OMOP_DB_FILENAME",
    "اكمك_وموب_فيرسيون_FILE": "acmc.omop.VERSION_FILE",
    "اكمك_وموب_يكسبورت_FILE": "acmc.omop.EXPORT_FILE",
}

IMPORT_MODULES = ['acmc', 'acmc.logging_config', 'acmc.main', 'acmc.omop', 'acmc.parse', 'acmc.phen', 'acmc.trud', 'acmc.util']
IMPORT_CHECK = r"(?<![\w.])(?:acmc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ACMC_HELP = [
    "# acmc - مكتبة acmc للغة APL",
]

_ACMC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _acmc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ACMC_CONSTS:
        return ACMC_CONSTS[word]
    if word in ACMC_FUNCS:
        return ACMC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ACMC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ACMC_TOKEN.sub(_acmc_replace, text)
