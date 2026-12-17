var body=document.body.innerText.replace(/\s+/g," ");var idx=body.indexOf("开始对比分析");JSON.stringify({t:idx>=0?body.slice(idx,idx+2500):"nf", l:body.length})
