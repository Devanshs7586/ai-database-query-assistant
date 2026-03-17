import sqlite3
import pandas as pd

connection=sqlite3.connect('company.db')
query='Select * from employees'

df=pd.read_sql(query,connection)

print(df)

connection.close()