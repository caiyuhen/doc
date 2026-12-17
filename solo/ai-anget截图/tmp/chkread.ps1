$code = 'var body=document.body.innerText.replace(/\s+/g," ");var a=Math.min(body.indexOf("粘贴文本"),body.length);var b=body.indexOf("分析失败");JSON.stringify({head:body.slice(0,a+400),tail:body.slice(b>=0?b:b, b>=0?b+800:0)})'
$b64=[Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($code))
agent-browser eval -b $b64
