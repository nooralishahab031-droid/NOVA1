#!/usr/bin/env python3
"""اصلاحات مرحله‌ی ممیزی 0.22.0 — هر تغییر فقط یک بار اعمال می‌شود."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

EDITS = [
    # P0: دو تست ماژول‌های stub را با مسیر غلط import می‌کردند و کل pytest را می‌شکستند.
    ("core/tests/test_stage22_free_text.py",
     "from core.tests.stub_llm import StubLlm",
     "from stub_llm import StubLlm"),
    ("core/tests/test_stage23_coding_complete.py",
     "from core.tests.stub_llm import StubLlm",
     "from stub_llm import StubLlm"),
    # P1: نسخه‌ی openapi.yaml و اسکریپت‌های Termux با __version__ (0.22.0) هم‌خوان نبودند.
    ("contracts/openapi.yaml", "  version: 0.21.0", "  version: 0.22.0"),
    ("termux/upgrade.sh", 'NOVA_VERSION="0.21.0"', 'NOVA_VERSION="0.22.0"'),
    ("termux/novactl", '(نسخه 0.21.0)', '(نسخه 0.22.0)'),
    ("termux/novactl", 'NOVA_VERSION="0.21.0"', 'NOVA_VERSION="0.22.0"'),
    # P1: تست قرارداد نسخه‌ی اندروید عقب بود (versionCode فعلی 33).
    ("core/tests/test_stage13_contract.py",
     'assert "versionCode = 31" in gradle',
     'assert "versionCode = 33" in gradle'),
    # P1: make test از core اجرا می‌شد و تست‌های قرارداد ریشه‌ی مخزن را نمی‌یافتند.
    ("Makefile", "\tcd core && .venv/bin/python -m pytest\n", "\tpython3 -m pytest core/tests\n"),
]


def main() -> int:
    changed = 0
    for rel, old, new in EDITS:
        p = ROOT / rel
        text = p.read_text(encoding="utf-8")
        if new in text:
            continue
        if old not in text:
            print(f"SKIP (pattern not found): {rel}")
            continue
        p.write_text(text.replace(old, new, 1), encoding="utf-8")
        print(f"OK: {rel}")
        changed += 1
    print(f"changed files/edits: {changed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
