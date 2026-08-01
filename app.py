
import streamlit as st
from main import run

st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Research Agent")
st.caption("Powered by Gemini 2.5 Flash")

topic = st.text_input("Enter a research topic")

if st.button("Research"):
    if not topic.strip():
        st.warning("Please enter a topic.")
    else:
        with st.spinner("Searching and generating report..."):
            result = run(topic)

        st.subheader("Summary")
        st.write(result["summary"])

        st.subheader("Research Report")
        st.markdown(result["report"])

        st.subheader("Sources")
        for item in result["results"]:
            title = item.get("title","Untitled")
            url = item.get("url","")
            if url:
                st.markdown(f"- **{title}**  
  {url}")
