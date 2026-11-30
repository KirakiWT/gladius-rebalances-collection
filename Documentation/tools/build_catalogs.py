#!/usr/bin/env python3
"""Пересборка автогенерируемых файлов XML_Reference/08..13.

Запуск из корня репозитория:  python3 Documentation/tools/build_catalogs.py
(для другого расположения репозитория — переменная окружения GLADIUS_ROOT)
Только стандартная библиотека Python 3. Смысловые пояснения берутся из gloss.json.
Файлы 08..13 вручную не править: менять gloss.json (по прямому указанию пользователя) и пересобирать.
"""
import collections
import datetime
import functools
import json
import os
import subprocess
import sys
import xml.etree.ElementTree as ET
from xml.parsers import expat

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
LEG = ("Колонка «Где»: V — оригинал игры, A — AllInOne, D — Chaos Demons Rework; `·` — нет в этом источнике. "
       "Число в скобках у атрибута — сколько раз он встречается. Примеры: `V:`/`A:`/`D:` + путь внутри `World/` "
       "соответствующего пакета + номер строки. Если путь или строка изменились, ищите тег в указанном XML-контексте. "
       "Образцами правильности служат только V и A. Метки в «Назначении» — по `../DOC_RULES.md`, §2.")
COVERAGE = ('Учитываются только файлы `.xml` под `World/` в V+A+D, которые разбирает строгий парсер. '
            'Файлы `.xml.ext` и ошибки разбора в подсчёт не входят.')


def head():
    try:
        h = subprocess.check_output(['git', '-C', ROOT, 'rev-parse', '--short', 'HEAD'], text=True).strip()
    except Exception:
        h = 'unknown'
    return h


def banner(name):
    return (f"> Сгенерировано `Documentation/tools/build_catalogs.py` ({datetime.date.today().isoformat()}, HEAD `{head()}`). "
            f"Вручную не править. Пояснения — в `tools/gloss.json`. Правила — `../DOC_RULES.md`.\n")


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


@functools.lru_cache(maxsize=None)
def tag_lines(path):
    """Номера строк начала элементов по тегу и цепочке до двух родителей."""
    parser = expat.ParserCreate()
    stack = []
    result = collections.defaultdict(list)

    def start(name, _attrs):
        stack.append(name)
        for depth in range(1, min(len(stack), 3) + 1):
            result[tuple(stack[-depth:])].append(parser.CurrentLineNumber)

    def end(_name):
        stack.pop()

    parser.StartElementHandler = start
    parser.EndElementHandler = end
    with open(path, 'rb') as source:
        parser.ParseFile(source)
    return result


def short(rel):
    for k, v in PFX.items():
        if rel.startswith(v):
            return k + ':' + rel[len(v):]
    return rel


def ex(d, *context):
    for k in CENSUS:
        if k in d['ex']:
            rel = d['ex'][k]
            n = tag_lines(os.path.join(ROOT, rel))[context][0]
            return f'`{short(rel)}:{n}`'
    return '—'


def where(d):
    return ''.join(k if k in d['n'] else '·' for k in CENSUS)


def attrs(d, limit=9):
    items = sorted(d['attrs'].items(), key=lambda x: (-sum(x[1].values()), x[0]))
    s = ', '.join(f"{a}({sum(v.values())})" for a, v in items[:limit])
    if len(items) > limit:
        s += f", +{len(items) - limit}"
    return s or '—'


def new():
    return {'n': collections.Counter(), 'attrs': collections.defaultdict(collections.Counter),
            'ex': {}, 'kids': collections.Counter(), 'parents': collections.Counter()}


