
import streamlit as st
import pandas as pd

from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier


# Load the Iris dataset

@st.cache_data
def load_data():
    iris = load_iris()

    df = pd.DataFrame(
        iris.data,
        columns=iris.feature_names
    )

    df["species"] = iris.target

    return df, iris.target_names


df, target_names = load_data()


# Train the machine learning model

model = RandomForestClassifier()

model.fit(df.iloc[:, :-1], df["species"])


# Streamlit application

st.title("Iris Species Classification")

st.sidebar.header("Input Features")


# Create input sliders

sepal_length = st.sidebar.slider(
    "Sepal Length",
    float(df["sepal length (cm)"].min()),
    float(df["sepal length (cm)"].max())
)

sepal_width = st.sidebar.slider(
    "Sepal Width",
    float(df["sepal width (cm)"].min()),
    float(df["sepal width (cm)"].max())
)

petal_length = st.sidebar.slider(
    "Petal Length",
    float(df["petal length (cm)"].min()),
    float(df["petal length (cm)"].max())
)

petal_width = st.sidebar.slider(
    "Petal Width",
    float(df["petal width (cm)"].min()),
    float(df["petal width (cm)"].max())
)


# Collect user input

input_data = [
    sepal_length,
    sepal_width,
    petal_length,
    petal_width
]


# Make predictions

# Collect user input
input_data = [
    sepal_length,
    sepal_width,
    petal_length,
    petal_width
]

# Convert input into a DataFrame
input_df = pd.DataFrame(
    [input_data],
    columns=df.columns[:-1]
)

# Make prediction
prediction = model.predict(input_df)

predicted_species = target_names[prediction[0]]

# Display prediction
st.write("Predicted Species:", predicted_species)


