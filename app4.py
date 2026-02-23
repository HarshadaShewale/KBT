import streamlit as st
st.title("simple Chatboat")
Question = st.text_input("Ask me anything")
if st.button("Send"):
    st.write("You said:", Question)
    st.write("Chatboat is on process of learning to answer your question.")
