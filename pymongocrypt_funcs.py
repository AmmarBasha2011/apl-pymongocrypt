"""مولّد تلقائياً — مكتبة pymongocrypt لـ APL.

مكتبة pymongocrypt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pymongocrypt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYMONGOCRYPT_FUNCS = {
    "بيمونجوكريبت_بيناري_مونجو_كريبت_بيناري_اوت": "pymongocrypt.binary.MongoCryptBinaryOut",
    "بيمونجوكريبت_بيناري_مونجو_كريبت_بيناري_ين": "pymongocrypt.binary.MongoCryptBinaryIn",
    "بيمونجوكريبت_بيندينج_ليبمونجوكريبت_فيرسيون": "pymongocrypt.binding.libmongocrypt_version",
    "بيمونجوكريبت_خيارات_بيانات_مفتاح_وبتس": "pymongocrypt.options.DataKeyOpts",
    "بيمونجوكريبت_خيارات_مونجو_كريبت_خيارات": "pymongocrypt.options.MongoCryptOptions",
    "بيمونجوكريبت_خيارات_يكسبليسيت_ينكريبت_وبتس": "pymongocrypt.options.ExplicitEncryptOpts",
    "بيمونجوكريبت_كومبات_نص_إلى_بايتات": "pymongocrypt.compat.str_to_bytes",
    "بيمونجوكريبت_مونجوكريبت_بيانات_مفتاح_كونتيكست": "pymongocrypt.mongocrypt.DataKeyContext",
    "بيمونجوكريبت_مونجوكريبت_ديكريبتيون_كونتيكست": "pymongocrypt.mongocrypt.DecryptionContext",
    "بيمونجوكريبت_مونجوكريبت_ريوراب_كثير_بيانات_مفتاح_كونتيكست": "pymongocrypt.mongocrypt.RewrapManyDataKeyContext",
    "بيمونجوكريبت_مونجوكريبت_مونجو_كريبت": "pymongocrypt.mongocrypt.MongoCrypt",
    "بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_أغلق": "pymongocrypt.mongocrypt.MongoCrypt.close",
    "بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_بيانات_مفتاح_كونتيكست": "pymongocrypt.mongocrypt.MongoCrypt.data_key_context",
    "بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_ديكريبتيون_كونتيكست": "pymongocrypt.mongocrypt.MongoCrypt.decryption_context",
    "بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_ريوراب_كثير_بيانات_مفتاح_كونتيكست": "pymongocrypt.mongocrypt.MongoCrypt.rewrap_many_data_key_context",
    "بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_كمس_كونتيكست": "pymongocrypt.mongocrypt.MongoCryptKmsContext",
    "بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_كمس_كونتيكست_فيد": "pymongocrypt.mongocrypt.MongoCryptKmsContext.feed",
    "بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_كمس_كونتيكست_فيل": "pymongocrypt.mongocrypt.MongoCryptKmsContext.fail",
    "بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_كونتيكست": "pymongocrypt.mongocrypt.MongoCryptContext",
    "بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_كونتيكست_أضف_مونجو_وبيراتيون_نتيجة": "pymongocrypt.mongocrypt.MongoCryptContext.add_mongo_operation_result",
    "بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_كونتيكست_بروفيد_كمس_بروفيديرس": "pymongocrypt.mongocrypt.MongoCryptContext.provide_kms_providers",
    "بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_كونتيكست_فينيش": "pymongocrypt.mongocrypt.MongoCryptContext.finish",
    "بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_كونتيكست_كمس_كونتيكستس": "pymongocrypt.mongocrypt.MongoCryptContext.kms_contexts",
    "بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_كونتيكست_كومبليت_كمس": "pymongocrypt.mongocrypt.MongoCryptContext.complete_kms",
    "بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_كونتيكست_كومبليت_مونجو_وبيراتيون": "pymongocrypt.mongocrypt.MongoCryptContext.complete_mongo_operation",
    "بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_كونتيكست_مونجو_وبيراتيون": "pymongocrypt.mongocrypt.MongoCryptContext.mongo_operation",
    "بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_يكسبليسيت_ديكريبتيون_كونتيكست": "pymongocrypt.mongocrypt.MongoCrypt.explicit_decryption_context",
    "بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_يكسبليسيت_ينكريبتيون_كونتيكست": "pymongocrypt.mongocrypt.MongoCrypt.explicit_encryption_context",
    "بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_ينكريبتيون_كونتيكست": "pymongocrypt.mongocrypt.MongoCrypt.encryption_context",
    "بيمونجوكريبت_مونجوكريبت_يكسبليسيت_ديكريبتيون_كونتيكست": "pymongocrypt.mongocrypt.ExplicitDecryptionContext",
    "بيمونجوكريبت_مونجوكريبت_يكسبليسيت_ينكريبتيون_كونتيكست": "pymongocrypt.mongocrypt.ExplicitEncryptionContext",
    "بيمونجوكريبت_مونجوكريبت_ينكريبتيون_كونتيكست": "pymongocrypt.mongocrypt.EncryptionContext",
    "بيمونجوكريبت_يرورس_مونجو_كريبت_خطأ": "pymongocrypt.errors.MongoCryptError",
    "بيمونجوكريبت_يرورس_مونجو_كريبت_خطأ_فروم_ستاتوس": "pymongocrypt.errors.MongoCryptError.from_status",
}

PYMONGOCRYPT_CONSTS = {
}

IMPORT_MODULES = ['pymongocrypt', 'pymongocrypt.binary', 'pymongocrypt.binding', 'pymongocrypt.compat', 'pymongocrypt.errors', 'pymongocrypt.mongocrypt', 'pymongocrypt.options']
IMPORT_CHECK = r"(?<![\w.])(?:pymongocrypt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYMONGOCRYPT_HELP = [
    "# pymongocrypt - مكتبة pymongocrypt للغة APL",
]

_PYMONGOCRYPT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pymongocrypt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYMONGOCRYPT_CONSTS:
        return PYMONGOCRYPT_CONSTS[word]
    if word in PYMONGOCRYPT_FUNCS:
        return PYMONGOCRYPT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYMONGOCRYPT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYMONGOCRYPT_TOKEN.sub(_pymongocrypt_replace, text)
