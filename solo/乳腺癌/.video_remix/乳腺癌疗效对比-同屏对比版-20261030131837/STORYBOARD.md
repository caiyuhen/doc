---
format: 1920x1080
duration: 18s
clarification_status: answered
design_concept: "四种治疗方案同屏并列、共用一条底部滑块时间轴，病灶体积读数随同一时间节点同步变化"
visual_motif: "hairline 仪表轴 + 单一青绿滑块"
hero_moment: "滑块推到第 4／8／12 周时四格读数同步跳变并脉冲"
---

# STORYBOARD

## Frame 1 — 四疗法同屏对比 · 时间轴推进

- scene_id: S01
- src: index.html#S01
- duration: 18s
- scene: 四格画面同屏并列，底部滑块时间轴自左向右推进，四格病灶体积读数随时间更新
- component_id: custom
- html_file: scenes/S01.html
- css_file: scenes/S01.css
- js_file: scenes/S01.js
- transition_in: cut
- camera_move: none
- shot_role: build
- media: [{"clip_id":"clip-01","id":"S01-media-1","container_id":"S01-media-1-box","box":[72,168,874,342],"fit":"cover"},{"clip_id":"clip-02","id":"S01-media-2","container_id":"S01-media-2-box","box":[974,168,874,342],"fit":"cover"},{"clip_id":"clip-03","id":"S01-media-3","container_id":"S01-media-3-box","box":[72,536,874,342],"fit":"cover"},{"clip_id":"clip-04","id":"S01-media-4","container_id":"S01-media-4-box","box":[974,536,874,342],"fit":"cover"}]

### Copy

```json
{"copy":{"eyebrow":"同一时间节点 · 四种治疗方案横向对比","title":"乳腺癌不同治疗方案疗效对比","meta1":"病灶体积基准 = 100%","meta2":"模拟推演 · 非临床结论"}}
```