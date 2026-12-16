"""Assemble the selected icons into IconsTesting/final with raw copies, 160 masters, preview sheets, metrics."""
from __future__ import annotations
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from finalize_icon import finalize

FINAL = ROOT / "final"
RAW = FINAL / "raw"
RAW.mkdir(parents=True, exist_ok=True)

PRIMARY = {
    "model01_termagant_icon": "IconsTesting/experiments/F_ctl_v3_guide/model01/ctl_v3_m01_s_s1_00001_.png",
    "model02_hormagaunt_icon": "IconsTesting/experiments/F_ctl_v3_guide/model02/ctl_v3_m02_s_s2_00001_.png",
    "web_dragon_icon": "IconsTesting/experiments/A_t2i_baseline/dragon_1024/t2i_dragon_1024_s2_00001_.png",
    "web_plague_doctor_icon": "IconsTesting/experiments/A_t2i_baseline/plague_1024/t2i_plague_1024_s2_00001_.png",
}
ALTERNATES = {
    "model01_alt_hybrid_grinning": "IconsTesting/experiments/D_ctl_hybrid_guide/model01/ctl_hybrid_m01_white_s2_00001_.png",
    "model01_alt_v3_ribcage": "IconsTesting/experiments/F_ctl_v3_guide/model01/ctl_v3_m01_s_s2_00001_.png",
    "model02_alt_hybrid_bold": "IconsTesting/experiments/D_ctl_hybrid_guide/model02/white/ctl_hybrid_m02_white_s2_00001_.png",
    "model02_alt_v3_s1": "IconsTesting/experiments/F_ctl_v3_guide/model02/ctl_v3_m02_s_s1_00001_.png",
    "web_dragon_alt_spines": "IconsTesting/experiments/A_t2i_baseline/dragon_1024/t2i_dragon_1024_s1_00001_.png",
    "web_plague_alt_s1": "IconsTesting/experiments/A_t2i_baseline/plague_1024/t2i_plague_1024_s1_00001_.png",
}

metrics = {"primary": {}, "alternates": {}}
for name, rel in PRIMARY.items():
    src = ROOT.parent / rel
    dst = RAW / f"{name}_raw.png"
    shutil.copyfile(src, dst)
    metric = finalize(dst, FINAL, name, thr=84)
    metrics["primary"][name] = metric
    print("PRIMARY", name, metric["bbox"], metric["coverage160"], metric["coverage32"], metric["components"])

alt_root = FINAL / "Alternates"
for name, rel in ALTERNATES.items():
    src = ROOT.parent / rel
    dst = RAW / f"{name}_raw.png"
    shutil.copyfile(src, dst)
    metric = finalize(dst, alt_root, name, thr=84)
    metrics["alternates"][name] = metric
    print("ALT", name, metric["bbox"], metric["coverage160"], metric["coverage32"], metric["components"])

(FINAL / "metrics.json").write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8")
print("done")
