import streamlit as st
st.markdown("""
<style>
            .stApp {
                background-color: white!important;
            }
            button {
                background-color: #4CAF50 !important;
                color: black!important;
                padding: 10px 20px !important;
                border: none !important;
                border-radius: 5px !important;
                
            }

</style>
            """, unsafe_allow_html=True)
st.title("Welcome to Streamlit app")
age = st.slider("select your age", 1, 100)
if st.button("Click Me"):
    st.write(f"You are {age} years old")
