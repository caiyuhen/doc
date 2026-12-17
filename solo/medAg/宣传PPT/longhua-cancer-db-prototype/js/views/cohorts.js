/* ============ 视图：科研队列（队列总览 + 条件构建器 + KM 分析 + 导出交付） ============ */
Views.cohorts = (function(){

  /* 队列详情抽屉：概况 / KM 分析 / 导出记录 三个 tab */
  function openCohort(obj){
    Promise.all([API.getKmByCohort(obj.id), API.listExports()]).then(function(res){
      var km=res[0], allEx=res[1];
      var exs = allEx.filter(function(e){return e.cohort===obj.id;});

      var head = '<div class="card card-pad">'
        + '<div style="display:flex;align-items:flex-start;gap:13px">'
        + '<div class="kpi-ic" style="margin:0;background:var(--primary-soft);color:var(--primary-dk);width:44px;height:44px;border-radius:10px">'+icon('flask-conical',20)+'</div>'
        + '<div style="flex:1;min-width:0"><div style="font-size:16px;font-weight:650">'+esc(obj.name)+'</div>'
        + '<div class="muted" style="font-size:12px;margin-top:3px">'+esc(obj.id)+' · 创建于 '+esc(obj.created)+' · 负责人 '+esc(obj.owner)+'</div></div>'
        + statusPill(obj.status)+'</div>'
        + '<div class="divider"></div>'
        + descList([
          ['队列规模', '<b style="font-size:16px">'+fmt(obj.n)+'</b> 例'],
          ['癌种', tag(obj.cancer,'blue')],
          ['匿名等级', 'k = '+esc(obj.k)],
          ['北极星门槛', obj.qualified?tag('达标，可对外服务','green'):tag('治理中，暂不达标','amber')],
          ['累计交付', obj.exports+' 次']
        ],96)
        + '</div>';

      var kmPane = '<div id="cPaneKm" class="d-pane">'
        + '<div class="soft-note" style="margin-bottom:12px">'+icon('activity',15)
        + '<span>'+esc(obj.id)+' 队列 KM 生存曲线（基于本队列随访结局绘制；尚无专属曲线的队列回退至肺癌气阴两虚 C-014 方法学样例：AP + 肺岩宁 18 月生存率 69%，单纯化疗 43%）。</span></div>'
        + '<div class="card card-pad">'+Chart.km({series:km.series,maxT:km.maxT})+'</div></div>';

      var exPane = '<div id="cPaneEx" class="d-pane">'
        + (exs.length?tableCard({rows:exs,size:5,
          columns:[
            {title:'申请单号',render:function(e){return '<div class="cell-main">'+esc(e.id)+'</div>';}},
            {title:'格式',render:function(e){return tag(e.format,'blue');}},
            {title:'样本量',render:function(e){return fmt(e.n)+' 例';}},
            {title:'申请方',render:function(e){return esc(e.applicant);}},
            {title:'日期',render:function(e){return esc(e.date);}},
            {title:'状态',render:function(e){return statusPill(e.status);}}
          ]}):'<div class="empty"><div class="e-t">该队列暂无导出交付记录</div><div class="e-s">可在下方"数据导出交付"区提交申请</div></div>')
        + '</div>';

      function subgroupCard(o){
        if(!o.subMode || o.subMode==='none' || !o.subGroups || !o.subGroups.length) return '';
        var blocks = o.subGroups.map(function(g){
          var isTcm = g.key==='tcm';
          var conds = isTcm
            ? [['干预方式', g.intervention||'不限'],['疗程', g.course||'不限']]
            : [['治疗方案', g.regimen||'不限'],['治疗线数', g.line||'不限']];
          return '<div class="wz-dsub '+g.key+'">'
            + '<div class="wz-dsub-h"><span class="wz-dsub-ic">'+icon(isTcm?'leaf':'pill',14)+'</span>'
            + '<b>'+esc(g.label)+'</b><span class="tag '+(isTcm?'tag-green':'tag-blue')+'">'+fmt(g.n)+' 例</span></div>'
            + descList(conds,84)
            + '</div>';
        }).join('');
        var note = o.subMode==='both'
          ? '<div class="soft-note mt12">'+icon('scale',14)+'<span>两亚组平行入组、按 1:1 配比管理，组间疗效与 PRO 可直接比较。</span></div>'
          : '<div class="soft-note mt12">'+icon('filter',14)+'<span>按单一亚组口径入组，亚组样本量即队列总规模。</span></div>';
        return '<div class="card card-pad mt16"><div class="card-title">亚组细分设计</div>'
          + '<div class="wz-dsubs'+(o.subGroups.length>1?' two':'')+'">'+blocks+'</div>'
          + note + '</div>';
      }

      var ovPane = '<div id="cPaneOv" class="d-pane on">'
        + '<div class="grid g-2">'
        + '<div class="card card-pad"><div class="card-title">入组与随访</div>'
        + descList([
          ['首发癌种',obj.cancer],
          ['观察起点','病理确诊 / 首治日期'],
          ['随访完整性','中位随访 '+(obj.fuM||14.2)+' 月，失访率 '+(obj.fuLoss||6.8)+'%'],
          ['关键时点',obj.points||'3 / 6 / 12 / 18 月'],
          ['结局事件','PFS、OS、复发转移、PRO']
        ],104)+'</div>'
        + '<div class="card card-pad"><div class="card-title">中西医变量覆盖</div>'
        + '<div style="display:flex;flex-wrap:wrap;gap:7px">'
        + ['证型序列','方剂/饮片','院内制剂','针灸','TNM','治疗线数','CEA/标志物','QLQ-C30','RECIST影像','名老中医经验'].map(function(t){return '<span class="tag tag-gray">'+t+'</span>';}).join('')
        + '</div><div class="soft-note mt12">'+icon('check-circle',15)+'<span>全部变量遵循 OMOP CDM 5.4 与中医六扩展域，跨队列 ID 可追溯。</span></div></div>'
        + '</div>' + subgroupCard(obj) + '</div>';

      var body = head
        + '<div class="d-tabs mt16"><div class="d-tab on" data-t="ov">队列概况</div>'
        + '<div class="d-tab" data-t="km">KM 生存分析</div>'
        + '<div class="d-tab" data-t="ex">导出记录</div></div>'
        + ovPane+kmPane+exPane;

      var footer = '<button class="btn btn-secondary" data-save>'+icon('download',14)+'另存为新版本</button>'
        + '<button class="btn btn-primary" data-apply>'+icon('send',14)+'申请数据导出</button>';

      var dr = openDrawer({title:obj.name,sub:obj.id+' · '+obj.cancer+' · n='+fmt(obj.n),body:body,footer:footer});
      $$('.d-tab',dr.el).forEach(function(t){
        t.addEventListener('click',function(){
          $$('.d-tab',dr.el).forEach(function(x){x.classList.remove('on');});
          t.classList.add('on');
          var k=t.getAttribute('data-t'), map={ov:'cPaneOv',km:'cPaneKm',ex:'cPaneEx'};
          Object.keys(map).forEach(function(key){ $('#'+map[key],dr.el).classList.toggle('on',key===k); });
        });
      });
      $('[data-save]',dr.el).addEventListener('click',function(){
        toast('已另存为队列草稿（演示）','success');
      });
      $('[data-apply]',dr.el).addEventListener('click',function(){
        dr.close(); exportModal(obj);
      });
    });
  }

  /* 导出申请弹窗：含合规校验 */
  function exportModal(cohort){
    var body = '<div class="field"><label>导出队列</label><input class="input" value="'+esc(cohort.name)+'" disabled></div>'
      + '<div class="grid g-2"><div class="field"><label>交付格式</label><select class="select" id="exFmt">'
      + ['OMOP CSV','SDTM','JSON','联邦统计（不出域）'].map(function(f){return '<option>'+f+'</option>';}).join('')+'</select></div>'
      + '<div class="field"><label>匿名化等级 k</label><select class="select" id="exK">'
      + ['k=5','k=6','k=7','k=8','k=9'].map(function(f){return '<option>'+f+'</option>';}).join('')+'</select></div></div>'
      + '<div class="field"><label>申请方 / 用途</label><input class="input" id="exUse" placeholder="如：恒瑞医药 RWE 研究"></div>'
      + '<ul class="checklist">'
      + '<li><input type="checkbox" checked>伦理批件已备案</li>'
      + '<li><input type="checkbox" checked>知情同意覆盖本次用途</li>'
      + '<li><input type="checkbox" id="ckOut">涉及数据出境（需安全评估）</li>'
      + '</ul>'
      + '<div class="soft-note">'+icon('shield-check',15)+'<span>提交后进入合规审查：数据交易委员会 + 伦理委员会双审，约 3 个工作日反馈。</span></div>';
    openModal({title:'申请数据导出',body:body,
      footer:'<button class="btn btn-secondary" data-close>取消</button><button class="btn btn-primary" id="exOk">提交合规审查</button>',
      onMount:function(m,close){
        $('#exOk',m).addEventListener('click',function(){
          var out=$('#ckOut',m).checked;
          close();
          toast(out?'出境类申请已提交，将触发安全评估':'导出申请已提交，等待合规审查','success');
        });
      }});
  }

  /* ============ 新建队列四步向导 ============ */
  function newCohortWizard(onCreated){
    var step = 1;
    var est = null;            /* 步骤2 实时估算结果 */
    var m = null, closeFn = null;

    /* 跨步骤状态：切换步骤时旧 pane 的 DOM 会被替换，所有取值统一存这里 */
    var state = {
      name:'', cancer:'肺癌', owner:'李和根', desc:'',
      stage:'', syn:'', therapy:'',
      points:'3 / 6 / 12 月',
      fuWay:{}, vars:{},
      loss:'8%', start:'病理确诊日',
      ethics:'',
      /* 亚组细分：none 不设 / tcm 中医中药 / wm 西医药 / both 中西医对照两组 */
      subMode:'none',
      tcm:{intervention:'', course:''},
      wm:{regimen:'', line:''}
    };

    var STEPS = [
      {n:1,t:'基本信息',ic:'clipboard-list'},
      {n:2,t:'入组条件',ic:'filter'},
      {n:3,t:'随访方案',ic:'calendar-heart'},
      {n:4,t:'伦理确认',ic:'shield-check'}
    ];

    function options(arr,sel){
      return arr.map(function(v){
        return '<option value="'+esc(v)+'"'+(v===sel?' selected':'')+'>'+esc(v)+'</option>';
      }).join('');
    }

    /* 多选 chips：选中状态从 state 映射读取 */
    function chipRow(arr,mapName){
      return arr.map(function(v){
        return '<button type="button" class="cb-chip'+(state[mapName][v]?' on':'')+'" data-v="'+esc(v)+'">'+esc(v)+'</button>';
      }).join('');
    }

    function stepBar(){
      return '<div class="wz-steps">' + STEPS.map(function(s,i){
        var cls = s.n===step?' on':s.n<step?' done':'';
        var inner = s.n<step
          ? icon('check',14)
          : '<b>'+s.n+'</b>';
        return '<div class="wz-step'+cls+'"><div class="wz-dot">'+inner+'</div>'
          + '<span class="wz-label">'+s.t+'</span></div>'
          + (i<STEPS.length-1?'<div class="wz-line'+(s.n<step?' on':'')+'"></div>':'');
      }).join('') + '</div>';
    }

    function pane1(){
      return '<div class="wz-pane">'
        + '<div class="field"><label>队列名称 <i>*</i></label>'
        + '<input class="input" id="wzName" value="'+esc(state.name)+'" placeholder="如：肺癌化疗后 癌因性疲乏 益气扶正队列">'
        + '<div class="f-hint">'+icon('microscope',12)+'建议命名口径：癌种 / 人群 + 干预或暴露 + 队列性质</div></div>'
        + '<div class="grid g-2">'
        + '<div class="field"><label>首发癌种 <i>*</i></label><select class="select" id="wzCancer">'
        + options(['肺癌','结直肠癌','胃癌','乳腺癌','肝癌','多癌种'],state.cancer) + '</select></div>'
        + '<div class="field"><label>队列负责人 <i>*</i></label><select class="select" id="wzOwner">'
        + options(['李和根','赵敏','王琳','周芸','陈智伟'],state.owner) + '</select></div>'
        + '</div>'
        + '<div class="field"><label>研究目的 / 队列说明</label>'
        + '<textarea class="textarea" id="wzDesc" rows="3" placeholder="如：评价益气扶正方案对化疗后癌因性疲乏的改善作用，支撑院内制剂人用经验研究">'+esc(state.desc)+'</textarea></div>'
        + '</div>';
    }

    /* 中医中药亚组细分卡片 */
    function tcmCard(){
      return '<div class="wz-subcard tcm" id="wzTcmCard">'
        + '<div class="wz-subhead"><span class="wz-subic tcm">'+icon('leaf',15)+'</span>'
        + '<div><div class="wz-subt">中医中药亚组</div>'
        + '<div class="wz-subs">按中医干预方式与疗程细分入组</div></div>'
        + '<span class="tag tag-green">A 组</span></div>'
        + '<div class="field"><label>干预方式（单选，可留空）</label><select class="select" id="wzTcmInt">'
        + '<option value="">不限中医干预</option>'
        + options(['肺岩宁','健脾方','益气养血方','名老中医经验方','针灸联合','中西医结合维持'],state.tcm.intervention)
        + '</select></div>'
        + '<div class="field"><label>疗程 / 干预周期（单选，可留空）</label><select class="select" id="wzTcmCourse">'
        + '<option value="">不限疗程</option>'
        + options(['≥ 1 月','≥ 3 月','≥ 6 月','≥ 12 月','全程维持治疗'],state.tcm.course)
        + '</select></div>'
        + '</div>';
    }

    /* 西医药亚组细分卡片 */
    function wmCard(){
      return '<div class="wz-subcard wm" id="wzWmCard">'
        + '<div class="wz-subhead"><span class="wz-subic wm">'+icon('pill',15)+'</span>'
        + '<div><div class="wz-subt">西医药亚组</div>'
        + '<div class="wz-subs">按西医治疗方案与治疗线数细分入组</div></div>'
        + '<span class="tag tag-blue">B 组</span></div>'
        + '<div class="field"><label>治疗方案（单选，可留空）</label><select class="select" id="wzWmReg">'
        + '<option value="">不限西医方案</option>'
        + options(['AP 化疗','mFOLFOX6','SOX','EGFR-TKI','介入治疗','内分泌治疗','免疫检查点抑制剂'],state.wm.regimen)
        + '</select></div>'
        + '<div class="field"><label>治疗线数（单选，可留空）</label><select class="select" id="wzWmLine">'
        + '<option value="">不限线数</option>'
        + options(['一线','二线','三线及以上','辅助/新辅助','维持治疗'],state.wm.line)
        + '</select></div>'
        + '</div>';
    }

    function pane2(){
      var subModes = [
        {v:'none', t:'不设亚组', ic:'users', d:'整体单一队列'},
        {v:'tcm',  t:'中医中药亚组', ic:'leaf', d:'按中医干预细分'},
        {v:'wm',   t:'西医药亚组', ic:'pill', d:'按西医方案细分'},
        {v:'both', t:'中西医对照两组', ic:'git-branch', d:'两组平行入组'}
      ];
      var modeBar = '<div class="field"><label>亚组细分</label><div class="wz-submodes" id="wzSubModes">'
        + subModes.map(function(s){
            return '<button type="button" class="wz-submode'+(state.subMode===s.v?' on':'')+'" data-v="'+s.v+'">'
              + '<span class="wz-sm-ic">'+icon(s.ic,16)+'</span>'
              + '<span class="wz-sm-t">'+s.t+'</span>'
              + '<span class="wz-sm-d">'+s.d+'</span></button>';
          }).join('')
        + '</div></div>';

      var subCards = '';
      if(state.subMode==='tcm') subCards = '<div class="wz-subcards single">'+tcmCard()+'</div>';
      else if(state.subMode==='wm') subCards = '<div class="wz-subcards single">'+wmCard()+'</div>';
      else if(state.subMode==='both') subCards = '<div class="wz-subcards">'+tcmCard()+wmCard()+'</div>';

      return '<div class="wz-pane">'
        + '<div class="wz-ctx">'+icon('flask-conical',14)+'<span>首发癌种：<b>'+esc(state.cancer)+'</b>（如需修改请返回上一步）</span></div>'
        + '<div class="grid g-2">'
        + '<div class="field"><label>分期（单选）</label><select class="select" id="wzStage">'
        + '<option value="">不限分期</option>'
        + options(['Ⅰ','Ⅱ','ⅢA','ⅢB','Ⅳ'],state.stage) + '</select></div>'
        + '<div class="field"><label>中医证型（单选）</label><select class="select" id="wzSyn">'
        + '<option value="">不限证型</option>'
        + options(['气阴两虚证','脾虚痰湿证','阴虚内热证','脾肾两虚证','痰瘀互结证','气血亏虚证'],state.syn)
        + '</select></div>'
        + '</div>'
        + '<div class="field"><label>通用治疗暴露（单选，可留空）</label><select class="select" id="wzTherapy">'
        + '<option value="">不限治疗暴露</option>'
        + options(['AP 化疗','mFOLFOX6','SOX','EGFR-TKI','介入治疗','内分泌治疗','肺岩宁','健脾方','益气养血方','名老中医经验方'],state.therapy)
        + '</select></div>'
        + '<div class="wz-subdivider"><span class="wz-subdl">亚组设计</span></div>'
        + modeBar
        + subCards
        + '<div class="card card-pad wz-est" id="wzEstBox">'
        + '<div class="wz-est-top"><span class="muted">按当前条件实时估算</span>'
        + '<button class="btn btn-ghost btn-sm" id="wzEstRun">'+icon('refresh-cw',13)+'重新估算</button></div>'
        + '<div id="wzEstBody"></div>'
        + '<div id="wzEstK" class="muted" style="font-size:12.5px">建议匿名等级 —</div>'
        + '<div id="wzEstStar" class="mt8"></div>'
        + '</div>'
        + '<div class="soft-note">'+icon('filter',14)
        + '<span>向导口径与下方「队列条件构建器」一致：亚组按各自干预口径分别估算，总量为各亚组合计；实际入组以数据治理后结果为准。</span></div>'
        + '</div>';
    }

    function pane3(){
      return '<div class="wz-pane">'
        + '<div class="grid g-2">'
        + '<div class="field"><label>随访时点</label><select class="select" id="wzPoints">'
        + options(['3 / 6 月','3 / 6 / 12 月','3 / 6 / 12 / 24 月','6 / 12 / 24 / 36 月'],state.points)
        + '</select></div>'
        + '<div class="field"><label>随访方式（可多选）</label><div class="cb-row" id="wzFuWay">'
        + chipRow(['医护门诊','App 自报','量表评定','穿戴/检验'],'fuWay')
        + '</div></div>'
        + '</div>'
        + '<div class="field"><label>核心采集变量（可多选）</label><div class="cb-row" id="wzVars">'
        + chipRow(['证候积分','QLQ-C30','CEA/标志物','RECIST影像','体重/营养','方药时点','可穿戴体征'],'vars')
        + '</div></div>'
        + '<div class="grid g-2">'
        + '<div class="field"><label>目标失访率上限</label><select class="select" id="wzLoss">'
        + ['5%','8%','10%','15%'].map(function(v){
            return '<option value="'+v+'"'+(v===state.loss?' selected':'')+'>≤ '+v+'</option>';
          }).join('') + '</select></div>'
        + '<div class="field"><label>观察起点</label><select class="select" id="wzStart">'
        + options(['病理确诊日','首治日期','入组登记日'],state.start) + '</select></div>'
        + '</div></div>';
    }

    function pane4(){
      return '<div class="wz-pane">'
        + '<div id="wzSummary" class="wz-summary"></div>'
        + '<div class="field"><label>伦理批件号 <i>*</i></label>'
        + '<input class="input" id="wzEthics" value="'+esc(state.ethics)+'" placeholder="如：2026LCSY058">'
        + '<div class="f-hint">'+icon('shield-check',12)+'队列数据对外开放前须完成伦理委员会备案</div></div>'
        + '<div class="wz-consent-box">'
        + '<label class="wz-check"><input type="checkbox" id="wzCkConsent">'
        + '<span>已确认入组患者知情同意覆盖本队列用途</span></label>'
        + '<label class="wz-check"><input type="checkbox" id="wzCkOMOP">'
        + '<span>队列变量遵循 OMOP CDM 5.4 与中医六扩展域，ID 全程可追溯</span></label>'
        + '<label class="wz-check"><input type="checkbox" id="wzCkLaw">'
        + '<span>已知悉《个人信息保护法》《数据安全法》及医疗数据出境要求</span></label>'
        + '</div>'
        + '<div class="soft-note">'+icon('scale',14)
        + '<span>提交后队列以「登记中」状态进入列表；样本量与治理达标后可申请转为「进行中 / 正常」并对外服务。</span></div>'
        + '</div>';
    }

    function footerHtml(){
      return '<button class="btn btn-secondary" data-close>取消</button>'
        + (step>1?'<button class="btn btn-secondary" id="wzPrev">'+icon('chevron-left',14)+'上一步</button>':'')
        + (step<4
          ? '<button class="btn btn-primary" id="wzNext">下一步'+icon('chevron-right',14)+'</button>'
          : '<button class="btn btn-primary" id="wzSubmit">'+icon('check-circle',14)+'提交创建队列</button>');
    }

    function render(){
      var body = stepBar()
        + '<div id="wzBody">' + (step===1?pane1():step===2?pane2():step===3?pane3():pane4()) + '</div>';
      if(m){
        $('.modal-body',m).innerHTML = body;
        $('.modal-foot',m).innerHTML = footerHtml();
        bindAll();
      }
    }

    function cond(){
      return {
        cancer: state.cancer,
        stage: state.stage,
        syndrome: state.syn,
        therapy: state.therapy,
        followup: []
      };
    }

    function runEstimate(){
      API.estimateCohort(cond()).then(function(base){
        var mode = state.subMode;
        var tcmN = 0, wmN = 0, total = base.n;

        if(mode==='tcm'){
          var tf = 0.62 * (state.tcm.intervention?0.75:1) * (state.tcm.course?0.85:1);
          tcmN = Math.round(base.n*tf);
          total = tcmN;
        }else if(mode==='wm'){
          var wf = 0.7 * (state.wm.regimen?0.7:1) * (state.wm.line?0.8:1);
          wmN = Math.round(base.n*wf);
          total = wmN;
        }else if(mode==='both'){
          tcmN = Math.round(base.n*0.58*(state.tcm.intervention?0.75:1)*(state.tcm.course?0.85:1));
          wmN  = Math.round(base.n*0.64*(state.wm.regimen?0.7:1)*(state.wm.line?0.8:1));
          total = tcmN + wmN;
        }

        est = {n:total, k:base.k, mode:mode, tcmN:tcmN, wmN:wmN};

        var bodyEl=$('#wzEstBody'), kEl=$('#wzEstK'), sEl=$('#wzEstStar');
        if(!bodyEl) return;

        if(mode==='both'){
          bodyEl.innerHTML =
            '<div class="wz-arms">'
            + '<div class="wz-arm tcm"><span class="wz-arm-k">'+icon('leaf',13)+'中医 A 组</span>'
            + '<b>'+fmt(tcmN)+'</b><span class="wz-arm-u">例</span></div>'
            + '<div class="wz-arm wm"><span class="wz-arm-k">'+icon('pill',13)+'西药 B 组</span>'
            + '<b>'+fmt(wmN)+'</b><span class="wz-arm-u">例</span></div>'
            + '</div>'
            + '<div class="wz-total"><span class="muted">合计预估</span>'
            + '<span><b>'+fmt(total)+'</b> 例</span></div>';
        }else{
          var label = mode==='tcm' ? (icon('leaf',13)+'中医中药亚组')
                    : mode==='wm'  ? (icon('pill',13)+'西医药亚组')
                    : '预估样本量';
          bodyEl.innerHTML = '<div class="wz-est-n"><span class="wz-est-l">'+label+'</span>'
            + '<span id="wzEstN">'+fmt(total)+'</span><span class="wz-est-u"> 例</span></div>';
        }

        kEl.textContent = '建议匿名等级 k='+base.k+'（脱敏后可开放字段随 k 升高而增多）';

        var notes = [];
        notes.push(total>=50
          ? '<div class="tag tag-green tag-dot">总样本量 ≥ 50，满足北极星最低门槛</div>'
          : '<div class="tag tag-red tag-dot">总样本量不足 50，建议放宽条件或联邦扩充</div>');
        if(mode==='both'){
          var minArm = Math.min(tcmN,wmN);
          if(minArm<25){
            notes.push('<div class="tag tag-amber tag-dot">较小亚组仅 '+fmt(minArm)+' 例（< 25），组间比较检验效能不足，建议按 1:1 配比扩充</div>');
          }else{
            notes.push('<div class="tag tag-blue tag-dot">两亚组均 ≥ 25 例，可支持中西医对照比较分析</div>');
          }
        }
        sEl.innerHTML = notes.join('');
      });
    }

    function validateStep(){
      if(step===1){
        var name=$('#wzName').value.trim();
        if(!name){ toast('请填写队列名称','error'); return false; }
        if(!$('#wzCancer').value){ toast('请选择首发癌种','error'); return false; }
        if(!$('#wzOwner').value){ toast('请选择队列负责人','error'); return false; }
      }
      if(step===2){
        if(!est){ toast('请先估算入组样本量','error'); return false; }
      }
      if(step===4){
        if(!$('#wzEthics').value.trim()){ toast('请填写伦理批件号','error'); return false; }
        if(!$('#wzCkConsent').checked){ toast('请确认知情同意覆盖情况','error'); return false; }
        if(!$('#wzCkOMOP').checked){ toast('请确认数据标准合规声明','error'); return false; }
        if(!$('#wzCkLaw').checked){ toast('请确认法律法规知悉声明','error'); return false; }
      }
      return true;
    }

    function selectedArr(mapName){
      return Object.keys(state[mapName]).filter(function(k){return state[mapName][k];});
    }

    function subSummaryRows(){
      var rows = [];
      if(state.subMode==='tcm'){
        rows.push(['亚组设计','中医中药亚组（单组）']);
        rows.push(['中医入组条件','干预 '+(state.tcm.intervention||'不限')+'；疗程 '+(state.tcm.course||'不限')]);
      }else if(state.subMode==='wm'){
        rows.push(['亚组设计','西医药亚组（单组）']);
        rows.push(['西药入组条件','方案 '+(state.wm.regimen||'不限')+'；治疗线数 '+(state.wm.line||'不限')]);
      }else if(state.subMode==='both'){
        rows.push(['亚组设计','中西医对照两组（A / B 平行入组）']);
        rows.push(['中医 A 组条件','干预 '+(state.tcm.intervention||'不限')+'；疗程 '+(state.tcm.course||'不限')]);
        rows.push(['西药 B 组条件','方案 '+(state.wm.regimen||'不限')+'；治疗线数 '+(state.wm.line||'不限')]);
      }
      return rows;
    }

    function fillSummary(){
      var box=$('#wzSummary');
      if(!box) return;
      var ways=selectedArr('fuWay');
      var vars=selectedArr('vars');

      var nText = est
        ? (fmt(est.n)+' 例（建议 k='+est.k+'）')
        : '—';
      if(est && est.mode==='both'){
        nText = fmt(est.n)+' 例 ＝ 中医 A 组 '+fmt(est.tcmN)+' ＋ 西药 B 组 '+fmt(est.wmN)+'（建议 k='+est.k+'）';
      }

      var rows = [
        ['队列名称', state.name],
        ['负责人 / 癌种', state.owner+' · '+state.cancer],
        ['入组口径', '分期 '+(state.stage||'不限')+' · 证型 '+(state.syn||'不限')+' · 暴露 '+(state.therapy||'不限')]
      ]
      .concat(subSummaryRows())
      .concat([
        ['预估样本量', nText],
        ['随访方案', state.points+'；'+(ways.length?ways.join('、'):'默认门诊')],
        ['采集变量', vars.length?vars.join('、'):'标准变量集'],
        ['失访控制', '上限 '+state.loss+'；观察起点：'+state.start],
        ['伦理批件', state.ethics]
      ]);
      box.innerHTML = rows.map(function(r){
        return '<div class="wz-sum-row"><span class="wz-sum-k">'+r[0]+'</span>'
          + '<span class="wz-sum-v">'+esc(r[1])+'</span></div>';
      }).join('');
    }

    function submit(){
      API.createCohort({
        name: state.name,
        cancer: state.cancer,
        owner: state.owner,
        description: state.desc,
        n: est.n,
        k: est.k,
        qualified: est.n>=50,
        points: state.points,
        fuLoss: parseInt(state.loss,10)||8,
        subMode: state.subMode,
        subGroups: state.subMode==='both'
          ? [
              {key:'tcm',label:'中医中药 A 组',n:est.tcmN,
                intervention:state.tcm.intervention,course:state.tcm.course},
              {key:'wm',label:'西医药 B 组',n:est.wmN,
                regimen:state.wm.regimen,line:state.wm.line}
            ]
          : (state.subMode==='tcm'
              ? [{key:'tcm',label:'中医中药亚组',n:est.tcmN,
                  intervention:state.tcm.intervention,course:state.tcm.course}]
              : state.subMode==='wm'
                ? [{key:'wm',label:'西医药亚组',n:est.wmN,
                    regimen:state.wm.regimen,line:state.wm.line}]
                : [])
      }).then(function(row){
        closeFn();
        toast('队列 '+row.id+' 已创建，进入登记中','success');
        if(onCreated) onCreated(row);
      });
    }

    function bindAll(){
      /* 步骤1：文本同步到 state */
      var nameEl=$('#wzName',m);
      if(nameEl) nameEl.addEventListener('input',function(){ state.name=nameEl.value; });
      var descEl=$('#wzDesc',m);
      if(descEl) descEl.addEventListener('input',function(){ state.desc=descEl.value; });
      var canEl=$('#wzCancer',m);
      if(canEl) canEl.addEventListener('change',function(){ state.cancer=canEl.value; });
      var ownEl=$('#wzOwner',m);
      if(ownEl) ownEl.addEventListener('change',function(){ state.owner=ownEl.value; });

      /* 步骤2：条件同步并实时估算 */
      var stageEl=$('#wzStage',m);
      if(stageEl) stageEl.addEventListener('change',function(){ state.stage=stageEl.value; runEstimate(); });
      var synEl=$('#wzSyn',m);
      if(synEl) synEl.addEventListener('change',function(){ state.syn=synEl.value; runEstimate(); });
      var thEl=$('#wzTherapy',m);
      if(thEl) thEl.addEventListener('change',function(){ state.therapy=thEl.value; runEstimate(); });
      var runBtn=$('#wzEstRun',m);
      if(runBtn) runBtn.addEventListener('click',runEstimate);

      /* 亚组模式切换：更新 state 并重渲染入组条件步骤（保留已填亚组字段） */
      $$('#wzSubModes .wz-submode',m).forEach(function(b){
        b.addEventListener('click',function(){
          var v=b.getAttribute('data-v');
          if(state.subMode===v) return;
          state.subMode=v;
          render();
          runEstimate();
        });
      });
      /* 亚组细分字段：回写 state 并重新估算（不重渲染，避免下拉跳动） */
      var tcmIntEl=$('#wzTcmInt',m);
      if(tcmIntEl) tcmIntEl.addEventListener('change',function(){ state.tcm.intervention=tcmIntEl.value; runEstimate(); });
      var tcmCourseEl=$('#wzTcmCourse',m);
      if(tcmCourseEl) tcmCourseEl.addEventListener('change',function(){ state.tcm.course=tcmCourseEl.value; runEstimate(); });
      var wmRegEl=$('#wzWmReg',m);
      if(wmRegEl) wmRegEl.addEventListener('change',function(){ state.wm.regimen=wmRegEl.value; runEstimate(); });
      var wmLineEl=$('#wzWmLine',m);
      if(wmLineEl) wmLineEl.addEventListener('change',function(){ state.wm.line=wmLineEl.value; runEstimate(); });

      /* 步骤3：chips 与下拉 */
      $$('#wzFuWay .cb-chip, #wzVars .cb-chip',m).forEach(function(ch){
        ch.addEventListener('click',function(){
          var box = ch.parentNode.id==='wzFuWay' ? 'fuWay':'vars';
          var v=ch.getAttribute('data-v');
          state[box][v]=!state[box][v];
          ch.classList.toggle('on');
        });
      });
      var ptsEl=$('#wzPoints',m);
      if(ptsEl) ptsEl.addEventListener('change',function(){ state.points=ptsEl.value; });
      var lossEl=$('#wzLoss',m);
      if(lossEl) lossEl.addEventListener('change',function(){ state.loss=lossEl.value; });
      var startEl=$('#wzStart',m);
      if(startEl) startEl.addEventListener('change',function(){ state.start=startEl.value; });

      /* 步骤4：伦理号 */
      var ethEl=$('#wzEthics',m);
      if(ethEl) ethEl.addEventListener('input',function(){ state.ethics=ethEl.value; });

      /* 导航 */
      var prev=$('#wzPrev',m);
      if(prev) prev.addEventListener('click',function(){ step--; render(); });
      var next=$('#wzNext',m);
      if(next) next.addEventListener('click',function(){
        if(!validateStep()) return;
        step++;
        render();
        if(step===2) runEstimate();
        if(step===4) fillSummary();
      });
      var sub=$('#wzSubmit',m);
      if(sub) sub.addEventListener('click',function(){
        if(!validateStep()) return;
        submit();
      });
    }

    openModal({title:'新建科研队列',large:true,body:stepBar()+pane1(),footer:footerHtml(),onMount:function(el,close){
      closeFn=close; m=el;
      bindAll();
    }});
  }

  /* 条件构建器 */
  function builderCard(opts){
    function optRow(label,id,arr,multi){
      return '<div class="field"><label>'+label+'</label><div class="cb-row" id="'+id+'">'
        + arr.map(function(v,i){
          return '<button type="button" class="cb-chip'+(multi&&i<0?' on':'')+'" data-v="'+esc(v)+'">'+esc(v)+'</button>';
        }).join('')+'</div></div>';
    }
    var card = '<div class="card card-pad" id="builderCard"><div class="card-head"><div>'
      + '<div class="card-title">队列条件构建器</div>'
      + '<div class="card-sub">点击标签组合纳入条件，右侧实时估算样本量</div></div>'
      + '<button class="btn btn-ghost btn-sm" id="cbReset">'+icon('refresh-cw',13)+'重置</button></div>'
      + '<div class="grid g-21">'
      + '<div>'
      + optRow('癌种','cbCancer',opts.cancer)
      + optRow('分期','cbStage',opts.stage,true)
      + optRow('中医证型','cbSyn',opts.syndrome,true)
      + optRow('治疗暴露','cbTherapy',opts.therapy,true)
      + '</div><div>'
      + optRow('标志物 / 分子','cbMarker',opts.marker,true)
      + optRow('随访与量表','cbFu',opts.followup,true)
      + '<div class="card card-pad" style="background:var(--surface-2);border-style:dashed" id="estBox">'
      + '<div class="muted" style="font-size:12.5px">预估纳入样本量</div>'
      + '<div style="font-size:34px;font-weight:650;color:var(--primary-dk);margin:2px 0"><span id="estN">—</span><span style="font-size:14px;font-weight:400;color:var(--ink-3)"> 例</span></div>'
      + '<div id="estK" class="muted" style="font-size:12.5px;margin-bottom:10px">建议匿名等级 —</div>'
      + '<div id="estStar"></div>'
      + '<button class="btn btn-primary btn-sm" style="width:100%" id="cbSave">'+icon('plus',14)+'保存为我的队列</button>'
      + '</div></div></div></div>';
    return card;
  }

  function readChips(root,id){
    return $$('#'+id+' .cb-chip.on',root).map(function(b){return b.getAttribute('data-v');});
  }
  function firstChip(root,id){
    var b=$('#'+id+' .cb-chip.on',root); return b?b.getAttribute('data-v'):'';
  }

  function paint(root){
    Promise.all([API.listCohorts(),API.getCohortOptions(),API.listExports()]).then(function(res){
      var list=res[0], opts=res[1], allEx=res[2];
      var totalN=list.reduce(function(a,c){return a+c.n;},0);
      var qualified=list.filter(function(c){return c.qualified;}).length;
      var newThisYear=list.filter(function(c){return String(c.created).slice(0,4)==='2026';}).length;
      var reviewing=allEx.filter(function(e){return e.status==='合规审查中';}).length;

      var kpiHtml = '<div class="grid g-4">'
        + '<div class="card kpi"><div class="kpi-top">队列总数'+icon('flask-conical',14)+'</div><div class="kpi-value">'+list.length+'<span class="kpi-unit">个</span></div><div class="kpi-delta" style="color:var(--green)">'+icon('arrow-up-right',13)+'今年新增 '+newThisYear+' 个</div></div>'
        + '<div class="card kpi"><div class="kpi-top">累计样本规模'+icon('users',14)+'</div><div class="kpi-value">'+wan(totalN)+'<span class="kpi-unit">万例</span></div><div class="kpi-delta muted">去重后口径</div></div>'
        + '<div class="card kpi"><div class="kpi-top">达标可对外队列'+icon('check-circle',14)+'</div><div class="kpi-value">'+qualified+'<span class="kpi-unit">个</span></div><div class="kpi-delta" style="color:var(--green)">'+icon('trending-up',13)+'北极星 50+ 推进中</div></div>'
        + '<div class="card kpi"><div class="kpi-top">累计交付次数'+icon('send',14)+'</div><div class="kpi-value">'+list.reduce(function(a,c){return a+c.exports;},0)+'<span class="kpi-unit">次</span></div><div class="kpi-delta" style="color:var(--amber)">'+reviewing+' 单审查中</div></div>'
        + '</div>';

      var listCard = tableCard({
        rows:list,size:8,clickRow:true,emptyText:'暂无队列',
        columns:[
          {title:'队列',render:function(c){return '<div class="cell-main">'+esc(c.name)+'</div><div class="cell-sub">'+esc(c.id)+' · '+esc(c.created)+'</div>';}},
          {title:'癌种',render:function(c){return tag(c.cancer,'blue');}},
          {title:'规模',render:function(c){return fmt(c.n)+' 例';}},
          {title:'匿名等级',render:function(c){return 'k = '+esc(c.k);}},
          {title:'负责人',render:function(c){return esc(c.owner);}},
          {title:'交付',render:function(c){return c.exports+' 次';}},
          {title:'状态',render:function(c){return statusPill(c.status);}},
          {title:'操作',render:function(c){return '<div class="ops"><button class="op-link" data-open="'+esc(c.id)+'">详情</button><button class="op-link" data-apply="'+esc(c.id)+'">导出</button></div>';}}
        ],
        onRowClick:function(id){ openCohort(list.filter(function(c){return c.id===id;})[0]); }
      });

      root.innerHTML = pageHead('科研队列','可视化队列构建、样本量估算、生存分析与合规导出（北极星：年度可对外队列 50+）',
          '<button class="btn btn-secondary btn-sm" id="coFu">'+icon('calendar-heart',14)+'随访补全</button>'
          + '<button class="btn btn-primary btn-sm" id="coNew">'+icon('plus',14)+'新建队列</button>')
        + kpiHtml
        + '<div class="mt16" id="coListHolder"></div>'
        + '<div class="section-t mt24">队列构建工作台</div>'
        + builderCard(opts);
      $('#coListHolder',root).appendChild(listCard);

      /* ---- 构建器交互 ---- */
      function runEstimate(){
        var cond={
          cancer:firstChip(root,'cbCancer'),
          stage:firstChip(root,'cbStage'),
          syndrome:firstChip(root,'cbSyn'),
          therapy:firstChip(root,'cbTherapy'),
          followup:readChips(root,'cbFu')
        };
        API.estimateCohort(cond).then(function(r){
          $('#estN',root).textContent=fmt(r.n);
          $('#estK',root).textContent='建议匿名等级 k='+r.k+'（脱敏后可开放字段随 k 升高而增多）';
          var okQ = r.n>=50;
          $('#estStar',root).innerHTML = okQ
            ? '<div class="tag tag-green tag-dot">样本量 ≥ 50，满足北极星最低门槛</div>'
            : '<div class="tag tag-red tag-dot">样本量不足 50，建议放宽条件或联邦扩充</div>';
        });
      }
      $$('.cb-chip',root).forEach(function(ch){
        ch.addEventListener('click',function(){ ch.classList.toggle('on'); runEstimate(); });
      });
      $('#cbReset',root).addEventListener('click',function(){
        $$('.cb-chip.on',root).forEach(function(ch){ch.classList.remove('on');});
        $('#estN',root).textContent='—';
        $('#estK',root).textContent='建议匿名等级 —';
        $('#estStar',root).innerHTML='';
      });
      $('#cbSave',root).addEventListener('click',function(){
        var n=$('#estN',root).textContent;
        if(n==='—'){ toast('请先选择至少一个条件','error'); return; }
        toast('队列草稿已保存（n='+n+'），进入治理中状态','success');
      });

      /* ---- 列表与页头 ---- */
      $$('[data-open]',root).forEach(function(b){
        b.addEventListener('click',function(e){
          e.stopPropagation();
          openCohort(list.filter(function(c){return c.id===b.getAttribute('data-open');})[0]);
        });
      });
      $$('[data-apply]',root).forEach(function(b){
        b.addEventListener('click',function(e){
          e.stopPropagation();
          exportModal(list.filter(function(c){return c.id===b.getAttribute('data-apply');})[0]);
        });
      });
      $('#coNew',root).addEventListener('click',function(){
        newCohortWizard(function(){ paint(root); });
      });
      $('#coFu',root).addEventListener('click',function(){ go('followup'); });

      /* 默认选中肺癌，给出首屏估算 */
      var first=$('#cbCancer .cb-chip',root);
      if(first){ first.classList.add('on'); runEstimate(); }
    });
  }

  function mount(root){ paint(root); }

  return {mount:mount, openCohort:openCohort};
})();
