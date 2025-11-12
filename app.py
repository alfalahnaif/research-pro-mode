
import os
import streamlit as st
from core.search import simple_answer
from core.pro_pipeline import pro_answer

st.set_page_config(page_title="Research Pro Mode", page_icon="🔎", layout="wide")
st.title("Research Pro Mode")
st.caption("Intelligent web research assistant — Simple vs Pro")

with st.sidebar:
    st.header("Settings")
    tav_key = st.text_input("Tavily API Key", value=os.getenv("TAVILY_API_KEY", ""), type="password")
    st.caption("Leave empty to use fallback search (DuckDuckGo HTML).")
    st.divider()
    st.markdown("**Tips**")
    st.markdown("- Simple Mode: quick snippet + 1–3 sources")
    st.markdown("- Pro Mode: multi-step retrieval, cross-check, verified summary")

query = st.text_input("Enter your question")
col1, col2 = st.columns([1,1], gap="small")
with col1:
    mode = st.radio("Mode", ["Simple", "Pro"], horizontal=True)
with col2:
    temperature = st.slider("Summary Sharpness", 0.0, 1.0, 0.3, help="Higher = more abstract phrasing (used in Pro).")

if st.button("Search", type="primary") and query.strip():
    with st.spinner("Thinking..."):
        if mode == "Simple":
            out = simple_answer(query, os.getenv("TAVILY_API_KEY") or tav_key)
            st.subheader("Answer")
            st.write(out.get("answer") or "No answer extracted.")
            st.subheader("Sources")
            for s in out.get("sources", []):
                st.write(f"- [{s.get('title','link')}]({s.get('url','#')})")
        else:
            out = pro_answer(query, tav_key=os.getenv("TAVILY_API_KEY") or tav_key, temperature=temperature)
            st.subheader("Final Answer")
            st.write(out.get("final_answer") or "No answer generated.")
            st.subheader("Sources")
            for s in out.get("sources", []):
                st.write(f"- [{s.get('title','link')}]({s.get('url','#')})")
            with st.expander("Explain Your Reasoning", expanded=False):
                for i, step in enumerate(out.get("reasoning", []), 1):
                    st.markdown(f"**Step {i}.** {step}")
            with st.expander("Debug (raw facts)"):
                facts = out.get("facts", [])
                if facts:
                    for f in facts[:12]:
                        st.write(f"- {f}")
                else:
                    st.write("No extracted facts.")

else:
    st.info("Type a question and click **Search**. Try: *Compare CRDT vs OT for real-time editors*.")
