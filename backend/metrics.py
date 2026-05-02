METRICS = {
    "销售额": "SUM(revenue)",
    "订单数": "COUNT(order_id)"
}

def get_metric(name):
    return METRICS.get(name, name)