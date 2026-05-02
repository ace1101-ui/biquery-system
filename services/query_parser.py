def parse_query(query: str):
    # 简单规则解析（故意不完美，更真实）
    result = {
        "metric": None,
        "region": None
    }

    if "销售额" in query:
        result["metric"] = "销售额"

    if "华东" in query:
        result["region"] = "华东"

    return result