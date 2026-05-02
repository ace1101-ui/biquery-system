from sqlalchemy import create_engine
import pandas as pd
from config import DB_URL

engine = create_engine(DB_URL)

def run_sql(sql: str):
    return pd.read_sql(sql, engine)