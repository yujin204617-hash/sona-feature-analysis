import json

# 模拟 analysis_timeline 工具的输出结构
test_output = {
    "timeline": [
        {
            "time": "2026-04-01",
            "event": "事件开始",
            "evidence": "用户原文：12306回应将优化座位分配",
            "impact": "发酵"
        },
        {
            "time": "2026-04-05",
            "event": "官方回应",
            "evidence": "官方声明：已注意到相关问题，将研究解决方案",
            "impact": "转折"
        },
        {
            "time": "2026-04-10",
            "event": "舆论缓和",
            "evidence": "媒体报道：12306承诺增加亲子连座功能",
            "impact": "正面"
        }
    ],
    "summary": "事件从发酵到官方回应，最终舆论趋于缓和"
}

print(json.dumps(test_output, ensure_ascii=False, indent=2))