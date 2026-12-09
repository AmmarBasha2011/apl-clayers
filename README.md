# مكتبة clayers للغة APL

مكتبة clayers للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `clayers`.

## التثبيت

```
عمار مكتبة تحميل clayers
```

أو من داخل مشروعك:

```apl
استورد clayers
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `clayers`، فلازم تكون متسطبة:

```
pip install clayers
```

## الكلمات اللي بتضيفها

**22 عنصراً عربياً** (الدوال: 22، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كليرس_بروتوكولس_كويريابل` | `clayers.protocols.Queryable` | دالة |
| `كليرس_بروتوكولس_كويريابل_كويري` | `clayers.protocols.Queryable.query` | دالة |
| `كليرس_كومبليانك_ترانساكتيون` | `clayers.compliance.Transaction` | دالة |
| `كليرس_كومبليانك_ترانساكتيون_بوت` | `clayers.compliance.Transaction.put` | دالة |
| `كليرس_كومبليانك_ترانساكتيون_رولباك` | `clayers.compliance.Transaction.rollback` | دالة |
| `كليرس_كومبليانك_ترانساكتيون_كوميت` | `clayers.compliance.Transaction.commit` | دالة |
| `كليرس_كومبليانك_ريف_ستور` | `clayers.compliance.RefStore` | دالة |
| `كليرس_كومبليانك_ريف_ستور_احذف_ريف` | `clayers.compliance.RefStore.delete_ref` | دالة |
| `كليرس_كومبليانك_ريف_ستور_جلب_ريف` | `clayers.compliance.RefStore.get_ref` | دالة |
| `كليرس_كومبليانك_ريف_ستور_ضبط_ريف` | `clayers.compliance.RefStore.set_ref` | دالة |
| `كليرس_كومبليانك_ريف_ستور_قائمة_ريفس` | `clayers.compliance.RefStore.list_refs` | دالة |
| `كليرس_كومبليانك_ريف_ستور_كاس_ريف` | `clayers.compliance.RefStore.cas_ref` | دالة |
| `كليرس_كومبليانك_ستور` | `clayers.compliance.Store` | دالة |
| `كليرس_كومبليانك_شغّل_كومبليانك` | `clayers.compliance.run_compliance` | دالة |
| `كليرس_كومبليانك_كومبليانك_تيستس` | `clayers.compliance.compliance_tests` | دالة |
| `كليرس_كومبليانك_كويري_ستور` | `clayers.compliance.QueryStore` | دالة |
| `كليرس_كومبليانك_كويري_ستور_كويري_دوكومينت` | `clayers.compliance.QueryStore.query_document` | دالة |
| `كليرس_كومبليانك_وبجيكت_ستور` | `clayers.compliance.ObjectStore` | دالة |
| `كليرس_كومبليانك_وبجيكت_ستور_ترانساكتيون` | `clayers.compliance.ObjectStore.transaction` | دالة |
| `كليرس_كومبليانك_وبجيكت_ستور_جلب` | `clayers.compliance.ObjectStore.get` | دالة |
| `كليرس_كومبليانك_وبجيكت_ستور_جلب_حسب_ينكلوسيف_هاش` | `clayers.compliance.ObjectStore.get_by_inclusive_hash` | دالة |
| `كليرس_كومبليانك_وبجيكت_ستور_يحتوي` | `clayers.compliance.ObjectStore.contains` | دالة |
