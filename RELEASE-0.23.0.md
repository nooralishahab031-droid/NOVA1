# NOVA core 0.23.0

- فایل: nova-core-0.23.0.zip
- حجم: 1260876 بایت
- sha256: 58e79830e6ffc395a902041486ac83d08cc35df28aed872bca8d64c409ecc27a
- لینک دانلود: https://nova-release-lnjifg-preview.freebuff.site/nova-core-0.23.0.zip

## تغییرات
- حافظه، مهارت، خودبهبودی و پروژه‌های دنباله‌دار به هسته‌ی NOVA وصل شدند (core.py، memory_external.py، skills_external.py، improve_external.py، projects_external.py، util.py).
- فرمان‌های فارسی حافظه، پروژه، بهبود و گزارش در گفتگو پاسخ می‌دهند (مسیر external در routes_turn.py).
- تست جدید: core/tests/test_nova_core_external.py.
- نسخه‌های __init__.py، pyproject.toml، openapi.yaml به 0.23.0 رفت.
- اندروید در سورس به versionCode 35 و versionName 0.23.0 رفت.

## آنچه انجام نشد
- APK جدید ساخته نشد (Android Gradle Plugin در محیط ساخت موجود نبود). APK منتشرشده هنوز 0.22.1 است.
- روی گوشی واقعی و با مدل محلی تست نشد.
