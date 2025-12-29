import streamlit as st
from scam_classifier import build_scam_classifier_chain
from internet_search import internet_search
import tavily_search as ts

st.set_page_config(
    page_title="ScamGuard AI",
    page_icon="🛡️",
    layout="centered"
)

st.title("🛡️ ScamGuard AI")
st.subheader("Detect scam messages using Generative AI")

st.write(
    "Paste a message below to check whether it is a scam, not a scam, or uncertain."
)

user_input = st.text_area(
    "Enter message",
    height=150,
    placeholder="Example: Your bank account will be suspended. Click this link immediately."
)

max_results = st.slider("Max results", 1, 10, 3)

if st.button("Analyze Message"):
    if not user_input.strip():
        st.warning("Please enter a message.")
    else:
        with st.spinner("Analyzing..."):
            chain = build_scam_classifier_chain()
            result = chain.invoke(
                {"user_message": user_input}
            )

        st.success("Analysis Complete")

        st.markdown("### 🔍 Classification")
        st.write(result.classification)

        st.markdown("### intent")
        st.write(result.intent_type)

        st.markdown("### 🧠 Reasoning")
        st.write(result.reasoning)
        
        # Tavily Search Result with slider UI
        if user_input.strip():
            with st.spinner("Searching the web..."):
                try:
                    results = internet_search(
                        query=user_input,
                        max_results=max_results,
                        topic="general",
                        include_raw_content=False,
                    )            

                    if "results" in results:
                        st.subheader("📰 Parsed Results")
                        for i, item in enumerate(results["results"], 1):
                            with st.expander(f"{i}. {item.get('title', 'No title')}"):
                                st.write(item.get("content", "N/A"))
                                st.write("🔗", item.get("url"))

                except Exception as e:
                    st.error(str(e))
        else:
            st.info("Start typing to trigger search automatically 👆")

        