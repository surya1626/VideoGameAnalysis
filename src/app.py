import streamlit as st

st.set_page_config(
    page_title="Video Game Analysis",
    page_icon="🏦",
    layout="wide"
)

st.sidebar.title("Video Game Analysis 🎮")

if st.sidebar.button("🔄 Hard Refresh"):
    st.cache_data.clear()
    st.cache_resource.clear()
    st.rerun()

pages = {
    "intro": "🏠 Introduction",
    "analysis": "🧠 Video Games Analytical Insights",
    "creator": "👨🏻‍💻About Creator"

}

page = st.sidebar.radio(
    "Go to",
    options=list(pages.keys()),
    format_func=lambda x: pages[x]
)

if page == "intro":
    import Paging.Intro as index
    index.app()

elif page == "analysis":
    import Paging.analysis as page5
    page5.app()

elif page == "creator":
    import Paging.creator as page6
    page6.app()
