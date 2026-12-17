$code = @'
JSON.stringify((function(){
  var body = document.body.innerText.replace(/\s+/g,' ');
  var idx = body.indexOf('检索结果');
  if (idx<0) return {snippet:'检索结果 not found', total: body.length};
  return {snippet: body.slice(Math.max(0,idx-100), idx+800), total: body.length};
})())
'@;
$b64 = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($code));
agent-browser eval -b $b64
