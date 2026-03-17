import streamlit as st
from backend import run_query

st.title("NLP Text-to-SQL Q & A")

question = st.text_input("Ask question about company database")

if st.button("Run"):
    if not question.strip():
        st.warning("Please Enter Valid Question")
    else:
        with st.spinner("Thinking..."):
            try:
                sql_query, result = run_query(question)

                st.subheader("Generated SQL")
                st.code(sql_query, language="sql")

                st.subheader("Result")
                if result:
                    st.write(result)
                else:
                    st.info("No rows returned")

            except Exception as e:
                st.error(str(e))