Last updated: 2026-12-04

# مكتبة pymongocrypt للغة APL

مكتبة pymongocrypt للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pymongocrypt`.

## التثبيت

```
عمار مكتبة تحميل pymongocrypt
```

أو من داخل مشروعك:

```apl
استورد pymongocrypt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pymongocrypt`، فلازم تكون متسطبة:

```
pip install pymongocrypt
```

## الكلمات اللي بتضيفها

**34 عنصراً عربياً** (الدوال: 34، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيمونجوكريبت_بيناري_مونجو_كريبت_بيناري_اوت` | `pymongocrypt.binary.MongoCryptBinaryOut` | دالة |
| `بيمونجوكريبت_بيناري_مونجو_كريبت_بيناري_ين` | `pymongocrypt.binary.MongoCryptBinaryIn` | دالة |
| `بيمونجوكريبت_بيندينج_ليبمونجوكريبت_فيرسيون` | `pymongocrypt.binding.libmongocrypt_version` | دالة |
| `بيمونجوكريبت_خيارات_بيانات_مفتاح_وبتس` | `pymongocrypt.options.DataKeyOpts` | دالة |
| `بيمونجوكريبت_خيارات_مونجو_كريبت_خيارات` | `pymongocrypt.options.MongoCryptOptions` | دالة |
| `بيمونجوكريبت_خيارات_يكسبليسيت_ينكريبت_وبتس` | `pymongocrypt.options.ExplicitEncryptOpts` | دالة |
| `بيمونجوكريبت_كومبات_نص_إلى_بايتات` | `pymongocrypt.compat.str_to_bytes` | دالة |
| `بيمونجوكريبت_مونجوكريبت_بيانات_مفتاح_كونتيكست` | `pymongocrypt.mongocrypt.DataKeyContext` | دالة |
| `بيمونجوكريبت_مونجوكريبت_ديكريبتيون_كونتيكست` | `pymongocrypt.mongocrypt.DecryptionContext` | دالة |
| `بيمونجوكريبت_مونجوكريبت_ريوراب_كثير_بيانات_مفتاح_كونتيكست` | `pymongocrypt.mongocrypt.RewrapManyDataKeyContext` | دالة |
| `بيمونجوكريبت_مونجوكريبت_مونجو_كريبت` | `pymongocrypt.mongocrypt.MongoCrypt` | دالة |
| `بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_أغلق` | `pymongocrypt.mongocrypt.MongoCrypt.close` | دالة |
| `بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_بيانات_مفتاح_كونتيكست` | `pymongocrypt.mongocrypt.MongoCrypt.data_key_context` | دالة |
| `بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_ديكريبتيون_كونتيكست` | `pymongocrypt.mongocrypt.MongoCrypt.decryption_context` | دالة |
| `بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_ريوراب_كثير_بيانات_مفتاح_كونتيكست` | `pymongocrypt.mongocrypt.MongoCrypt.rewrap_many_data_key_context` | دالة |
| `بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_كمس_كونتيكست` | `pymongocrypt.mongocrypt.MongoCryptKmsContext` | دالة |
| `بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_كمس_كونتيكست_فيد` | `pymongocrypt.mongocrypt.MongoCryptKmsContext.feed` | دالة |
| `بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_كمس_كونتيكست_فيل` | `pymongocrypt.mongocrypt.MongoCryptKmsContext.fail` | دالة |
| `بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_كونتيكست` | `pymongocrypt.mongocrypt.MongoCryptContext` | دالة |
| `بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_كونتيكست_أضف_مونجو_وبيراتيون_نتيجة` | `pymongocrypt.mongocrypt.MongoCryptContext.add_mongo_operation_result` | دالة |
| `بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_كونتيكست_بروفيد_كمس_بروفيديرس` | `pymongocrypt.mongocrypt.MongoCryptContext.provide_kms_providers` | دالة |
| `بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_كونتيكست_فينيش` | `pymongocrypt.mongocrypt.MongoCryptContext.finish` | دالة |
| `بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_كونتيكست_كمس_كونتيكستس` | `pymongocrypt.mongocrypt.MongoCryptContext.kms_contexts` | دالة |
| `بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_كونتيكست_كومبليت_كمس` | `pymongocrypt.mongocrypt.MongoCryptContext.complete_kms` | دالة |
| `بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_كونتيكست_كومبليت_مونجو_وبيراتيون` | `pymongocrypt.mongocrypt.MongoCryptContext.complete_mongo_operation` | دالة |
| `بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_كونتيكست_مونجو_وبيراتيون` | `pymongocrypt.mongocrypt.MongoCryptContext.mongo_operation` | دالة |
| `بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_يكسبليسيت_ديكريبتيون_كونتيكست` | `pymongocrypt.mongocrypt.MongoCrypt.explicit_decryption_context` | دالة |
| `بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_يكسبليسيت_ينكريبتيون_كونتيكست` | `pymongocrypt.mongocrypt.MongoCrypt.explicit_encryption_context` | دالة |
| `بيمونجوكريبت_مونجوكريبت_مونجو_كريبت_ينكريبتيون_كونتيكست` | `pymongocrypt.mongocrypt.MongoCrypt.encryption_context` | دالة |
| `بيمونجوكريبت_مونجوكريبت_يكسبليسيت_ديكريبتيون_كونتيكست` | `pymongocrypt.mongocrypt.ExplicitDecryptionContext` | دالة |
| `بيمونجوكريبت_مونجوكريبت_يكسبليسيت_ينكريبتيون_كونتيكست` | `pymongocrypt.mongocrypt.ExplicitEncryptionContext` | دالة |
| `بيمونجوكريبت_مونجوكريبت_ينكريبتيون_كونتيكست` | `pymongocrypt.mongocrypt.EncryptionContext` | دالة |
| `بيمونجوكريبت_يرورس_مونجو_كريبت_خطأ` | `pymongocrypt.errors.MongoCryptError` | دالة |
| `بيمونجوكريبت_يرورس_مونجو_كريبت_خطأ_فروم_ستاتوس` | `pymongocrypt.errors.MongoCryptError.from_status` | دالة |
