import streamlit as st

from src.rag import answer

st.set_page_config(page_title="AppSec RAG Assistant", page_icon="🔐")
st.title("🔐 AppSec Knowledge Assistant")
st.caption("RAG over an OWASP/CWE-based knowledge base. Answers cite retrieved sources.")

with st.sidebar:
    top_k = st.slider("Documents to retrieve (top-K)", 1, 8, 4)
    show_sources = st.checkbox("Show retrieved sources", value=True)

question = st.text_area(
    "Ask an application security question:",
    placeholder="e.g. How do I prevent users from reading other users' invoices by changing the ID?",
)

if st.button("Ask", type="primary") and question.strip():
    with st.spinner("Searching knowledge base and generating answer..."):
        try:
            reply, hits = answer(question, top_k=top_k)
        except Exception as e:
            st.error(f"Error: {e}")
            st.stop()

    st.subheader("Answer")
    st.markdown(reply)

    if show_sources:
        st.subheader("Retrieved sources")
        for i, h in enumerate(hits, start=1):
            p = h.payload
            with st.expander(f"[{i}] {p['title']} - {p['cwe']} (score {h.score:.3f})"):
                st.write(f"**OWASP:** {p['owasp_category']}  |  **Severity:** {p['severity']}")
                st.write(p["text"])
                st.caption(f"Source: {p['source']}")
