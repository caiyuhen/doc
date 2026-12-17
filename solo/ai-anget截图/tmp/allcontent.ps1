$code='var all=document.querySelectorAll("*"); var res=[]; for(var i=0;i<all.length;i++){var x=all[i]; var v=x.innerText; if(v&&v.length>100&&v.length<4000&&(v.indexOf("背景")>=0||v.indexOf("Background")>=0)){res.push({t:v.replace(/\s+/g," ").slice(0,300),h:x.offsetHeight,c:(x.className+"").slice(0,60)}); if(res.length>30)break;}} JSON.stringify(res.slice(0,20))'
$b64=[Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($code))
agent-browser eval -b $b64
