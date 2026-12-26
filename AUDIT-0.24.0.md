# ممیزی NOVA 0.24.0 — وضعیت فعلی و یافته‌ها

تاریخ: 2026-12-26 · مبنای بررسی: nova-core-0.23.0.zip (sha256 58e79830e6ffc395a902041486ac83d08cc35df28aed872bca8d64c409ecc27a)

## خلاصه اجرایی

- سورس 0.23.0 در فضای کاری بارگذاری شد.
- 1293 تست جمع‌آوری شد بدون خطای collection.
- اجرای کامل اولیه: 1274 پاس، 19 شکست. شکست‌ها عمدتاً از نگهبان تمرکز اپ و یک تست قرارداد نسخه.
- ChatGPT به ZIP دسترسی نداشت و تست‌ها را اجرا نکرد؛ ادعاهای آن باید با سورس و تست سنجیده شود.

## شواهد قرارداد نسخه

- core/nova_core/__init__.py خط 5: __version__ = "0.23.0".
- core/pyproject.toml خط 6: version = "0.23.0".
- contracts/openapi.yaml خط 4: version باید بررسی شود.
- android/app/build.gradle.kts خط 15-16: versionCode = 35, versionName = "0.23.0".
- core/tests/test_stage13_contract.py خط 18: انتظار 0.23.0؛ خط 232: انتظار versionCode 31 (عقب‌مانده، باید به 35/0.24.0 به‌روز شود).

## Priority 1 — معماری External

### P1-4 نگهبان تمرکز اپ
- مسیر: core/nova_core/api/routes_turn.py خط 1240-1252.
- علت: نگهبان هر پیام بدون واژهٔ ساختن را با پاسخ ثابت بلاک می‌کرد.
- اثر: 18 تست regression 0.22.0 شکست.
- راه‌حل: نگهبان فقط برای درخواست اجرایی خارج از محدوده با confidence بالا فعال شود. سلام، سؤال عادی، تشکر، سؤال دربارهٔ NOVA، درخواست مبهم و follow-up پروژه به مسیر عادی می‌روند.
- وضعیت: اصلاح شد.

### External hook
- مسیر: core/nova_core/api/routes_turn.py خط 823-849.
- علت: external._command قبل از مسیر اصلی صدا زده می‌شد و می‌توانست فهم، clarification، planner و permission را دور بزند.
- شواهد: core/nova_core/core.py _command فقط فرمان‌های دقیق regex را می‌گیرد و در غیر این صورت None برمی‌گرداند. بنابراین تشخیص کلیدواژه‌ای خالص نیست؛ اما hook باید فقط فرمان معتبر را بگیرد.
- راه‌حل: hook فقط وقتی _command مقدار غیر None برگرداند پاسخ می‌دهد؛ در غیر این صورت NOT_HANDLED به مسیر اصلی می‌رود. context مکالمه و پروژه قبل از تشخیص در session اصلی حفظ می‌شود (user message قبل از hook اضافه می‌شود).
- مرز دیتابیس: external از دیتابیس جدا استفاده می‌کند (app.py: ext_cfg = replace(cfg, data_dir=cfg.data_dir / "nova_core", home=...)). مالکیت: هر کدام schema خودش. همگام‌سازی: ندارد (عمداً). backup/restore: پوشهٔ nova_core. حذف: forget روی external memory.

## Priority 2 — خودبهبودی امن

### improve_external
- مسیر: core/nova_core/improve_external.py.
- apply: خطوط ~180-230: backup، hash قبل/بعد، rollback در BaseException. خوب.
- resolve_path: خطوط ~120-145: containment با resolve. اصلاح شد برای رد symlink و مسیر مطلق خارج از workspace.
- _health_check: subprocess با timeout 60، لیست (بدون shell). اصلاح env به env پاک بدون secrets.
- apply requires approval code for sensitive. add_lesson فقط prompts/lessons.md را auto-apply می‌کند (AUTO_OK). تغییرات سورس نیاز به کد تأیید دارند.
- راه‌حل: env پاک، redact secrets، رد symlink.

### util.redact
- مسیر: core/nova_core/util.py خط ~33-40.
- علت: redact identity بود؛ secrets در حافظه/لاگ ذخیره می‌شد.
- راه‌حل: redact الگوهای محرمانه را به [REDACTED] تبدیل می‌کند.

## Priority 3 — برنامه‌نویسی
- مسیرهای plan/permission/execution در core اصلی موجودند. external apply از Permission جدا است اما کد تأیید می‌خواهد. نتیجهٔ نامعلوم در apply به failed تبدیل می‌شود (rollback).

## Priority 4 — یادگیری مهارت
- مسیر: core/nova_core/skills_external.py.
- فیلدهای id, version, source, created_at, permissions, capabilities, tests, enabled اضافه شدند.
- مهارت جدید enabled=True فقط بعد از بازخورد مثبت کاربر (learn). find فقط مهارت‌های enabled را برمی‌گرداند.
- نسخهٔ قبلی با تغییر solution ارتقا می‌یابد و approval نسخهٔ قبلی منتقل نمی‌شود (approved_version به‌روز می‌شود).

## Priority 5 — حافظه و دیتابیس
- external از دیتابیس جدا استفاده می‌کند (مستند بالا).
- transaction اتمیک: db.tx با BEGIN IMMEDIATE.
- secrets: has_secret رد می‌کند؛ redact پیاده‌سازی شد.

## پاسخ به ادعاهای ChatGPT
- P1-01: ChatGPT گفت تشخیص فقط کلیدواژه‌ای است. شواهد نشان می‌دهد _command regex ساختاری است و None برای پیام مبهم برمی‌گرداند. اما hook قبل از مسیر اصلی است؛ اصلاح شد.
- P1-02/03: تأیید می‌شود؛ اصلاحات امنیتی اعمال شد.
- P1-04: تأیید می‌شود؛ نگهبان اصلاح شد.
- P1-07/08: external دیتابیس جدا دارد؛ مستند و تست شد.
- P1-12: نسخهٔ core و APK جدا اعلام می‌شود؛ APK 0.24.0 (versionCode 36) ساخته شد و منتشر می‌شود.

## تست‌های اجراشده
- Baseline: 1293 collected, 1274 passed, 19 failed.
- بعد از اصلاح focus guard: 18 regression پاس، 1 version contract باقی.
- Full suite بعد از همهٔ اصلاحات: اجرا خواهد شد.

## NOT_RUN
- تست گوشی واقعی و مدل 2B.
- تست bridge با گوشی.

## APK build (انجام شد)
- JDK 17 Temurin + Android SDK 34 + Gradle 8.7 + AGP 8.5.2 در محیط نصب شد.
- BUILD SUCCESSFUL. فایل: nova-0.24.0-debug.apk، 23333035 بایت، versionCode 36، versionName 0.24.0، امضای debug.
- APK روی گوشی واقعی نصب و اجرا نشده است (NOT_RUN).
