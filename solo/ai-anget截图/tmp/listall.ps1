$code = @'
JSON.stringify(Array.prototype.slice.call(document.querySelectorAll('div.nav-item, span.nav-item__label, div.nav-capability, button')).map(function(x){ return {tag: x.tagName, cls: x.className ? (x.className+'').slice(0,100) : '', t: (x.innerText||x.textContent||'').replace(/\s+/g,' ').trim().slice(0,60)}; }).filter(function(x){return x.t.length>0;}).slice(0,80))
'@;
$b64 = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($code));
agent-browser eval -b $b64
