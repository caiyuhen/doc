/* ============ 自研轻量 SVG 图表库（离线，无依赖） ============ */
var Chart = (function(){
  var FONT = '"PingFang SC","Microsoft YaHei","Noto Sans CJK SC",sans-serif';
  var PAL = ['#6B9080','#C2A36B','#5F8299','#BC7F6E','#8AA39B','#C99A4B','#7D9B76'];

  function svgEl(w,h){
    return '<svg viewBox="0 0 '+w+' '+h+'" width="100%" height="'+h+'" preserveAspectRatio="xMidYMid meet" font-family="'+FONT+'">';
  }
  /* 面积/折线图：series:[{name,color,data:[n]}], labels:[x] */
  function line(o){
    var w=o.width||640,h=o.height||240,pL=42,pR=14,pT=16,pB=28;
    var all=[]; o.series.forEach(function(s){all=all.concat(s.data);});
    var max=o.max!=null?o.max:Math.max.apply(null,all)*1.15, min=o.min!=null?o.min:0;
    var iw=w-pL-pR, ih=h-pT-pB;
    function X(i){ return pL + (o.labels.length===1?iw/2:i*iw/(o.labels.length-1)); }
    function Y(v){ return pT + ih - (v-min)/(max-min)*ih; }
    var s='';
    for(var g=0;g<=4;g++){
      var v=min+(max-min)*g/4, y=Y(v);
      s+='<line x1="'+pL+'" y1="'+y+'" x2="'+(w-pR)+'" y2="'+y+'" stroke="#EEF1ED"/>';
      s+='<text x="'+(pL-7)+'" y="'+(y+4)+'" text-anchor="end" font-size="10.5" fill="#8A978F">'+(o.yfmt?o.yfmt(v):Math.round(v))+'</text>';
    }
    o.labels.forEach(function(l,i){
      s+='<text x="'+X(i)+'" y="'+(h-8)+'" text-anchor="middle" font-size="10.5" fill="#8A978F">'+l+'</text>';
    });
    o.series.forEach(function(se){
      var pts=se.data.map(function(v,i){return X(i)+','+Y(v);});
      if(se.area){
        s+='<polygon points="'+pL+','+(pT+ih)+' '+pts.join(' ')+' '+(w-pR)+','+(pT+ih)+'" fill="'+(se.color||PAL[0])+'" opacity=".1"/>';
      }
      s+='<polyline points="'+pts.join(' ')+'" fill="none" stroke="'+(se.color||PAL[0])+'" stroke-width="2.2" stroke-linejoin="round"/>';
      se.data.forEach(function(v,i){
        s+='<circle cx="'+X(i)+'" cy="'+Y(v)+'" r="3" fill="#fff" stroke="'+(se.color||PAL[0])+'" stroke-width="2"><title>'+se.name+' '+o.labels[i]+'：'+v+'</title></circle>';
      });
    });
    var leg = o.series.map(function(se,i){return '<i style="background:'+(se.color||PAL[i])+'"></i>'+se.name;}).join('');
    return '<div>'+svgEl(w,h)+s+'</svg></div>'+(o.legend?'<div class="legend">'+leg+'</div>':'');
  }

  /* 柱状图：data:[{label,value,color}] 或多系列 groups + series */
  function bar(o){
    var w=o.width||640,h=o.height||240,pL=40,pR=12,pT=14,pB=30;
    var iw=w-pL-pR, ih=h-pT-pB;
    var max = o.max!=null?o.max:Math.max.apply(null,o.data.map(function(d){return d.value;}))*1.15;
    function Y(v){ return pT+ih-(v/max)*ih; }
    var n=o.data.length, slot=iw/n, bw=Math.min(34,slot*0.55);
    var s='';
    for(var g=0;g<=4;g++){var v=max*g/4,y=Y(v);
      s+='<line x1="'+pL+'" y1="'+y+'" x2="'+(w-pR)+'" y2="'+y+'" stroke="#EEF1ED"/>';
      s+='<text x="'+(pL-7)+'" y="'+(y+4)+'" text-anchor="end" font-size="10.5" fill="#8A978F">'+(o.yfmt?o.yfmt(v):Math.round(v))+'</text>';}
    o.data.forEach(function(d,i){
      var x=pL+slot*i+(slot-bw)/2, y=Y(d.value), hgt=pT+ih-y;
      s+='<rect x="'+x+'" y="'+y+'" width="'+bw+'" height="'+hgt+'" rx="3" fill="'+(d.color||PAL[0])+'"><title>'+d.label+'：'+(o.tipfmt?o.tipfmt(d.value):d.value)+'</title></rect>';
      if(o.showVal) s+='<text x="'+(x+bw/2)+'" y="'+(y-5)+'" text-anchor="middle" font-size="10.5" fill="#5B6B64">'+o.tipfmt(d.value)+'</text>';
      s+='<text x="'+(pL+slot*i+slot/2)+'" y="'+(h-9)+'" text-anchor="middle" font-size="10.5" fill="#8A978F">'+d.label+'</text>';
    });
    return svgEl(w,h)+s+'</svg>';
  }

  /* 环形图 data:[{label,value,color}] */
  function donut(o){
    var w=o.width||240,h=o.height||210,cx=95,cy=100,r=72,sw=18;
    var total=o.data.reduce(function(a,b){return a+b.value;},0);
    var ang=-Math.PI/2, s='';
    o.data.forEach(function(d,i){
      var frac=d.value/total, a2=ang+frac*Math.PI*2;
      var x1=cx+r*Math.cos(ang),y1=cy+r*Math.sin(ang),x2=cx+r*Math.cos(a2),y2=cy+r*Math.sin(a2);
      var col=d.color||PAL[i%PAL.length];
      s+='<path d="M'+x1+' '+y1+' A'+r+' '+r+' 0 '+(frac>.5?1:0)+' 1 '+x2+' '+y2+'" fill="none" stroke="'+col+'" stroke-width="'+sw+'"><title>'+d.label+'：'+d.value+'（'+(frac*100).toFixed(1)+'%）</title></path>';
      ang=a2;
    });
    s+='<text x="'+cx+'" y="'+(cy-3)+'" text-anchor="middle" font-size="21" font-weight="650" fill="#2E3A36">'+(o.centerFmt?o.centerFmt(total):total)+'</text>';
    s+='<text x="'+cx+'" y="'+(cy+16)+'" text-anchor="middle" font-size="10.5" fill="#8A978F">'+(o.centerLabel||'总计')+'</text>';
    var lx=190, ly=46;
    o.data.forEach(function(d,i){
      s+='<rect x="'+lx+'" y="'+(ly+i*24-9)+'" width="9" height="9" rx="2.5" fill="'+(d.color||PAL[i%PAL.length])+'"/>';
      s+='<text x="'+(lx+15)+'" y="'+(ly+i*24)+'" font-size="11.5" fill="#5B6B64">'+d.label+'</text>';
      s+='<text x="'+(w-12)+'" y="'+(ly+i*24)+'" text-anchor="end" font-size="11.5" fill="#2E3A36" font-weight="600">'+d.value+'</text>';
    });
    return svgEl(w,h)+s+'</svg>';
  }

  /* 水平条（占比） data:[{label,value,color}] */
  function hbar(o){
    var rowH=30, w=o.width||420, pL=o.pL||96, pR=46, h=o.data.length*rowH+8;
    var iw=w-pL-pR, max=o.max||Math.max.apply(null,o.data.map(function(d){return d.value;}));
    var s='';
    o.data.forEach(function(d,i){
      var y=8+i*rowH, bw=iw*d.value/max;
      s+='<text x="'+(pL-9)+'" y="'+(y+13)+'" text-anchor="end" font-size="11.5" fill="#5B6B64">'+d.label+'</text>';
      s+='<rect x="'+pL+'" y="'+y+'" width="'+iw+'" height="17" rx="4.5" fill="#F1F4F0"/>';
      s+='<rect x="'+pL+'" y="'+y+'" width="'+bw+'" height="17" rx="4.5" fill="'+(d.color||PAL[0])+'"><title>'+d.label+'：'+d.value+'</title></rect>';
      s+='<text x="'+(pL+bw+6)+'" y="'+(y+13)+'" font-size="11" fill="#5B6B64">'+(o.fmt?o.fmt(d):d.value)+'</text>';
    });
    return svgEl(w,h)+s+'</svg>';
  }

  /* KM 生存曲线：series:[{name,color,steps:[{t,surv}]}] */
  function km(o){
    var w=o.width||600,h=o.height||260,pL=44,pR=16,pT=14,pB=30;
    var iw=w-pL-pR,ih=h-pT-pB,maxT=o.maxT||12;
    function X(t){return pL+t/maxT*iw;} function Y(v){return pT+ih-v*ih;}
    function survAt(se,t){
      var st=se.steps;
      for(var i=0;i<st.length;i++){ if(st[i].t>=t) return st[i].surv; }
      return st[st.length-1].surv;
    }
    var s='';
    [0,.25,.5,.75,1].forEach(function(v){
      s+='<line x1="'+pL+'" y1="'+Y(v)+'" x2="'+(w-pR)+'" y2="'+Y(v)+'" stroke="#EEF1ED"/>';
      s+='<text x="'+(pL-7)+'" y="'+(Y(v)+4)+'" text-anchor="end" font-size="10.5" fill="#8A978F">'+(v*100)+'%</text>';
    });
    for(var m=0;m<=maxT;m+=2){
      s+='<text x="'+X(m)+'" y="'+(h-8)+'" text-anchor="middle" font-size="10.5" fill="#8A978F">'+m+'</text>';
    }
    s+='<text x="'+(w/2)+'" y="'+(h-0)+'" text-anchor="middle" font-size="10.5" fill="#8A978F" font-weight="600"></text>';
    o.series.forEach(function(se){
      var pts=se.steps.map(function(st){return X(st.t)+','+Y(st.surv);});
      s+='<polyline points="'+pts.join(' ')+'" fill="none" stroke="'+se.color+'" stroke-width="2"/>';
      (se.censors||[]).forEach(function(t){
        s+='<line x1="'+X(t)+'" y1="'+(Y(survAt(se,t))-4)+'" x2="'+X(t)+'" y2="'+(Y(survAt(se,t))+4)+'" stroke="'+se.color+'" stroke-width="1.5"/>';
      });
    });
    s+='<text x="'+(pL+iw/2)+'" y="'+(h-0)+'" text-anchor="middle" font-size="10.5" fill="#8A978F"></text>';
    s+='<text x="'+(w/2)+'" y="'+h+'" text-anchor="middle" font-size="10" fill="#8A978F">随访月</text>';
    var leg=o.series.map(function(se){return '<i style="background:'+se.color+'"></i>'+se.name;}).join('');
    return '<div>'+svgEl(w,h)+s+'</svg></div><div class="legend">'+leg+'</div>';
  }

  /* Sparkline */
  function spark(data,color,w,h){
    w=w||90;h=h||28;var max=Math.max.apply(null,data),min=Math.min.apply(null,data);
    var pts=data.map(function(v,i){return (i/(data.length-1)*w)+','+(h-(v-min)/(max-min||1)*(h-4)-2);});
    return '<svg width="'+w+'" height="'+h+'" viewBox="0 0 '+w+' '+h+'" preserveAspectRatio="none"><polyline points="'+pts.join(' ')+'" fill="none" stroke="'+(color||'#6B9080')+'" stroke-width="1.8"/></svg>';
  }

  /* 热力矩阵 cells:[{x,y,v}], v:0-1 */
  function heatmap(o){
    var cell=34,gap=5,pL=70,pT=26,w=pL+o.cols.length*(cell+gap),h=pT+o.rows.length*(cell+gap)+4;
    var s='';
    o.cols.forEach(function(c,i){ s+='<text x="'+(pL+i*(cell+gap)+cell/2)+'" y="'+(pT-8)+'" text-anchor="middle" font-size="10.5" fill="#8A978F">'+c+'</text>';});
    o.rows.forEach(function(r,i){
      s+='<text x="'+(pL-8)+'" y="'+(pT+i*(cell+gap)+cell/2+4)+'" text-anchor="end" font-size="10.5" fill="#5B6B64">'+r+'</text>';
      o.cols.forEach(function(c,j){
        var v=o.cells[i][j];
        var col = v>=.9?'#6B9080':v>=.8?'#9bb8a3':v>=.7?'#c2d3c4':'#e4ebe4';
        s+='<rect x="'+(pL+j*(cell+gap))+'" y="'+(pT+i*(cell+gap))+'" width="'+cell+'" height="'+cell+'" rx="5" fill="'+col+'"><title>'+r+' / '+c+'：'+(v*100).toFixed(0)+'%</title></rect>';
        s+='<text x="'+(pL+j*(cell+gap)+cell/2)+'" y="'+(pT+i*(cell+gap)+cell/2+4)+'" text-anchor="middle" font-size="10.5" fill="'+(v>=.85?'#fff':'#5B6B64')+'" font-weight="600">'+(v*100).toFixed(0)+'</text>';
      });
    });
    return svgEl(w,h)+s+'</svg>';
  }

  return {line:line,bar:bar,donut:donut,hbar:hbar,km:km,spark:spark,heatmap:heatmap,PAL:PAL};
})();
