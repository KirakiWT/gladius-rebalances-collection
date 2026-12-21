# PlagueBurstCrawler — перетекстурирование (HQ v2)

Рабочая папка для перетекстурирования юнита. Исходный `PlagueBurstCrawler.blend` не изменялся.

## Готовые файлы

| Путь | Что это |
|---|---|
| `PlagueBurstCrawler_retextured.blend` | Модель с уплотнённой UV-раскладкой (`AtlasUV`) и материалом `Combined_Material`, ссылающимся на `textures/` (внешние относительные пути) |
| `textures/PlagueBurstCrawler_base_4096.png` | **HQ v2** базовая текстура (RGB, 4096×4096): тайловый MOSS img2img по материалам + ESRGAN 4×, цвет приведён к исходному референсу, фон чёрный |
| `textures/PlagueBurstCrawler_normal_2048.png` | Normal map на новой UV-раскладке (Non-Color, 2048²) |
| `textures/PlagueBurstCrawler_metallic_2048.png`, `..._roughness_2048.png` | Metallic/Roughness на новой UV-раскладке (чёрные, как в исходном bake) |
| `preview/comparison_preview.png` | Рендеры исходной и новой модели (одинаковые камера/свет, EEVEE) |
| `preview/preview_original.png`, `preview/preview_retextured.png` | Отдельные рендеры |
| `preview/texture_comparison.png` | Сравнение 1:1 по зонам материалов: transferred reference (2048) / v1 (4096) / v2 HQ (4096) |
| `preview/base_v1_4096.png` | Архив первой версии base 4096 (v1) для сравнения |
| `materials/atlas_source_materials.png`, `materials/model_source_materials.png` | Карты **исходных материалов** (`crawler_main_tank`, `crawler_weapons`, `plagueburst_track_l/r`) по атласу и на модели |
| `materials/atlas_parts.png`, `materials/model_parts.png` | Карты частей/костей (vertex groups: `bp_tank`, `bp_left_side`, `bp_right_side`, `bp_main_cannon`, `land_raider_lascannons_l/r`, `bp_main_gear`, `plagueburst_main_cannon`, `bp_secondary_gear`, `front_bone_recoil`) |
| `materials/atlas_appearance.png`, `materials/model_appearance.png` | Приблизительная карта внешнего вида материалов (armor/metal, dark iron, brass/gold, bone/cloth, flesh/pink, tracks) |

## Где какой материал

В исходном NK-bake было 4 набора текстур: `crawler_main_tank` (1024²), `crawler_weapons` (512²), `plagueburst_track_l/r` (128²). В `Combined` они объединены в один материал/атлас, но принадлежность каждого UV-острова восстанавливается по **vertex groups** (каждый остров жёстко принадлежит одной кости) и содержимому source-текстур:

| Исходный набор | Части / vertex groups | Островов | Где в атласе (UV: 0,0 — левый нижний угол) |
|---|---|---|---|
| `crawler_main_tank` | `bp_tank` (135), `bp_left_side` (34), `bp_right_side` (34) — без гусеничных полос | 195 | Броня корпуса/бортов по всему атласу; крупные плиты внизу и в центре |
| `crawler_weapons` | `bp_main_cannon` (77), `land_raider_lascannons_l` (28), `land_raider_lascannons_r` (29), `bp_main_gear` (46), `plagueburst_main_cannon` (2), `bp_secondary_gear` (3), `front_bone_recoil` (7) | 192 | Орудия, ласканноны, механизмы/шестерни, костяной противооткат; большей частью верх/правая часть атласа |
| `plagueburst_track_l/r` | 8 узких высоких островов (`2308, 1200, 1216, 2324, 2314, 1206, 1238, 2346`) из `bp_left_side`/`bp_right_side` | 8 | Нижняя левая зона атласа, `u ≤ 0.26`, `v ≤ 0.50`: вертикальные полосы траков |

Внешний вид (приближённо, по цвету/фактуре): `armor_metal` — 311 островов (оливково-коричневая/стальная окрашенная броня), `dark_iron` — 22 (тёмный проржавевший металл), `brass_gold` — 27 (латунь/золото/золотистая броня), `bone_cloth_light` — 19 (черепа, кость, светлая ткань), `flesh_pink` — 8 (розовые наросты), `tracks` — 8 (траки). Точные границы зон — на картах `materials/`.

