from metrics import get_metric

def build_sql(parsed):
    metric = get_metric(parsed["metric"] or "销售额")

    sql = f"""
        SELECT {metric} as value
        FROM sales
        WHERE 1=1
    """

    if parsed["region"]:
        sql += f" AND region = '{parsed['region']}'"

    return sql