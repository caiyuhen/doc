var body=document.body.innerText.replace(/\s+/g," ");var idx=body.lastIndexOf("检索结果");JSON.stringify({idx:idx,s:idx>=0?body.slice(Math.max(0,idx-50),Math.min(body.length,idx+1500)):"nf"})
