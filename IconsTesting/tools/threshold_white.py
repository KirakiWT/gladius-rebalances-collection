"""Threshold MOSS raw output into a pure white-on-black two-tone icon.
Usage: threshold_white.py IN OUT [thr]  (default 80)
Non-black pixels (luma/saturation) above thr become white; everything else black.
"""
from __future__ import annotations
import sys
from pathlib import Path
import cv2
import numpy as np

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
thr = int(sys.argv[3]) if len(sys.argv) > 3 else 80
img = cv2.imread(str(src))
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
lum = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
# Ink mask: bright or saturated pixels (colored guide regions count as ink too)
ink = (lum > thr) | ((hsv[:, :, 1] > 70) & (hsv[:, :, 2] > 45))
out = np.zeros_like(img)
out[ink] = (255, 255, 255)
dst.parent.mkdir(parents=True, exist_ok=True)
cv2.imwrite(str(dst), out)
print(dst, "white fraction", round(float(ink.mean()), 3))
