# -*- coding: utf-8 -*-
"""汇总五章 Markdown -> 单文件结构化 HTML 报告"""
import os, re, subprocess, html

BASE = r"D:\d\workBubddy_workspace\汽车+健康"
OUT = os.path.join(BASE, "四领域结合方式系统分析.html")

CHAPTERS = [
    ("01_用户画像分层与目标用户体系_明察.md", "用户画像分层与目标用户体系", "01", "👥"),
    ("02_典型应用场景与落地案例_小探.md", "典型应用场景与落地案例", "02", "🚗"),
    ("03_数据与智能技术架构_数数.md", "数据与智能技术架构", "03", "🧠"),
    ("04_商业模式与合规隐私_远山.md", "商业模式与合规隐私", "04", "⚖️"),
    ("05_合作供应商生态与GTM_小增.md", "合作供应商生态与 GTM", "05", "🤝"),
]

def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)

def slug(text, used):
    t = re.sub(r"[^0-9A-Za-z\u4e00-\u9fff]+", "-", strip_tags(text)).strip("-")
    t = t or "sec"
    base, i = t, 2
    while t in used:
        t = f"{base}-{i}"; i += 1
    used.add(t)
    return t

def pandoc(md_path):
    r = subprocess.run(
        ["pandoc", md_path, "--from=gfm", "--to=html5", "--wrap=none"],
        capture_output=True, text=True, encoding="utf-8"
    )
    if r.returncode != 0:
        raise RuntimeError(f"pandoc failed for {md_path}: {r.stderr[:400]}")
    return r.stdout

def add_ids(fragment, ch_no):
    """给 h1/h2/h3 加锚点 id（兼容 pandoc 自带 id），返回 (html, [(level,text,id)])"""
    used = set()
    toc = []
    def repl(m):
        level = int(m.group(1))
        inner = m.group(2)  # 标题内部 HTML
        txt = strip_tags(inner).strip()
        sid = f"ch{ch_no}-{slug(txt, used)}"
        toc.append((level, txt, sid))
        return f'<h{level} id="{sid}">{inner}</h{level}>'
    # 匹配 <hN> 或 <hN 任意属性>，捕获内部内容
    out = re.sub(r"<h([1-3])(?:\s[^>]*)?>(.*?)</h\1>", repl, fragment, flags=re.S)
    return out, toc

