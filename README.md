Last updated: 2026-12-04

# مكتبة intuit_oauth للغة APL

مكتبة intuitlib للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `intuitlib`.

## التثبيت

```
عمار مكتبة تحميل intuit_oauth
```

أو من داخل مشروعك:

```apl
استورد intuitlib
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `intuitlib`، فلازم تكون متسطبة:

```
pip install intuit-oauth
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 18، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ينتويتليب_كلينت_اوث_كلينت` | `intuitlib.client.AuthClient` | دالة |
| `ينتويتليب_كلينت_اوث_كلينت_جلب_اوثوريزاتيون_ورل` | `intuitlib.client.AuthClient.get_authorization_url` | دالة |
| `ينتويتليب_كلينت_اوث_كلينت_جلب_بيرير_توكين` | `intuitlib.client.AuthClient.get_bearer_token` | دالة |
| `ينتويتليب_كلينت_اوث_كلينت_جلب_وسير_معلومات` | `intuitlib.client.AuthClient.get_user_info` | دالة |
| `ينتويتليب_كلينت_اوث_كلينت_ريفريش` | `intuitlib.client.AuthClient.refresh` | دالة |
| `ينتويتليب_كلينت_اوث_كلينت_ريفوك` | `intuitlib.client.AuthClient.revoke` | دالة |
| `ينتويتليب_كلينت_اوث_كلينت_ضبط_اوثوريز_UR_لس` | `intuitlib.client.AuthClient.setAuthorizeURLs` | دالة |
| `ينتويتليب_ميجراتيون_ميجرات` | `intuitlib.migration.migrate` | دالة |
| `ينتويتليب_وتيلس_جلب_اوث_هيدير` | `intuitlib.utils.get_auth_header` | دالة |
| `ينتويتليب_وتيلس_جلب_جوك` | `intuitlib.utils.get_jwk` | دالة |
| `ينتويتليب_وتيلس_جلب_ديسكوفيري_دوك` | `intuitlib.utils.get_discovery_doc` | دالة |
| `ينتويتليب_وتيلس_جينيرات_توكين` | `intuitlib.utils.generate_token` | دالة |
| `ينتويتليب_وتيلس_سكوبيس_إلى_نص` | `intuitlib.utils.scopes_to_string` | دالة |
| `ينتويتليب_وتيلس_سيند_ريكويست` | `intuitlib.utils.send_request` | دالة |
| `ينتويتليب_وتيلس_ضبط_اتريبوتيس` | `intuitlib.utils.set_attributes` | دالة |
| `ينتويتليب_وتيلس_فاليدات_يد_توكين` | `intuitlib.utils.validate_id_token` | دالة |
| `ينتويتليب_يكسيبتيونس_اوث_كلينت_خطأ` | `intuitlib.exceptions.AuthClientError` | دالة |
| `ينتويتليب_ينومس_سكوبيس` | `intuitlib.enums.Scopes` | دالة |
| `ينتويتليب_إعداد_OS_ريليس_VER` | `intuitlib.config.OS_RELEASE_VER` | ثابت |
| `ينتويتليب_إعداد_OS_سيستيم` | `intuitlib.config.OS_SYSTEM` | ثابت |
| `ينتويتليب_إعداد_OS_ماتشين` | `intuitlib.config.OS_MACHINE` | ثابت |
| `ينتويتليب_إعداد_X_ريفريش_TOKEN_HARD_ينتهي_IN` | `intuitlib.config.X_REFRESH_TOKEN_HARD_EXPIRES_IN` | ثابت |
| `ينتويتليب_إعداد_بيثون_فيرسيون` | `intuitlib.config.PYTHON_VERSION` | ثابت |
| `ينتويتليب_إعداد_تضمين_ريفريش_TOKEN_HARD_ينتهي_IN_هيدير` | `intuitlib.config.INCLUDE_REFRESH_TOKEN_HARD_EXPIRES_IN_HEADER` | ثابت |
| `ينتويتليب_كلينت_تضمين_ريفريش_TOKEN_HARD_ينتهي_IN_هيدير` | `intuitlib.client.INCLUDE_REFRESH_TOKEN_HARD_EXPIRES_IN_HEADER` | ثابت |
