var body=document.body.innerText.replace(/\s+/g," ");var idx=body.indexOf("开始阅读分析");JSON.stringify({t:idx>=0?body.slice(idx,idx+3000):"nf", l:body.length})
