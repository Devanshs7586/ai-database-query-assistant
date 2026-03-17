import os
from langchain_community.chat_models import ChatOllama
from langchain_community.utilities import SQLDatabase
from langchain_core.prompts import PromptTemplate
from langchain_classic.chains.sql_database.query import create_sql_query_chain

BASE_DIR = os.getcwd()
DB_PATH = os.path.join(BASE_DIR, "company.db")


def get_database():
    return SQLDatabase.from_uri(f"sqlite:///{DB_PATH.replace('\\', '/')}")


def get_sql_chain():
    db = get_database()
    llm = ChatOllama(
        model="llama3",
        temperature=0
    )

    prompt = PromptTemplate(
        input_variables=["input", "table_info", "top_k"],
        template="""
    You are a SQLite developer.Use only the employees table(id,name,age,department,salary).
        
    
    Rules:
    -Do not create new tables.
    -Do not invent tables.
    -Return only the SQL query(no explaination).

    Schema:
    {table_info}

    Question:{input}

    Return at most {top_k} rows unless the question asks for more.

    SQL:
    """
    )

    chain = create_sql_query_chain(db=db, llm=llm, prompt=prompt)

    return chain, db


def run_query(user_question: str):
    chain, db = get_sql_chain()
    schema = db.get_table_info()
    sql_query = chain.invoke({
        "question": user_question,
        "table_info": schema,
        "top_k": 5
    })

    result = db.run(sql_query)
    return sql_query, result