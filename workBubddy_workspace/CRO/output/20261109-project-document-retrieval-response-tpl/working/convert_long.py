# -*- coding: utf-8 -*-
"""长文档转换驱动：仅放宽 tools/call 的 RPC 超时，不改官方脚本。

editor_sdk 默认单次请求超时 30s，本套模板 HTML 约 826 KB，
doc_insert_html_content 处理时间超过 30s 即被客户端判定超时。
此处在调用 convert_doc.main() 前对 edsdk._request 做一层包装，
把 tools/call 的超时提高到 300s，其余调用（端口探测等）保持原值。
"""
import sys

HERE = r"C:\Users\Administrator\.workbuddy\plugins\cache\workbuddy-builtin\workbuddy-docx\5.9.3-wb.42398134.gd4692421.h480e8d1fee0f\skills\html-to-doc\scripts"
sys.path.insert(0, HERE)

import edsdk  # noqa: E402

_orig_request = edsdk._request


def _long_request(endpoint, method, params=None, timeout=30, *, with_auth=False):
    if method == "tools/call":
        timeout = max(timeout, 480)
    return _orig_request(endpoint, method, params, timeout=timeout, with_auth=with_auth)


edsdk._request = _long_request

import convert_doc  # noqa: E402

BASE = r"D:\d\workBubddy_workspace\CRO\output\20261109-project-document-retrieval-response-tpl"
sys.argv = [
    "convert_doc.py",
    "--html", BASE + r"\stage2\formatted-项目文档调取响应记录模板.html",
    "--output", BASE + r"\stage3\项目文档调取响应记录模板.docx",
    "--no-preflight",
    "--no-verify",
]
convert_doc.main()
