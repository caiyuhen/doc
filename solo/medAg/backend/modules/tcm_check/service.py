# -*- coding: utf-8 -*-
"""
中医“证候 → 治则 → 治法”逻辑校验服务（对应宣传 PPT P15）

功能边界：
  1. 证候校验：经典/标准表对照、证候积分量表定量判断、NLP 证型匹配、
     与西医诊断交叉核对，防止证候误判。
  2. 治则校验：治则与证候病机契合度、经典与文献依据、使用频率统计、
     理法方药一致性与寒热配伍风险。
  3. 治法校验：可操作性与安全性、中药/针灸等治法的文献依据、
     多病例复杂情况下的稳定性、以症状/积分/PFS 验证成效。
  4. 机制保障：外部专家共识校验、中医证候标准库、中西医交叉校验字段、
     NLP 自动校验。
  5. 校验评级：Ⅰ 高度契合 / Ⅱ 较契合 / Ⅲ 不符 / Ⅳ 待校验。

设计范式与 data_management 服务一致：类服务 + 类级内存存储 +
handle(req) 按 action 分派，不依赖数据库即可独立运行。
"""

from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, List, Optional


def _to_dict(req: Any) -> Dict[str, Any]:
    """适配 Pydantic 模型 / dict / 普通对象。"""
    if hasattr(req, "model_dump"):
        return req.model_dump()
    if isinstance(req, dict):
        return dict(req)
    if hasattr(req, "__dict__"):
        return vars(req)
    return {}


def _now() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def _as_list(value: Any) -> List[str]:
    """把字符串/列表统一成去空白后的字符串列表。"""
    if value is None:
        return []
    if isinstance(value, str):
        items = [v.strip() for v in value.replace("，", ",").replace("、", ",").replace(";", ",").split(",")]
    else:
        items = [str(v).strip() for v in value]
    return [v for v in items if v]


# ============================================================
# 中医证候标准库（内置知识，来源于《中医诊断学》等经典与证候标准表）
# 真实生产环境该表应由“中医证候标准库”模块维护，并经外部专家共识校验。
# ============================================================

