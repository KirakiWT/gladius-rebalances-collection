"""Prepare 1024x1024 reference images for MOSS Edit LoRA experiments."""
from __future__ import annotations
from pathlib import Path
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "inputs" / "edit_refs"
OUT.mkdir(parents=True, exist_ok=True)


def square_on_bg(img, crop, size=1024, bg=(64, 64, 64)):
    x0, y0, x1, y1 = crop
    sub = img[y0:y1, x0:x1]
    h, w = sub.shape[:2]
    side = max(h, w)
    canvas = np.full((side, side, 3), bg, np.uint8)
    oy, ox = (side - h) // 2, (side - w) // 2
    canvas[oy:oy + h, ox:ox + w] = sub
    return cv2.resize(canvas, (size, size), interpolation=cv2.INTER_CUBIC)


img = cv2.imread(str(ROOT / "refs" / "prompt_02.png"))
cv2.imwrite(str(OUT / "model02_ref_sq1024.png"), square_on_bg(img, (0, 40, 541, 581)))
img = cv2.imread(str(ROOT / "refs" / "prompt_01.png"))
cv2.imwrite(str(OUT / "model01_ref_sq1024.png"), square_on_bg(img, (0, 0, 759, 565)))
# tighter head-only crop for model02 (to test if simpler subject helps edit LoRA)
img2 = cv2.imread(str(ROOT / "refs" / "prompt_02.png"))
cv2.imwrite(str(OUT / "model02_head_sq1024.png"), square_on_bg(img2, (130, 50, 500, 360)))
# dragon & plague square refs for edit baseline
d = cv2.imread(str(ROOT / "refs" / "web_dragon_head.jpg"))
cv2.imwrite(str(OUT / "web_dragon_ref_sq1024.png"), square_on_bg(d, (0, 0, 600, 899), bg=(110, 112, 115)))
p = cv2.imread(str(ROOT / "refs" / "web_plague_doctor_mask.jpg"))
# crop around the mask itself (x 700..1200, y 300..700 roughly in 1920x1080)
cv2.imwrite(str(OUT / "web_plague_mask_crop.png"), p[300:760, 680:1240])
print("written", [x.name for x in OUT.iterdir()])
