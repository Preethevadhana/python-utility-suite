import streamlit as st
import random
import string
import qrcode
import pyshorteners
from PIL import Image

st.set_page_config(page_title="Python Utility Suite", layout="centered")

st.title("🛠 Python Utility Suite")
st.write("A collection of 8 useful utilities built using Python and Streamlit")

menu = st.sidebar.selectbox(
    "Select Utility",
    [
        "Password Generator",
        "QR Code Generator",
        "URL Shortener",
        "Unit Converter",
        "Expense Calculator",
        "BMI Calculator",
        "File Renamer Tool",
        "Text Analyzer"
    ]
)

# 1 Password Generator
if menu == "Password Generator":

    st.header("🔐 Password Generator")

    length = st.number_input(
        "Enter Password Length",
        min_value=4,
        max_value=30,
        value=8
    )

    if st.button("Generate Password"):
        chars = string.ascii_letters + string.digits + "!@#$%^&*"
        password = ''.join(random.choice(chars) for _ in range(length))
        st.success(password)

# 2 QR Code Generator
elif menu == "QR Code Generator":

    st.header("📱 QR Code Generator")

    data = st.text_input("Enter Text or URL")

    if st.button("Generate QR Code"):

        if data.strip() == "":
            st.error("Please enter text")
        else:
            qr = qrcode.make(data)
            qr.save("qr_code.png")

            image = Image.open("qr_code.png")
            st.image(image, caption="Generated QR Code")

# 3 URL Shortener
elif menu == "URL Shortener":

    st.header("🔗 URL Shortener")

    long_url = st.text_input("Enter URL")

    if st.button("Shorten URL"):

        if long_url.strip() == "":
            st.error("Please enter URL")
        else:
            try:
                shortener = pyshorteners.Shortener()
                short_url = shortener.tinyurl.short(long_url)

                st.success(short_url)

            except:
                st.error("Invalid URL")

# 4 Unit Converter
elif menu == "Unit Converter":

    st.header("📏 Unit Converter")

    conversion = st.selectbox(
        "Choose Conversion",
        ["Kilometers to Miles", "Miles to Kilometers"]
    )

    value = st.number_input("Enter Value", min_value=0.0)

    if st.button("Convert"):

        if conversion == "Kilometers to Miles":
            result = value * 0.621371
            st.success(f"{round(result,2)} Miles")

        else:
            result = value * 1.60934
            st.success(f"{round(result,2)} Kilometers")

# 5 Expense Calculator
elif menu == "Expense Calculator":

    st.header("💰 Expense Calculator")

    expenses = st.text_input(
        "Enter Expenses separated by commas",
        "100,200,300"
    )

    if st.button("Calculate Total"):

        try:
            expense_list = [float(x) for x in expenses.split(",")]
            total = sum(expense_list)

            st.success(f"Total Expense: ₹{total}")

        except:
            st.error("Enter valid numbers")

# 6 BMI Calculator
elif menu == "BMI Calculator":

    st.header("⚕ BMI Calculator")

    weight = st.number_input("Weight (kg)", min_value=1.0)

    height = st.number_input(
        "Height (meters)",
        min_value=0.1,
        format="%.2f"
    )

    if st.button("Calculate BMI"):

        bmi = weight / (height ** 2)

        st.success(f"BMI = {round(bmi,2)}")

        if bmi < 18.5:
            st.info("Underweight")

        elif bmi < 25:
            st.info("Normal Weight")

        elif bmi < 30:
            st.info("Overweight")

        else:
            st.info("Obese")

# 7 File Renamer Tool
elif menu == "File Renamer Tool":

    st.header("📂 File Renamer Tool")

    old_name = st.text_input("Old File Name")

    new_name = st.text_input("New File Name")

    if st.button("Rename File"):

        if old_name and new_name:
            st.success(
                f"File renamed from {old_name} to {new_name}"
            )
        else:
            st.error("Enter both file names")

# 8 Text Analyzer
elif menu == "Text Analyzer":

    st.header("📝 Text Analyzer")

    text = st.text_area("Enter Text")

    if st.button("Analyze Text"):

        if text.strip() == "":
            st.error("Please enter text")

        else:
            words = len(text.split())
            characters = len(text)

            st.success(f"Words: {words}")
            st.success(f"Characters: {characters}")