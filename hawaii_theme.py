#!/usr/bin/env python3
"""Красит ByeDPIAndroid в гавайский стиль: переименовывает приложение и
подменяет основные цвета. Использование: hawaii_theme.py <папка_с_исходниками>"""
import re, sys, pathlib

root = pathlib.Path(sys.argv[1])

PALETTE = {  # ключевое слово в имени цвета -> гавайский цвет
    "primary": "#00A6A6",      # океан
    "secondary": "#FF6B4A",    # закат
    "tertiary": "#FF4F8B",     # гибискус
    "accent": "#FF4F8B",
    "background": "#FFF1D6",   # песок
    "surface": "#FFF8EA",
    "seed": "#00A6A6",
}
APP_NAME = "Aloha DPI 🌺"

changed = 0
for f in root.rglob("colors.xml"):
    if "/res/values" not in f.as_posix():
        continue
    night = "night" in f.as_posix()
    text = f.read_text(encoding="utf-8")

    def repl(m):
        name, val = m.group(1), m.group(2)
        low = name.lower()
        if re.search(r'(^|_)on[_A-Z]', name) or "container" in low:
            return m.group(0)  # цвета текста "on*" и container не трогаем
        for key, color in PALETTE.items():
            if key in low:
                if night and key in ("background", "surface"):
                    color = "#0B3C49"  # ночной океан
                return f'<color name="{name}">{color}</color>'
        return m.group(0)

    new = re.sub(r'<color name="([^"]+)">([^<]+)</color>', repl, text)
    if new != text:
        f.write_text(new, encoding="utf-8")
        changed += 1

for f in root.rglob("strings.xml"):
    text = f.read_text(encoding="utf-8")
    new = re.sub(r'(<string name="app_name"[^>]*>)[^<]*(</string>)', rf'\g<1>{APP_NAME}\g<2>', text)
    if new != text:
        f.write_text(new, encoding="utf-8")
        changed += 1

print(f"Изменено файлов: {changed}")
