"""Render human-readable comparison sheets inside the trial folder (no generation)."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

TRIAL = Path(__file__).resolve().parent
OUT = TRIAL / "out"
PREV = TRIAL / "preview"
BG = (20, 21, 25)
PANEL = (27, 29, 35)
BORDER = (52, 55, 66)
TEXT = (242, 240, 232)
MUTED = (169, 173, 184)
GOLD = (232, 184, 74)
RED = (216, 106, 74)
GREEN = (126, 200, 150)


def fonts(size, bold=False):
    name = "segoeuib.ttf" if bold else "segoeui.ttf"
    return ImageFont.truetype(str(Path(r"C:\Windows\Fonts") / name), size)


def wrap(draw, text, font, max_width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        test = w if not cur else cur + " " + w
        if draw.textlength(test, font=font) <= max_width:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, text, font, fill, max_width, line_gap=4):
    for line in wrap(draw, text, font, max_width):
        draw.text((x, y), line, font=font, fill=fill)
        y += font.size + line_gap
    return y


def paste_panel(canvas, img, x, y, w, h):
    d = ImageDraw.Draw(canvas)
    d.rectangle([x - 2, y - 2, x + w + 1, y + h + 1], fill=BORDER)
    im = img.convert("RGB").resize((w, h), Image.Resampling.LANCZOS)
    canvas.paste(im, (x, y))


def header(draw, W, title, subtitle):
    draw.text((28, 20), title, font=fonts(27, True), fill=TEXT)
    y = 58
    y = draw_text_block(draw, 28, y, subtitle, fonts(14), MUTED, W - 56, 3)
    return max(y + 10, 86)


def build_trials():
    src = Image.open(TRIAL / "source_crop.png")
    items = [
        (src, "Исходник · source_crop.png", "Кроп 768×768 из текущей base_4096 (HQ v2)", "MAE 0 · изменено 0%", MUTED),
        (Image.open(OUT / "armor_bold_d48.png"), "Проба 1 · refine, denoise 0.48",
         "seed 912001 · 24 шага · CFG 3.5 · 184 с (холодный старт)",
         "MAE 12.6 · изменено 76.0% · чисто, но эффект сдержанный", GOLD),
        (Image.open(OUT / "armor_heavy_d65.png"), "Проба 2 · refine, denoise 0.65",
         "seed 912001 · 26 шагов · CFG 3.8 · 27 с",
         "MAE 23.1 · изменено 89.2% · сколы и коррозия яркие, но плывут края/силуэты и серая панель", RED),
        (Image.open(OUT / "armor_inpaint_d56.png"), "Проба 3 · inpaint по маске, denoise 0.56",
         "seed 912001 · 26 шагов · CFG 3.6 · 29 с · маска ~43% кропа (окрашенная броня)",
         "MAE 4.8 (в маске 11.0) · изменено 30.0% · чисто, но мало выраженных сколов", GREEN),
    ]
    W, margin, gap, img = 1250, 30, 26, 560
    cell_w = (W - 2 * margin - gap) // 2
    c = Image.new("RGB", (W, 1000), BG)
    d = ImageDraw.Draw(c)
    y0 = header(
        d, W,
        "PlagueBurstCrawler · броня: 3 пробные генерации 768×768",
        "Участок base_4096: x 1984–2752, y 3072–3840 · MOSS-Image img2img, RTX 4060 8 ГБ · без ESRGAN · полный атлас не изменялся",
    )
    row_h = img + 112
    H = y0 + 2 * row_h + 8
    c = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(c)
    y0 = header(
        d, W,
        "PlagueBurstCrawler · броня: 3 пробные генерации 768×768",
        "Участок base_4096: x 1984–2752, y 3072–3840 · MOSS-Image img2img, RTX 4060 8 ГБ · без ESRGAN · полный атлас не изменялся",
    )
    for i, (im, cap, sub, metric, col) in enumerate(items):
        col_i, row_i = i % 2, i // 2
        x = margin + col_i * (cell_w + gap)
        y = y0 + row_i * row_h
        paste_panel(c, im, x, y, img, img)
        d.text((x, y + img + 10), cap, font=fonts(18, True), fill=TEXT)
        yy = draw_text_block(d, x, y + img + 38, sub, fonts(13), MUTED, img, 3)
        draw_text_block(d, x, yy + 3, metric, fonts(13, True), col, img, 3)
    c.save(TRIAL / "comparison_trials.png")
    print("saved", TRIAL / "comparison_trials.png", c.size)


def build_candidate():
    panels = [
        (Image.open(TRIAL / "source_crop.png"), "Исходник", "base_4096, участок 768×768", MUTED),
        (Image.open(OUT / "armor_inpaint_d56.png"), "Проба 3 · inpaint 0.56",
         "края и фон сохранены; MAE 4.8 · изменено 30.0%", GREEN),
        (Image.open(OUT / "armor_candidate_locked.png"), "Локальный кандидат · armor_candidate_locked.png",
         "MAE 9.5 · изменено 52.6% · MAE внутри маски 17.5 · вне маски 0", GOLD),
    ]
    W, margin, gap, img = 1724, 28, 24, 512
    cells = 3
    cell_w = (W - 2 * margin - 2 * gap) // cells
    c = Image.new("RGB", (W, 760), BG)
    d = ImageDraw.Draw(c)
    y0 = header(
        d, W,
        "Локальный кандидат: композит из Пробы 2, без новой генерации",
        "Три генерации израсходованы. Интерьер окрашенной брони взят из Пробы 2 и приведён по цвету к исходнику; контуры, фон и серая панель — исходные (мягкая маска 22 px, синие сколы нейтрализованы в тёмное железо).",
    )
    H = y0 + img + 98
    c = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(c)
    y0 = header(
        d, W,
        "Локальный кандидат: композит из Пробы 2, без новой генерации",
        "Три генерации израсходованы. Интерьер окрашенной брони взят из Пробы 2 и приведён по цвету к исходнику; контуры, фон и серая панель — исходные (мягкая маска 22 px, синие сколы нейтрализованы в тёмное железо).",
    )
    for i, (im, cap, sub, col) in enumerate(panels):
        x = margin + i * (cell_w + gap)
        paste_panel(c, im, x, y0, img, img)
        d.text((x, y0 + img + 10), cap, font=fonts(17, True), fill=TEXT)
        draw_text_block(d, x, y0 + img + 36, sub, fonts(13), col, img, 3)
    c.save(TRIAL / "comparison_candidate.png")
    print("saved", TRIAL / "comparison_candidate.png", c.size)


def build_model():
    base = Image.open(PREV / "preview_baseline.png").convert("RGB")
    cand = Image.open(PREV / "preview_candidate_locked.png").convert("RGB")
    zoom_box = (260, 220, 580, 460)
    zb = base.crop(zoom_box).resize((640, 480), Image.Resampling.LANCZOS)
    zc = cand.crop(zoom_box).resize((640, 480), Image.Resampling.LANCZOS)
    W, margin, gap, img = 1352, 24, 24, 640
    cell_w = (W - 2 * margin - gap) // 2
    c = Image.new("RGB", (W, 1300), BG)
    d = ImageDraw.Draw(c)
    title = "Превью на модели: одинаковые камера, свет и экспозиция"
    subtitle = "Blender EEVEE, 640×640; текстура-патч подставлена только в памяти background-процесса, .blend и base_4096 на диске не сохранялись."
    y0 = header(d, W, title, subtitle)
    H = y0 + img + 36 + 16 + 480 + 36 + 12
    c = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(c)
    y0 = header(d, W, title, subtitle)
    for i, (im, cap) in enumerate([(base, "Исходная текстура (HQ v2, base_4096)"), (cand, "С локальным кандидатом (изменён только участок 768×768)")]):
        x = margin + i * (cell_w + gap)
        paste_panel(c, im, x, y0, 640, 640)
        d.text((x, y0 + 640 + 8), cap, font=fonts(16, True), fill=TEXT)
    yz = y0 + 640 + 40
    for i, (im, cap) in enumerate([(zb, "Увеличение 2× · исходник"), (zc, "Увеличение 2× · кандидат")]):
        x = margin + i * (cell_w + gap)
        paste_panel(c, im, x, yz, 640, 480)
        d.text((x, yz + 480 + 8), cap, font=fonts(14), fill=MUTED)
    c.save(TRIAL / "comparison_on_model.png")
    print("saved", TRIAL / "comparison_on_model.png", c.size)


if __name__ == "__main__":
    build_trials()
    build_candidate()
    build_model()
