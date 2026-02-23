import streamlit as st
st.title("Basic Calculator")
num1 = st.number_input("Enter first number")
converted_num1 = int(num1)
num2 = st.number_input("Enter second number")
converted_num2 = int(num2)
operation = st.selectbox("Select operation", ["add", "subtract", "multiply", "divide"])
if st.button("Calculate"):
    if operation == "add":
        result = converted_num1 + converted_num2
    elif operation == "subtract":
        result = converted_num1 - converted_num2
    elif operation == "multiply":
        result = converted_num1 * converted_num2
    elif operation == "divide":
        if converted_num2 != 0:
            result = converted_num1 / converted_num2
        else:
            result = "Cannot divide by zero"
    st.write("The result is", result)