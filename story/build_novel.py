#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Собирает полную версию рассказа с главами-воспоминаниями между каждыми тремя главами."""

import glob
import os
import re

STORY_DIR = os.path.dirname(os.path.abspath(__file__))
EXPANSION = os.path.join(STORY_DIR, "expansion")
MEMORY = os.path.join(STORY_DIR, "memory")
OUTPUT = os.path.join(STORY_DIR, "Колесо_двенадцати_ключей_полная_версия.md")

MAIN_TITLES = {
    "01": "Сергиев Посад — пробуждение",
    "02": "Совет Колеса",
    "03": "Иордан и Кумран",
    "04": "Египет — правда об апостолах",
    "05": "Кульминация",
    "06": "Воспоминания о Риме",
    "07": "Символы и загадки",
    "08": "Охота в Москве",
    "09": "Спор об апокрифе",
    "10": "Иуда в одиночестве",
    "11": "Исповедь Анны",
    "12": "Финал — двенадцать ключей",
    "13": "Мать и правда",
    "14": "Тайны Лавры",
    "15": "Стамбул",
    "16": "Костёр у Мёртвого моря",
    "17": "Диалог у свечи",
    "18": "Последствия",
    "19": "Погоня по Подмосковью",
    "20": "Глубинные символы",
    "21": "Совет Колеса — полный",
    "22": "Эпилог",
}

MEMORY_TITLES = {
    "01": "Память I. Сорок дней — дарование ключей",
    "02": "Память II. Рим, 70 год — первый срыв",
    "03": "Память III. Наг-Хаммади — погребение апокрифа",
    "04": "Память IV. Константинополь, 612 — сделка Фомы",
    "05": "Память V. Лавра, 1422 — камень северного замка",
    "06": "Память VI. Каир, 89 — раскол под таблицей",
    "07": "Память VII. Рим, 64 — три печати",
}


def strip_header(content: str) -> str:
    lines = content.split("\n")
    start = 0
    if lines and lines[0].startswith("# "):
        start = 1
        while start < len(lines) and (
            lines[start].startswith("#")
            or lines[start].strip() in ("", "---")
            or lines[start].startswith("*Вставка")
        ):
            start += 1
    return "\n".join(lines[start:]).strip()


def read_file(path: str) -> str:
    with open(path, encoding="utf-8") as f:
        return strip_header(f.read())


def main_files() -> list[str]:
    return sorted(glob.glob(os.path.join(EXPANSION, "*.md")))


def memory_file(n: int) -> str:
    return os.path.join(MEMORY, f"memory_{n:02d}.md")


def build_order() -> list[tuple[str, str, str]]:
    """Возвращает список (тип, ключ, заголовок): main/memory."""
    order = []
    mains = main_files()
    mem_idx = 0
    for i, path in enumerate(mains):
        key = os.path.basename(path)[:2]
        order.append(("main", key, MAIN_TITLES.get(key, key)))
        if (i + 1) % 3 == 0:
            mem_idx += 1
            mk = f"{mem_idx:02d}"
            order.append(("memory", mk, MEMORY_TITLES.get(mk, f"Память {mem_idx}")))
    return order


def build():
    order = build_order()
    parts = [
        "# КОЛЕСО ДВЕНАДЦАТИ КЛЮЧЕЙ\n\n",
        "*Рассказ в духе «Кода да Винчи» и «Константина: Повелителя тьмы»*\n\n",
        "**Полная версия с главами-воспоминаниями (альтернативная временная линия)**\n\n",
        "Между каждыми тремя основными главами — вставка «Память»: прошлое, "
        "раскрывающее лор мира и персонажей.\n\n",
        "---\n\n## ОГЛАВЛЕНИЕ\n\n",
    ]

    ch = 0
    for kind, key, title in order:
        ch += 1
        prefix = "📜" if kind == "memory" else ""
        parts.append(f"{ch}. {prefix} {title}\n")

    parts.append("\n---\n\n")
    ch = 0
    for kind, key, title in order:
        ch += 1
        if kind == "main":
            path = os.path.join(EXPANSION, f"{key}_*.md")
            matches = glob.glob(path)
            if not matches:
                raise FileNotFoundError(path)
            content = read_file(matches[0])
        else:
            path = memory_file(int(key))
            content = read_file(path)
        parts.append(f"# Глава {ch}. {title}\n\n")
        parts.append(content)
        parts.append("\n\n---\n\n")

    text = "".join(parts)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Собрано: {OUTPUT}")
    print(f"Глав всего: {len(order)} ({sum(1 for k,_,_ in order if k=='main')} основных + "
          f"{sum(1 for k,_,_ in order if k=='memory')} памяти)")
    print(f"Знаков: {len(text):,}")


if __name__ == "__main__":
    build()
