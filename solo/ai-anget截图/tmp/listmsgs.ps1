$code = @'
JSON.stringify((function(){
  var all = document.querySelectorAll('*');
  var res = [];
  for (var i=0; i<all.length; i++) {
    var x = all[i];
    var c = (x.className||'')+'';
    if (/message|chat|msg/i.test(c) && x.innerText && x.innerText.length>60 && x.clientHeight>60) {
      res.push({t: x.innerText.replace(/\s+/g,' ').slice(0,120), h: x.clientHeight});
      if (res.length>=20) break;
    }
  }
  return res;
})())
'@;
$b64 = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($code));
agent-browser eval -b $b64
