# Gladius Motion Studio — инструкция для OpenCode / DeepSeek

Эти инструкции относятся к локальному конвертеру. Работай из распакованной папки. После установки зависимостей программа работает локально. Не загружай .blend во внешние сервисы. Отдельно согласовывай публикацию или замену файлов мода, если это не было поручено.

1. Запусти сканирование и прочитай stdout как один объект UTF-8 JSON. Windows cmd.exe и PowerShell поддерживают `.\Start.cmd scan --input "D:\Models\Unit.blend"`. В Linux или macOS используй `python3 MotionStudio.pyz scan --input "/path/Unit.blend"`. К любой команде можно дописать `--blender "полный путь к исполняемому файлу Blender"`. Код выхода 0 и ok=true означают успех. При ошибке прочитай error. Не игнорируй предупреждения.
2. Из data.meshes выбери точное имя сетки со скелетом и UV. Из data.actions выбери действия по именам, диапазонам и fps. Если есть несколько слотов, проверь data.actions[].slots и задай точный идентификатор slot. Не выбирай vis_* как боевую анимацию. Для marker_muzzle и аналогичных маркеров используй только реально существующие имена из bones. Не добавляй кости второго скелета.
3. Создай отдельный JSON UTF-8. Используй Pathfinder.json как пример структуры. Обязательны mesh, faction, unit, clips. Для новых моделей без заданного масштаба начни с 1. Установи 15 только когда модель нужно увеличить в 15 раз. Если переданы input и out на командной строке, они приоритетны. Сохраняй числа числами. Имена клипов задают суффиксы файлов.
4. Экспортируй в отдельную папку. Например `python3 MotionStudio.pyz export --input "/path/Unit.blend" --preset job.json --out "./Builds"`. Сохрани значение data.folder. Запусти `python3 MotionStudio.pyz verify --out "<значение data.folder>"`. Проверь data.clips, data.validation, data.mesh, data.bones, data.warnings. Не используй «последнюю папку» вместо возвращённого пути.
5. Отчитайся об исходнике, сетке, выбранных действиях, масштабе, числе кадров и предупреждениях. Отдельно укажи, какие проверки действительно выполнены в игре. Если просили только конвертацию, остановись после проверки.

## Рецепты

Дважды воспроизвести атаку, сначала и в конце плавно перейти к Idle. В существующем пресете замени только clips.Attack, сохранив реальное имя Action.

```json
{"action":"fb_fire_stand","anchor":"Idle","intro":4,"repeat":2,"join":4,"outro":4,"speed":1}
```

Если нужны отдельные переходы атаки, убери intro и outro, затем добавь в bridges следующие записи. Встроенные и отдельные переходы одного действия одновременно нужны редко. Названия ресурсов не гарантируют автоматического подключения в игре.

```json
{
  "MoveBegin":{"from":"Idle","to":"Move","frames":4,"from_index":-1,"to_index":0},
  "MoveEnd":{"from":"Move","to":"Idle","frames":4},
  "AttackBegin":{"from":"Idle","to":"Attack","frames":4},
  "AttackEnd":{"from":"Attack","to":"Idle","frames":4}
}
```

Сокращение исходника по кадрам и переопределение FPS. start/end включительны, значения в исходной временной шкале Blender. После пересчёта частота всегда 30. Не указывай fps вручную, если значение в Action верно.

```json
{"action":"Run","start":10,"end":40,"speed":1.25,"fps":24}
```

Время начала первого основного кадра после входа = max(intro − 1, 0) / 30. Шаг между началами повторов = (body_frames + max(join − 2, 0)) / 30. Обязательно учитывай эти интервалы при работе с игровыми эффектами. Если действие отсутствует, сообщи о пропуске и доступных альтернативах. Не подменяй клипы молча.

## Текстуры в 2.1

Команда python MotionStudio.pyz textures --preset maps.json --out Builds работает без Blender. Пример maps.json

    {"unit":"Pathfinder","textures":{"format":"DXT5","mips":true,"Diffuse":"D:/Maps/RangerDiffuse.png","Normal":"D:/Maps/RangerNormal.png","SIC":"D:/Maps/RangerSIC.png","sic_min":20,"include":true,"flip":false,"z":false}}

Допустимы DDS, DXT1, DXT5, PNG, TGA. Для создания SIC вместо готовой карты задай pack=true и три пути R, G, B. В общем пресете export использует textures при include=true. Пути к файлам относительны к рабочему каталогу процесса. При проверке данных не публикуй абсолютные локальные пути из пресета. Для работы с картами нужны Pillow и NumPy. Тесты запускай с установленными зависимостями.

textures.sic_min — целый процент от 0 до 100 для нижней границы R в SIC. По умолчанию 20, включая старые пресеты без параметра. Для сохранения исходной карты укажи 0. Прозрачная Diffuse при запросе DXT1 сохраняется как DXT5. Проверь data.warnings. Для точной альфы выбери DDS.

## Группа Idle в 2.2

Оставь clips.Idle основным действием. Добавь к корню пресета два поля. Сначала проверь существование каждого Action через scan. Пример фрагмента

    "idle_variants": [{"action":"Idle_B","speed":1},{"action":"Idle_C","start":1,"end":25}],
    "idle_blend": 5

Итоговое количество равно 1 + длина idle_variants. Варианты поддерживают slot, start, end, fps, speed, repeat, join. intro и outro у участников группы запрещены. Диапазон idle_blend равен 2–120 с учётом концов, 0 отключает стыки. Не меняй ссылки на Idle в bridges и anchor. Одиночный Idle экспортируется без номера. У группы в выходных файлах нумерация с 0. Проверь data.idle.keys, data.idle.attributes, data.links и результат verify. В IdleAttributes.txt лежит фрагмент для /unit/model/unit. Применяй к юниту только по поручению пользователя. Не меняй другие атрибуты и не дублируй существующие.

## Генерация Normal в 2.3

Пример полного пресета для команды textures

    {"unit":"Ranger","textures":{"format":"DDS","Diffuse":"D:/Maps/RangerDiffuse.png","mips":true,"normal_only":true,"generate_normal":{"enabled":true,"source":"Diffuse","channel":"L","strength":3,"blur":1,"detail":0,"invert":false,"mask":""}}}

Параметр source принимает Diffuse или Height. Путь задаётся соответствующим ключом в textures. Каналы L, R, G, B, A. Диапазоны strength от 0 до 20, blur от 0 до 12 пикселей, detail от 0 до 2. mask — путь к необязательной маске, чёрный сохраняет плоскую нормаль. textures.flip меняет зелёный канал. При enabled=true игнорируются textures.Normal и textures.z. Для вывода всех карт убери normal_only. Сборка вместе с XML использует textures.include=true.

SIC 2.4 — textures.sic_gain (целое 0–200, по умолчанию 100) применяется перед textures.sic_min (0–100, по умолчанию 20). Для сохранения R используйте 100 и 0 соответственно.

## 2.5 · Полёт
Используй Winged.json как пример. В clips.<имя>.overlay или idle_variants[i].overlay укажи action, cycles (целое 1–100), weight (0–1), reference (first или rest), bones (массив точных имён, пустой означает все кости). При необходимости задай start, end, slot и seam (0–0.5). Циклы слоя укладываются в длительность всей основы с повторами, до добавления входа и выхода. Не дублируй базовый Action ради числа взмахов. Проверь размер маски, report.clips[key].overlay.bones, длительность и предупреждения. Для отдельного полёта собери bridges.FlyBegin из Idle в Fly и FlyEnd обратно. Если полёт назначен Move, используй Move вместо Fly в обоих переходах. Не предполагай автоматического подключения в игре.
