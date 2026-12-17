/* ============ 模拟 API 层（Promise + 延迟，视图只通过 API 取数） ============ */
var API = (function(){
  function delay(ms){ return new Promise(function(r){ setTimeout(r, ms||120); }); }
  function ok(data){ return delay(80+Math.random()*140).then(function(){ return JSON.parse(JSON.stringify(data)); }); }

  return {
    /* 患者 */
    listPatients: function(f){
      return ok(MOCK.patients.filter(function(p){
        if(f && f.kw){ var k=f.kw.toLowerCase(); if(!(p.id.toLowerCase().indexOf(k)>=0||p.name.indexOf(f.kw)>=0)) return false; }
        if(f && f.cancer && f.cancer!=='全部' && p.cancer!==f.cancer) return false;
        if(f && f.status && f.status!=='全部' && p.status!==f.status) return false;
        if(f && f.syn && f.syn!=='全部' && p.syn!==f.syn) return false;
        return true;
      }));
    },
    getPatient: function(id){ return ok(MOCK.patients.filter(function(p){return p.id===id;})[0]); },
    getTimeline: function(id){ return ok(MOCK.timelines[id]||[]); },
    getMeasures: function(id){ return ok(MOCK.measures[id]||null); },
    getPatientFollowups: function(pid){ return ok(MOCK.followups.filter(function(f){return f.pid===pid;})); },
    getPatientWarnings: function(pid){ return ok(MOCK.fuWarnings.filter(function(w){return w.pid===pid;})); },
    getPatientCohorts: function(pid){
      var rel = MOCK.patientCohorts[pid] || [];
      var data = rel.map(function(r){
        var c = MOCK.cohorts.filter(function(x){return x.id===r.cohort;})[0];
        var exps = MOCK.exports.filter(function(e){return e.cohort===r.cohort;});
        return {
          cohort: r.cohort, joined: r.joined, status: r.status, note: r.note,
          cohortName: c ? c.name : r.cohort, cancer: c ? c.cancer : '', owner: c ? c.owner : '',
          cohortStatus: c ? c.status : '', k: c ? c.k : null, exports: exps.length
        };
      });
      return ok(data);
    },
    getPatientConsent: function(pid, consentId){
      var c = (MOCK.consents||[]).filter(function(x){return x.id===consentId;})[0] || null;
      return ok(c);
    },
    getPatientProfile: function(patient){
      return ok(MOCK.getPatientProfile ? MOCK.getPatientProfile(patient) : null);
    },

    /* 随访 */
    listFollowups: function(status){ return ok(status&&status!=='全部'?MOCK.followups.filter(function(f){return f.status===status;}):MOCK.followups); },
    listWarnings: function(){ return ok(MOCK.fuWarnings); },
    getFuAdherence: function(){ return ok(MOCK.fuAdherence); },

    /* 队列 */
    listCohorts: function(){ return ok(MOCK.cohorts); },
    getCohortOptions: function(){ return ok(MOCK.cohortOptions); },
    listExports: function(){ return ok(MOCK.exports); },
    getKm: function(){ return ok(MOCK.kmData); },
    getKmByCohort: function(id){ return ok(MOCK.kmByCohort && MOCK.kmByCohort[id] ? MOCK.kmByCohort[id] : MOCK.kmData); },
    estimateCohort: function(cond){
      /* 模拟条件计数：基础规模按条件随机联动，始终为整数且自洽 */
      var n = 120;
      if(cond.cancer) n = {肺癌:8620,结直肠癌:5240,胃癌:3460,乳腺癌:1840,肝癌:1272}[cond.cancer]||1200;
      if(cond.stage) n = Math.round(n*0.32);
      if(cond.syndrome) n = Math.round(n*0.55);
      if(cond.therapy) n = Math.round(n*0.7);
      if(cond.followup && cond.followup.length) n = Math.round(n*0.82);
      return ok({n:Math.max(0,n), k: Math.max(5, Math.min(9, Math.round(n/400)+5))});
    },
    createCohort: function(data){
      /* 模拟队列落库：ID 按现有最大编号顺延，写入内存 MOCK，列表立即可见 */
      var maxN = MOCK.cohorts.reduce(function(a,c){
        var m = /^C-(\d+)$/.exec(c.id); return Math.max(a, m?+m[1]:0);
      },0);
      var id = 'C-'+String(maxN+1).padStart(3,'0');
      var row = {
        id: id,
        name: data.name,
        n: data.n,
        cancer: data.cancer,
        owner: data.owner,
        status: data.status || '登记中',
        created: data.created || '2026-09-21',
        exports: 0,
        k: data.k,
        qualified: !!data.qualified,
        fuM: data.fuM || 0,
        fuLoss: data.fuLoss != null ? data.fuLoss : 5,
        points: data.points || '3 / 6 / 12 月',
          description: data.description || '', isNew: true,
          subMode: data.subMode || 'none',
          subGroups: data.subGroups || []
        };
      MOCK.cohorts.unshift(row);
      return ok(row);
    },

    /* 制剂 */
    listPreps: function(){ return ok(MOCK.preps); },
    listExperts: function(){ return ok(MOCK.experts); },
    listRwePackages: function(){ return ok(MOCK.rwePackages); },

    /* 元数据 */
    listDomains: function(){ return ok(MOCK.tcmDomains); },
    listDataElements: function(kw){
      return ok(kw?MOCK.dataElements.filter(function(d){return d.name.indexOf(kw)>=0||d.code.toLowerCase().indexOf(kw.toLowerCase())>=0;}):MOCK.dataElements);
    },
    listMappings: function(){ return ok(MOCK.termMappings); },
    listMdr: function(){ return ok(MOCK.mdr); },

    /* 资产 */
    listAssets: function(type){ return ok(type&&type!=='全部'?MOCK.assets.filter(function(a){return a.type===type;}):MOCK.assets); },
    getAssetStats: function(){ return ok(MOCK.assetStats); },
    getLineage: function(){ return ok(MOCK.lineage); },

    /* 工厂 */
    listJobs: function(){ return ok(MOCK.pipelineTasks); },
    listRuleDims: function(){ return ok(MOCK.ruleDims); },
    listNlp: function(){ return ok(MOCK.nlpTasks); },
    getQualityTrend: function(){ return ok(MOCK.qualityTrend); },

    /* 交易 */
    listListings: function(){ return ok(MOCK.listings); },
    listOrders: function(){ return ok(MOCK.orders); },
    getTradeStats: function(){ return ok(MOCK.tradeStats); },
    listShare: function(){ return ok(MOCK.revenueShare); },
    listSandbox: function(){ return ok(MOCK.sandboxSessions); },

    /* 治理 */
    getQualityKpis: function(){ return ok(MOCK.qualityKpis); },
    listDeident: function(){ return ok(MOCK.deidentBatches); },
    listRbac: function(){ return ok(MOCK.rbac); },
    listAudit: function(){ return ok(MOCK.auditLogs); },
    listConsents: function(){ return ok(MOCK.consents); },

    /* 合规 */
    listCerts: function(){ return ok(MOCK.certifications); },
    listLaw: function(){ return ok(MOCK.lawMatrix); },
    listStages: function(){ return ok(MOCK.sixStages); },
    listRisks: function(){ return ok(MOCK.risks); },
    listReviews: function(){ return ok(MOCK.annualReview); },

    /* 驾驶舱/通知 */
    getDashboard: function(){ return ok(MOCK.dashboard); },
    getClinician: function(){ return ok(MOCK.clinician); },
    getNotifications: function(){ return ok(MOCK.notifications); },
    getNodes: function(){ return ok(MOCK.nodes); },

    /* 中医知识引擎：诊-证-治-法 */
    getTcmPathSteps: function(){ return ok(MOCK.tcmPathSteps); },
    getTcmDataElements7: function(){ return ok(MOCK.tcmDataElements7); },
    getKnowledgeGraph: function(){ return ok(MOCK.knowledgeGraph); },
    getPhenotypeMethod: function(){ return ok(MOCK.phenotypeMethod); },
    getPhenotypeModules: function(){ return ok(MOCK.phenotypeModules); },
    getPhenotypeEdges: function(){ return ok(MOCK.phenotypeEdges); },
    getPhenotypeSim: function(){ return ok(MOCK.phenotypeSim); },
    getStandardBases: function(){ return ok(MOCK.standardBases); },
    getDiseaseNameMap: function(){ return ok(MOCK.diseaseNameMap); },
    getGastricCase: function(){ return ok(MOCK.gastricCase); },
    getExpertHeritage: function(){ return ok(MOCK.expertHeritage); }
  };
})();
