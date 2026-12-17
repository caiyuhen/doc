$code = 'var b=document.body.innerText.replace(/\s+/g," ");JSON.stringify({len:b.length, tail:b.slice(Math.max(0,b.length-1200))})'
$b64=[Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($code))
agent-browser eval -b $b64