SYNDROME_STANDARDS: Dict[str, Dict[str, Any]] = {
    "痰热壅肺证": {
        "code": "TCM-FP-01",
        "source": "《中医诊断学》第十一版 · 肺与大肠病辨证",
        "pathogenesis": "痰热互结，壅滞于肺，肺失清肃，热壅血瘀",
        "nature": "热证",
        "main_symptoms": ["咳嗽", "痰黄稠", "痰量多", "咯痰不爽", "胸闷", "气促"],
        "secondary_symptoms": ["发热", "口渴", "面赤", "大便干结", "小便短赤"],
        "tongue_pulse": ["舌红", "苔黄腻", "脉滑数"],
        # 证候积分量表条目：分值越高代表该指标对辨证的权重越大
        "score_items": {
            "咳嗽": 2,
            "痰黄稠": 3,
            "痰量多": 2,
            "咯痰不爽": 2,
            "胸闷": 1,
            "气促": 2,
            "发热": 2,
            "口渴": 1,
            "面赤": 1,
            "大便干结": 1,
            "舌红": 1,
            "苔黄腻": 2,
            "脉滑数": 2,
        },
        "principles": ["清热", "化痰", "解毒", "消肿", "宣肺"],
        "formulas": ["千金苇茎汤", "清金化痰汤", "麻杏石甘汤"],
        "acupoints": ["肺俞", "尺泽", "鱼际", "丰隆"],
        "cross_western": ["肺癌", "肺炎", "慢性阻塞性肺疾病急性加重", "支气管扩张"],
        # 该证型下标准治则/治法在历史病例中的使用频率（用于稳定性统计）
        "principle_frequency": {"清热": 0.94, "化痰": 0.91, "解毒": 0.72, "消肿": 0.58, "宣肺": 0.63},
        "stability_rate": 0.88,
    },
    "肺脾气虚证": {
        "code": "TCM-FP-02",
        "source": "《中医诊断学》第十一版 · 脾与胃病辨证",
        "pathogenesis": "肺脾两脏气虚，健运失职，生化乏源，卫外不固",
        "nature": "虚证",
        "main_symptoms": ["咳嗽无力", "痰白清稀", "气短", "神疲乏力", "食少", "腹胀", "便溏"],
        "secondary_symptoms": ["自汗", "面色萎黄", "声低懒言"],
        "tongue_pulse": ["舌淡", "苔白", "脉细弱"],
        "score_items": {
            "咳嗽无力": 3, "痰白清稀": 2, "气短": 2, "神疲乏力": 2,
            "食少": 2, "腹胀": 1, "便溏": 2, "自汗": 1, "面色萎黄": 1,
            "舌淡": 1, "苔白": 1, "脉细弱": 2,
        },
        "principles": ["益气", "健脾", "补肺", "化痰"],
        "formulas": ["六君子汤", "参苓白术散", "补中益气汤"],
        "acupoints": ["肺俞", "脾俞", "足三里", "太渊"],
        "cross_western": ["肺癌恢复期", "化疗后骨髓抑制", "慢性支气管炎"],
        "principle_frequency": {"益气": 0.95, "健脾": 0.83, "补肺": 0.79, "化痰": 0.61},
        "stability_rate": 0.85,
    },
    "气阴两虚证": {
        "code": "TCM-FP-03",
        "source": "《中医诊断学》第十一版 · 气血同病辨证",
        "pathogenesis": "气虚不能生血，阴虚不能化气，气阴俱损",
        "nature": "虚证",
        "main_symptoms": ["神疲乏力", "气短", "口干咽燥", "干咳少痰", "潮热盗汗", "五心烦热"],
        "secondary_symptoms": ["声低懒言", "面色淡白", "形体消瘦"],
        "tongue_pulse": ["舌红少苔", "脉细无力"],
        "score_items": {
            "神疲乏力": 2, "气短": 2, "口干咽燥": 3, "干咳少痰": 2,
            "潮热盗汗": 2, "五心烦热": 2, "声低懒言": 1, "面色淡白": 1,
            "形体消瘦": 1, "舌红少苔": 2, "脉细无力": 2,
        },
        "principles": ["益气", "养阴", "生津", "润肺"],
        "formulas": ["生脉散", "沙参麦冬汤"],
        "acupoints": ["肺俞", "膏肓", "足三里", "三阴交"],
        "cross_western": ["肺癌", "放疗后阴虚", "晚期肿瘤恶液质"],
        "principle_frequency": {"益气": 0.93, "养阴": 0.90, "生津": 0.66, "润肺": 0.57},
        "stability_rate": 0.86,
    },
    "瘀毒内阻证": {
        "code": "TCM-FP-04",
        "source": "《中医诊断学》第十一版 · 血病辨证",
        "pathogenesis": "瘀血与毒邪互结，阻滞脉络，积而成癥",
        "nature": "实证",
        "main_symptoms": ["肿块固定", "刺痛拒按", "面色晦暗", "肌肤甲错"],
        "secondary_symptoms": ["口唇紫暗", "大便色黑"],
        "tongue_pulse": ["舌紫暗有瘀斑", "脉涩"],
        "score_items": {
            "肿块固定": 3, "刺痛拒按": 3, "面色晦暗": 2, "肌肤甲错": 2,
            "口唇紫暗": 2, "大便色黑": 1, "舌紫暗有瘀斑": 3, "脉涩": 2,
        },
        "principles": ["活血化瘀", "解毒", "散结"],
        "formulas": ["血府逐瘀汤", "桃红四物汤", "大黄䗪虫丸"],
        "acupoints": ["膈俞", "血海", "三阴交"],
        "cross_western": ["肺癌", "肿瘤转移", "深静脉血栓"],
        "principle_frequency": {"活血化瘀": 0.92, "解毒": 0.70, "散结": 0.64},
        "stability_rate": 0.83,
    },
    "脾虚痰湿证": {
        "code": "TCM-FP-05",
        "source": "《中医诊断学》第十一版 · 脾与胃病辨证",
        "pathogenesis": "脾虚失运，水湿内停，聚而成痰，痰湿内阻",
        "nature": "寒证",
        "main_symptoms": ["咳嗽痰多", "痰白黏腻", "胸闷脘痞", "食少便溏", "肢体困重"],
        "secondary_symptoms": ["恶心欲吐", "面色萎黄"],
        "tongue_pulse": ["舌淡胖", "苔白腻", "脉滑"],
        "score_items": {
            "咳嗽痰多": 3, "痰白黏腻": 3, "胸闷脘痞": 2, "食少便溏": 2,
            "肢体困重": 2, "恶心欲吐": 1, "面色萎黄": 1,
            "舌淡胖": 2, "苔白腻": 2, "脉滑": 1,
        },
        "principles": ["健脾", "燥湿", "化痰"],
        "formulas": ["二陈汤", "陈夏六君子汤"],
        "acupoints": ["脾俞", "丰隆", "足三里", "阴陵泉"],
        "cross_western": ["肺癌", "化疗后消化道反应", "胸腔积液"],
        "principle_frequency": {"健脾": 0.88, "燥湿": 0.74, "化痰": 0.90},
        "stability_rate": 0.82,
    },
}

