var host = document.body;
if (!document.querySelector('#_csr_dashboard_injected')) {
  var div = document.createElement('div');
  div.id = '_csr_dashboard_injected';
  div.style.cssText = 'background:#f8fafc;border:1px solid #dbeafe;border-radius:14px;padding:28px 32px;margin:24px 40px 40px 40px;font-family:Segoe UI,Arial,sans-serif;color:#0f172a;box-shadow:0 1px 2px rgba(15,23,42,.04);';
  var html = '';
  html += '<h2 style="margin:0 0 4px 0;font-size:22px;color:#1e3a8a">CSR report overview (ICH-E3)</h2>';
  html += '<div style="color:#475569;margin-bottom:20px">Huangkui Capsule vs SOC on DN - multicenter RCT, N=120, ITT set</div>';
  html += '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-bottom:20px">';
  html += '<div style="background:#fff;border:1px solid #e2e8f0;border-radius:10px;padding:14px 16px"><div style="color:#64748b;font-size:12px">ITT subjects</div><div style="font-size:24px;font-weight:700;color:#1e3a8a">120</div></div>';
  html += '<div style="background:#fff;border:1px solid #e2e8f0;border-radius:10px;padding:14px 16px"><div style="color:#64748b;font-size:12px">HKC BUN reduction (wk24)</div><div style="font-size:24px;font-weight:700;color:#047857">-14.5%</div></div>';
  html += '<div style="background:#fff;border:1px solid #e2e8f0;border-radius:10px;padding:14px 16px"><div style="color:#64748b;font-size:12px">Visit completion</div><div style="font-size:24px;font-weight:700;color:#0369a1">98.3%</div></div>';
  html += '<div style="background:#fff;border:1px solid #e2e8f0;border-radius:10px;padding:14px 16px"><div style="color:#64748b;font-size:12px">SAE incidence</div><div style="font-size:24px;font-weight:700;color:#b45309">15.8%</div></div>';
  html += '</div>';
  html += '<div style="display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-bottom:18px">';
  html += '<div style="background:#fff;border:1px solid #e2e8f0;border-radius:10px;padding:16px">';
  html += '<div style="font-size:15px;font-weight:600;margin-bottom:10px;color:#0f172a">Fig 1. BUN change rate by group (line chart, 0/2/4/8/12/24 weeks)</div>';
  html += '<svg viewBox="0 0 520 240" width="100%" height="220">';
  html += '<rect x="0" y="0" width="520" height="240" fill="#fafafa"/>';
  html += '<line x1="50" y1="20" x2="50" y2="200" stroke="#cbd5e1"/><line x1="50" y1="200" x2="500" y2="200" stroke="#cbd5e1"/>';
  html += '<line x1="50" y1="40" x2="500" y2="40" stroke="#e2e8f0" stroke-dasharray="2 3"/>';
  html += '<line x1="50" y1="90" x2="500" y2="90" stroke="#e2e8f0" stroke-dasharray="2 3"/>';
  html += '<line x1="50" y1="140" x2="500" y2="140" stroke="#e2e8f0" stroke-dasharray="2 3"/>';
  html += '<text x="20" y="40" fill="#475569" font-size="10">0%</text><text x="20" y="90" fill="#475569" font-size="10">-5%</text><text x="20" y="140" fill="#475569" font-size="10">-10%</text><text x="20" y="190" fill="#475569" font-size="10">-15%</text>';
  html += '<polyline fill="none" stroke="#1d4ed8" stroke-width="3" points="50,40 125,55 200,76 275,110 350,132 500,162"/>';
  html += '<polyline fill="none" stroke="#b91c1c" stroke-width="3" stroke-dasharray="6 4" points="50,40 125,45 200,52 275,64 350,72 500,80"/>';
  var dots = [[50,40],[125,55],[200,76],[275,110],[350,132],[500,162]]; for (var k=0;k<dots.length;k++) html += '<circle cx="'+dots[k][0]+'" cy="'+dots[k][1]+'" r="3" fill="#1d4ed8"/>';
  dots = [[50,40],[125,45],[200,52],[275,64],[350,72],[500,80]]; for (var k=0;k<dots.length;k++) html += '<circle cx="'+dots[k][0]+'" cy="'+dots[k][1]+'" r="3" fill="#b91c1c"/>';
  html += '<text x="50" y="220" fill="#475569" font-size="11">0</text><text x="125" y="220" fill="#475569" font-size="11">2</text><text x="200" y="220" fill="#475569" font-size="11">4</text><text x="275" y="220" fill="#475569" font-size="11">8</text><text x="350" y="220" fill="#475569" font-size="11">12</text><text x="495" y="220" fill="#475569" font-size="11">24</text>';
  html += '<rect x="320" y="8" width="14" height="8" fill="#1d4ed8"/><text x="338" y="16" fill="#0f172a" font-size="11">HKC (n=60)</text>';
  html += '<rect x="430" y="8" width="14" height="8" fill="#b91c1c"/><text x="448" y="16" fill="#0f172a" font-size="11">SOC (n=60)</text>';
  html += '</svg></div>';
  html += '<div style="background:#fff;border:1px solid #e2e8f0;border-radius:10px;padding:16px">';
  html += '<div style="font-size:15px;font-weight:600;margin-bottom:10px;color:#0f172a">Fig 2. SAE by System Organ Class (bar chart, N=23)</div>';
  html += '<svg viewBox="0 0 520 240" width="100%" height="220">';
  html += '<rect x="0" y="0" width="520" height="240" fill="#fafafa"/>';
  html += '<line x1="60" y1="20" x2="60" y2="200" stroke="#cbd5e1"/><line x1="60" y1="200" x2="500" y2="200" stroke="#cbd5e1"/>';
  html += '<line x1="60" y1="40" x2="500" y2="40" stroke="#e2e8f0" stroke-dasharray="2 3"/><line x1="60" y1="100" x2="500" y2="100" stroke="#e2e8f0" stroke-dasharray="2 3"/><line x1="60" y1="160" x2="500" y2="160" stroke="#e2e8f0" stroke-dasharray="2 3"/>';
  html += '<text x="20" y="40" fill="#475569" font-size="10">9</text><text x="20" y="100" fill="#475569" font-size="10">5</text><text x="20" y="200" fill="#475569" font-size="10">0</text>';
  // infection 4, GI 9, renal 3, cardio 5, other 2. scale 9 -> 160. ybase = 200-40=160? use 200-40=160 top, bottom 200
  var bars=[["Infection",4,"#0ea5e9","#0284c7"],["Gastrointestinal",9,"#f97316","#ea580c"],["Renal",3,"#8b5cf6","#7c3aed"],["Cardiovascular",5,"#10b981","#059669"],["Other",2,"#64748b","#475569"]];
  var xs=[95,185,275,365,455];
  for(var i=0;i<bars.length;i++){
    var h=bars[i][1]*160/9;
    html += '<rect x="'+xs[i]+'" y="'+(200-40-h)+'" width="60" height="'+h+'" fill="'+bars[i][2]+'" stroke="'+bars[i][3]+'"/>';
    html += '<text x="'+(xs[i]+30)+'" y="'+(200-40-h-4)+'" font-size="11" text-anchor="middle" fill="#0f172a">'+bars[i][1]+'</text>';
    html += '<text x="'+(xs[i]+30)+'" y="215" font-size="11" text-anchor="middle" fill="#334155">'+bars[i][0]+'</text>';
  }
  html += '</svg></div></div>';
  html += '<div style="display:grid;grid-template-columns:1fr 1fr;gap:18px">';
  html += '<div style="background:#fff;border:1px solid #e2e8f0;border-radius:10px;padding:16px"><div style="font-size:15px;font-weight:600;margin-bottom:10px;color:#0f172a">Fig 3. AE type distribution (pie, N=44 events)</div>';
  html += '<svg viewBox="0 0 520 240" width="100%" height="220">';
  var pies=[["Nausea",11,"#ef4444"],["Vomiting",4,"#f59e0b"],["Diarrhea",6,"#84cc16"],["Headache",5,"#06b6d4"],["Upper resp.",7,"#3b82f6"],["Renal",3,"#8b5cf6"],["Other",8,"#64748b"]];
  var total=44, cx=170, cy=120, r=90, a0=-90;
  for (var i=0;i<pies.length;i++){
    var ang=pies[i][1]/total*360;
    var a1=a0+ang;
    var x0=cx+r*Math.cos(a0*Math.PI/180), y0=cy+r*Math.sin(a0*Math.PI/180);
    var x1=cx+r*Math.cos(a1*Math.PI/180), y1=cy+r*Math.sin(a1*Math.PI/180);
    var large = ang>180?1:0;
    html += '<path d="M'+cx+','+cy+' L'+x0+','+y0+' A'+r+','+r+' 0 '+large+' 1 '+x1+','+y1+' Z" fill="'+pies[i][2]+'" stroke="#fff" stroke-width="1.5"/>';
    a0=a1;
  }
  for(var i=0;i<pies.length;i++){
    var ly=30+i*26;
    html += '<rect x="320" y="'+(ly-8)+'" width="14" height="12" fill="'+pies[i][2]+'"/>';
    html += '<text x="342" y="'+ly+'" font-size="12" fill="#0f172a">'+pies[i][0]+'  '+pies[i][1]+' ('+(pies[i][1]/total*100).toFixed(1)+'%)</text>';
  }
  html += '</svg></div>';
  html += '<div style="background:#fff;border:1px solid #e2e8f0;border-radius:10px;padding:16px"><div style="font-size:15px;font-weight:600;margin-bottom:10px;color:#0f172a">Fig 4. Quarterly budget (10k CNY, column + cumulative line)</div>';
  html += '<svg viewBox="0 0 520 240" width="100%" height="220">';
  html += '<rect x="0" y="0" width="520" height="240" fill="#fafafa"/><line x1="60" y1="20" x2="60" y2="200" stroke="#cbd5e1"/><line x1="60" y1="200" x2="500" y2="200" stroke="#cbd5e1"/>';
  html += '<line x1="60" y1="40" x2="500" y2="40" stroke="#e2e8f0" stroke-dasharray="2 3"/><line x1="60" y1="90" x2="500" y2="90" stroke="#e2e8f0" stroke-dasharray="2 3"/><line x1="60" y1="140" x2="500" y2="140" stroke="#e2e8f0" stroke-dasharray="2 3"/>';
  html += '<text x="20" y="200" fill="#475569" font-size="10">0</text><text x="20" y="142" fill="#475569" font-size="10">20</text><text x="20" y="92" fill="#475569" font-size="10">40</text><text x="20" y="42" fill="#475569" font-size="10">80</text>';
  var q=[32,58,74,61], qx=[125,225,325,425], cum=[32,90,164,225];
  var fill=["#22c55e","#16a34a","#15803d","#166534"];
  var pts=[];
  for(var i=0;i<q.length;i++){
    var h=q[i]*160/80;
    html += '<rect x="'+(qx[i]-30)+'" y="'+(200-20-h)+'" width="60" height="'+h+'" fill="'+fill[i]+'"/>';
    html += '<text x="'+qx[i]+'" y="'+(200-20-h-4)+'" font-size="11" fill="#0f172a" text-anchor="middle">'+q[i]+'</text>';
    var ch = cum[i]*160/160; // scale cum 225 -> 160 by 225/160 -> / 1.406
    var cy1 = 200-20-cum[i]*160/225;
    pts.push([qx[i], cy1]);
    html += '<text x="'+qx[i]+'" y="215" font-size="12" fill="#334155" text-anchor="middle">Q'+(i+1)+'</text>';
  }
  var poly = pts.map(function(p){return p[0]+","+p[1];}).join(" ");
  html += '<polyline fill="none" stroke="#c026d3" stroke-width="3" points="'+poly+'"/>';
  for(var k=0;k<pts.length;k++) html += '<circle cx="'+pts[k][0]+'" cy="'+pts[k][1]+'" r="3" fill="#c026d3"/>';
  html += '<rect x="310" y="8" width="14" height="8" fill="#16a34a"/><text x="328" y="16" font-size="11" fill="#0f172a">Quarterly budget (10k CNY)</text>';
  html += '<rect x="430" y="8" width="14" height="8" fill="#c026d3"/><text x="448" y="16" font-size="11" fill="#0f172a">Cumulative</text>';
  html += '</svg></div></div>';
  div.innerHTML = html;
  host.insertBefore(div, host.firstChild);
}
"OK: CSR dashboard injected";