def build():
    chapters_html = []
    nav_groups = []
    for fname, title, no, icon in CHAPTERS:
        path = os.path.join(BASE, fname)
        frag = pandoc(path)
        frag, toc = add_ids(frag, no)
        chapters_html.append(f"""
        <section class="chapter" id="chapter-{no}">
          <div class="chapter-head">
            <div class="chapter-no">{no}</div>
            <div><div class="chapter-icon">{icon}</div><h2 class="chapter-title">{title}</h2></div>
          </div>
          <div class="chapter-body">{frag}</div>
        </section>""")
        nav_groups.append((no, title, icon, toc))

    # 构建侧边导航
    nav_items = []
    for no, title, icon, toc in nav_groups:
        sub = "".join(
            f'<a class="nav-sub lv{l}" href="#{sid}">{html.escape(t)}</a>'
            for (l, t, sid) in toc if l >= 2
        )
        nav_items.append(f"""
        <div class="nav-group">
          <a class="nav-chapter" href="#chapter-{no}"><span class="nc-icon">{icon}</span>{html.escape(title)}</a>
          <div class="nav-subs">{sub}</div>
        </div>""")

    # 用户问题 -> 章节锚点索引（用第一级锚点）
    anchor = {}
    for no, title, icon, toc in nav_groups:
        for (l, t, sid) in toc:
            for key in ["结论", "概览", "全景", "画像", "场景", "血压", "情绪", "传感器", "大模型", "进化", "商业模式", "合规", "供应商", "医疗服务"]:
                if key in t:
                    anchor.setdefault(key, sid)
    def link(key, label=None):
        sid = anchor.get(key)
        return f'<a href="#{sid}">{label or key}</a>' if sid else label or key

    overview = f"""
    <section class="chapter overview" id="chapter-00">
      <div class="chapter-head">
        <div class="chapter-no">00</div>
        <div><div class="chapter-icon">🧭</div><h2 class="chapter-title">总览导读（主理人汇编）</h2></div>
      </div>
      <div class="chapter-body">
        <div class="callout lead">
          <strong>一句话结论：</strong>医疗、中医、大健康、汽车的结合，本质是<strong>"汽车提供载体、医疗定标准、中医给招数、大健康做运营付费"</strong>——把被动体检变成驾驶场景里连续、实时、可干预、且有人付费的健康管理闭环。最优切入点不是"健康人群"，而是<strong>网约车三重身份（司机+乘客+平台）构成的天然闭环</strong>，据此先做疲劳/血压/情绪三大安全相关场景，先 B 端后 C 端、先轻后重。
        </div>

        <h3 id="ch00-core">四个领域各自的角色与独家价值</h3>
        <div class="grid-4">
          <div class="card c-car"><div class="card-ico">🚗</div><b>汽车</b><p>场景与传感载体：DMS/OMS、座椅、方向盘、CAN、座舱执行器、导航、T-Box。提供每天 2–12 小时高频、可感知、可即时干预的"移动健康第三空间"。</p></div>
          <div class="card c-med"><div class="card-ico">🏥</div><b>医疗</b><p>循证标准与责任边界：定筛查/诊断分级、阈值、转诊红线、执业主体，提供问诊、急救、慢病、早筛、康复等履约服务。</p></div>
          <div class="card c-tcm"><div class="card-ico">🌿</div><b>中医</b><p>治未病内容与低门槛干预：体质辨识、穴位、茶饮食疗、五音、节气导引、情志调理；对应一/二级预防，是差异化护城河（定位健康促进，不替代诊疗）。</p></div>
          <div class="card c-health"><div class="card-ico">💚</div><b>大健康</b><p>持续运营与支付入口：可穿戴数据、生活方式干预、会员运营、企业福利、保险联动，把一次性服务变成长期关系与现金流。</p></div>
        </div>

        <h3 id="ch00-index">你的问题 → 报告中的位置（点击直达）</h3>
        <table class="idx">
          <thead><tr><th>你的提问</th><th>核心答案一句话</th><th>详见</th></tr></thead>
          <tbody>
            <tr><td>四领域如何结合（场景/用户/形态/模式/数据协同/合规/落地）</td><td>汽车载体+医疗标准+中医招数+大健康运营；12 场景 + 5 条落地路径</td><td>{link('场景')}、{link('商业模式')}、{link('合规')}</td></tr>
            <tr><td>用户画像如何分层（健康/疲劳/慢病/一二级预防/车主/司机/网约车等）</td><td>四轴交叉（健康×预防×车辆×人口）拆掉重叠，共 21 类画像</td><td>{link('画像')}</td></tr>
            <tr><td>血压、情绪如何结合</td><td>血压=生理安全底线、情绪=心理安全变量，经 HRV/自主神经耦合为三元联合模型</td><td>{link('血压')}、{link('情绪')}</td></tr>
            <tr><td>如何结合大模型</td><td>大模型=知识脑+交互界面（非安全判定器），RAG 接地、七类角色、不许诊断</td><td>{link('大模型')}</td></tr>
            <tr><td>数据计算与传输方式</td><td>端-边-云三层：安全判定锁端侧，知识服务上云端，分级传输</td><td>{link('全景')}、{link('概览')}</td></tr>
            <tr><td>模型如何进化（大模型+RAG/AI-Agent/具身/世界模型等）</td><td>L1 规则→L2 ML→L3 大模型+RAG→L4 Agent→L5 具身→L6 世界模型/数字孪生，另补 6 条方向</td><td>{link('进化')}</td></tr>
            <tr><td>可结合哪些传感器</td><td>六大类 20+ 种，按前装/后装/BYO 三态部署</td><td>{link('传感器')}</td></tr>
            <tr><td>有哪些医疗服务</td><td>7 大类约 30 项，真正闭环 4 类（院前急救/慢病/早筛/治未病）</td><td>{link('医疗服务')}、{link('全景')}</td></tr>
            <tr><td>合作服务供应商（方向、产品如何结合）</td><td>14 类方向×五层生态×七级合作深度，协议无关接入+能合作不自建</td><td>{link('供应商')}</td></tr>
          </tbody>
        </table>

        <h3 id="ch00-framework">贯穿全书的三套骨架</h3>
        <table>
          <thead><tr><th>框架</th><th>内容</th><th>用途</th></tr></thead>
          <tbody>
            <tr><td><b>四轴画像</b></td><td>A 健康状态 × B 预防阶段 × C 车辆角色 × D 人口历程 → 21 类画像</td><td>推荐逻辑、权益分层、数据授权分级、服务分层的统一底座</td></tr>
            <tr><td><b>六级模型进化</b></td><td>L1 规则 → L2 ML → L3 大模型+RAG → L4 Agent → L5 具身座舱 → L6 世界模型/数字孪生</td><td>能力按数据积累逐级放量，不跳级承诺</td></tr>
            <tr><td><b>五层供应商生态</b></td><td>底座 → 感知 → 供给 → 渠道付费 → 履约支撑；七级合作深度</td><td>分清付费方与履约方，协议无关、能合作不自建</td></tr>
          </tbody>
        </table>

        <h3 id="ch00-next">下一步建议（从分析到落地）</h3>
        <ol>
          <li><b>先跑通一个闭环：</b>选 1 家网约车平台、单城 100–200 名司机，做"疲劳+血压+情绪"三合一安全守护试点（4–6 周，Wizard-of-Oz + 规则兜底冷启动）。</li>
          <li><b>把红线前置：</b>启动即引入医学顾问校准阈值、法务/执业律师确认器械定性与单独同意流程； adherence 三条铁律（提示级≠诊断级、L2 单独同意、健康不歧视定价）。</li>
          <li><b>建自建内核：</b>优先建统一健康数据模型+协议无关接入层、画像与触发引擎、端侧安全判定锁、B 端风控 SaaS 与结算中枢；其余能力走合作生态。</li>
          <li><b>按梯队放量：</b>第一梯队（网约车/职业司机/车队/货运/睡眠）验证→第二梯队（慢病/早筛/亚临床/代谢/银发/术后）共建服务包→第三梯队做规模与数据培育。</li>
        </ol>

        <div class="callout warn">
          <strong>统一口径（全书冻结）：</strong>A3/A4 已确诊一律配 B3；B2（三早）只配 A2/A3 早期；A7 情绪按干预阶段跨 B1（路怒风险拦截）/B3（临床转诊）。所有健康阈值、精度、价格、周期均为<strong>示意/区间</strong>，需医学专家与实测校准。商务/合规/器械认定须法务、执业律师、监管与医学专家确认——本报告为分析性方案，<strong>非正式法律意见、非医疗建议</strong>；文中企业名均为类型示意，非背书、非真实合作声明。
        </div>
      </div>
    </section>"""

    css = """
:root{--bg:#f6f8fb;--panel:#ffffff;--ink:#1f2a3d;--muted:#5b6b82;--line:#e3e9f2;--brand:#0f766e;--brand2:#1e4e79;--car:#2563eb;--med:#dc2626;--tcm:#16a34a;--health:#0891b2;--amber:#d97706;--shadow:0 2px 14px rgba(20,40,80,.07)}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:24px}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;background:var(--bg);color:var(--ink);line-height:1.75;font-size:15px}
.layout{display:flex;max-width:1600px;margin:0 auto}
/* sidebar */
.sidebar{width:300px;flex:0 0 300px;position:sticky;top:0;height:100vh;overflow-y:auto;background:#0e2233;color:#cfe0ee;padding:22px 0 40px}
.sidebar .brand{padding:0 22px 16px;border-bottom:1px solid #1d3b54;margin-bottom:12px}
.sidebar .brand h1{font-size:17px;color:#fff;margin:0 0 6px;line-height:1.4}
.sidebar .brand p{font-size:12px;color:#8fb0c9;margin:0}
.nav-group{margin:6px 12px}
.nav-chapter{display:flex;gap:9px;align-items:center;padding:9px 10px;border-radius:8px;font-weight:600;color:#eaf3fa;text-decoration:none;font-size:14px}
.nav-chapter:hover{background:#183b57}
.nc-icon{font-size:16px}
.nav-subs{display:flex;flex-direction:column;margin:2px 0 6px 30px;border-left:1px solid #214462;padding-left:8px}
.nav-sub{font-size:12px;color:#9fbdd2;text-decoration:none;padding:3px 6px;border-radius:5px;line-height:1.4}
.nav-sub:hover{color:#fff;background:#183b57}
.nav-sub.lv1{font-weight:600;color:#c3d9e9}
/* main */
.main{flex:1;min-width:0;padding:0 34px 80px}
.hero{background:linear-gradient(135deg,#0f766e 0%,#155e75 45%,#1e4e79 100%);color:#fff;margin:28px 0 26px;border-radius:16px;padding:38px 42px;box-shadow:var(--shadow)}
.hero .tag{display:inline-block;background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.3);padding:4px 12px;border-radius:20px;font-size:12px;letter-spacing:1px;margin-bottom:16px}
.hero h1{margin:0 0 12px;font-size:30px;line-height:1.35}
.hero p{margin:0;font-size:15px;color:#dceef3;max-width:900px}
.hero .meta{margin-top:18px;display:flex;flex-wrap:wrap;gap:10px}
.hero .meta span{background:rgba(255,255,255,.12);padding:5px 12px;border-radius:6px;font-size:12px}
/* chapter */
.chapter{background:var(--panel);border:1px solid var(--line);border-radius:14px;margin-bottom:26px;box-shadow:var(--shadow);overflow:hidden}
.chapter-head{display:flex;align-items:center;gap:18px;padding:20px 30px;background:linear-gradient(90deg,#f0f7f6,#fbfdff);border-bottom:1px solid var(--line)}
.chapter-no{font-size:26px;font-weight:800;color:#cbd9e7;letter-spacing:1px}
.chapter-icon{font-size:22px;line-height:1}
.chapter-title{margin:0;font-size:21px;color:var(--brand2)}
.chapter-body{padding:12px 34px 34px}
.chapter-body h1{font-size:22px;color:var(--brand2);border-bottom:2px solid var(--brand);padding-bottom:8px;margin-top:26px}
.chapter-body h2{font-size:19px;color:#173a5e;margin-top:28px;padding-left:12px;border-left:4px solid var(--brand)}
.chapter-body h3{font-size:16.5px;color:#1d4e6b;margin-top:22px}
.chapter-body h4{font-size:15px;color:#334e68}
.chapter-body p,.chapter-body li{color:#2b3849}
.chapter-body hr{border:none;border-top:1px dashed var(--line);margin:26px 0}
.chapter-body blockquote{margin:14px 0;padding:10px 16px;background:#f4f9fb;border-left:4px solid #4aa3b8;color:#37506a;border-radius:0 8px 8px 0}
.chapter-body code{background:#eef3f8;color:#b3306b;padding:1px 6px;border-radius:5px;font-size:13px;font-family:"SFMono-Regular",Consolas,monospace}
.chapter-body pre{background:#102a3d;color:#d7e6f0;padding:16px 18px;border-radius:10px;overflow-x:auto;font-size:12.5px;line-height:1.55}
.chapter-body pre code{background:none;color:inherit;padding:0}
.chapter-body table{border-collapse:collapse;width:100%;margin:14px 0 20px;font-size:13px;display:block;overflow-x:auto}
.chapter-body th,.chapter-body td{border:1px solid var(--line);padding:8px 11px;text-align:left;vertical-align:top;min-width:72px}
.chapter-body th{background:#eaf2f8;color:#16425f;font-weight:700;position:sticky;top:0}
.chapter-body tr:nth-child(even) td{background:#fafcfe}
.chapter-body ul,.chapter-body ol{padding-left:24px}
.chapter-body li{margin:3px 0}
.chapter-body strong{color:#123a52}
/* callouts & cards (overview) */
.callout{padding:16px 20px;border-radius:10px;margin:16px 0;font-size:14px}
.callout.lead{background:linear-gradient(90deg,#eff8f6,#f6fbff);border:1px solid #bfe3dc}
.callout.warn{background:#fff9ee;border:1px solid #f0d9a8;color:#6b501f}
.grid-4{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px;margin:18px 0}
.card{padding:16px 18px;border-radius:12px;border:1px solid var(--line);background:#fbfdff}
.card-ico{font-size:24px;margin-bottom:6px}
.card b{font-size:15px;display:block;margin-bottom:6px}
.card p{font-size:13px;color:var(--muted);margin:0}
.c-car{border-top:3px solid var(--car)}.c-med{border-top:3px solid var(--med)}.c-tcm{border-top:3px solid var(--tcm)}.c-health{border-top:3px solid var(--health)}
table.idx td:nth-child(3){white-space:nowrap}
.idx a{color:var(--brand);text-decoration:none;border-bottom:1px dotted var(--brand)}
a{color:var(--brand)}
.footer{text-align:center;color:#8a9bb0;font-size:12px;padding:20px 0 8px}
.totop{position:fixed;right:26px;bottom:26px;background:var(--brand);color:#fff;border:none;border-radius:50%;width:44px;height:44px;font-size:20px;cursor:pointer;box-shadow:var(--shadow);opacity:.85}
.totop:hover{opacity:1}
@media(max-width:980px){.sidebar{display:none}.main{padding:0 16px 60px}.hero{padding:26px 22px}.hero h1{font-size:23px}.chapter-body{padding:8px 16px 24px}.chapter-head{padding:16px}}
"""

    js = """
const links=[...document.querySelectorAll('.nav-sub, .nav-chapter')];
const secs=links.map(a=>document.querySelector(a.getAttribute('href'))).filter(Boolean);
function onScroll(){let cur='';for(const s of secs){if(s.getBoundingClientRect().top<=120)cur=s.id;}links.forEach(a=>a.classList.toggle('active',a.getAttribute('href')==='#'+cur));}
window.addEventListener('scroll',onScroll,{passive:true});onScroll();
"""

    doc = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>四领域结合方式系统分析｜医疗·中医·大健康·汽车</title>
