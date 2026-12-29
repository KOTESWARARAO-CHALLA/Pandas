from sqlalchemy import create_engine ,text
from dotenv import load_dotenv 
import os 
import pandas as pd
import pymysql 
load_dotenv()
engine=create_engine(
    f'mysql+pymysql://{os.getenv('user')}:{os.getenv('pass')}@{os.getenv('host')}:{os.getenv('port',3306)}/pandas_db'
) 
df=pd.read_sql('select * from employees',engine)
print(df)
connection=pymysql.connect(
    user=os.getenv('user'),
    password=os.getenv('pass'),
    host=os.getenv('host'),
    port=3306,
    database='pandas_db'
)
df=pd.read_sql('select * from employees',connection)
print(df)