## Что сделано (HQ v2)

1. **UV-дубликаты и перепаковка (без изменений с v1).** Из 395 островов совмещено 130 копий (113 кластеров) на представителей с проверкой совпадения текстуры; осталось 265 уникальных островов; UV-покрытие 42.3% → 70.1%, линейная плотность текселей **+28.7%** (1.287×). 61 дубликат оставлен отдельно (другая текстура/несовместимая UV-раскладка). Перенос карт old→new UV: Cycles EMIT bake (base diff mean 0.0117, normal 0.0003, metallic/roughness 0).
2. **Тайловый MOSS img2img (HQ v2).** Референс 2048² разрезан на 4 перекрывающихся тайла 1152² (позиции 0 и 896, перекрытие 256 px). Каждый тайл обработан отдельно с материал-ориентированным промптом (броня корпуса; оружие/латунь/кость/ткань/плоть; траки и нижний корпус; крупные плиты/ткань/наросты) при `denoise 0.22`, 18 шагов, CFG 3.2, `er_sde/simple`, seeds 881001–881004; на каждом тайле `color_match=meanstd` + `preserve_black`. Тайлы сшиты косинусным feather-блендом в 2048².
   - Тайминги RTX 4060 8 ГБ: первый (холодный) тайл 194 с, тёплые тайлы 40–41 с; ESRGAN `4x-UltraSharpV2` 2048²→8192²→4096² — 155 с; итого тёплый цикл ≈ 4.5–5 мин, холодный ≈ 8 мин.
3. **ESRGAN 4× и цветокоррекция.** 2048² → 4× → resize 4096²; глобальное приведение цвета к референсу (`meanstd` по foreground) и сохранение чёрного фона.
4. **Применение в Blender.** `PlagueBurstCrawler_retextured.blend` ссылается на обновлённый `textures/PlagueBurstCrawler_base_4096.png` (4K), normal/metallic/roughness — 2048² на новой раскладке. Проверено открытием в background Blender и рендером EEVEE (см. `preview/`).

### Метрики v1 → v2 (относительно transferred reference 2048)

| Метрика | v1 (whole-atlas refine 1024) | v2 (тайловый refine 1152 + ESRGAN) |
|---|---|---|
| MAE по foreground (0–255) | 12.24 | **9.35** |
| Средние RGB foreground | 59.3, 50.7, 41.9 | 59.3, 50.7, 41.9 |
| Градиентная энергия (proxy детализации) | 10.79 | 10.62 |

v2 ближе к исходной текстуре по композиции/деталям (меньше «дорисовывания» не того), при этом на крупных зонах (траки, золотые орнаменты, розовые наросты, ткань) больше связной проработанной фактуры; визуально — см. `preview/texture_comparison.png`.

## Как повторить/продолжить

Тулкит: `D:\AI\ToolsForUse\Texturing\` (`texture_studio.py`, `blender_texture.py`, `Texture_Workflows.md`; workflow `texture_img2img_refine`, `texture_esrgan_upscale`, `texture_t2i_material` зарегистрированы в `ComfyUI\approved\`).
Пайплайн: `blender_texture.consolidate_uv_islands → bake_uv_transfer → нарезка тайлов → texture_studio.py run (4× refine, denoise 0.22) → feather-stitch → texture_studio.py run (upscale 4×, final 4096) → postprocess meanstd/preserve_black → замена/обновление `textures/` → рендер-превью`.

Ограничения:
- Проверено в Blender (EEVEE-рендеры, background-открытие), **в игре Gladius не проверялось**.
- Карта `appearance` — цветовая эвристика (не точная сегментация); карты `source_materials`/`parts` — по rig vertex groups.
- Normal map оставлен 2048²; при необходимости можно поднять отдельно.
- Blend хранит внешние ссылки на `textures/`; переносите папку целиком (или упакуйте текстуры в blend).
- В `PlagueBurstCrawler_retextured.blend` нет старых упакованных текстур исходного bake — они сохранены в неизменённом `PlagueBurstCrawler.blend`.
