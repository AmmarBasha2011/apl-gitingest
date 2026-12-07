"""مولّد تلقائياً — مكتبة gitingest لـ APL.

مكتبة gitingest للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gitingest، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GITINGEST_FUNCS = {
    "جيتينجيست_اوتبوت_فورماتير_فورمات_نود": "gitingest.output_formatter.format_node",
    "جيتينجيست_ستشيماس_فيليسيستيم_ملف_سيستيم_إحصاءات": "gitingest.schemas.filesystem.FileSystemStats",
    "جيتينجيست_ستشيماس_فيليسيستيم_ملف_سيستيم_نود": "gitingest.schemas.filesystem.FileSystemNode",
    "جيتينجيست_ستشيماس_فيليسيستيم_ملف_سيستيم_نود_رتّب_تشيلدرين": "gitingest.schemas.filesystem.FileSystemNode.sort_children",
    "جيتينجيست_ستشيماس_فيليسيستيم_ملف_سيستيم_نود_نوع": "gitingest.schemas.filesystem.FileSystemNodeType",
    "جيتينجيست_ستشيماس_كلونينج_كلون_إعداد": "gitingest.schemas.cloning.CloneConfig",
    "جيتينجيست_ستشيماس_ينجيستيون_ينجيستيون_كويري": "gitingest.schemas.ingestion.IngestionQuery",
    "جيتينجيست_ستشيماس_ينجيستيون_ينجيستيون_كويري_يكستراكت_كلون_إعداد": "gitingest.schemas.ingestion.IngestionQuery.extract_clone_config",
    "جيتينجيست_كلون_كلون_ريبو": "gitingest.clone.clone_repo",
    "جيتينجيست_كويري_بارسير_بارس_ريموت_ريبو": "gitingest.query_parser.parse_remote_repo",
    "جيتينجيست_كويري_بارسير_بارس_لوكال_دير_مسار": "gitingest.query_parser.parse_local_dir_path",
    "جيتينجيست_وتيلس_اوث_ريسولف_توكين": "gitingest.utils.auth.resolve_token",
    "جيتينجيست_وتيلس_باتيرن_وتيلس_بروسيس_باتيرنس": "gitingest.utils.pattern_utils.process_patterns",
    "جيتينجيست_وتيلس_تسجيل_إعداد_جسون_سينك": "gitingest.utils.logging_config.json_sink",
    "جيتينجيست_وتيلس_تسجيل_إعداد_جلب_لوجير": "gitingest.utils.logging_config.get_logger",
    "جيتينجيست_وتيلس_تسجيل_إعداد_فورمات_يكسترا_فيلدس": "gitingest.utils.logging_config.format_extra_fields",
    "جيتينجيست_وتيلس_تسجيل_إعداد_كونفيجور_تسجيل": "gitingest.utils.logging_config.configure_logging",
    "جيتينجيست_وتيلس_تسجيل_إعداد_يكسترا_صفّي": "gitingest.utils.logging_config.extra_filter",
    "جيتينجيست_وتيلس_تسجيل_إعداد_ينتيرسيبت_هاندلير": "gitingest.utils.logging_config.InterceptHandler",
    "جيتينجيست_وتيلس_تسجيل_إعداد_ينتيرسيبت_هاندلير_يميت": "gitingest.utils.logging_config.InterceptHandler.emit",
    "جيتينجيست_وتيلس_جيت_وتيلس_إنشاء_جيت_اوث_هيدير": "gitingest.utils.git_utils.create_git_auth_header",
    "جيتينجيست_وتيلس_جيت_وتيلس_إنشاء_جيت_كوماند": "gitingest.utils.git_utils.create_git_command",
    "جيتينجيست_وتيلس_جيت_وتيلس_تشيك_ريبو_يكسيستس": "gitingest.utils.git_utils.check_repo_exists",
    "جيتينجيست_وتيلس_جيت_وتيلس_تشيكاوت_بارتيال_كلون": "gitingest.utils.git_utils.checkout_partial_clone",
    "جيتينجيست_وتيلس_جيت_وتيلس_ريسولف_كوميت": "gitingest.utils.git_utils.resolve_commit",
    "جيتينجيست_وتيلس_جيت_وتيلس_شغّل_كوماند": "gitingest.utils.git_utils.run_command",
    "جيتينجيست_وتيلس_جيت_وتيلس_فاليدات_جيثوب_توكين": "gitingest.utils.git_utils.validate_github_token",
    "جيتينجيست_وتيلس_جيت_وتيلس_فيتش_ريموت_برانتشيس_ور_تاجس": "gitingest.utils.git_utils.fetch_remote_branches_or_tags",
    "جيتينجيست_وتيلس_جيت_وتيلس_هل_جيثوب_هوست": "gitingest.utils.git_utils.is_github_host",
    "جيتينجيست_وتيلس_جيت_وتيلس_ينسور_جيت_ينستاليد": "gitingest.utils.git_utils.ensure_git_installed",
    "جيتينجيست_وتيلس_كومبات_فونك_ريدلينك": "gitingest.utils.compat_func.readlink",
    "جيتينجيست_وتيلس_كومبات_فونك_ريموفيسوفيكس": "gitingest.utils.compat_func.removesuffix",
    "جيتينجيست_وتيلس_كويري_بارسير_وتيلس_مسار_كيند": "gitingest.utils.query_parser_utils.PathKind",
    "جيتينجيست_وتيلس_مهلة_غلاف_اسينك_مهلة": "gitingest.utils.timeout_wrapper.async_timeout",
    "جيتينجيست_وتيلس_نوتيبوك_بروسيس_نوتيبوك": "gitingest.utils.notebook.process_notebook",
    "جيتينجيست_وتيلس_وس_وتيلس_ينسور_ديريكتوري_يكسيستس_ور_إنشاء": "gitingest.utils.os_utils.ensure_directory_exists_or_create",
    "جيتينجيست_وتيلس_يجنور_باتيرنس_حمّل_يجنور_باتيرنس": "gitingest.utils.ignore_patterns.load_ignore_patterns",
    "جيتينجيست_وتيلس_يكسيبتيونس_اسينك_مهلة_خطأ": "gitingest.utils.exceptions.AsyncTimeoutError",
    "جيتينجيست_وتيلس_يكسيبتيونس_ينفاليد_جيت_هوب_توكين_خطأ": "gitingest.utils.exceptions.InvalidGitHubTokenError",
    "جيتينجيست_وتيلس_يكسيبتيونس_ينفاليد_نوتيبوك_خطأ": "gitingest.utils.exceptions.InvalidNotebookError",
    "جيتينجيست_ينتريبوينت_ينجيست": "gitingest.entrypoint.ingest",
    "جيتينجيست_ينتريبوينت_ينجيست_اسينك": "gitingest.entrypoint.ingest_async",
    "جيتينجيست_ينجيستيون_حد_يكسيديد": "gitingest.ingestion.limit_exceeded",
    "جيتينجيست_ينجيستيون_ينجيست_كويري": "gitingest.ingestion.ingest_query",
}

GITINGEST_CONSTS = {
    "جيتينجيست_إعداد_MAX_FILES": "gitingest.config.MAX_FILES",
    "جيتينجيست_إعداد_MAX_FILE_SIZE": "gitingest.config.MAX_FILE_SIZE",
    "جيتينجيست_إعداد_MAX_TOTAL_SIZE_BYTES": "gitingest.config.MAX_TOTAL_SIZE_BYTES",
    "جيتينجيست_إعداد_MAX_ديريكتوري_DEPTH": "gitingest.config.MAX_DIRECTORY_DEPTH",
    "جيتينجيست_إعداد_افتراضي_مهلة": "gitingest.config.DEFAULT_TIMEOUT",
    "جيتينجيست_إعداد_اوتبوت_FILE_NAME": "gitingest.config.OUTPUT_FILE_NAME",
    "جيتينجيست_اوتبوت_فورماتير_TYPE_تشيكينج": "gitingest.output_formatter.TYPE_CHECKING",
    "جيتينجيست_ستشيماس_فيليسيستيم_TYPE_تشيكينج": "gitingest.schemas.filesystem.TYPE_CHECKING",
    "جيتينجيست_ستشيماس_فيليسيستيم_سيباراتور": "gitingest.schemas.filesystem.SEPARATOR",
    "جيتينجيست_ستشيماس_ينجيستيون_MAX_FILE_SIZE": "gitingest.schemas.ingestion.MAX_FILE_SIZE",
    "جيتينجيست_كلون_TYPE_تشيكينج": "gitingest.clone.TYPE_CHECKING",
    "جيتينجيست_كلون_افتراضي_مهلة": "gitingest.clone.DEFAULT_TIMEOUT",
    "جيتينجيست_وتيلس_جيت_وتيلس_HTTP_200_OK": "gitingest.utils.git_utils.HTTP_200_OK",
    "جيتينجيست_وتيلس_جيت_وتيلس_HTTP_401_وناوثوريزيد": "gitingest.utils.git_utils.HTTP_401_UNAUTHORIZED",
    "جيتينجيست_وتيلس_جيت_وتيلس_HTTP_403_فوربيدين": "gitingest.utils.git_utils.HTTP_403_FORBIDDEN",
    "جيتينجيست_وتيلس_جيت_وتيلس_HTTP_404_NOT_FOUND": "gitingest.utils.git_utils.HTTP_404_NOT_FOUND",
    "جيتينجيست_وتيلس_جيت_وتيلس_TYPE_تشيكينج": "gitingest.utils.git_utils.TYPE_CHECKING",
    "جيتينجيست_وتيلس_كويري_بارسير_وتيلس_TYPE_تشيكينج": "gitingest.utils.query_parser_utils.TYPE_CHECKING",
    "جيتينجيست_وتيلس_كويري_بارسير_وتيلس_مسار_كيند_BLOB": "gitingest.utils.query_parser_utils.PathKind.BLOB",
    "جيتينجيست_وتيلس_كويري_بارسير_وتيلس_مسار_كيند_PULL": "gitingest.utils.query_parser_utils.PathKind.PULL",
    "جيتينجيست_وتيلس_كويري_بارسير_وتيلس_مسار_كيند_TREE": "gitingest.utils.query_parser_utils.PathKind.TREE",
    "جيتينجيست_وتيلس_كويري_بارسير_وتيلس_مسار_كيند_يسويس": "gitingest.utils.query_parser_utils.PathKind.ISSUES",
    "جيتينجيست_وتيلس_ملف_وتيلس_TYPE_تشيكينج": "gitingest.utils.file_utils.TYPE_CHECKING",
    "جيتينجيست_وتيلس_نوتيبوك_TYPE_تشيكينج": "gitingest.utils.notebook.TYPE_CHECKING",
    "جيتينجيست_وتيلس_ينجيستيون_وتيلس_TYPE_تشيكينج": "gitingest.utils.ingestion_utils.TYPE_CHECKING",
    "جيتينجيست_ينتريبوينت_MAX_FILE_SIZE": "gitingest.entrypoint.MAX_FILE_SIZE",
    "جيتينجيست_ينتريبوينت_TYPE_تشيكينج": "gitingest.entrypoint.TYPE_CHECKING",
    "جيتينجيست_ينجيستيون_MAX_FILES": "gitingest.ingestion.MAX_FILES",
    "جيتينجيست_ينجيستيون_MAX_TOTAL_SIZE_BYTES": "gitingest.ingestion.MAX_TOTAL_SIZE_BYTES",
    "جيتينجيست_ينجيستيون_MAX_ديريكتوري_DEPTH": "gitingest.ingestion.MAX_DIRECTORY_DEPTH",
    "جيتينجيست_ينجيستيون_TYPE_تشيكينج": "gitingest.ingestion.TYPE_CHECKING",
}

IMPORT_MODULES = ['gitingest', 'gitingest.clone', 'gitingest.config', 'gitingest.entrypoint', 'gitingest.ingestion', 'gitingest.output_formatter', 'gitingest.query_parser', 'gitingest.schemas.cloning', 'gitingest.schemas.filesystem', 'gitingest.schemas.ingestion', 'gitingest.utils.auth', 'gitingest.utils.compat_func', 'gitingest.utils.exceptions', 'gitingest.utils.file_utils', 'gitingest.utils.git_utils', 'gitingest.utils.ignore_patterns', 'gitingest.utils.ingestion_utils', 'gitingest.utils.logging_config', 'gitingest.utils.notebook', 'gitingest.utils.os_utils', 'gitingest.utils.pattern_utils', 'gitingest.utils.query_parser_utils', 'gitingest.utils.timeout_wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:gitingest)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GITINGEST_HELP = [
    "# gitingest - مكتبة gitingest للغة APL",
]

_GITINGEST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gitingest_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GITINGEST_CONSTS:
        return GITINGEST_CONSTS[word]
    if word in GITINGEST_FUNCS:
        return GITINGEST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GITINGEST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GITINGEST_TOKEN.sub(_gitingest_replace, text)
