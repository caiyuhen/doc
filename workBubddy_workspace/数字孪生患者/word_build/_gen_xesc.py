# -*- coding: utf-8 -*-
"""生成 _verify_lib.py 中的 xesc 函数（用 chr() 规避编辑器实体规范化）"""
import io

NEW = '''def xesc(s):
    """Decode XML entities: amp / lt / gt / quot / apos + numeric"""
    s = s.replace("&" + "lt;", "<").replace("&" + "gt;", ">")
    s = s.replace("&" + "quot;", chr(34)).replace("&" + "apos;", chr(39))
    s = s.replace("&" + "nbsp;", " ")
    s = re.sub(r"&#(\\d+);", lambda m: chr(int(m.group(1))), s)
    s = re.sub(r"&#x([0-9A-Fa-f]+);", lambda m: chr(int(m.group(1), 16)), s)
    s = s.replace("&" + "amp;", "&")
    return s

'''

p = '_verify_lib.py'
s = io.open(p, encoding='utf-8').read()
a = s.index('def xesc(s):')
b = s.index('BASE = r')
s = s[:a] + NEW + s[b:]
io.open(p, 'w', encoding='utf-8').write(s)
print('rewritten ok')
