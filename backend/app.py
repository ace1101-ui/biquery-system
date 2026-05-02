from flask import Flask, request, jsonify
from services.query_parser import parse_query
from services.sql_builder import build_sql
from services.chart_service import draw_chart
from services.analysis_service import analyze
from db import run_sql
from cache import get_cache, set_cache
from logger import log

app = Flask(__name__)

def is_safe_sql(sql):
    bad = ["DROP", "DELETE", "UPDATE"]
    return not any(x in sql.upper() for x in bad)

@app.route("/query")
def query():
    q = request.args.get("q")

    log(f"Query: {q}")

    # 缓存
    cached = get_cache(q)
    if cached:
        return jsonify(cached)

    parsed = parse_query(q)
    sql = build_sql(parsed)

    if not is_safe_sql(sql):
        return jsonify({"error": "非法SQL"})

    try:
        df = run_sql(sql)
    except Exception as e:
        return jsonify({"error": str(e), "sql": sql})

    chart = draw_chart(df)
    insight = analyze(df)

    result = {
        "sql": sql,
        "data": df.to_dict(),
        "chart": chart,
        "insight": insight
    }

    set_cache(q, result)

    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)