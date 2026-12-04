#!/usr/bin/env python3
"""Пересборка автогенерируемых файлов XML_Reference/08..12.

Запуск из корня репозитория:  python3 Documentation/tools/build_catalogs.py
(для другого расположения репозитория — переменная окружения GLADIUS_ROOT)
Только стандартная библиотека Python 3. Смысловые пояснения берутся из gloss.json.
Файлы 08..13 вручную не править: менять gloss.json (по прямому указанию пользователя) и пересобирать.
"""
import collections
import json
import os
import sys
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.environ.get('GLADIUS_ROOT') or os.path.join(HERE, '..', '..'))
OUT = os.path.join(HERE, '..', 'XML_Reference')
PFX = {
    'V': 'ORIGINAL VANILLA FILES/World/',
    'A': 'Faction Reworks All-In-One Fixed + Eradication Integrated/Data/World/',
    'D': 'Chaos Demons Faction Rework [FRAIO Integration]/Data/World/',
    'S': 'Faction Reworks - Suppressive Neutrals Addon/Data/World/',
}
CENSUS = 'VAD'  # источники, по которым строится перепись
GL = json.load(open(os.path.join(HERE, 'gloss.json'), encoding='utf-8'))
LEG = 'Легенда и пути слоёв — `README.md` этой папки.'


def banner(name):
    return f"> Сгенерировано `tools/build_catalogs.py`, вручную не править. {LEG}\n"


def xml_files(base):
    for dp, dn, fn in os.walk(base):
        dn.sort()
        for f in sorted(fn):
            if f.endswith('.xml'):
                yield os.path.join(dp, f)


def parse(p):
    try:
        return ET.parse(p).getroot()
    except Exception:
        return None


def where(d):
    return ''.join(k if k in d['n'] else '·' for k in CENSUS)


def attrs(d, limit=9):
    items = sorted(d['attrs'].items(), key=lambda x: (-sum(x[1].values()), x[0]))
    s = ', '.join(a for a, _ in items[:limit])
    if len(items) > limit:
        s += f", +{len(items) - limit}"
    return s or '—'


def new():
    return {'n': collections.Counter(), 'attrs': collections.defaultdict(collections.Counter),
            'kids': collections.Counter(), 'parents': collections.Counter()}


def add(tbl, tag, k, e, rel, parent=None):
    d = tbl[tag]
    d['n'][k] += 1
    for a in e.attrib:
        d['attrs'][a][k] += 1
    for c in e:
        d['kids'][c.tag] += 1
    if parent:
        d['parents'][parent] += 1


def census():
    allt = collections.defaultdict(new)
    eff = collections.defaultdict(new)
    cond = collections.defaultdict(new)
    act = collections.defaultdict(new)
    roots = collections.defaultdict(lambda: {'n': 0, 'attrs': collections.Counter(), 'kids': collections.Counter()})
    by_root = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
    for k in CENSUS:
        base = os.path.join(ROOT, PFX[k])
        if not os.path.isdir(base):
            sys.exit(f'нет папки {base}')
        for p in xml_files(base):
            r = parse(p)
            if r is None:
                continue
            rel = os.path.relpath(p, ROOT)
            rd = roots[r.tag]
            rd['n'] += 1
            rd['attrs'].update(r.attrib.keys())
            rd['kids'].update(c.tag for c in r)

            def walk(e, par):
                add(allt, e.tag, k, e, rel, par)
                for c in e:
                    walk(c, e.tag)
            walk(r, '^')
            for e in r.iter():
                if e.tag == 'effects':
                    for c in e:
                        add(eff, c.tag, k, c, rel)
                elif e.tag == 'conditions':
                    for c in e:
                        for cc in c:
                            add(cond, c.tag + '/' + cc.tag, k, cc, rel)
                elif e.tag == 'actions':
                    for c in e:
                        add(act, c.tag, k, c, rel)
                        by_root[r.tag][c.tag][k] += 1
    return allt, eff, cond, act, roots, by_root


def egroup(t):
    if t in ('addTrait', 'removeTrait', 'addFeature', 'removeFeature', 'addUnit', 'removeUnit', 'changePlayer',
             'foundCity', 'processUse', 'consumeResources', 'reveal', 'effect', 'addRandomBoonOfChaos', 'hitpoints'):
        return 'Действие'
    if t.startswith('increase') and t.endswith('Score'):
        return 'Оценка ИИ'
    if t.endswith('Cost') or t.endswith('Upkeep') or t in ('slotsRequired', 'populationRequired', 'cargoSlotsRequired'):
        return 'Стоимость/содержание'
    if (t in ('influence', 'ore', 'energy', 'food', 'research', 'requisitions', 'biomass', 'production', 'growth',
              'loyalty', 'population', 'populationLimit', 'cityRadius', 'buildingSlots') or 'Adjacent' in t
            or t.startswith('loyalty') or t.endswith('PerKillValue') or t.endswith('PerExperience') or t.endswith('PerTile')):
        return 'Экономика/город'
    return 'Боевые и прочие параметры'


