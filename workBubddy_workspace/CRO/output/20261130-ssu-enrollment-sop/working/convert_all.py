# -*- coding: utf-8 -*-
"""长超时驱动：循环把 18 份 HTML 转成 DOCX，只放宽 tools/call 超时，不改官方脚本。"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from config import DOCS, ROOT

HERE = (r"C:\Users\Administrator\.workbuddy\plugins\cache\workbuddy-builtin"
        r"\workbuddy-docx\5.11.3-wb.43806934.gecace0f7.ha395516167d4"
        r"\skills\html-to-doc\scripts")
sys.path.insert(0, HERE)

import edsdk  # noqa: E402

_orig_request = edsdk._request


def _long_request(endpoint, method, params=None, timeout=30, *, with_auth=False):
    if method == "tools/call":
        timeout = max(timeout, 480)
    return _orig_request(endpoint, method, params, timeout=timeout, with_auth=with_auth)


edsdk._request = _long_request

import convert_doc  # noqa: E402

ROOT = Path(ROOT)
results = []
for cfg in DOCS:
    base = ROOT / "docs" / cfg["folder"]
    html = base / "stage2" / f"formatted-{cfg['title']}.html"
    out = base / "stage3" / f"{cfg['title']}.docx"
    out.parent.mkdir(parents=True, exist_ok=True)
    if not html.exists():
        results.append({"slug": cfg["slug"], "success": False, "error": "missing html"})
        continue
    sys.argv = ["convert_doc.py", "--html", str(html), "--output", str(out),
                "--no-preflight", "--no-verify"]
    try:
        convert_doc.main()
        results.append({"slug": cfg["slug"], "success": True, "docx": str(out)})
    except SystemExit as e:
        results.append({"slug": cfg["slug"], "success": False, "error": f"SystemExit {e.code}"})
    except Exception as e:
        results.append({"slug": cfg["slug"], "success": False, "error": str(e)[:200]})

print("=== CONVERT SUMMARY ===")
print(json.dumps(results, ensure_ascii=False, indent=2))
ok = sum(1 for r in results if r.get("success"))
print(f"OK={ok}/{len(results)}")
