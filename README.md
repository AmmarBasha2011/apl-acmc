Last updated: 2026-12-24

# مكتبة acmc للغة APL

مكتبة acmc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `acmc`.

## التثبيت

```
عمار مكتبة تحميل acmc
```

أو من داخل مشروعك:

```apl
استورد acmc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `acmc`، فلازم تكون متسطبة:

```
pip install acmc
```

## الكلمات اللي بتضيفها

**72 عنصراً عربياً** (الدوال: 55، الثوابت: 17).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اكمك_بارس_اتك` | `acmc.parse.Atc` | دالة |
| `اكمك_بارس_اقرأ_2` | `acmc.parse.Read2` | دالة |
| `اكمك_بارس_اقرأ_3` | `acmc.parse.Read3` | دالة |
| `اكمك_بارس_بروتو` | `acmc.parse.Proto` | دالة |
| `اكمك_بارس_بروتو_بروسيس` | `acmc.parse.Proto.process` | دالة |
| `اكمك_بارس_بروتو_ريس_استثناء` | `acmc.parse.Proto.raise_exception` | دالة |
| `اكمك_بارس_بروتو_فيريفي` | `acmc.parse.Proto.verify` | دالة |
| `اكمك_بارس_بروتو_ين_داتاباس` | `acmc.parse.Proto.in_database` | دالة |
| `اكمك_بارس_سنوميد` | `acmc.parse.Snomed` | دالة |
| `اكمك_بارس_كبرد` | `acmc.parse.Cprd` | دالة |
| `اكمك_بارس_كود_نوع_بارسير` | `acmc.parse.CodeTypeParser` | دالة |
| `اكمك_بارس_كوديس_خطأ` | `acmc.parse.CodesError` | دالة |
| `اكمك_بارس_ميد` | `acmc.parse.Med` | دالة |
| `اكمك_بارس_وبكس_4` | `acmc.parse.Opcs4` | دالة |
| `اكمك_بارس_يكد_10` | `acmc.parse.Icd10` | دالة |
| `اكمك_بارس_ينفاليد_كوديس_استثناء` | `acmc.parse.InvalidCodesException` | دالة |
| `اكمك_ترود_إنشاء_طبّق_ديريكتوريس` | `acmc.trud.create_map_directories` | دالة |
| `اكمك_ترود_جلب_ريليسيس` | `acmc.trud.get_releases` | دالة |
| `اكمك_ترود_دونلود_ريليس_ملف` | `acmc.trud.download_release_file` | دالة |
| `اكمك_ترود_فاليدات_دونلود_هاش` | `acmc.trud.validate_download_hash` | دالة |
| `اكمك_ترود_فك_الضم_دونلود` | `acmc.trud.unzip_download` | دالة |
| `اكمك_ترود_يكستراكت_نهس_اقرأ_بروسير` | `acmc.trud.extract_nhs_read_browser` | دالة |
| `اكمك_ترود_يكستراكت_نهس_بيانات_ميجراتيونس` | `acmc.trud.extract_nhs_data_migrations` | دالة |
| `اكمك_ترود_يكستراكت_وبسك_4` | `acmc.trud.extract_opsc4` | دالة |
| `اكمك_ترود_يكستراكت_يكد_10` | `acmc.trud.extract_icd10` | دالة |
| `اكمك_ترود_ينستال` | `acmc.trud.install` | دالة |
| `اكمك_تسجيل_إعداد_سيتوب_لوجير` | `acmc.logging_config.setup_logger` | دالة |
| `اكمك_تسجيل_إعداد_ضبط_سجل_ليفيل` | `acmc.logging_config.set_log_level` | دالة |
| `اكمك_فين_أضف_ميتاداتا` | `acmc.phen.add_metadata` | دالة |
| `اكمك_فين_اكتب_فوكاب_فيرسيون` | `acmc.phen.write_vocab_version` | دالة |
| `اكمك_فين_انسخ` | `acmc.phen.copy` | دالة |
| `اكمك_فين_بوبليش` | `acmc.phen.publish` | دالة |
| `اكمك_فين_ترانسلات_كوديس` | `acmc.phen.translate_codes` | دالة |
| `اكمك_فين_ديف` | `acmc.phen.diff` | دالة |
| `اكمك_فين_ديف_إعداد` | `acmc.phen.diff_config` | دالة |
| `اكمك_فين_ديف_طبّق_فيليس` | `acmc.phen.diff_map_files` | دالة |
| `اكمك_فين_ديف_فين` | `acmc.phen.diff_phen` | دالة |
| `اكمك_فين_طبّق` | `acmc.phen.map` | دالة |
| `اكمك_فين_فاليدات` | `acmc.phen.validate` | دالة |
| `اكمك_فين_فورك` | `acmc.phen.fork` | دالة |
| `اكمك_فين_فين_فاليداتيون_استثناء` | `acmc.phen.PhenValidationException` | دالة |
| `اكمك_فين_يكسبورت` | `acmc.phen.export` | دالة |
| `اكمك_فين_يكستراكت_كونسيبتس` | `acmc.phen.extract_concepts` | دالة |
| `اكمك_فين_ينيت` | `acmc.phen.init` | دالة |
| `اكمك_مين_مين` | `acmc.main.main` | دالة |
| `اكمك_وتيل_كوتيد_دومبير` | `acmc.util.QuotedDumper` | دالة |
| `اكمك_وتيل_كوتيد_دومبير_ينكريس_يندينت` | `acmc.util.QuotedDumper.increase_indent` | دالة |
| `اكمك_وموب_احذف` | `acmc.omop.delete` | دالة |
| `اكمك_وموب_اكتب_فيرسيون_ملف` | `acmc.omop.write_version_file` | دالة |
| `اكمك_وموب_امسح` | `acmc.omop.clear` | دالة |
| `اكمك_وموب_تابل_يكسيستس` | `acmc.omop.table_exists` | دالة |
| `اكمك_وموب_فوكاب_يكسيستس` | `acmc.omop.vocab_exists` | دالة |
| `اكمك_وموب_كونسيبت_ضبط_يكسيست` | `acmc.omop.concept_set_exist` | دالة |
| `اكمك_وموب_يكسبورت` | `acmc.omop.export` | دالة |
| `اكمك_وموب_ينستال` | `acmc.omop.install` | دالة |
| `اكمك_ترود_FQDN` | `acmc.trud.FQDN` | ثابت |
| `اكمك_ترود_فيرسيون_FILE` | `acmc.trud.VERSION_FILE` | ثابت |
| `اكمك_تسجيل_إعداد_افتراضي_LOG_FILE` | `acmc.logging_config.DEFAULT_LOG_FILE` | ثابت |
| `اكمك_فين_CODES_COL_اكتيون` | `acmc.phen.CODES_COL_ACTION` | ثابت |
| `اكمك_فين_MAP_DIR` | `acmc.phen.MAP_DIR` | ثابت |
| `اكمك_فين_PHEN_DIR` | `acmc.phen.PHEN_DIR` | ثابت |
| `اكمك_فين_SPLIT_COL_اكتيون` | `acmc.phen.SPLIT_COL_ACTION` | ثابت |
| `اكمك_فين_VOCAB_فيرسيون_FILE` | `acmc.phen.VOCAB_VERSION_FILE` | ثابت |
| `اكمك_فين_إعداد_FILE` | `acmc.phen.CONFIG_FILE` | ثابت |
| `اكمك_فين_افتراضي_GIT_برانتش` | `acmc.phen.DEFAULT_GIT_BRANCH` | ثابت |
| `اكمك_فين_افتراضي_فيرسيون_INC` | `acmc.phen.DEFAULT_VERSION_INC` | ثابت |
| `اكمك_فين_ديفيد_COL_اكتيون` | `acmc.phen.DIVIDE_COL_ACTION` | ثابت |
| `اكمك_فين_كونسيبت_SET_DIR` | `acmc.phen.CONCEPT_SET_DIR` | ثابت |
| `اكمك_فين_كونسيبتس_DIR` | `acmc.phen.CONCEPTS_DIR` | ثابت |
| `اكمك_وموب_OMOP_DB_فيلينام` | `acmc.omop.OMOP_DB_FILENAME` | ثابت |
| `اكمك_وموب_فيرسيون_FILE` | `acmc.omop.VERSION_FILE` | ثابت |
| `اكمك_وموب_يكسبورت_FILE` | `acmc.omop.EXPORT_FILE` | ثابت |
