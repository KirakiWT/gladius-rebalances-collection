# Графы ComfyUI (API JSON) — журнал

Все графы — API-формат ComfyUI, сохранены через comfy-agent MCP в `D:\AI\comfy-agent-mcp\workflows\` и скопированы сюда без изменений. Входные изображения загружены в ComfyUI `input/iconstest/` (исходники и guide-карты — в `../guides/`, `../refs/`, `../inputs/`).

## Параметры, общие для всех графов

- Модель: `moss_image_sft_int8_convrot.safetensors`; энкодер: `qwen3.5_9b_int8_convrot.safetensors` (`type=moss_image`); VAE: `flux2-vae.safetensors`.
- T2I: `KSampler`, `er_sde` + `simple`, CFG 3.2, 26 шагов (512) / 28 шагов (1024), denoise 1.0.
- Control: UNET + `moss_image_color_depth_control.safetensors` (1.0) → `TemporalScoreRescaling(0.95, 1)` → `ModelSamplingAuraFlow(shift=5, flow)` → `SkipLayerGuidanceDiTSimple(single_layers="24")`; `MOSSImageControl(strength=1, start=0, end=0.85)`; `SamplerCustom(er_sde, simple, 25 шагов, CFG 3)`, 1024×1024.
- Edit: UNET + `moss_image_edit_lora_rank_64_bf16.safetensors` (1.0) → `SkipLayerGuidanceDiTSimple(single_layers="22")`; `TextEncodeMOSSImageEdit(edit_format="Moss-Image-Edit", image_strength=1)` с VAE; `KSampler(euler, normal, 30 шагов, CFG 4, denoise 1)`, 1024×1024.
- Постобработка: `../tools/finalize_icon.py` (порог 84, удаление компонент <14 px на 1024, LANCZOS → 160, белый RGB + альфа).

## Список графов

| Файл | Эксперимент | Что делает | Сиды / файлы | Prompt ID | Итог |
|---|---|---|---|---|---|
| `iconstest_t2i_01_termagant.json` | A | T2I 512×512, 4 сида, модель 1 | seeds 31001–31004 → `t2i_termagant_00..03.png` | `0556fb7b-d77f-4c8e-ba10-f570dfb1f493` | Стиль хорош, форма обобщённая → отбраковано |
| `iconstest_t2i_02_hormagaunt.json` | A | T2I 512×512, 4 сида, модель 2 | 32001–32004 → `t2i_hormagaunt_s1..s4.png` | `6af9b653-fd2d-4d05-a4e5-5017d565606b` | Стиль хорош, форма обобщённая → отбраковано; `s2` позже использован как референс в H |
| `iconstest_t2i_03_dragon.json` | A | T2I 512×512, 4 сида, дракон | 33001–33004 | `3aead6b1-5bbc-4e61-b5d8-6a736224448c` | Разведка; 1024-версия ниже |
| `iconstest_t2i_04_plague_doctor.json` | A | T2I 512×512, 4 сида, чумной доктор | 34001–34004 | `a90bbe1e-1b46-49b6-895e-987867ddd00e` | Разведка; 1024-версия ниже |
| `iconstest_t2i_05_dragon_1024.json` | A | T2I 1024×1024, 3 сида, дракон | s1=33001, s2=33002, s3=33004 | `ece85725-8024-4edb-b95e-5164cc6189a4` | Финалы: s2 основной, s1 альтернат |
| `iconstest_t2i_06_plague_1024.json` | A | T2I 1024×1024, 3 сида, чумной доктор | s1=34001, s2=34002, s3=34003 | `c5edaed7-1bba-4a88-816b-7176ed38001a` | Финалы: s2 основной, s1 альтернат |
| `iconstest_edit_01_model02.json` | B | Edit LoRA напрямую по скриншоту модели 2 (1024, 2 сида) | 41001, 41002; вход `iconstest/iconstest_model02_sq1024.png` | `f8eb32c5-7106-45d3-845e-63d6f59d46ad` | Стиль хорош, анатомия подменена → отбраковано |
| `iconstest_ctl_02_photo_model02.json` | C | Photo-guide v1 (шумный) + Control, промпт называет цвета | 51001, 51002; `iconstest/iconstest_model02_photo_{color,mask}.png` | `40e03c4e-6750-4ded-ba81-92a4cec35786` | Цветной выход; после порога — «гравюра» → отбраковано |
| `iconstest_ctl_03_hybrid_model02.json` | D1 | Hybrid guide + Control, промпт называет цвета | 52001, 52002; `iconstest/iconstest_model02_hybrid_{color,mask}.png` | `4863cced-0783-4232-a77b-1e1fb52acf0f` | Цветной/инвертированный выход → отбраковано |
| `iconstest_ctl_04_hybrid_model02_white.json` | D2 | Hybrid guide + Control, чистый белый промпт | 52101, 52102 | `9a3689b5-7c50-4ddb-a245-eb6120903ea1` | s2 → альтернат `model02_alt_hybrid_bold` |
| `iconstest_ctl_05_hybrid_model01_white.json` | D2 | Hybrid guide модели 1 + Control, белый промпт | 53001, 53002; `iconstest/iconstest_model01_hybrid_{color,mask}.png` | `79399154-4cf4-44c1-a77b-093c70903a26` | s2 → альтернат `model01_alt_hybrid_grinning` |
| `iconstest_ctl_06_simple_model02.json` | E | Simple guide (150 px) + Control, модель 2 | 54001, 54002; `iconstest/iconstest_model02_simple_{color,mask}.png` | `9596a165-0448-44ed-b3c0-3f21f02f71db` | Черновик/не финал |
| `iconstest_ctl_07_simple_model01.json` | E | Simple guide (150 px) + Control, модель 1 | 55001, 55002; `iconstest/iconstest_model01_simple_{color,mask}.png` | `b5b3155e-b763-4ca2-84cc-22619ad4f994` | Черновик/не финал |
| `iconstest_ctl_08_v3_model02.json` | F | Guide v3 (шлем-гребень с глазом и 2 клыками) + Control | 56001, 56002; `iconstest/iconstest_model02_v3_{color,mask}.png` | `a782fde0-d459-43ee-bbc0-ccd83201a239` | s2 → основной `model02_hormagaunt_icon`; s1 → альтернат |
| `iconstest_ctl_09_v3_model01.json` | F | Guide v3 (гладкий закрытый клюв) + Control | 57001, 57002; `iconstest/iconstest_model01_v3_{color,mask}.png` | `6342154f-4560-4cba-b5c4-a30a2f0297a4` | s1 → основной `model01_termagant_icon`; s2 → альтернат |
| `iconstest_i2i_01_v3_model01.json` | G | Обычный img2img по v3-маске, denoise 0.55 | 58001, 58002; `iconstest/iconstest_model01_v3_mask.png` | `bb74eec1-4c30-4377-85c6-83014b1455fe` | Почти не меняет guide → отбраковано |
| `iconstest_edit_02_blend_model02.json` | H | Edit LoRA с 2 референсами (модель 2 + T2I-черновик `s2`) | 59001, 59002 | `8f6061ef-1acb-47b2-9938-148eeeec86fe` | См. `../experiments/RUN_STATUS.md` |

## Как запускать

- Обычные графы (без динамических autogrow-входов) можно валидировать и ставить через MCP: `validate_workflow` → `submit_workflow`.
- Графы с `TextEncodeMOSSImageEdit` (`iconstest_edit_*.json`) содержат динамические входы `images.image_0`, `images.image_1`; статический валидатор MCP считает их отсутствующими. Они ставятся напрямую в API ComfyUI: `python tools/comfy_io.py` / `comfy_io.queue(graph)` (см. `tools/comfy_io.py`).
- Перед запуском входные изображения должны лежать в ComfyUI `input/iconstest/` (загрузка: `python tools/comfy_io.py upload <local> <name>`, затем в `LoadImage` указывается `iconstest/<name>`).
- Сиды в `KSampler`/`SamplerCustom` при необходимости меняйте в JSON или через `patch_workflow`; сохраняйте новые графы под новыми именами.
