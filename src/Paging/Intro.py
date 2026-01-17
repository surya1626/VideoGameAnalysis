import streamlit as st

def app():
    # Main page content
    st.title("GameSight: Video Game Analytics Dashboard 🎮")

    st.header("Project Overview")

    st.markdown(
        "GameSight is a video game analytics platform built using Python, Streamlit, "
        "and pandas. It allows users to explore video game datasets, including sales, "
        "ratings, genres, platforms, and developer information. Users can view top games, "
        "analyze regional sales trends, and gain insights into player preferences and market dynamics."
    )

    st.header("Objectives:")

    st.markdown("""
        - Analyze video game sales across regions and platforms
        - Explore top-rated games and developer performance
        - Identify trends in genres and release years
        - Visualize insights using interactive charts and heatmaps
    """)
