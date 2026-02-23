import streamlit as st
st.title("Welcome to Streamlit app")
age=st.slider("select your age",1,100)
city=st.selectbox("select your city",["delhi","mumbai","Nashik","pune"])

if st.button("show details"):
    st.write("your age is",age)
    st.write("your city is",city)
    