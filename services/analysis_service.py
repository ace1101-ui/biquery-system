from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def analyze(df):
    if df.empty:
        return "没有数据"

    prompt = f"""
    数据如下：
    {df.to_string()}

    请用一句话总结
    """

    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return resp.choices[0].message.content