
# Interactive Streamlit Widgets

import streamlit as st
import pandas as pd

# Title
st.title("Streamlit Widgets")

# Text input
name = st.text_input("Enter your name")

if name:
    st.write(f"Hello, {name}")

# Slider
age = st.slider("Select your age", 0, 100, 25)

st.write(f"Your age is {age}")

# Select box
options = ["Python", "Java", "C", "C++", "JavaScript"]

choice = st.selectbox(
    "Choose your favorite programming language",
    options
)

st.write(f"You selected {choice}")

# Create a dataframe
data = {
    "Name": ["Ajay", "Krish", "John"],
    "Age": [22, 32, 25],
    "City": ["Bengaluru", "Hyderabad", "Chennai"]
}

df = pd.DataFrame(data)

st.write(df)

# Create a sample CSV file
df.to_csv("sample_data.csv", index=False)

# File uploader
uploaded_file = st.file_uploader(
    "Choose a CSV file",
    type="csv"
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write(df)
