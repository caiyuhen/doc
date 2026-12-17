/* ============ 视图：数据治理（质量 · 去标识 · RBAC/ABAC · WORM 审计 · 知情同意） ============ */
Views.governance = (function(){
  var IC_SOFT = {green:'var(--green-soft)',blue:'var(--blue-soft)',gold:'var(--gold-soft)',red:'var(--red-soft)'};
  var IC_COL  = {green:'var(--green)',blue:'var(--blue)',gold:'var(--gold)',red:'var(--red)'};

  function kpiCard(k){
    return '<div class="card kpi">'
      + '<div class="kpi-top"><span>'+esc(k.label)+'</span>'
      + '<span class="kpi-ic" style="background:'+IC_SOFT[k.icColor]+';color:'+IC_COL[k.icColor]+'">'+icon(k.ic,15)+'</span></div>'
      + '<div class="kpi-value num">'+esc(k.value)+'<span class="kpi-unit">'+esc(k.unit)+'</span></div>'
      + '<div class="muted" style="font-size:12px">'+esc(k.note)+'</div>'
      + '</div>';
  }

  function deidentStatusTag(s){
    return s==='通过'?tag(s,'green',true):tag(s,'amber',true);
  }

  function exportTag(e){
    if(e==='否') return tag(e,'gray');
    if(e==='审批后') return tag(e,'amber');
    if(e==='仅聚合结果') return tag(e,'blue');
    return tag(e,'gray');
  }

  function auditResultTag(r){
    if(r.indexOf('拒绝')>=0) return tag(r,'red',true);
    if(r==='允许'||r==='通过') return tag(r,'green',true);
    if(r.indexOf('允许（')>=0) return tag(r,'green',true);
    if(r==='待审') return tag(r,'amber',true);
    return tag(r,'blue',true);
  }

  /* 审计条目 WORM 详情弹层 */
  function openAuditDetail(row){
    var body = '<div class="soft-note alert" style="margin-bottom:14px">'
      + icon('shield-check',15)+'<span>该日志写入 WORM（一次写入，多次读取）存储，追加后不可篡改、不可删除；任何修改尝试本身亦会被记录。</span></div>'
      + descList([
        ['时间',esc(row.time)],
        ['操作主体',esc(row.user)],
        ['行为',esc(row.action)],
        ['对象',esc(row.target)],
        ['结果',auditResultTag(row.result)],
        ['存储形态','WORM 不可篡改 · 哈希链校验'],
        ['保留期限','不少于 3 年']
      ],92)
      + '<div class="soft-note mt12">'+icon('file-text',15)+'<span>日志序号 #gv-'+esc(row._i)+'，与前后日志以哈希链串联，可逐条校验完整性。</span></div>';
    openModal({title:'审计日志详情',body:body});
  }

  /* 撤回知情同意 */
  function withdrawConsent(row){
    confirmDialog('撤回授权','确认为患者 '+row.patient+'（'+row.id+'）撤回 '+row.scope+' 授权？撤回后该患者数据将停止用于对应科研与数据产品，并触发下游任务重算。',
      function(){
        toast('授权已撤回，已通知下游任务停止使用该患者数据','success');
      });
  }

  function mount(root){
    Promise.all([API.getQualityKpis(),API.listDeident(),API.listRbac(),API.listAudit(),API.listConsents()])
      .then(function(res){
        var q=res[0], deident=res[1], rbac=res[2], audit=res[3], consents=res[4];
        audit.forEach(function(r,i){ r._i=i+1; r.id='gv-a'+i; });

        var kpis = [
          {label:'完整性',value:q.completeness,unit:'%',note:'阈值 > 98%',ic:'file-check',icColor:'green'},
          {label:'准确性',value:q.accuracy,unit:'%',note:'阈值 > 99%',ic:'check-circle',icColor:'blue'},
          {label:'一致性',value:q.consistency,unit:'%',note:'阈值 > 97%',ic:'git-branch',icColor:'gold'},
          {label:'及时性',value:q.timeliness,unit:'',note:'诊疗点入库时延',ic:'clock',icColor:'blue'},
          {label:'SDV 源数据核查',value:q.sdv,unit:'%',note:'阈值 = 100%',ic:'shield-check',icColor:'red'}
        ];

        var html = pageHead('数据治理','质量规则、去标识、RBAC/ABAC 授权、WORM 审计与知情同意全链路治理',
          '<button class="btn btn-secondary btn-sm" id="gv-rerun">'+icon('refresh-cw',14)+'问题数据重跑</button>')
          + '<div class="grid g-4">'+kpis.map(kpiCard).join('')+'</div>'
          + '<div class="soft-note mt12">'+icon('alert-triangle',15)
          + '<span>质量阈值红线：完整性 &gt; 98%、准确性 &gt; 99%、一致性 &gt; 97%、SDV = 100%；低于阈值自动派单重跑并暂停相关数据产品交付。</span></div>'
          + '<div class="mt16" id="gv-deident-slot"></div>'
          + '<div class="mt16" id="gv-rbac-slot"></div>'
          + '<div class="mt16" id="gv-audit-slot"></div>'
          + '<div class="mt16" id="gv-consent-slot"></div>';

        root.innerHTML = html;

        /* 去标识批次 */
        var deidentCard = tableCard({
          title:'去标识批次', size:10,
          extra:'<span class="tag tag-blue">18 项直接标识符</span>',
          rows:deident,
          emptyText:'暂无去标识批次',
          columns:[
            {title:'批次',render:function(r){return '<div class="cell-main">'+esc(r.id)+'</div>';}},
            {title:'来源',render:function(r){return esc(r.source);}},
            {title:'18 项直标',render:function(r){return tag(r.direct+' 项','blue');}},
            {title:'k 值',render:function(r){return tag('k='+r.k, r.k>=5?'green':'red');}},
            {title:'重标识风险',render:function(r){return levelTag(r.risk);}},
            {title:'日期',render:function(r){return esc(r.date);}},
            {title:'状态',render:function(r){return deidentStatusTag(r.status);}}
          ]
        });
        $('#gv-deident-slot',root).appendChild(deidentCard);

        /* RBAC 角色授权 */
        var rbacCard = tableCard({
          title:'角色与授权（RBAC + ABAC）', size:10,
          extra:'<span class="tag tag-gold">ABAC 默认拒绝</span>',
          rows:rbac.map(function(r,i){return {id:'gv-r'+i,role:r.role,scope:r.scope,abac:r.abac,export:r.export};}),
          emptyText:'暂无角色配置',
          columns:[
            {title:'角色',render:function(r){return '<div class="cell-main">'+esc(r.role)+'</div>';}},
            {title:'数据范围',render:function(r){return esc(r.scope);}},
            {title:'ABAC 属性',render:function(r){return esc(r.abac);}},
            {title:'导出权限',render:function(r){return exportTag(r.export);}}
          ]
        });
        $('#gv-rbac-slot',root).appendChild(rbacCard);

        /* 审计日志 */
        var auditCard = tableCard({
          title:'审计日志（WORM）', size:10,
          extra:'<span class="tag tag-red">默认拒绝</span>',
          rows:audit,
          emptyText:'暂无审计日志',
          columns:[
            {title:'时间',render:function(r){return '<span class="num">'+esc(r.time)+'</span>';}},
            {title:'用户',render:function(r){return esc(r.user);}},
            {title:'行为',render:function(r){return esc(r.action);}},
            {title:'对象',render:function(r){return esc(r.target);}},
            {title:'结果',render:function(r){return auditResultTag(r.result);}},
            {title:'操作',render:function(r){return '<div class="ops"><button class="op-link" data-gv-view="'+esc(r._i)+'">查看</button></div>';}}
          ],
          onMount:function(card){
            $$('[data-gv-view]',card).forEach(function(b){
              b.addEventListener('click',function(e){
                e.stopPropagation();
                var row=audit.filter(function(r){return String(r._i)===b.getAttribute('data-gv-view');})[0];
                if(row) openAuditDetail(row);
              });
            });
          }
        });
        $('#gv-audit-slot',root).appendChild(auditCard);

        /* 知情同意 */
        var consentCard = tableCard({
          title:'知情同意', size:10,
          extra:'<span class="tag tag-blue">'+consents.length+' 份在册</span>',
          rows:consents,
          emptyText:'暂无知情同意记录',
          columns:[
            {title:'号',render:function(r){return '<div class="cell-main">'+esc(r.id)+'</div>';}},
            {title:'患者',render:function(r){return esc(r.patient);}},
            {title:'授权范围',render:function(r){return esc(r.scope);}},
            {title:'伦理批号',render:function(r){return tag(r.ethics,'gold');}},
            {title:'日期',render:function(r){return esc(r.date);}},
            {title:'操作',render:function(r){return '<div class="ops"><button class="op-link danger" data-gv-withdraw="'+esc(r.id)+'">撤回授权</button></div>';}}
          ],
          onMount:function(card){
            $$('[data-gv-withdraw]',card).forEach(function(b){
              b.addEventListener('click',function(e){
                e.stopPropagation();
                var row=consents.filter(function(r){return r.id===b.getAttribute('data-gv-withdraw');})[0];
                if(row) withdrawConsent(row);
              });
            });
          }
        });
        $('#gv-consent-slot',root).appendChild(consentCard);

        /* 页头：问题数据重跑 */
        $('#gv-rerun',root).addEventListener('click',function(){ go('pipeline'); });
      });
  }

  return {mount:mount};
})();