def add(tbl, tag, k, e, rel, parent=None):
    d = tbl[tag]
    d['n'][k] += 1
    for a in e.attrib:
        d['attrs'][a][k] += 1
    for c in e:
        d['kids'][c.tag] += 1
    if parent:
        d['parents'][parent] += 1
    d['ex'].setdefault(k, rel)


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
    out = ['# Каталог эффектов (`<effects>`)', '', banner('08'), LEG, COVERAGE, '',
           'Все теги — прямые дети `<effects>`. Группа — условная (для поиска), не из игры. Колонка «Назначение» заполнена '
           'только там, где смысл подтверждён; «—» значит: описание следует только из названия, поведение не проверялось.', '',
           'Атрибуты значения числовых эффектов: `base`, `add`, `mul`, `set` (устарел, см. `02_modifiers_effects.md`), `min`, `max`, '
           'пары `addMin/addMax`, `mulMin/mulMax`, `minMin/minMax` (ранги).', '']
    rows = sorted(eff.items(), key=lambda x: (-sum(x[1]['n'].values()), x[0]))
    for g in ['Действие', 'Боевые и прочие параметры', 'Стоимость/содержание', 'Экономика/город', 'Оценка ИИ']:
        out += [f'## {g}', '', '| Тег | Атрибуты | Где | Всего | Назначение | Пример |', '|---|---|---|---:|---|---|']
        for t, d in rows:
            if egroup(t) == g:
                out.append(f"| `{t}` | {attrs(d)} | {where(d)} | {sum(d['n'].values())} | {GL['eff'].get(t, '—')} | {ex(d, 'effects', t)} |")
        out.append('')
    write('08_effects_catalog.md', '\n'.join(out))
    # 09 условия
    out = ['# Каталог условий (`<conditions>`)', '', banner('09'), LEG, COVERAGE, '',
           'Запись `unit/allied` = тег `<allied/>` внутри `<unit>` внутри `<conditions>`.', '',
           '| Условие | Атрибуты | Дочерние | Где | Всего | Назначение | Пример |', '|---|---|---|---|---:|---|---|']
    for t, d in sorted(cond.items()):
        kids = ', '.join(k for k, _ in sorted(d['kids'].items(), key=lambda x: (-x[1], x[0]))[:5]) or '—'
        out.append(f"| `{t}` | {attrs(d)} | {kids} | {where(d)} | {sum(d['n'].values())} | {GL['cond'].get(t, '—')} | {ex(d, 'conditions', *t.split('/'))} |")
    write('09_conditions_catalog.md', '\n'.join(out))
    # 10 действия
    out = ['# Каталог типов действий (`<actions>`)', '', banner('10'), LEG, COVERAGE, '',
           'Тег — тип действия; его логика заложена в движок, XML задаёт параметры. Для нового поведения использовать существующий '
           'тип действия с образцом (V/A), а не придумывать тип.', '',
           '## По корням (кроме `unit`)', '',
           'Где встречаются типы действий в зданиях, городах, фракциях и предметах. Тип без образца в нужном корне — «нет образца».', '']
    for root in ['building', 'city', 'faction', 'item']:
        items = sorted(by_root[root].items(), key=lambda x: (-sum(x[1].values()), x[0]))
        out.append(f"- **`{root}`**: " + ', '.join(f"`{t}` ({''.join(k for k in CENSUS if k in c)})" for t, c in items))
    out += ['', '## Все типы', '', '| Тип | Атрибуты | Блоки | Где | Всего | Назначение | Пример |', '|---|---|---|---|---:|---|---|']
    for t, d in sorted(act.items(), key=lambda x: (-sum(x[1]['n'].values()), x[0])):
        kids = ', '.join(k for k, _ in sorted(d['kids'].items(), key=lambda x: (-x[1], x[0]))[:6]) or '—'
        out.append(f"| `{t}` | {attrs(d, 8)} | {kids} | {where(d)} | {sum(d['n'].values())} | {GL['act'].get(t, '—')} | {ex(d, 'actions', t)} |")
    write('10_actions_catalog.md', '\n'.join(out))
    # 11 контейнеры
    out = ['# Каталог контейнеров и событий', '', banner('11'), LEG, COVERAGE, '',
           'Контейнер — тег, внутри которого лежат `<modifier>`, `<area>`, цели или условия. «Назначение» — выводы из названия и '
           'примеров; фактический момент срабатывания событий (`on…`) в репозитории не подтверждён, кроме отмеченных случаев.', '',
           '| Контейнер | Родитель | Внутри | Атрибуты | Где | Всего | Назначение | Пример |', '|---|---|---|---|---|---:|---|---|']
    for t, note in GL['cont'].items():
        d = allt.get(t)
        if not d:
            continue
        par = ', '.join(p for p, _ in sorted(d['parents'].items(), key=lambda x: (-x[1], x[0]))[:3])
        kids = ', '.join(k for k, _ in sorted(d['kids'].items(), key=lambda x: (-x[1], x[0]))[:4]) or '—'
        out.append(f"| `{t}` | {par} | {kids} | {attrs(d)} | {where(d)} | {sum(d['n'].values())} | {note} | {ex(d, t)} |")
    write('11_containers_catalog.md', '\n'.join(out))
    # 12 корневые типы
    out = ['# Корневые типы объектов: атрибуты и блоки', '', banner('12'), COVERAGE,
           'Учтены корневые атрибуты и прямые дочерние блоки с числом вхождений. '
           'Назначение блоков — в `01_file_types.md`, `06`, `07`.', '',
           '| Корень | Файлов | Атрибуты корня | Дочерние блоки |', '|---|---:|---|---|']
    for t in ['unit', 'weapon', 'trait', 'building', 'city', 'faction', 'feature', 'upgrade', 'item', 'unitTypeManager']:
        d = roots.get(t)
        if not d:
            continue
        a = ', '.join(f'{k}({n})' for k, n in sorted(d['attrs'].items(), key=lambda x: (-x[1], x[0]))) or '—'
        c = ', '.join(f'{k}({n})' for k, n in sorted(d['kids'].items(), key=lambda x: (-x[1], x[0]))[:18])
        out.append(f"| `{t}` | {d['n']} | {a} | {c} |")
    write('12_object_types_catalog.md', '\n'.join(out))
    # 13 указатель образцов
    out = ['# Указатель образцов: задача → где смотреть', '', banner('13'),
           'Путь и номер строки могут измениться после правок. Ищите пример по фрагменту из колонки «Что искать». '
           'Образцами правильности считаются только `V` и `A`; `D` и `S` показывают состояние модов, но не доказывают конструкцию.', '',
           '| Нужно | Что искать | Образец |', '|---|---|---|']
    for title, key, rel, needle in GL['examples']:
        p = os.path.join(ROOT, PFX[key], rel)
        ln = None
        if os.path.exists(p):
            for i, l in enumerate(open(p, encoding='utf-8', errors='replace'), 1):
                if needle in l:
                    ln = i
                    break
            example = f'`{key}:{rel}:{ln}`' if ln else f'ФРАГМЕНТ НЕ НАЙДЕН `{key}:{rel}`'
        else:
            example = f'ФАЙЛ НЕ НАЙДЕН `{key}:{rel}`'
        out.append(f'| {title} | `{needle}` | {example} |')
    out += ['', 'Обозначения: `V` — `ORIGINAL VANILLA FILES/World/`; `A` — `Faction Reworks All-In-One Fixed + Eradication Integrated/Data/World/`; '
            '`D` — `Chaos Demons Faction Rework [FRAIO Integration]/Data/World/`; `S` — `Faction Reworks - Suppressive Neutrals Addon/Data/World/`.']
    write('13_examples_index.md', '\n'.join(out))
    print('готово: 08..13')


if __name__ == '__main__':
    main()
