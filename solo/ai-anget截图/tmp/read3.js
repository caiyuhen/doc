var b=document.body.innerText.replace(/\s+/g," ");var i=b.indexOf("分析失败");JSON.stringify({i:i,t:i>=0?b.slice(Math.max(0,i-50),i+1000):"nf"})