def write(name, text):
    open(os.path.join(OUT, name), 'w', encoding='utf-8').write(text.rstrip('\n') + '\n')


def main():
    allt, eff, cond, act, roots, by_root = census()
    # 08 эффекты
    out = ['# Каталог эффектов (`<effects>`)', '', banner('08'),
           'Прямые дети `<effects>`; группы условные. Атрибуты значений — `02_modifiers_effects.md`.', '']
    rows = sorted(eff.items(), key=lambda x: (-sum(x[1]['n'].values()), x[0]))
    for g in ['Действие', 'Боевые и прочие параметры', 'Стоимость/содержание', 'Экономика/город', 'Оценка ИИ']:
        out += [f'## {g}', '', '| Тег | Атрибуты | Где | Назначение |', '|---|---|---|---|']
        for t, d in rows:
            if egroup(t) == g:
                out.append(f"| `{t}` | {attrs(d)} | {where(d)} | {GL['eff'].get(t, '—')} |")
        out.append('')
    write('08_effects_catalog.md', '\n'.join(out))
    # 09 условия
    out = ['# Каталог условий (`<conditions>`)', '', banner('09'),
           'Запись `unit/allied` = тег `<allied/>` внутри `<unit>` внутри `<conditions>`.', '',
           '| Условие | Атрибуты | Дочерние | Где | Назначение |', '|---|---|---|---|---|']
    for t, d in sorted(cond.items()):
        kids = ', '.join(k for k, _ in sorted(d['kids'].items(), key=lambda x: (-x[1], x[0]))[:5]) or '—'
        out.append(f"| `{t}` | {attrs(d)} | {kids} | {where(d)} | {GL['cond'].get(t, '—')} |")
    write('09_conditions_catalog.md', '\n'.join(out))
    # 10 действия
    out = ['# Каталог типов действий (`<actions>`)', '', banner('10'),
           '## По корням (кроме `unit`)', '',
           'Тип без образца в нужном корне — «нет образца».', '']
    for root in ['building', 'city', 'faction', 'item']:
        items = sorted(by_root[root].items(), key=lambda x: (-sum(x[1].values()), x[0]))
        out.append(f"- **`{root}`**: " + ', '.join(f"`{t}` ({''.join(k for k in CENSUS if k in c)})" for t, c in items))
    rows = sorted(act.items(), key=lambda x: (-sum(x[1]['n'].values()), x[0]))
    out += ['', '## Описанные типы', '', '| Тип | Атрибуты | Блоки | Где | Назначение |', '|---|---|---|---|---|']
    for t, d in rows:
        if t in GL['act']:
            kids = ', '.join(k for k, _ in sorted(d['kids'].items(), key=lambda x: (-x[1], x[0]))[:6]) or '—'
            out.append(f"| `{t}` | {attrs(d, 8)} | {kids} | {where(d)} | {GL['act'][t]} |")
    out += ['', '## Прочие типы', '', 'Назначение не описано; атрибуты и блоки смотреть в образце (`grep` по типу в слоях `V`/`A`). Формат: тип (слои).', '']
    out.append(', '.join(f"`{t}` ({where(d)})" for t, d in sorted(rows) if t not in GL['act']))
    write('10_actions_catalog.md', '\n'.join(out))
    # 11 контейнеры
    out = ['# Каталог контейнеров и событий', '', banner('11'),
           'Момент срабатывания событий (`on…`) не подтверждён, кроме отмеченного.', '',
           '| Контейнер | Родитель | Внутри | Атрибуты | Где | Назначение |', '|---|---|---|---|---|---|']
    for t, note in GL['cont'].items():
        d = allt.get(t)
        if not d:
            continue
        par = ', '.join(p for p, _ in sorted(d['parents'].items(), key=lambda x: (-x[1], x[0]))[:3])
        kids = ', '.join(k for k, _ in sorted(d['kids'].items(), key=lambda x: (-x[1], x[0]))[:4]) or '—'
        out.append(f"| `{t}` | {par} | {kids} | {attrs(d)} | {where(d)} | {note} |")
    write('11_containers_catalog.md', '\n'.join(out))
    # 12 корневые типы
    out = ['# Корневые типы объектов: атрибуты и блоки', '', banner('12'),
           'Назначение блоков — `01`, `06`. Порядок по убыванию частоты.', '',
           '| Корень | Атрибуты корня | Дочерние блоки |', '|---|---|---|']
    for t in ['unit', 'weapon', 'trait', 'building', 'city', 'faction', 'feature', 'upgrade', 'item', 'unitTypeManager']:
        d = roots.get(t)
        if not d:
            continue
        a = ', '.join(k for k, _ in sorted(d['attrs'].items(), key=lambda x: (-x[1], x[0]))) or '—'
        c = ', '.join(k for k, _ in sorted(d['kids'].items(), key=lambda x: (-x[1], x[0]))[:18])
        out.append(f"| `{t}` | {a} | {c} |")
    write('12_object_types_catalog.md', '\n'.join(out))
    print('готово: 08..12')


if __name__ == '__main__':
    main()
