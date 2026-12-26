# NOVA core 0.24.0

- فایل: nova-core-0.24.0.zip
- حجم: 1244664 بایت
- sha256: 50608d8b0851bc80b86394825f28c4c02241e235c4f69cb8986034e76067b5ac
- لینک دانلود: https://nova-release-lnjifg-preview.freebuff.site/nova-core-0.24.0.zip

## APK
- فایل: nova-0.24.0-debug.apk
- حجم: 23333035 بایت
- sha256: dbe4317a85625430cfa7549c8a7dcb8bbdd6a7846809b809cdbf8bda902b6d4d
- versionCode: 36
- versionName: 0.24.0
- امضا: debug (Android debug keystore)
- لینک دانلود: https://nova-release-lnjifg-preview.freebuff.site/nova-0.24.0-debug.apk

## تغییرات
- Priority 1: نگهبان تمرکز اپ فقط برای درخواست اجرایی خارج از محدوده با confidence بالا فعال می‌شود. external hook فقط فرمان‌های معتبر را می‌گیرد و در غیر این صورت به مسیر اصلی برمی‌گردد.
- Priority 2: خودبهبودی امن: env پاک در health check، redact secrets، رد symlink و مسیر مطلق خارج از workspace.
- Priority 4: مهارت‌ها فیلدهای version, source, created_at, permissions, capabilities, tests, enabled را دارند.
- Priority 5: external از دیتابیس جدا استفاده می‌کند (مستند در AUDIT-0.24.0.md).
- نسخه‌ها به 0.24.0 رسیدند (core, pyproject, openapi, android source).
- تست‌ها: 1293 passed, 0 failed.

## راه‌اندازی Termux (رفع خطای Exit 127)
- فایل `termux/llm-server.sh` داخل زیپ قرار دارد. باید از پوشهٔ استخراج‌شده اجرا شود، نه از `~`.
- دستور صحیح: `cd ~/nova-0.24.0 && nohup bash termux/llm-server.sh > ~/llm-server.log 2>&1 &`
- یا با مسیر مطلق: `nohup bash "$HOME/nova-0.24.0/termux/llm-server.sh" > "$HOME/llm-server.log" 2>&1 &`
- اگر `llama-server` نصب نیست: `pkg install llama-cpp`. اگر مدل نیست: فایل GGUF را در `~/models` بگذارید.
- نصب هسته: `unzip nova-core-0.24.0.zip -d ~/nova-0.24.0 && cd ~/nova-0.24.0 && bash install.sh`

## آنچه انجام نشد
- روی گوشی واقعی و با مدل محلی تست نشد.
- Priority 3 (plan→permission→execution→verification) و Priority 5 (transaction/migration/backup/restore کامل) به‌صورت جزئی اعمال شدند؛ بقیهٔ جزئیات در NOT_RUN.

## NOT_RUN
- تست گوشی واقعی و مدل 2B.
- تست bridge با گوشی.

## فایل‌های متنی تغییریافته (فهرست)
- core/nova_core/api/routes_turn.py
- core/nova_core/improve_external.py
- core/nova_core/util.py
- core/nova_core/skills_external.py
- core/nova_core/__init__.py
- core/pyproject.toml
- contracts/openapi.yaml
- android/app/build.gradle.kts
- android/app/src/main/java/dev/nova/app/bridge/BridgeServer.kt
- android/app/src/main/java/dev/nova/app/ui/AppRoot.kt
- core/tests/test_stage13_contract.py
- core/tests/test_stage23_coding_complete.py
- release/download-page/manifest.json
- release/download-page/index.html
- AUDIT-0.24.0.md
