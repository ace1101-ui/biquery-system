import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

DB_URL = "sqlite:///./test.db"
# 也可以换 MySQL：
# mysql+pymysql://root:password@localhost/bi