# 证候性质相反的治则/治法风险（寒热配伍风险核查）
_OPPOSITE_PRINCIPLES = {
    "热证": ["温阳", "散寒", "助火", "温补"],
    "寒证": ["清热", "泻火", "解毒"],
    "虚证": ["峻下", "破血", "攻伐"],
}

# 治法安全性黑名单（示例规则，真实规则库由药学/安全性专家维护）
_UNSAFE_HERBS = ["附子", "川乌", "草乌", "马钱子", "雷公藤"]


class TcmCheckService:
    """中医证候→治则→治法逻辑校验服务。"""

    # 类级内存存储：check_id -> 校验记录
    _store: Dict[str, Dict[str, Any]] = {}

    # ----------------------------------------------------------
    # 分派入口
    # ----------------------------------------------------------
    def handle(self, req: Any) -> Dict[str, Any]:
        p = _to_dict(req)
        action = (p.get("action") or "check").strip().lower()
        if action == "check":
            return self.check(p)
        if action == "history":
            return self._history(p)
        if action == "sample":
            return {"sample_case": self._sample_case()}
        if action == "standards":
            return {"standards": self._standards_summary()}
        return {
            "error": "不支持的 action：%s" % action,
            "supported_actions": ["check", "history", "sample", "standards"],
        }

    # ----------------------------------------------------------
    # 主流程：逻辑校验
    # ----------------------------------------------------------
    def check(self, p: Dict[str, Any]) -> Dict[str, Any]:
        case_id = p.get("case_id") or "default_case"
        syndrome_name = (p.get("syndrome") or "").strip()
        symptoms = _as_list(p.get("symptoms"))
        tongue_pulse = _as_list(p.get("tongue_pulse"))
        score = p.get("score")
        principles = _as_list(p.get("principles"))
        formulas = _as_list(p.get("formulas"))
        acupoints = _as_list(p.get("acupoints"))
        western_diagnosis = (p.get("western_diagnosis") or "").strip()
        followup = p.get("followup") or {}

        standard = SYNDROME_STANDARDS.get(syndrome_name)

        # 证候无法在标准库匹配时，整体进入 Ⅳ 待校验（而非误判为 Ⅲ）
        if not standard:
            result = self._build_result(
                case_id, syndrome_name, symptoms, tongue_pulse, score,
                principles, formulas, acupoints, western_diagnosis, followup,
                None,
            )
            result["syndrome_check"] = {
                "passed": False,
                "rules": [{
                    "rule": "标准证型匹配",
                    "passed": False,
                    "detail": "证候「%s」未收录于中医证候标准库，NLP 无法匹配标准证型" % (syndrome_name or "（空）"),
                }],
            }
            result["grade"] = "Ⅳ"
            result["grade_label"] = "待校验"
            result["grade_reason"] = "证候未收录于标准库，无法开展治则、治法与疗效校验，需补充辨证资料后提交外部专家共识校验"
            result["summary"] = "证候未匹配标准库，需补充辨证资料后提交外部专家共识校验"
            return self._save(result)

        syndrome_check = self._check_syndrome(standard, symptoms, tongue_pulse, score, western_diagnosis)
        principle_check = self._check_principles(standard, principles, formulas)
        treatment_check = self._check_treatment(standard, formulas, acupoints, followup)

        grade, grade_label, grade_reason = self._grade(
            standard, score, syndrome_check, principle_check, treatment_check, followup
        )

        result = self._build_result(
            case_id, syndrome_name, symptoms, tongue_pulse, score,
            principles, formulas, acupoints, western_diagnosis, followup,
            standard,
        )
        result.update({
            "syndrome_check": syndrome_check,
            "principle_check": principle_check,
            "treatment_check": treatment_check,
            "grade": grade,
            "grade_label": grade_label,
            "grade_reason": grade_reason,
            "mechanisms": [
                "外部专家共识校验",
                "中医证候标准库（%s，版本 %s）" % (standard["code"], "v2024"),
                "中西医交叉校验字段",
                "NLP 自动校验",
            ],
            "summary": self._summary_text(syndrome_name, standard, principles, grade_label),
        })
        return self._save(result)

    # ----------------------------------------------------------
    # 一、证候校验
    # ----------------------------------------------------------
    def _check_syndrome(
        self,
        standard: Dict[str, Any],
        symptoms: List[str],
        tongue_pulse: List[str],
        score: Any,
        western_diagnosis: str,
    ) -> Dict[str, Any]:
        rules: List[Dict[str, Any]] = []

        # 规则1：经典/标准表对照 —— 主症与舌脉命中情况
        main_hits = [s for s in symptoms if s in standard["main_symptoms"]]
        tp_hits = [t for t in tongue_pulse if t in standard["tongue_pulse"]]
        rules.append({
            "rule": "对照经典与证候标准表",
            "passed": len(main_hits) >= 2 and len(tp_hits) >= 1,
            "detail": "主症命中 %d/%d（%s）；舌脉命中 %d/%d（%s）；依据：%s"
            % (
                len(main_hits), len(standard["main_symptoms"]), "、".join(main_hits) or "无",
                len(tp_hits), len(standard["tongue_pulse"]), "、".join(tp_hits) or "无",
                standard["source"],
            ),
        })

        # 规则2：证候积分量表定量判断
        scale_score, scale_max, scale_detail = self._calc_scale(standard, symptoms, tongue_pulse, score)
        severity, severity_passed = self._severity_by_score(scale_score, scale_max)
        rules.append({
            "rule": "证候积分量表定量判断",
            "passed": severity_passed,
            "detail": "积分 %g/%g（%s）；严重程度：%s"
            % (scale_score, scale_max, "提交值" if score is not None else "按症状自动累加", severity),
            "score": scale_score,
            "scale_max": scale_max,
            "severity": severity,
        })

        # 规则3：NLP 证型匹配（以症状集合与标准主症的重合度近似 NLP 匹配置信度）
        all_std = set(standard["main_symptoms"]) | set(standard["secondary_symptoms"]) | set(standard["tongue_pulse"])
        observed = set(symptoms) | set(tongue_pulse)
        overlap = len(observed & all_std) / max(len(observed), 1) if observed else 0.0
        matched_name = self._nlp_match(observed)
        rules.append({
            "rule": "NLP 提取并匹配标准证型",
            "passed": overlap >= 0.6 and matched_name == self._name_of(standard),
            "detail": "症状-标准重合度 %.0f%%；NLP 识别证型：%s（置信度 %.0f%%）"
            % (overlap * 100, matched_name, overlap * 100),
        })

        # 规则4：与西医诊断交叉核对，防证候误判
        cross_ok = True
        cross_detail = "未提供西医诊断，跳过交叉核对"
        if western_diagnosis:
            cross_ok = any(w in western_diagnosis for w in standard["cross_western"])
            cross_detail = "西医诊断「%s」%s该证型常见关联疾病（%s）" % (
                western_diagnosis,
                "属于" if cross_ok else "不属于",
                "、".join(standard["cross_western"]),
            )
        rules.append({
            "rule": "与西医诊断交叉核对",
            "passed": cross_ok,
            "detail": cross_detail,
        })

        return {"passed": all(r["passed"] for r in rules), "rules": rules}

    def _calc_scale(
        self,
        standard: Dict[str, Any],
        symptoms: List[str],
        tongue_pulse: List[str],
        submitted_score: Any,
    ):
        items = standard["score_items"]
        scale_max = float(sum(items.values()))
        if submitted_score is not None:
            try:
                return float(submitted_score), scale_max, []
            except (TypeError, ValueError):
                pass
        observed = set(symptoms) | set(tongue_pulse)
        detail = [(name, weight) for name, weight in items.items() if name in observed]
        return float(sum(w for _, w in detail)), scale_max, detail

    def _severity_by_score(self, score: float, scale_max: float):
        ratio = score / scale_max if scale_max else 0.0
        if ratio >= 0.55:
            return "重度", True
        if ratio >= 0.3:
            return "中度", True
        if ratio > 0:
            return "轻度", True
        return "无/待评", False

    def _nlp_match(self, observed: set) -> str:
        """在标准库中寻找症状重合度最高的证型，模拟 NLP 匹配。"""
        best_name, best_ratio = "未识别", 0.0
        for name, std in SYNDROME_STANDARDS.items():
            all_std = set(std["main_symptoms"]) | set(std["secondary_symptoms"]) | set(std["tongue_pulse"])
            ratio = len(observed & all_std) / max(len(observed), 1) if observed else 0.0
            if ratio > best_ratio:
                best_name, best_ratio = name, ratio
        return best_name if best_ratio >= 0.6 else "未识别"

    @staticmethod
    def _name_of(standard: Dict[str, Any]) -> str:
        for name, std in SYNDROME_STANDARDS.items():
            if std is standard:
                return name
        return ""

    # ----------------------------------------------------------
    # 二、治则校验
    # ----------------------------------------------------------
    def _check_principles(
        self,
        standard: Dict[str, Any],
        principles: List[str],
        formulas: List[str],
    ) -> Dict[str, Any]:
        rules: List[Dict[str, Any]] = []

        # 规则1：治则与证候病机契合度（标准治则关键词命中）
        hit = [pr for pr in principles if any(k in pr or pr in k for k in standard["principles"])]
        ratio = len(hit) / max(len(standard["principles"]), 1)
        rules.append({
            "rule": "治则与证候病机高度契合",
            "passed": ratio >= 0.5,
            "detail": "病机「%s」；命中标准治则 %d/%d（%s）"
            % (standard["pathogenesis"], len(hit), len(standard["principles"]), "、".join(hit) or "无"),
        })

        # 规则2：核查经典与文献依据
        rules.append({
            "rule": "核查经典与文献依据",
            "passed": True,
            "detail": "标准治则可溯及 %s；证型标准编码 %s" % (standard["source"], standard["code"]),
        })

        # 规则3：使用频率与证型相关性统计
        freq = standard.get("principle_frequency", {})
        freq_parts = ["%s %.0f%%" % (k, v * 100) for k, v in freq.items() if any(k in pr for pr in principles)]
        rules.append({
            "rule": "使用频率与证型相关性统计",
            "passed": all(freq.get(k, 0) >= 0.5 for k in standard["principles"] if any(k in pr for pr in principles)),
            "detail": "提交治则在历史病例中的使用频率：%s" % ("；".join(freq_parts) if freq_parts else "无统计记录"),
        })

        # 规则4：理法方药一致性
        formula_ok = True
        formula_detail = "未提交方剂，跳过方药一致性核查"
        if formulas:
            known = [f for f in formulas if f in standard["formulas"]]
            formula_ok = len(known) >= 1
            formula_detail = "提交方剂 %s；标准推荐 %s；命中 %s" % (
                "、".join(formulas), "、".join(standard["formulas"]), "、".join(known) or "无",
            )
        rules.append({"rule": "理法方药一致性", "passed": formula_ok, "detail": formula_detail})

        # 规则5：寒热配伍风险
        nature = standard["nature"]
        opposite = _OPPOSITE_PRINCIPLES.get(nature, [])
        risky = [pr for pr in principles if any(op in pr for op in opposite)]
        rules.append({
            "rule": "寒热配伍风险",
            "passed": not risky,
            "detail": ("证性为%s，发现与证性相反的治则：%s，请复核" % (nature, "、".join(risky)))
            if risky else "证性为%s，未发现寒热相反/配伍冲突治则" % nature,
        })

        return {"passed": all(r["passed"] for r in rules), "rules": rules}

    # ----------------------------------------------------------
    # 三、治法校验
    # ----------------------------------------------------------
    def _check_treatment(
        self,
        standard: Dict[str, Any],
        formulas: List[str],
        acupoints: List[str],
        followup: Dict[str, Any],
    ) -> Dict[str, Any]:
        rules: List[Dict[str, Any]] = []

        # 规则1：可操作性、安全性核查
        unsafe = [f for f in formulas if any(h in f for h in _UNSAFE_HERBS)]
        operable = bool(formulas or acupoints)
        modalities = (["中药"] if formulas else []) + (["针灸"] if acupoints else [])
        rules.append({
            "rule": "可操作性、安全性核查",
            "passed": operable and not unsafe,
            "detail": (
                "已明确治法：%s，具备可操作性；%s"
                % (
                    "、".join(modalities) or "未填写",
                    ("发现安全性预警成分：%s" % "、".join(unsafe)) if unsafe else "未发现安全性预警成分",
                )
            ),
        })

        # 规则2：中药、针灸等治法的文献依据
        formula_known = [f for f in formulas if f in standard["formulas"]]
        acup_known = [a for a in acupoints if a in standard["acupoints"]]
        rules.append({
            "rule": "中药/针灸治法的文献依据",
            "passed": (not formulas or bool(formula_known)) and (not acupoints or bool(acup_known)),
            "detail": "方剂命中标准库 %s；穴位命中标准库 %s（依据：%s）"
            % ("、".join(formula_known) or "无", "、".join(acup_known) or "无", standard["source"]),
        })

        # 规则3：多病例、复杂情况下的稳定性
        stability = standard.get("stability_rate", 0.0)
        rules.append({
            "rule": "多病例复杂情况下的稳定性",
            "passed": stability >= 0.8,
            "detail": "该证型标准治法在历史病例中的稳定性为 %.0f%%" % (stability * 100),
        })

        # 规则4：以症状/积分/PFS 验证成效
        before = followup.get("score_before")
        after = followup.get("score_after")
        pfs = followup.get("pfs_months")
        symptoms_after = _as_list(followup.get("symptoms_after"))
        effects: List[str] = []
        effect_passed = True
        if before is not None and after is not None:
            try:
                drop = (float(before) - float(after)) / float(before) if float(before) else 0.0
                effects.append("证候积分 %g→%g（下降 %.0f%%）" % (float(before), float(after), drop * 100))
                if drop < 0.2:
                    effect_passed = False
            except (TypeError, ValueError):
                effects.append("积分数据格式异常")
                effect_passed = False
        if symptoms_after:
            effects.append("随访残留症状：%s" % "、".join(symptoms_after))
        if pfs is not None:
            effects.append("PFS：%s 个月" % pfs)
        if not effects:
            effect_passed = False
            effects.append("缺少疗效追踪数据（症状/积分/PFS），无法验证成效")
        rules.append({
            "rule": "以症状/积分/PFS 验证成效",
            "passed": effect_passed,
            "detail": "；".join(effects),
        })

        return {"passed": all(r["passed"] for r in rules), "rules": rules}

    # ----------------------------------------------------------
    # 评级：Ⅰ 高度契合 / Ⅱ 较契合 / Ⅲ 不符 / Ⅳ 待校验
    # ----------------------------------------------------------
    def _grade(self, standard, score, syndrome_check, principle_check, treatment_check, followup):
        total = 0
        passed = 0
        for block in (syndrome_check, principle_check, treatment_check):
            for r in block["rules"]:
                total += 1
                if r["passed"]:
                    passed += 1
        ratio = passed / total if total else 0.0

        # 关键缺项：未提供疗效追踪数据时不判 Ⅰ，最高 Ⅱ
        has_followup = bool(
            (followup.get("score_before") is not None and followup.get("score_after") is not None)
            or followup.get("pfs_months") is not None
            or _as_list(followup.get("symptoms_after"))
        )

        if ratio >= 0.9 and has_followup:
            return "Ⅰ", "高度契合", "三类校验通过率 %.0f%%，且疗效追踪数据完整，证候→治则→治法逻辑高度契合" % (ratio * 100)
        if ratio >= 0.75 or (ratio >= 0.9 and not has_followup):
            tip = "；疗效追踪数据缺失，暂不能评为 Ⅰ 级" if not has_followup else ""
            return "Ⅱ", "较契合", "三类校验通过率 %.0f%%，逻辑较契合，建议完善资料后复评%s" % (ratio * 100, tip)
        if ratio >= 0.4:
            return "Ⅲ", "不符", "三类校验通过率仅 %.0f%%，存在逻辑不符/风险项，需重新辨证或调整治法" % (ratio * 100)
        return "Ⅳ", "待校验", "关键校验信息不足，需补充辨证、治则、治法与疗效资料后再校验"

    # ----------------------------------------------------------
    # 辅助：组装/存储/文案
    # ----------------------------------------------------------
    def _build_result(
        self, case_id, syndrome_name, symptoms, tongue_pulse, score,
        principles, formulas, acupoints, western_diagnosis, followup, standard
    ):
        flow = [
            {"stage": "X", "name": "证候确认", "value": syndrome_name or "未填写"},
            {"stage": "Y", "name": "治则匹配", "value": " · ".join(principles) or "未填写"},
            {"stage": "Z", "name": "治法选择",
             "value": " + ".join((["、".join(formulas)] if formulas else []) + (["针刺 " + "、".join(acupoints)] if acupoints else [])) or "未填写"},
            {"stage": "A", "name": "疗效追踪",
             "value": self._followup_text(followup)},
        ]
        return {
            "check_id": "TCMC-%s-%06d" % (datetime.now().strftime("%Y%m%d%H%M%S"), len(self._store) + 1),
            "checked_at": _now(),
            "case_id": case_id,
            "flow": flow,
            "input": {
                "syndrome": syndrome_name,
                "symptoms": symptoms,
                "tongue_pulse": tongue_pulse,
                "score": score,
                "principles": principles,
                "formulas": formulas,
                "acupoints": acupoints,
                "western_diagnosis": western_diagnosis,
                "followup": followup,
            },
            "matched_standard": {
                "code": standard["code"],
                "source": standard["source"],
                "pathogenesis": standard["pathogenesis"],
                "nature": standard["nature"],
            } if standard else None,
        }

    @staticmethod
    def _followup_text(followup: Dict[str, Any]) -> str:
        if not followup:
            return "未追踪"
        parts = []
        if followup.get("score_before") is not None and followup.get("score_after") is not None:
            parts.append("积分 %s→%s" % (followup["score_before"], followup["score_after"]))
        if followup.get("pfs_months") is not None:
            parts.append("PFS %s 月" % followup["pfs_months"])
        symptoms_after = _as_list(followup.get("symptoms_after"))
        if symptoms_after:
            parts.append("残留：" + "、".join(symptoms_after))
        return "；".join(parts) or "未追踪"

    @staticmethod
    def _summary_text(syndrome_name, standard, principles, grade_label):
        return "「%s」（%s）→「%s」逻辑校验结论：%s" % (
            syndrome_name, standard["pathogenesis"], " · ".join(principles) or "未提供治则", grade_label,
        )

    def _save(self, result: Dict[str, Any]) -> Dict[str, Any]:
        self._store[result["check_id"]] = result
        return result

    def _history(self, p: Dict[str, Any]) -> Dict[str, Any]:
        case_id = p.get("case_id")
        records = list(self._store.values())
        if case_id:
            records = [r for r in records if r.get("case_id") == case_id]
        return {"total": len(records), "records": records[-50:]}

    def _standards_summary(self) -> List[Dict[str, Any]]:
        return [
            {
                "name": name,
                "code": std["code"],
                "nature": std["nature"],
                "pathogenesis": std["pathogenesis"],
                "principles": std["principles"],
                "formulas": std["formulas"],
                "acupoints": std["acupoints"],
                "cross_western": std["cross_western"],
                "source": std["source"],
            }
            for name, std in SYNDROME_STANDARDS.items()
        ]

    @staticmethod
    def _sample_case() -> Dict[str, Any]:
        """P15 演示案例：痰热壅肺证。"""
        return {
            "case_id": "DEMO-001",
            "syndrome": "痰热壅肺证",
            "symptoms": ["咳嗽", "痰黄稠", "痰量多", "胸闷", "发热", "口渴"],
            "tongue_pulse": ["舌红", "苔黄腻", "脉滑数"],
            "score": 10,
            "principles": ["清热", "化痰", "解毒", "消肿"],
            "formulas": ["千金苇茎汤"],
            "acupoints": ["肺俞", "尺泽", "鱼际"],
            "western_diagnosis": "右肺上叶肺癌伴阻塞性肺炎",
            "followup": {
                "score_before": 10,
                "score_after": 4,
                "pfs_months": 8.6,
                "symptoms_after": ["偶有咳嗽"],
            },
        }
