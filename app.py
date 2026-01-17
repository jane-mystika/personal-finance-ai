import streamlit as st
from ai_assistant import answer_question

st.set_page_config(page_title="Finance Insights Assistant", layout="centered")
st.title("💰 Finance Insights Assistant")
st.caption("Data-driven finance summaries with AI-assisted explanations")

st.write("Ask questions about your spending, categories, and subscriptions.")

question = st.text_input("Ask a finance question:")

if question:
    with st.spinner("Thinking..."):
        response = answer_question(question)

    st.markdown("### AI Response")
    st.write(response)

st.markdown("---")
st.markdown("#### Supported questions:")
st.markdown("""
- Why was December expensive?  
- Do I have any subscriptions?  
- How much did I spend on shopping?  
- How much did I spend on food?  
- What did I spend the most on last month?
""")
