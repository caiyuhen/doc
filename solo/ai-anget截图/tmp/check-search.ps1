$code = @'
JSON.stringify((function(){
  var all = document.querySelectorAll('*');
  var hits = [];
  var titles = [];
  var srcKey = ['PubMed','Cochrane','Embase','Crossref','CNKI','Result','result'];
  for (var i=0;i<all.length;i++){
    var x = all[i];
    var t = (x.innerText||'').replace(/\s+/g,' ').trim();
    if (t.length<10 || t.length>500) continue;
    var m = false;
    for (var k=0;k<srcKey.length;k++){ if (t.indexOf(srcKey[k])>=0) { m=true; break; } }
    if (m) hits.push({t:t.slice(0,300), h:x.clientHeight, cls: (x.className||'').slice(0,60)});
  }
  var cards = document.querySelectorAll('[class*=card], [class*=result], [class*=paper], [class*=item]');
  for (var j=0;j<cards.length && j<20;j++){
    var t2 = (cards[j].innerText||'').replace(/\s+/g,' ').trim().slice(0,220);
    if (t2.length>60) titles.push(t2);
  }
  return {hits: hits.slice(0,20), titles: titles.slice(0,8), cardsCount: cards.length};
})())
'@;
$b64 = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($code));
agent-browser eval -b $b64
