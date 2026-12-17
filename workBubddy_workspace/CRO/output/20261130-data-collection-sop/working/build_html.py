# -*- coding: utf-8 -*-
"""配置驱动：把 18 份 Markdown 稿件批量排成符合 html-to-doc 契约的单文件 HTML。"""
import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import render_base as R
from config import DOCS, ROOT

ROOT = Path(ROOT)


def esc(text):
    return html.escape(text, quote=False)


def build_doc(cfg, md_text):
    blocks = R.parse(md_text)
    title = next((v for k, v in blocks if k == "title"), cfg["title"])
    toc_html, _ = R.build_toc(blocks)
    body_html = R.render_body(blocks)

    notes_html = "\n".join(
        f'  <p class="cover-note" style="font-family:{R.FF_BODY};font-size:10.5pt;'
        f'color:{R.MUTED};text-align:center;text-indent:0;line-height:1.7;'
        f'margin-bottom:6pt;">{esc(n)}</p>'
        for n in cfg["notes"]
    )

    doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="docx-page-size" content="A4">
<title>{esc(title)}</title>
<style>{R.CSS}</style>
</head>
<body>
<section role="cover">
  <p class="cover-kicker" style="font-family:{R.FF_HEAD};font-size:11pt;font-weight:bold;color:{R.ACCENT};text-align:center;text-indent:0;letter-spacing:0.1em;margin-top:120pt;margin-bottom:26pt;">{esc(cfg["kicker"])}</p>
  <p class="cover-title" style="font-family:{R.FF_HEAD};font-size:30pt;font-weight:bold;color:{R.PRIMARY};text-align:center;text-indent:0;line-height:1.4;margin-bottom:14pt;">{esc(title)}</p>
  <p class="cover-subtitle" style="font-family:{R.FF_BODY};font-size:13pt;color:{R.MUTED};text-align:center;text-indent:0;margin-bottom:54pt;">{esc(cfg["subtitle"])}</p>
{notes_html}
  <p class="cover-meta" style="font-family:{R.FF_BODY};font-size:10.5pt;color:{R.MUTED};text-align:center;text-indent:0;line-height:1.9;margin-top:40pt;margin-bottom:2pt;">文件编号：〔填写〕　　版本：V1.0</p>
  <p class="cover-meta" style="font-family:{R.FF_BODY};font-size:10.5pt;color:{R.MUTED};text-align:center;text-indent:0;line-height:1.9;margin-top:0;margin-bottom:2pt;">生效日期：〔填写〕　　保密级别：内部 / 保密</p>
  <p class="cover-meta" style="font-family:{R.FF_BODY};font-size:10.5pt;color:{R.MUTED};text-align:center;text-indent:0;line-height:1.9;margin-top:0;">编制部门：〔填写〕　　适用项目：〔填写，或写"通用"〕</p>
</section>
<section role="cover">
  <nav class="doc-toc" aria-label="文档目录">
    <p class="toc-title" style="font-family:{R.FF_HEAD};font-size:18pt;font-weight:bold;color:{R.PRIMARY};text-align:center;text-indent:0;margin-bottom:14pt;">目　录</p>
{toc_html}
  </nav>
</section>
<section role="body" data-page-restart="1">
{body_html}
</section>
</body>
</html>
"""
    tokens = {
        "theme_name": cfg["theme"],
        "genre": cfg["genre"],
        "typography": {"fontFamily": {"body": "SimSun", "heading": "SimHei"},
                       "fontSize": {"h1": "15pt", "h2": "12.5pt", "body": "12pt", "small": "10pt"},
                       "lineHeight": {"body": 1.6}},
        "color": {"primary": R.PRIMARY, "accent": R.ACCENT, "muted": R.MUTED,
                  "border": R.BORDER, "headBg": R.HEAD_BG, "noteBg": R.NOTE_BG},
        "layout": {"pageSize": "A4", "contentWidth": "15.6cm"},
    }
    return doc, tokens, len(blocks)


def main():
    summary = []
    for cfg in DOCS:
        base = ROOT / "docs" / cfg["folder"]
        md_path = base / "stage1" / "final_draft.md"
        out_path = base / "stage2" / f"formatted-{cfg['title']}.html"
        tok_path = base / "stage2" / "design_tokens.json"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        if not md_path.exists():
            summary.append({"slug": cfg["slug"], "error": f"missing {md_path}"})
            continue
        doc, tokens, nblocks = build_doc(cfg, md_path.read_text(encoding="utf-8"))
        out_path.write_text(doc, encoding="utf-8")
        tok_path.write_text(json.dumps(tokens, ensure_ascii=False, indent=2), encoding="utf-8")
        summary.append({"slug": cfg["slug"], "html": str(out_path),
                        "blocks": nblocks, "bytes": len(doc.encode("utf-8"))})
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
