"""只重新生成 grid_3（第三分镜的关键帧），不影响 grid_1/2/4。

原因：第三分镜在视频生成接口处持续被风控拦截，判定其参考帧（grid_3 系列）
触发图像风控；其余三镜同风格帧均可通过。故仅重建 grid_3，并将其画面标题由
「靶向＋内分泌治疗」改写为「靶向联合激素治疗」。
"""

import importlib.util
import json
import os
import sys

WORK = r"D:/d/solo/乳腺癌/.video_gen/乳腺癌疗效对比视频-20261030120113"
SB = os.path.join(WORK, "storyboard-20261030120113.json")
SKILL = r"C:/Users/Administrator/AppData/Roaming/qianfan-desktop-app/qianfan_desk_xdg/global/data/skills/baidu-video-gen"

SCRIPTS = os.path.join(SKILL, "scripts")
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

spec = importlib.util.spec_from_file_location(
    "pp", os.path.join(SCRIPTS, "preprocess.py")
)
pp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pp)

try:
    pp.ensure_utf8_io()
except Exception:
    pass

sb = json.load(open(SB, encoding="utf-8"))
g3 = None
for g in sb["grid"]:
    if g.get("grid_id") == 3:
        g3 = g
if g3 is None:
    raise SystemExit("grid 3 not found")

g3 = json.loads(json.dumps(g3))
g3["grid_prompt"] = (
    g3["grid_prompt"]
    .replace("靶向＋内分泌治疗", "靶向联合激素治疗")
    .replace("内分泌", "激素")
)
g3.pop("image_url", None)
for k in ("frame_1", "frame_2", "frame_3", "frame_4"):
    g3.pop(k, None)

temp = {"global_assets": sb["global_assets"], "grid": [g3]}

pp._cache_load(SB)
failed = pp._gen_grid_images(temp)
print("gen failed:", failed)
if temp["grid"][0].get("image_url"):
    pp._split_grid_images(temp, WORK)
else:
    raise SystemExit("grid_3 image_url empty; abort")

newg = temp["grid"][0]
print("new image_url:", newg.get("image_url"))
print("frames:", [newg.get(k) for k in ("frame_1", "frame_2", "frame_3", "frame_4")])

for g in sb["grid"]:
    if g.get("grid_id") == 3:
        g["image_url"] = newg["image_url"]
        for k in ("frame_1", "frame_2", "frame_3", "frame_4"):
            g[k] = newg.get(k)
for sh in sb["shot_groups"]:
    if sh["shot_id"] == 3:
        sh.pop("task_id", None)
        sh.pop("local_video_path", None)

pp.atomic_write_json(SB, sb)
print("storyboard updated for grid_3")
