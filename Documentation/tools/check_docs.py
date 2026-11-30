#!/usr/bin/env python3
"""Проверка целостности Documentation/ (только стандартная библиотека).

Запуск из корня репозитория:  python3 Documentation/tools/check_docs.py
(для другого расположения репозитория — переменная окружения GLADIUS_ROOT)
Код возврата 0 — замечаний нет, 1 — есть замечания. Правила — Documentation/DOC_RULES.md.
"""
import glob
import os
import re
import sys
from xml.parsers.expat import ExpatError

from build_catalogs import tag_lines

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.abspath(os.path.join(HERE, '..'))
ROOT = os.path.abspath(os.environ.get('GLADIUS_ROOT') or os.path.join(DOCS, '..'))
PFX = {
    'V': 'ORIGINAL VANILLA FILES/World/',
    'A': 'Faction Reworks All-In-One Fixed + Eradication Integrated/Data/World/',
    'D': 'Chaos Demons Faction Rework [FRAIO Integration]/Data/World/',
    'S': 'Faction Reworks - Suppressive Neutrals Addon/Data/World/',
}
GENERATED = {'08_effects_catalog.md', '09_conditions_catalog.md', '10_actions_catalog.md',
             '11_containers_catalog.md', '12_object_types_catalog.md', '13_examples_index.md'}
CATALOG_PARENTS = {'08_effects_catalog.md': 'effects', '09_conditions_catalog.md': 'conditions',
                   '10_actions_catalog.md': 'actions', '11_containers_catalog.md': None}
EXAMPLE_REF = r'`([VADS]):([^`:\n]+?)(?::(\d+))?`'
LABELS = ['[ОБРАЗЕЦ]', '[ТЕСТ]', '[ВИКИ]', '[ФОРУМ]', '[НЕ ПРОВЕРЕНО]', '[НЕТ ОБРАЗЦА]']
# Лимиты строк для рукописных файлов (путь относительно Documentation/). Превышение — замечание.
CAPS = {
    'README.md': 36, 'AI_RULES.md': 80, 'DOC_RULES.md': 110, 'PROJECT_MAP.md': 48, 'WORKFLOW.md': 52,
    'PITFALLS.md': 44, 'LOCALIZATION.md': 38, 'CHANGELOG.md': 80,
    'XML_Reference/README.md': 42, 'XML_Reference/01_file_types.md': 56, 'XML_Reference/02_modifiers_effects.md': 60,
    'XML_Reference/03_conditions.md': 36, 'XML_Reference/04_actions.md': 38, 'XML_Reference/05_targets_areas.md': 46,
    'XML_Reference/06_traits_features.md': 44, 'XML_Reference/07_units_weapons_buildings_upgrades.md': 39,
    'XML_Reference/14_tested_patterns.md': 48,
}
FORBIDDEN = [r'\bTODO\b', r'\bFIXME\b', r'\bTBD\b']
problems = []


def bad(msg):
    problems.append(msg)


def rel(p):
    return os.path.relpath(p, DOCS).replace(os.sep, '/')


files = sorted(glob.glob(os.path.join(DOCS, '**', '*.md'), recursive=True))
for f in files:
    r = rel(f)
    text = open(f, encoding='utf-8').read()
    ls = text.split('\n')
    name = os.path.basename(f)
    # 1. заголовок и строка «Назначение»
    if not ls[0].startswith('# '):
        bad(f'{r}: первая строка должна быть заголовком "# …"')
    if r != 'CHANGELOG.md' and name not in GENERATED and not any(l.startswith('> Назначение:') for l in ls[:6]):
        bad(f'{r}: нет строки "> Назначение:" в первых строках')
    # 2. лимиты
    if r in CAPS and len(ls) > CAPS[r]:
        bad(f'{r}: {len(ls)} строк при лимите {CAPS[r]}')
    # 3. запрещённые маркеры
    for pat in FORBIDDEN:
        if re.search(pat, text):
            bad(f'{r}: запрещённый маркер {pat}')
    # 4. ссылки-образцы V:/A:/D:/S:
    for line in ls:
        for m in re.finditer(EXAMPLE_REF, line):
            p = os.path.join(ROOT, PFX[m.group(1)], m.group(2))
            if not os.path.isfile(p):
                bad(f'{r}: не найден образец {m.group(0)}')
                continue
            is_sample = line.startswith('| ') and line[m.end():] == ' |'
            if not m.group(3):
                if is_sample and (name in CATALOG_PARENTS or name == '13_examples_index.md'):
                    bad(f'{r}: не найдена строка образца {m.group(0)}')
                continue
            number = int(m.group(3))
            with open(p, encoding='utf-8', errors='replace') as source:
                source_lines = source.read().splitlines()
            if not 1 <= number <= len(source_lines):
                bad(f'{r}: строка вне файла {m.group(0)} (в файле {len(source_lines)})')
                continue
            if is_sample and name in CATALOG_PARENTS:
                tag = line[2:].split(' | ', 1)[0].strip('`')
                parent = CATALOG_PARENTS[name]
                context = (parent, *tag.split('/')) if parent else (tag,)
                try:
                    locations = tag_lines(p).get(context, ())
                except ExpatError:
                    locations = ()
                if number not in locations:
                    bad(f'{r}: образец {m.group(0)} не указывает на {"/".join(context)}')
            elif is_sample and name == '13_examples_index.md':
                needle = line[:m.start()].rsplit(' | ', 2)[-2].strip('`')
                if needle not in source_lines[number - 1]:
                    bad(f'{r}: не найден фрагмент {needle} в {m.group(0)}')
    # 5. неизвестные метки достоверности
    for m in re.finditer(r'\[([А-ЯЁ ]{3,})\]', text):
        tag = '[' + m.group(1) + ']'
        if tag not in LABELS:
            bad(f'{r}: неизвестная метка {tag}')
    # 6. относительные ссылки на .md
    for m in re.finditer(r'`((?:\.\./)?[A-Za-z0-9_./]+\.md)`', text):
        t = m.group(1)
        cand = [os.path.normpath(os.path.join(os.path.dirname(f), t)), os.path.normpath(os.path.join(DOCS, t)),
                os.path.normpath(os.path.join(DOCS, 'XML_Reference', t)), os.path.normpath(os.path.join(ROOT, t))]
        if not any(os.path.exists(c) for c in cand):
            bad(f'{r}: ссылка на несуществующий файл {t}')
    # 7. сгенерированные файлы: нужна пометка
    if name in GENERATED and 'Сгенерировано' not in text:
        bad(f'{r}: нет пометки «Сгенерировано»')

# 8. в рукописных файлах не должно быть «сырых» словесных пометок вместо меток
legacy = ['(опыт пользователя)', '(интернет)', '(интернет, не проверено)', 'по чатам пользователя']
for f in files:
    if os.path.basename(f) in GENERATED:
        continue
    t = open(f, encoding='utf-8').read()
    for w in legacy:
        if w in t:
            bad(f'{rel(f)}: устаревшая пометка источника «{w}» — заменить на метку из DOC_RULES.md')

if problems:
    print('\n'.join(problems))
    print(f'Замечаний: {len(problems)}')
    sys.exit(1)
print('Замечаний нет.')
