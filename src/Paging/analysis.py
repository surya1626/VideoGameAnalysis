import streamlit as st
import pandas as pd
from utils.analyticalQueries import questions
from utils.analysisUtils import get_games_data ,get_games_sales_data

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
