"""Probe automatic background cutout for Blender reference screenshots."""
import numpy as np, cv2
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for name in ["prompt_01.png", "prompt_02.png"]:
    img = cv2.imread(str(ROOT / "refs" / name))
    h, w = img.shape[:2]
    print(name, w, h, "corners bgr:", img[5,5].tolist(), img[5,w-6].tolist(), img[h-6,5].tolist(), img[h-6,w-6].tolist())
    # saturation/value stats of top-right region
    tr = img[0:80, w-120:w-40]
    print("  top-right mean bgr", tr.reshape(-1,3).mean(0).round(1), "std", tr.reshape(-1,3).std(0).round(1))
    bg = np.median(np.concatenate([img[0:40,0:40].reshape(-1,3), img[0:40,w-150:w-40].reshape(-1,3)]), axis=0).astype(np.float32)
    diff = np.linalg.norm(img.astype(np.float32) - bg, axis=2)
    sat = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)[:,:,1].astype(np.float32)
    # background candidates: close to bg & low saturation, include grid lines?
    cand = ((diff < 26) & (sat < 25)).astype(np.uint8)
    # flood fill from border where cand
    # simple connected comps of candidate and keep those touching border
    n, lab, stats, cent = cv2.connectedComponentsWithStats(cand, 8)
    border_labels = set(lab[0,:].tolist()) | set(lab[-1,:].tolist()) | set(lab[:,0].tolist()) | set(lab[:,-1].tolist())
    bgmask = np.isin(lab, list(border_labels)).astype(np.uint8)
    fg = 1 - bgmask
    # preview: cutout on magenta, plus bg mask
    prev = img.copy()
    prev[bgmask.astype(bool)] = (180, 0, 180)
    cv2.imwrite(str(ROOT / "inputs" / f"probe_{name}"), cv2.resize(prev, None, fx=1.5, fy=1.5, interpolation=cv2.INTER_NEAREST))
    print("  fg fraction", fg.mean().round(3))
