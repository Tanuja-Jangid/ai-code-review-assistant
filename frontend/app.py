import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000/research"

st.set_page_config(page_title="Agentic AI Research Assistant", page_icon="🤖", layout="wide")

st.title("🤖 Agentic AI Research Assistant")
st.write("Ask a research question and let the assistant plan, search, summarize, and generate action points.")

question = st.text_input("Enter your research question", "How can agentic AI improve business workflows?")

if st.button("Run Research Agent"):
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Agent is thinking..."):
            try:
                response = requests.post(API_URL, json={"question": question}, timeout=20)
                response.raise_for_status()
                data = response.json()

                st.subheader("Agent Plan")
                for step in data["plan"]:
                    st.write(f"✅ {step}")

                st.subheader("Findings")
                for item in data["findings"]:
                    st.info(item)

                st.subheader("Summary")
                st.success(data["summary"])

                st.subheader("Action Points")
                for action in data["action_points"]:
                    st.write(f"➡️ {action}")

                st.metric("Confidence Score", f"{data['confidence_score'] * 100:.0f}%")
            except requests.exceptions.RequestException:
                st.error("Backend is not running. Start it using: uvicorn backend.main:app --reload")
