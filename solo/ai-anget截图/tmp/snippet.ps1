$code = 'JSON.stringify((function(){ var b = document.body.innerText.replace(/\s+/g," "); var i = b.indexOf("检索结果"); if (i<0) return {s:"nf", l:b.length}; return {s: b.slice(Math.max(0,i-50), i+600), l:b.length}; })())';
$b64 = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($code));
agent-browser eval -b $b64
