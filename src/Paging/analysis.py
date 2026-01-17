import streamlit as st
from db import get_connection
import pandas as pd
from utils.analyticalQueries import questions
from utils.analysisUtils import get_games_data ,get_games_sales_data,Q1

def app():
    st.header("🧠 Analytical Insights")
    st.write(
        "Select a question to view the Analytical Insights."
    )
    print(questions)
    selected_question = st.selectbox(
        "Select an analytical question",
        list(questions.keys()),
        index=None,
        placeholder="Choose a question"
    )
    video_games = get_games_data()
    vgsales = get_games_sales_data()
    if not selected_question:
        st.info("Please select a question")
        return
  
    query = questions[selected_question]

    df, fig = query(video_games,vgsales)    

    st.dataframe(df, use_container_width=True)
    st.pyplot(fig)
    print(query)
    # st.subheader("📄 SQL Query")
    # st.code(query, language="sql")
    # conn = get_connection()
    # with st.spinner("Running query..."):
    #     with conn.cursor() as cursor:
    #         cursor.execute(query)
    #         rows = cursor.fetchall()
    # if rows:
    #     df = pd.DataFrame(rows)
    #     st.dataframe(df, width="stretch")
    # else:
    #     st.warning("No data returned")