<style>{css}</style></head><body>
<div class="layout">
  <aside class="sidebar">
    <div class="brand"><h1>四领域结合方式<br>系统分析</h1><p>医疗 × 中医 × 大健康 × 汽车</p></div>
    <div class="nav-group"><a class="nav-chapter" href="#chapter-00"><span class="nc-icon">🧭</span>总览导读</a>
      <div class="nav-subs">
        <a class="nav-sub lv1" href="#ch00-core">四领域角色</a>
        <a class="nav-sub lv1" href="#ch00-index">问题索引</a>
        <a class="nav-sub lv1" href="#ch00-framework">三套骨架</a>
        <a class="nav-sub lv1" href="#ch00-next">下一步建议</a>
      </div></div>
    {''.join(nav_items)}
  </aside>
  <main class="main">
    <div class="hero">
      <span class="tag">产品管理专家团 · 五角色协同产出</span>
      <h1>医疗 · 中医 · 大健康 · 汽车<br>四领域结合方式系统分析</h1>
      <p>从典型场景、目标用户、产品形态、商业模式、数据协同、合规隐私，到传感器、大模型、模型进化与合作生态——一份面向落地的完整分析。全书以「汽车提供载体、医疗定标准、中医给招数、大健康做运营付费」为主线，以网约车三重身份闭环为首选试点。</p>
      <div class="meta"><span>21 类用户画像</span><span>12 个应用场景</span><span>6 类传感器 20+ 种</span><span>6 级模型进化</span><span>14 类供应商方向</span></div>
    </div>
    {overview}
    {''.join(chapters_html)}
    <div class="footer-note footer">本报告由产品管理专家团协同生成 · 结论与数字为分析性示意，落地前须经医学、法务与实测校准 · 企业名为类型示意，非背书</div>
  </main>
</div>
<button class="totop" onclick="window.scrollTo({{top:0,behavior:'smooth'}})" title="回到顶部">↑</button>
<style>.totop{{position:fixed;right:26px;bottom:80px;width:42px;height:42px;border-radius:50%;border:none;background:var(--brand);color:#fff;font-size:20px;cursor:pointer;box-shadow:var(--shadow);opacity:.85}}</style>
<script>{''}</script>
</body></html>"""

    with open(OUT, "w", encoding="utf-8") as f:
        f.write(doc)
    print("WROTE", OUT)
    print("SIZE", os.path.getsize(OUT), "bytes")
    return OUT

if __name__ == "__main__":
    build()
