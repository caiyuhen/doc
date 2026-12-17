# -*- coding: utf-8 -*-
"""Add '既往问题整改与追溯边界' slide and shift following page numbers."""
import json
import subprocess
import sys

SKILL = r"C:\Users\Administrator\.workbuddy\plugins\cache\workbuddy-builtin\workbuddy-pptx\5.12.3-wb.45538627.gecf7b820.hab444e380f8a\skills\workbuddy-pptx"
EDSDK = SKILL + r"\scripts\edsdk.py"
FID = "D:/d/workBubddy_workspace/医保/医盾医保合规自查方案_交付内容完善版.pptx"


def call(tool, **kwargs):
    payload = {"file_id": FID}
    payload.update(kwargs)
    cmd = [sys.executable, EDSDK, "call", tool, "--json", json.dumps(payload, ensure_ascii=False)]
    r = subprocess.run(cmd, cwd=SKILL, capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        print("FAIL", tool, json.dumps(kwargs, ensure_ascii=False)[:300])
        print(r.stdout[-1200:], r.stderr[-1200:])
        raise SystemExit(1)
    print("OK  ", tool, kwargs.get("page_index", ""))
    return r.stdout.strip()


def T(x, y, w, h, text, size, color="16292C", bold=False):
    return {"x": x, "y": y, "w": w, "h": h, "text": text,
            "font_name": "微软雅黑", "font_size": size, "font_color": color, "_b": bold}


def add_texts(page, specs):
    clean = [{k: v for k, v in s.items() if k != "_b"} for s in specs]
    out = call("slide_add_texts", page_index=page, texts=clean)
    try:
        ids = json.loads(out).get("shape_ids", [])
    except Exception:
        ids = []
    for s, sid in zip(specs, ids):
        if s.get("_b"):
            call("slide_set_text_property", page_index=page, shape_id=sid,
                 index=0, count=len(s["text"]), bold=True)


def rect(x, y, w, h, fill, border=None, bw=1):
    d = {"x": x, "y": y, "w": w, "h": h, "fill_color": fill}
    if border:
        d["border_color"] = border
        d["border_width"] = bw
    return d


PAGE = 23
STEPS = [
    ("01", "复核定性", "人工逐条确认，区分误报与真问题"),
    ("02", "分类纠偏", "退费、修案、改流程，按类型处置"),
    ("03", "留痕销号", "整改工单 + 复验结论 + 证据包"),
    ("04", "防复发", "纳入下季度规则包与培训建议"),
]
ROWS = [
    ("问题类型", "处置动作", "必须留存的证据"),
    ("收费/结算违规", "按医保服务协议主动退回或冲正多收费用", "退费凭证、冲正记录、医保确认回执"),
    ("病案首页/编码错误", "更正首页编码、补记手术操作，不覆盖原记录", "修改前后对照、审批记录"),
    ("医嘱与收费不一致", "补记缺失医嘱或书面说明，完善收费核对", "补记记录、复核签字"),
    ("诊疗行为问题", "院内处理 + 制度整改 + 培训，不靠改数据弥补", "处理决定、制度修订、培训签到"),
    ("系统性/规则漏洞", "修订收费维护与病案质控流程，纳入下季度规则包", "制度文件、规则版本说明"),
]


def main():
    call("slide_add_slide", index=PAGE, layout_index=1)
    info = call("slide_get_page_info", page_index=PAGE)
    ids = [s["id"] for s in json.loads(info).get("shapes", [])]
    if ids:
        call("slide_remove_shapes", page_index=PAGE, shape_ids=ids)
    call("slide_add_shape", page_index=PAGE, **rect(0, 0, 960, 540, "F7F9F8"))
    call("slide_add_shape", page_index=PAGE, **rect(45, 88, 870, 1, "D7E2E0"))

    add_texts(PAGE, [
        T(45, 45, 870, 29, "既往问题整改：追溯边界与处置方式", 24, "16292C", True),
        T(45, 98, 870, 17, "发现既往问题后按四步闭环处理，不做历史数据改写；结论以人工复核签署为准。", 11, "5C7375"),
    ])

    # Four-step process strip
    for i, (num, name, desc) in enumerate(STEPS):
        x = 45 + i * 223
        add_texts(PAGE, [
            T(x, 125, 201, 15, num + "  " + name, 12, "0E5C63", True),
        ])
        call("slide_add_shape", page_index=PAGE, **rect(x, 144, 201, 1, "0E5C63"))
        add_texts(PAGE, [
            T(x, 150, 201, 30, desc, 10, "5C7375"),
        ])

    # Classification table
    call("slide_add_table", page_index=PAGE, x=45, y=190, w=870, h=222, rows=6, cols=3)
    info = call("slide_get_page_info", page_index=PAGE)
    tid = next((s["id"] for s in json.loads(info).get("shapes", []) if s.get("type") == "table"), None)
    if not tid:
        raise SystemExit("table not found")
    for r, row in enumerate(ROWS):
        for c, v in enumerate(row):
            call("slide_set_cell_text", page_index=PAGE, shape_id=tid, row=r, col=c, text=v)
    call("slide_set_cell_style", page_index=PAGE, shape_id=tid,
         start_row=0, start_col=0, row_span=1, col_span=3,
         fill_color="0E5C63", font_color="FFFFFF", font_name="微软雅黑",
         font_size=12, bold=True, vertical_align="ctr",
         margin_left=6, margin_right=4, margin_top=2, margin_bottom=2)
    for r in (1, 3, 5):
        call("slide_set_cell_style", page_index=PAGE, shape_id=tid,
             start_row=r, start_col=0, row_span=1, col_span=3, fill_color="F7F9F8")
    call("slide_set_cell_style", page_index=PAGE, shape_id=tid,
         start_row=1, start_col=0, row_span=5, col_span=3,
         font_name="微软雅黑", font_size=10.5, font_color="16292C", vertical_align="ctr",
         margin_left=6, margin_right=4, margin_top=2, margin_bottom=2)
    call("slide_set_cell_style", page_index=PAGE, shape_id=tid,
         start_row=1, start_col=0, row_span=5, col_span=1,
         font_color="0E5C63", bold=True)

    # Red-line note
    call("slide_add_shape", page_index=PAGE, **rect(45, 424, 870, 50, "E6F1EF"))
    add_texts(PAGE, [
        T(56, 430, 44, 16, "红线", 12, "0E5C63", True),
        T(100, 429, 800, 38,
          "原始病历、结算流水与操作日志不得删改；更正须冲正或补录，并保留审计轨迹。\r"
          "口径｜按规则版本与检查期间回溯，不用新规则追溯旧行为；误报剔除也需写明理由。", 10, "16292C"),
    ])

    add_texts(PAGE, [
        T(45, 514, 167, 13, "医盾 MedShield · 医保合规自查自纠", 10, "5C7375"),
        T(903, 514, 12, 13, "24", 10, "5C7375"),
    ])

    # Shift the following slide's page number 24 -> 25
    coord = 24
    info = call("slide_get_page_info", page_index=coord)
    pnum = None
    for s in json.loads(info).get("shapes", []):
        t = (s.get("text") or "").strip()
        if t.isdigit() and t == "24" and s.get("x", 0) > 890:
            pnum = s["id"]
            break
    if pnum:
        call("slide_set_text", page_index=coord, shape_id=pnum, text="25")
        call("slide_set_text_property", page_index=coord, shape_id=pnum,
             index=0, count=2, font_name="微软雅黑", font_size=10.5, color="5C7375")
    else:
        print("WARN: page-number shape not found on coordination slide")

    call("save_file", file_path=FID)
    print("DONE")


if __name__ == "__main__":
    main()
