# -*- coding: utf-8 -*-
"""汇总五章 EV 聚焦修订稿 -> 单文件结构化 HTML 报告（电动车聚焦版）"""
import os, re, subprocess, html

BASE = r"D:\d\workBubddy_workspace\汽车+健康"
OUT = os.path.join(BASE, "四领域结合方式系统分析_电动车聚焦版.html")

CHAPTERS = [
    ("EV_01_用户画像分层_明察.md", "用户画像分层（EV 版）", "01", "👥"),
    ("EV_02_典型场景与案例_小探.md", "典型场景与案例（EV 版）", "02", "⚡"),
    ("EV_03_技术架构_数数.md", "数据与智能技术架构（EV 版）", "03", "🧠"),
    ("EV_04_商业模式与合规_远山.md", "商业模式与合规隐私（EV 版）", "04", "⚖️"),
    ("EV_05_供应商生态与GTM_小增.md", "供应商生态与 GTM（EV 版）", "05", "🔌"),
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
    r = subprocess.run(["pandoc", md_path, "--from=gfm", "--to=html5", "--wrap=none"],
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise RuntimeError(f"pandoc failed for {md_path}: {r.stderr[:400]}")
    return r.stdout

def add_ids(fragment, ch_no):
    used, toc = set(), []
    def repl(m):
        level, inner = int(m.group(1)), m.group(2)
        txt = strip_tags(inner).strip()
        sid = f"ch{ch_no}-{slug(txt, used)}"
        toc.append((level, txt, sid))
        return f'<h{level} id="{sid}">{inner}</h{level}>'
    out = re.sub(r"<h([1-3])(?:\s[^>]*)?>(.*?)</h\1>", repl, fragment, flags=re.S)
    return out, toc

CSS = """
:root{--bg:#f5f9f8;--panel:#fff;--ink:#1c2b33;--muted:#5a6f79;--line:#dfe9e8;--brand:#0f766e;--brand2:#155b6b;--ev:#0891b2;--amber:#d97706;--shadow:0 2px 16px rgba(10,70,70,.08)}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:24px}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;background:var(--bg);color:var(--ink);line-height:1.75;font-size:15px}
.layout{display:flex;max-width:1600px;margin:0 auto}
.sidebar{width:306px;flex:0 0 306px;position:sticky;top:0;height:100vh;overflow-y:auto;background:#0c2730;color:#cfe3e8;padding:22px 0 40px}
.sidebar .brand{padding:0 22px 16px;border-bottom:1px solid #1b3f49;margin-bottom:12px}
.sidebar .brand h1{font-size:17px;color:#fff;margin:0 0 6px;line-height:1.4}.sidebar .brand p{font-size:12px;color:#8db6c2;margin:0}
.nav-group{margin:6px 12px}.nav-chapter{display:flex;gap:9px;align-items:center;padding:9px 10px;border-radius:8px;font-weight:600;color:#e8f5f7;text-decoration:none;font-size:14px}.nav-chapter:hover{background:#154451}
.nc-icon{font-size:16px}.nav-subs{display:flex;flex-direction:column;margin:2px 0 6px 30px;border-left:1px solid #1d4a55;padding-left:8px}
.nav-sub{font-size:12px;color:#a3c7d1;text-decoration:none;padding:3px 6px;border-radius:5px;line-height:1.4}.nav-sub:hover{color:#fff;background:#154451}.nav-sub.lv1{font-weight:600;color:#c6e0e7}
.main{flex:1;min-width:0;padding:0 34px 80px}
.hero{background:linear-gradient(135deg,#0f766e 0%,#0a7490 45%,#155e75 100%);color:#fff;margin:28px 0 26px;border-radius:16px;padding:38px 42px;box-shadow:var(--shadow)}
.hero .tag{display:inline-block;background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.3);padding:4px 12px;border-radius:20px;font-size:12px;letter-spacing:1px;margin-bottom:16px}
.hero h1{margin:0 0 12px;font-size:29px;line-height:1.35}.hero p{margin:0;font-size:15px;color:#dcf0f2;max-width:920px}
.hero .meta{margin-top:18px;display:flex;flex-wrap:wrap;gap:10px}.hero .meta span{background:rgba(255,255,255,.12);padding:5px 12px;border-radius:6px;font-size:12px}
.chapter{background:var(--panel);border:1px solid var(--line);border-radius:14px;margin-bottom:26px;box-shadow:var(--shadow);overflow:hidden}
.chapter-head{display:flex;align-items:center;gap:18px;padding:20px 30px;background:linear-gradient(90deg,#eef7f5,#f9fdfc);border-bottom:1px solid var(--line)}
.chapter-no{font-size:26px;font-weight:800;color:#c3d8d8;letter-spacing:1px}.chapter-icon{font-size:22px;line-height:1}.chapter-title{margin:0;font-size:21px;color:var(--brand2)}
.chapter-body{padding:12px 34px 34px}
.chapter-body h1{font-size:22px;color:var(--brand2);border-bottom:2px solid var(--brand);padding-bottom:8px;margin-top:26px}
.chapter-body h2{font-size:19px;color:#154861;margin-top:28px;padding-left:12px;border-left:4px solid var(--brand)}
.chapter-body h3{font-size:16.5px;color:#1a5568;margin-top:22px}.chapter-body h4{font-size:15px;color:#33525f}
.chapter-body blockquote{margin:14px 0;padding:10px 16px;background:#f2f9fa;border-left:4px solid #48a5b8;color:#375563;border-radius:0 8px 8px 0}
.chapter-body code{background:#edf4f4;color:#b3306b;padding:1px 6px;border-radius:5px;font-size:13px;font-family:"SFMono-Regular",Consolas,monospace}
.chapter-body pre{background:#0f2b33;color:#d9e9ee;padding:16px 18px;border-radius:10px;overflow-x:auto;font-size:12.5px;line-height:1.55}.chapter-body pre code{background:none;color:inherit;padding:0}
.chapter-body table{border-collapse:collapse;width:100%;margin:14px 0 20px;font-size:13px;display:block;overflow-x:auto}
.chapter-body th,.chapter-body td{border:1px solid var(--line);padding:8px 11px;text-align:left;vertical-align:top;min-width:72px}
.chapter-body th{background:#e9f3f2;color:#154e60;font-weight:700;position:sticky;top:0}.chapter-body tr:nth-child(even) td{background:#fafdfc}
.chapter-body ul,.chapter-body ol{padding-left:24px}.chapter-body li{margin:3px 0}.chapter-body strong{color:#124150}
.callout{padding:16px 20px;border-radius:10px;margin:16px 0;font-size:14px}
.callout.lead{background:linear-gradient(90deg,#eff8f6,#f5fbff);border:1px solid #bfe3dc}
.callout.warn{background:#fff9ee;border:1px solid #f0d9a8;color:#6b501f}
.callout.ev{background:linear-gradient(90deg,#ecf9fd,#f4fbff);border:1px solid #b9e2ef}
.grid-4{display:grid;grid-template-columns:repeat(auto-fit,minmax(205px,1fr));gap:14px;margin:18px 0}
.card{padding:16px 18px;border-radius:12px;border:1px solid var(--line);background:#fbfefd}.card-ico{font-size:24px;margin-bottom:6px}.card b{font-size:15px;display:block;margin-bottom:6px}.card p{font-size:13px;color:var(--muted);margin:0}
.c-car{border-top:3px solid #0891b2}.c-med{border-top:3px solid #dc2626}.c-tcm{border-top:3px solid #16a34a}.c-health{border-top:3px solid #0f766e}
.idx a{color:var(--brand);text-decoration:none;border-bottom:1px dotted var(--brand)}a{color:var(--brand)}
.cmp td:first-child{font-weight:600;color:#155b6b;background:#f2f9fa}
.footer{text-align:center;color:#8aa0a6;font-size:12px;padding:20px 0 8px}
@media(max-width:980px){.sidebar{display:none}.main{padding:0 16px 60px}.hero{padding:26px 22px}.hero h1{font-size:23px}.chapter-body{padding:8px 16px 24px}.chapter-head{padding:16px}}
"""

OVERVIEW = """
    <section class="chapter overview" id="chapter-00">
      <div class="chapter-head"><div class="chapter-no">00</div><div><div class="chapter-icon">🧭</div><h2 class="chapter-title">总览导读：从"汽车"收窄到"电动车"（主理人汇编）</h2></div></div>
      <div class="chapter-body">
        <div class="callout ev">
          <strong>一句话结论：</strong>把范围收窄为纯电动车后，四领域结合的主线不变（<strong>汽车提供载体、医疗定标准、中医给招数、大健康做运营付费</strong>），但出现了一个燃油车完全没有的<strong>结构性新机会——充电等待时长</strong>。燃油车加油约 5 分钟，电车充电 15–60 分钟甚至更久，这段"被动停留时间"把车从"交通工具"变成"有停留价值的健康服务触点"。同时 EV 的<strong>静谧座舱、强端侧算力、驻车对外供电(V2L)、充电场站网络</strong>，让健康服务的采集精度、算力上限、设备形态与落地场景都系统性升级。首选试点仍是<strong>电动网约车三重身份闭环</strong>，且电动化政策使其比燃油版更成立。
        </div>

        <h3 id="ch00-cmp">燃油车 → 电动车：什么变了（一张表看懂）</h3>
        <table class="cmp">
          <thead><tr><th>维度</th><th>燃油车版</th><th>电动车版（本报告）</th><th>带来的新机会</th></tr></thead>
          <tbody>
            <tr><td>补能停留时间</td><td>加油约 5 分钟，无服务窗口</td><td>充电 15–60min（快充）/ 数小时（慢充家充）/ 3min（换电）</td><td><b>充电等待=黄金健康服务窗口</b>：测血压、体质辨识、小憩、问诊、筛查</td></tr>
            <tr><td>座舱噪音</td><td>发动机噪音干扰</td><td>静谧，信噪比高</td><td>声纹情绪识别、语音交互、咳嗽/呼吸监测更准</td></tr>
            <tr><td>端侧算力</td><td>座舱芯片算力有限</td><td>智驾/座舱 SoC 算力余量大</td><td>端侧多模态推理、部分大模型上车，安全判定更可靠</td></tr>
            <tr><td>驻车供电</td><td>受限（怠速/电瓶）</td><td>V2L/V2G 对外放电</td><td>车载医疗/筛查/恢复设备供电不再受限</td></tr>
            <tr><td>新数据源</td><td>OBD/发动机/油耗</td><td>BMS/SOH/SOC/充电曲线/能耗/热管理</td><td>电池健康、续航应激、充电作息等新行为特征</td></tr>
            <tr><td>数据传输窗口</td><td>行驶中弱网为主</td><td>充电站固定网络 + 家充夜间 Wi-Fi</td><td>充电即同步：大文件/模型 OTA/健康数据回流</td></tr>
            <tr><td>渠道与付费方</td><td>4S 店、加油站、车险</td><td>+充电运营商、换电运营商、电池厂、新势力车企</td><td>充电 APP 健康入口、充电站驿站、场站分账</td></tr>
            <tr><td>用户画像</td><td>车主/司机/网约车等</td><td>+家充/无家充、充电等待、换电、电池健康关注者</td><td>电动网约车因政策电动化，第一梯队地位更强</td></tr>
            <tr><td>合规新增</td><td>常规车载合规</td><td>高压/充电场站设备安全、充电/电池/能源数据隐私</td><td>充电场景器械资质与场地安全、数据共享边界</td></tr>
          </tbody>
        </table>

        <h3 id="ch00-core">EV 版四领域角色（主线不变，载体升级）</h3>
        <div class="grid-4">
          <div class="card c-car"><div class="card-ico">⚡</div><b>电动车（载体升级）</b><p>从"移动空间"升级为"有停留价值的可供电健康空间"：静谧座舱、强算力、V2L 供电、充电场站落点、BMS/充电新数据源。</p></div>
          <div class="card c-med"><div class="card-ico">🏥</div><b>医疗</b><p>仍是循证标准与责任边界：筛查/诊断分级、阈值、转诊红线；新增充电场站场景下的器械资质与电气安全要求。</p></div>
          <div class="card c-tcm"><div class="card-ico">🌿</div><b>中医</b><p>治未病与低门槛干预；充电等待时长恰好容纳穴位操、茶饮、体质辨识、五音导引等"轻而慢"的中医服务。</p></div>
          <div class="card c-health"><div class="card-ico">💚</div><b>大健康</b><p>运营与支付入口；充电等待的" captive 时间"与充电运营商渠道，让健康服务变现窗口第一次真正打开。</p></div>
        </div>

        <h3 id="ch00-priority">EV 版最该先做的三件事</h3>
        <ol>
          <li><b>充电等待健康服务窗口（EV 独有、最高优先）</b>：按"充电时长×可做服务"设计——快充 15–30min 做血压/中医体质辨识/小憩；慢充/家充数小时做深度问诊、睡眠数据回流、随访；换电 3min 做极简打卡。充电站升级为"健康驿站"。</li>
          <li><b>电动网约车三重身份闭环（比燃油版更成立）</b>：多城网约车/出租电动化政策使 P8 天然是电车，司机健康福利+乘客应急+平台风控的闭环叠加充电场景，获客成本更低。</li>
          <li><b>静谧座舱 + 端侧算力的感知升级</b>：把声纹情绪识别、语音健康助手、端侧多模态推理作为体验差异点，安全判定锁端侧、知识服务上云端的边界在 EV 上更优。</li>
        </ol>

        <div class="callout warn">
          <strong>统一口径与边界：</strong>沿用全书冻结口径——A3/A4 已确诊一律配 B3，B2（三早）只配 A2/A3 早期，A7 情绪按阶段跨 B1（路怒）/B3（转诊）；场景码 SCxx、数据授权 L0–L3、模型进化 L1–L6 均延续。所有阈值/时长/价格/周期均为<strong>示意区间</strong>，需医学专家与实测校准；合规为分析性意见、非正式法律意见；企业名均为类型示意、非背书、非真实合作声明。
        </div>
      </div>
    </section>"""

def build():
    chapters_html, nav_groups = [], []
    missing = []
    for fname, title, no, icon in CHAPTERS:
        path = os.path.join(BASE, fname)
        if not os.path.exists(path):
            missing.append(fname); continue
        frag, toc = add_ids(pandoc(path), no)
        chapters_html.append(f"""
        <section class="chapter" id="chapter-{no}">
          <div class="chapter-head"><div class="chapter-no">{no}</div><div><div class="chapter-icon">{icon}</div><h2 class="chapter-title">{title}</h2></div></div>
          <div class="chapter-body">{frag}</div>
        </section>""")
        nav_groups.append((no, title, icon, toc))
    if missing:
        print("MISSING CHAPTERS:", missing)
    nav_items = []
    for no, title, icon, toc in nav_groups:
        sub = "".join(f'<a class="nav-sub lv{l}" href="#{sid}">{html.escape(t)}</a>' for (l,t,sid) in toc if l>=2)
        nav_items.append(f'<div class="nav-group"><a class="nav-chapter" href="#chapter-{no}"><span class="nc-icon">{icon}</span>{html.escape(title)}</a><div class="nav-subs">{sub}</div></div>')

    doc = f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>四领域结合方式系统分析·电动车聚焦版｜医疗·中医·大健康·EV</title><style>{CSS}</style></head><body>
<div class="layout"><aside class="sidebar">
  <div class="brand"><h1>四领域结合方式<br>系统分析 · EV 版</h1><p>医疗 × 中医 × 大健康 × 电动车</p></div>
  <div class="nav-group"><a class="nav-chapter" href="#chapter-00"><span class="nc-icon">🧭</span>总览导读</a><div class="nav-subs">
    <a class="nav-sub lv1" href="#ch00-cmp">燃油车→电车</a><a class="nav-sub lv1" href="#ch00-core">四领域角色</a><a class="nav-sub lv1" href="#ch00-priority">优先三件事</a></div></div>
  {''.join(nav_items)}
</aside><main class="main">
  <div class="hero"><span class="tag">电动车聚焦版 · 产品管理专家团协同修订</span>
    <h1>医疗 · 中医 · 大健康 · 电动车<br>四领域结合方式系统分析（EV 聚焦版）</h1>
    <p>在通用版基础上收窄为纯电动车：新增充电等待黄金场景、静谧座舱感知升级、强端侧算力、V2L 驻车供电、BMS 新数据源与充电运营商生态。主线仍是"汽车提供载体、医疗定标准、中医给招数、大健康做运营付费"，首选试点为电动网约车三重身份闭环。</p>
    <div class="meta"><span>⚡ 充电等待黄金窗口</span><span>21+ 类画像（EV 重构）</span><span>静谧座舱感知</span><span>端侧算力升级</span><span>充电运营商生态</span></div>
  </div>
  {OVERVIEW}
  {''.join(chapters_html)}
  <div class="footer">本报告由产品管理专家团协同生成 · EV 聚焦修订版 · 结论与数字为分析性示意，落地前须经医学、法务与实测校准 · 企业名为类型示意，非背书</div>
</main></div>
<button class="totop" onclick="window.scrollTo({{top:0,behavior:'smooth'}})" title="回到顶部">↑</button>
<style>.totop{{position:fixed;right:26px;bottom:26px;width:44px;height:44px;border-radius:50%;border:none;background:var(--brand);color:#fff;font-size:20px;cursor:pointer;box-shadow:var(--shadow);opacity:.86}}</style>
</body></html>"""
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(doc)
    print("WROTE", OUT)
    print("SIZE", os.path.getsize(OUT), "bytes", "| chapters:", len(chapters_html))

if __name__ == "__main__":
    build()
