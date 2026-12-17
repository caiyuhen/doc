$code = @'
JSON.stringify(Array.prototype.slice.call(document.querySelectorAll('*')).filter(function(x){ var t = (x.innerText||x.textContent||'').trim(); return t.length>0 && t.length<60 && /新建对话|新建项目|文献检索|论文阅读|论文对比|研究方案|课题标书|CSR|样本量计算|eCRF|SAP|Skill|MCP|对话助手|医疗模式|我的文献库|论文诊断|个人中心|系统后台/.test(t); }).map(function(x){ return {tag: x.tagName, t: (x.innerText||'').replace(/\s+/g,' ').slice(0,60), sel: x.className && (typeof x.className === 'string') ? x.className.slice(0,120) : ''}; }).slice(0,40))
'@;
$b64 = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($code));
agent-browser eval -b $b64
