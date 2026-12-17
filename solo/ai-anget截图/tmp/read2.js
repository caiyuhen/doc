var body=document.body.innerText.replace(/\s+/g," ");var i=body.indexOf("结构化摘要");if(i<0)i=body.indexOf("开始阅读分析");JSON.stringify({i:i,t:i>=0?body.slice(i,i+3500):"nf",l:body.length})
