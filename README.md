Last updated: 2026-12-07

# مكتبة gitingest للغة APL

مكتبة gitingest للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gitingest`.

## التثبيت

```
عمار مكتبة تحميل gitingest
```

أو من داخل مشروعك:

```apl
استورد gitingest
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gitingest`، فلازم تكون متسطبة:

```
pip install gitingest
```

## الكلمات اللي بتضيفها

**75 عنصراً عربياً** (الدوال: 44، الثوابت: 31).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جيتينجيست_اوتبوت_فورماتير_فورمات_نود` | `gitingest.output_formatter.format_node` | دالة |
| `جيتينجيست_ستشيماس_فيليسيستيم_ملف_سيستيم_إحصاءات` | `gitingest.schemas.filesystem.FileSystemStats` | دالة |
| `جيتينجيست_ستشيماس_فيليسيستيم_ملف_سيستيم_نود` | `gitingest.schemas.filesystem.FileSystemNode` | دالة |
| `جيتينجيست_ستشيماس_فيليسيستيم_ملف_سيستيم_نود_رتّب_تشيلدرين` | `gitingest.schemas.filesystem.FileSystemNode.sort_children` | دالة |
| `جيتينجيست_ستشيماس_فيليسيستيم_ملف_سيستيم_نود_نوع` | `gitingest.schemas.filesystem.FileSystemNodeType` | دالة |
| `جيتينجيست_ستشيماس_كلونينج_كلون_إعداد` | `gitingest.schemas.cloning.CloneConfig` | دالة |
| `جيتينجيست_ستشيماس_ينجيستيون_ينجيستيون_كويري` | `gitingest.schemas.ingestion.IngestionQuery` | دالة |
| `جيتينجيست_ستشيماس_ينجيستيون_ينجيستيون_كويري_يكستراكت_كلون_إعداد` | `gitingest.schemas.ingestion.IngestionQuery.extract_clone_config` | دالة |
| `جيتينجيست_كلون_كلون_ريبو` | `gitingest.clone.clone_repo` | دالة |
| `جيتينجيست_كويري_بارسير_بارس_ريموت_ريبو` | `gitingest.query_parser.parse_remote_repo` | دالة |
| `جيتينجيست_كويري_بارسير_بارس_لوكال_دير_مسار` | `gitingest.query_parser.parse_local_dir_path` | دالة |
| `جيتينجيست_وتيلس_اوث_ريسولف_توكين` | `gitingest.utils.auth.resolve_token` | دالة |
| `جيتينجيست_وتيلس_باتيرن_وتيلس_بروسيس_باتيرنس` | `gitingest.utils.pattern_utils.process_patterns` | دالة |
| `جيتينجيست_وتيلس_تسجيل_إعداد_جسون_سينك` | `gitingest.utils.logging_config.json_sink` | دالة |
| `جيتينجيست_وتيلس_تسجيل_إعداد_جلب_لوجير` | `gitingest.utils.logging_config.get_logger` | دالة |
| `جيتينجيست_وتيلس_تسجيل_إعداد_فورمات_يكسترا_فيلدس` | `gitingest.utils.logging_config.format_extra_fields` | دالة |
| `جيتينجيست_وتيلس_تسجيل_إعداد_كونفيجور_تسجيل` | `gitingest.utils.logging_config.configure_logging` | دالة |
| `جيتينجيست_وتيلس_تسجيل_إعداد_يكسترا_صفّي` | `gitingest.utils.logging_config.extra_filter` | دالة |
| `جيتينجيست_وتيلس_تسجيل_إعداد_ينتيرسيبت_هاندلير` | `gitingest.utils.logging_config.InterceptHandler` | دالة |
| `جيتينجيست_وتيلس_تسجيل_إعداد_ينتيرسيبت_هاندلير_يميت` | `gitingest.utils.logging_config.InterceptHandler.emit` | دالة |
| `جيتينجيست_وتيلس_جيت_وتيلس_إنشاء_جيت_اوث_هيدير` | `gitingest.utils.git_utils.create_git_auth_header` | دالة |
| `جيتينجيست_وتيلس_جيت_وتيلس_إنشاء_جيت_كوماند` | `gitingest.utils.git_utils.create_git_command` | دالة |
| `جيتينجيست_وتيلس_جيت_وتيلس_تشيك_ريبو_يكسيستس` | `gitingest.utils.git_utils.check_repo_exists` | دالة |
| `جيتينجيست_وتيلس_جيت_وتيلس_تشيكاوت_بارتيال_كلون` | `gitingest.utils.git_utils.checkout_partial_clone` | دالة |
| `جيتينجيست_وتيلس_جيت_وتيلس_ريسولف_كوميت` | `gitingest.utils.git_utils.resolve_commit` | دالة |
| `جيتينجيست_وتيلس_جيت_وتيلس_شغّل_كوماند` | `gitingest.utils.git_utils.run_command` | دالة |
| `جيتينجيست_وتيلس_جيت_وتيلس_فاليدات_جيثوب_توكين` | `gitingest.utils.git_utils.validate_github_token` | دالة |
| `جيتينجيست_وتيلس_جيت_وتيلس_فيتش_ريموت_برانتشيس_ور_تاجس` | `gitingest.utils.git_utils.fetch_remote_branches_or_tags` | دالة |
| `جيتينجيست_وتيلس_جيت_وتيلس_هل_جيثوب_هوست` | `gitingest.utils.git_utils.is_github_host` | دالة |
| `جيتينجيست_وتيلس_جيت_وتيلس_ينسور_جيت_ينستاليد` | `gitingest.utils.git_utils.ensure_git_installed` | دالة |
| `جيتينجيست_وتيلس_كومبات_فونك_ريدلينك` | `gitingest.utils.compat_func.readlink` | دالة |
| `جيتينجيست_وتيلس_كومبات_فونك_ريموفيسوفيكس` | `gitingest.utils.compat_func.removesuffix` | دالة |
| `جيتينجيست_وتيلس_كويري_بارسير_وتيلس_مسار_كيند` | `gitingest.utils.query_parser_utils.PathKind` | دالة |
| `جيتينجيست_وتيلس_مهلة_غلاف_اسينك_مهلة` | `gitingest.utils.timeout_wrapper.async_timeout` | دالة |
| `جيتينجيست_وتيلس_نوتيبوك_بروسيس_نوتيبوك` | `gitingest.utils.notebook.process_notebook` | دالة |
| `جيتينجيست_وتيلس_وس_وتيلس_ينسور_ديريكتوري_يكسيستس_ور_إنشاء` | `gitingest.utils.os_utils.ensure_directory_exists_or_create` | دالة |
| `جيتينجيست_وتيلس_يجنور_باتيرنس_حمّل_يجنور_باتيرنس` | `gitingest.utils.ignore_patterns.load_ignore_patterns` | دالة |
| `جيتينجيست_وتيلس_يكسيبتيونس_اسينك_مهلة_خطأ` | `gitingest.utils.exceptions.AsyncTimeoutError` | دالة |
| `جيتينجيست_وتيلس_يكسيبتيونس_ينفاليد_جيت_هوب_توكين_خطأ` | `gitingest.utils.exceptions.InvalidGitHubTokenError` | دالة |
| `جيتينجيست_وتيلس_يكسيبتيونس_ينفاليد_نوتيبوك_خطأ` | `gitingest.utils.exceptions.InvalidNotebookError` | دالة |
| `جيتينجيست_ينتريبوينت_ينجيست` | `gitingest.entrypoint.ingest` | دالة |
| `جيتينجيست_ينتريبوينت_ينجيست_اسينك` | `gitingest.entrypoint.ingest_async` | دالة |
| `جيتينجيست_ينجيستيون_حد_يكسيديد` | `gitingest.ingestion.limit_exceeded` | دالة |
| `جيتينجيست_ينجيستيون_ينجيست_كويري` | `gitingest.ingestion.ingest_query` | دالة |
| `جيتينجيست_إعداد_MAX_FILES` | `gitingest.config.MAX_FILES` | ثابت |
| `جيتينجيست_إعداد_MAX_FILE_SIZE` | `gitingest.config.MAX_FILE_SIZE` | ثابت |
| `جيتينجيست_إعداد_MAX_TOTAL_SIZE_BYTES` | `gitingest.config.MAX_TOTAL_SIZE_BYTES` | ثابت |
| `جيتينجيست_إعداد_MAX_ديريكتوري_DEPTH` | `gitingest.config.MAX_DIRECTORY_DEPTH` | ثابت |
| `جيتينجيست_إعداد_افتراضي_مهلة` | `gitingest.config.DEFAULT_TIMEOUT` | ثابت |
| `جيتينجيست_إعداد_اوتبوت_FILE_NAME` | `gitingest.config.OUTPUT_FILE_NAME` | ثابت |
| `جيتينجيست_اوتبوت_فورماتير_TYPE_تشيكينج` | `gitingest.output_formatter.TYPE_CHECKING` | ثابت |
| `جيتينجيست_ستشيماس_فيليسيستيم_TYPE_تشيكينج` | `gitingest.schemas.filesystem.TYPE_CHECKING` | ثابت |
| `جيتينجيست_ستشيماس_فيليسيستيم_سيباراتور` | `gitingest.schemas.filesystem.SEPARATOR` | ثابت |
| `جيتينجيست_ستشيماس_ينجيستيون_MAX_FILE_SIZE` | `gitingest.schemas.ingestion.MAX_FILE_SIZE` | ثابت |
| `جيتينجيست_كلون_TYPE_تشيكينج` | `gitingest.clone.TYPE_CHECKING` | ثابت |
| `جيتينجيست_كلون_افتراضي_مهلة` | `gitingest.clone.DEFAULT_TIMEOUT` | ثابت |
| `جيتينجيست_وتيلس_جيت_وتيلس_HTTP_200_OK` | `gitingest.utils.git_utils.HTTP_200_OK` | ثابت |
| `جيتينجيست_وتيلس_جيت_وتيلس_HTTP_401_وناوثوريزيد` | `gitingest.utils.git_utils.HTTP_401_UNAUTHORIZED` | ثابت |
| `جيتينجيست_وتيلس_جيت_وتيلس_HTTP_403_فوربيدين` | `gitingest.utils.git_utils.HTTP_403_FORBIDDEN` | ثابت |
| `جيتينجيست_وتيلس_جيت_وتيلس_HTTP_404_NOT_FOUND` | `gitingest.utils.git_utils.HTTP_404_NOT_FOUND` | ثابت |
| `جيتينجيست_وتيلس_جيت_وتيلس_TYPE_تشيكينج` | `gitingest.utils.git_utils.TYPE_CHECKING` | ثابت |
| `جيتينجيست_وتيلس_كويري_بارسير_وتيلس_TYPE_تشيكينج` | `gitingest.utils.query_parser_utils.TYPE_CHECKING` | ثابت |
| `جيتينجيست_وتيلس_كويري_بارسير_وتيلس_مسار_كيند_BLOB` | `gitingest.utils.query_parser_utils.PathKind.BLOB` | ثابت |
| `جيتينجيست_وتيلس_كويري_بارسير_وتيلس_مسار_كيند_PULL` | `gitingest.utils.query_parser_utils.PathKind.PULL` | ثابت |
| `جيتينجيست_وتيلس_كويري_بارسير_وتيلس_مسار_كيند_TREE` | `gitingest.utils.query_parser_utils.PathKind.TREE` | ثابت |
| `جيتينجيست_وتيلس_كويري_بارسير_وتيلس_مسار_كيند_يسويس` | `gitingest.utils.query_parser_utils.PathKind.ISSUES` | ثابت |
| `جيتينجيست_وتيلس_ملف_وتيلس_TYPE_تشيكينج` | `gitingest.utils.file_utils.TYPE_CHECKING` | ثابت |
| `جيتينجيست_وتيلس_نوتيبوك_TYPE_تشيكينج` | `gitingest.utils.notebook.TYPE_CHECKING` | ثابت |
| `جيتينجيست_وتيلس_ينجيستيون_وتيلس_TYPE_تشيكينج` | `gitingest.utils.ingestion_utils.TYPE_CHECKING` | ثابت |
| `جيتينجيست_ينتريبوينت_MAX_FILE_SIZE` | `gitingest.entrypoint.MAX_FILE_SIZE` | ثابت |
| `جيتينجيست_ينتريبوينت_TYPE_تشيكينج` | `gitingest.entrypoint.TYPE_CHECKING` | ثابت |
| `جيتينجيست_ينجيستيون_MAX_FILES` | `gitingest.ingestion.MAX_FILES` | ثابت |
| `جيتينجيست_ينجيستيون_MAX_TOTAL_SIZE_BYTES` | `gitingest.ingestion.MAX_TOTAL_SIZE_BYTES` | ثابت |
| `جيتينجيست_ينجيستيون_MAX_ديريكتوري_DEPTH` | `gitingest.ingestion.MAX_DIRECTORY_DEPTH` | ثابت |
| `جيتينجيست_ينجيستيون_TYPE_تشيكينج` | `gitingest.ingestion.TYPE_CHECKING` | ثابت |
