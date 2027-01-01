"""Contact sheets: final icons vs shipped originals and UI-scale mock-up."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out"
REF = ROOT / "refs"
PREV = ROOT / "previews"
PREV.mkdir(parents=True, exist_ok=True)
TILE = (27, 26, 22, 255)
BG = (58, 55, 46)
FONT = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 12)
FONT_B = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 16)


def tile_from(path: Path, size: int = 160, resample=Image.Resampling.LANCZOS) -> Image.Image:
    im = Image.open(path).convert("RGBA").resize((size, size), resample)
    t = Image.new("RGB", (size, size), TILE[:3])
    t.paste(im, (0, 0), im)
    return t


def row_sheet(items, out_path: Path, size: int = 160) -> None:
    gap = 10
    w = len(items) * (size + gap) + gap
    h = size + 44
    sheet = Image.new("RGB", (w, h), BG)
    d = ImageDraw.Draw(sheet)
    for i, (label, path) in enumerate(items):
        x = gap + i * (size + gap)
        sheet.paste(tile_from(path, size), (x, 8))
        d.text((x + 2, size + 16), label, fill=(232, 228, 214), font=FONT)
    sheet.save(out_path)


def ui_mock(out_path: Path) -> None:
    # Game-like brown panel: rows for 64 / 48 / 32 px downscale checks.
    icons = [
        ("RangerHero (ours)", OUT / "RangerHero.png"),
        ("Emblem (ours)", OUT / "PathfinderEyeRune.png"),
        ("Pathfinder (old)", REF / "mod_Units_Eldar_Pathfinder.png"),
        ("Succubus (vanilla)", REF / "van_Units_Drukhari_Succubus.png"),
        ("Kabalite (vanilla)", REF / "van_Units_Drukhari_KabaliteTrueborn.png"),
    ]
    W, H = 780, 268
    sheet = Image.new("RGB", (W, H), (34, 31, 24))
    d = ImageDraw.Draw(sheet)
    d.rectangle([0, 0, W - 1, H - 1], outline=(72, 64, 48), width=2)
    d.text((16, 10), "UI-scale readability on Gladius-like dark tiles (LANCZOS downscale)", fill=(214, 203, 176), font=FONT_B)
    # column labels
    x = 84
    for label, _ in icons:
        d.text((x, 38), label, fill=(186, 175, 148), font=FONT)
        x += 136
    y = 60
    for size in (64, 48, 32):
        d.text((16, y + size // 2 - 7), f"{size} px", fill=(214, 203, 176), font=FONT)
        x = 84
        for _, path in icons:
            sheet.paste(tile_from(path, size), (x, y))
            x += 136
        y += size + 14
    sheet.save(out_path)


if __name__ == "__main__":
    row_sheet(
        [
            ("Ours: RangerHero", OUT / "RangerHero.png"),
            ("Mod Pathfinder (previous)", REF / "mod_Units_Eldar_Pathfinder.png"),
            ("Vanilla Succubus", REF / "van_Units_Drukhari_Succubus.png"),
            ("Vanilla KabaliteTrueborn", REF / "van_Units_Drukhari_KabaliteTrueborn.png"),
            ("Vanilla Eldar Ranger", REF / "van_Units_Eldar_Ranger.png"),
            ("Vanilla Autarch", REF / "van_Units_Eldar_Autarch.png"),
        ],
        PREV / "compare_RangerHero_vs_originals.png",
    )
    row_sheet(
        [
            ("Ours: PathfinderEyeRune", OUT / "PathfinderEyeRune.png"),
            ("Vanilla upgrade 1", REF / "van_Upgrades_Eldar_AsuryaniArrivalsBonus.png"),
            ("Vanilla upgrade 2", REF / "van_Upgrades_Eldar_GhostwalkMatrix.png"),
            ("Vanilla upgrade 3", REF / "van_Upgrades_Eldar_SpiritPreservationBonus.png"),
            ("Vanilla upgrade 4", REF / "van_Upgrades_Eldar_WebwayGateBonus.png"),
        ],
        PREV / "compare_PathfinderEyeRune_vs_originals.png",
        size=150,
    )
    ui_mock(PREV / "ui_scale_mock.png")
    print("sheets written to", PREV)
