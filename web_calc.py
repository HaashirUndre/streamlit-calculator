import streamlit as st

st.set_page_config(page_title="Python Web Calculator")

st.title("simple Calculator")
st.markdown("made in python using straemlit")

# Input numbers
num1 = st.number_input("Enter first number", format="%.2f")
num2 = st.number_input("Enter second number", format="%.2f")

# Operation
operation = st.selectbox("Select Operation", ["Add", "Subtract", "Multiply", "Divide", "Power", "Modulus"])

# Calculate on button click
if st.button("Calculate"):
    if operation == "Add":
        result = num1 + num2
        op = "+"
    elif operation == "Subtract":
        result = num1 - num2
        op = "-"
    elif operation == "Multiply":
        result = num1 * num2
        op = "*"
    elif operation == "Divide":
        if num2 == 0:
            st.error("❌ Cannot divide by zero!")
            result = None
        else:
            result = num1 / num2
            op = "/"
    elif operation == "Power":
        result = num1 ** num2
        op = "^"
    elif operation == "Modulus":
        result = num1 % num2
        op = "%"

    if result is not None:
        st.success(f"✅ Result: {num1} {op} {num2} = {result}")
        