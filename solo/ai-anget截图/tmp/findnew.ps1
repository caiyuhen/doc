$code = @'
JSON.stringify(Array.prototype.slice.call(document.querySelectorAll('*')).filter(function(x){ var txt = (x.innerText||x.textContent||'').replace(/\s+/g,' ').trim(); return /新建/.test(txt) && txt.length < 30; }).map(function(x){ return {tag: x.tagName, cls: (x.className||'').slice(0,80), t: (x.innerText||'').replace(/\s+/g,' ').trim().slice(0,60)}; }).slice(0,20))
'@;
$b64 = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($code));
agent-browser eval -b $b64
