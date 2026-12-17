$tmpDir = "d:\d\solo\ai-anget截图\tmp"
$js = @'
var textarea1 = document.querySelector('textarea[placeholder*="SAP"]');
if(!textarea1) textarea1 = document.querySelectorAll('textarea')[0];
textarea1.value = '## 1. Title and Investigator\nStudy: HKC vs SOC on renal function in DN. Sponsor: MedAg. Protocol: DN-2025-HKC-001. PI: Dr. XXX. Version: 1.0 (2025-01-15).\n## 2. Objectives\nPrimary: Compare change rate of BUN at 24w (HKC vs SOC). Secondary: eGFR change, UACR reduction, IL-6, TNF-A, AEs, treatment compliance.\n## 3. Study Design\nRCT, multicenter, double-blind, placebo-controlled. 4 sites. 24 months total, 24 weeks core treatment.\n## 4. Population\nInclusion: T2DM, DN stage 1-2, UACR>30, 18-75y, HbA1c 7-10%. Exclusion: eGFR<30, dialysis, prior HKC, pregnant.\n## 5. Randomization and Blinding\n1:1, block randomization. Subjects, investigators, statisticians blinded to treatment.\n## 6. Visits and Assessments\nVisits: baseline, w2, w4, w8, w12, w24. Assessments: vital signs, lab, AEs, concomitant meds.\n## 7. Endpoint Definitions\nPrimary: change rate BUN = (BUN_24w-BUN_baseline)/BUN_baseline. Secondary: eGFR slope, UACR ratio. AEs: MedDRA 24.0 coding.\n## 8. Statistical Methods\nITT set. Mixed effect model for repeated measures. Cox for time-to-event. Sensitivity: per-protocol set.\n## 9. Data Quality and Monitoring\nCentral monitoring, CRA on-site every 3 months, DMC semi-annually, eCRF validation rate >95%.\n';
["input","change","blur"].forEach(function(n){textarea1.dispatchEvent(new Event(n,{bubbles:true}))});

var textarea2 = document.querySelectorAll('textarea')[1];
textarea2.value = JSON.stringify({
  demographics: {n: 120, age: [58,61,65,68,72], female_pct: 48, bmi_mean: 28.7, hba1c_mean: 8.4},
  visits: {
    months: [0,1,2,3,4,5,6],
    recruitment: [20,38,57,72,91,105,120],
    retention:   [20,38,57,72,91,105,118]
  },
  endpoints: {
    primary: {weeks: [0,2,4,8,12,24], HKC_BUN_pct: [0,-2.1,-4.6,-8.3,-11.2,-14.5], SOC_BUN_pct: [0,-0.4,-1.1,-2.3,-3.2,-4.1]},
    safety: {SAE_by_system: {infection: 4, GI: 9, renal: 3, cardio: 5, other: 2}},
    budget_by_quarter: {"Q1": 32, "Q2": 58, "Q3": 74, "Q4": 61},
    AE_distribution: {"Nausea":11,"Vomiting":4,"Diarrhea":6,"Headache":5,"UpperResp":7,"RenalWorsening":3,"Other":8}
  }
});
["input","change","blur"].forEach(function(n){textarea2.dispatchEvent(new Event(n,{bubbles:true}))});
JSON.stringify({sap_len: textarea1.value.length, data_len: textarea2.value.length});
'@

[System.IO.File]::WriteAllText((Join-Path $tmpDir "fillcsr_b64.txt"), [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($js)))
$b64 = [System.IO.File]::ReadAllText((Join-Path $tmpDir "fillcsr_b64.txt"))
agent-browser eval -b $b64
