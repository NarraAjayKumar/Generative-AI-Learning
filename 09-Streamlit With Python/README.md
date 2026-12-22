# 09 - Streamlit With Python

## Overview

This section covers the development of interactive web applications using Streamlit and the integration of machine learning models with user-friendly web interfaces.

## Topics Covered

| No. | Topic | Key Concepts |
|---|---|---|
| 01 | Getting Started With Streamlit | Application development, DataFrames, charts, interactive widgets, and CSV file uploading |
| 02 | ML Application With Streamlit | Iris dataset, Random Forest classification, data caching, sidebar widgets, and interactive predictions |

## Practical Implementations

### 1. Streamlit Fundamentals

- Creating and running Streamlit applications
- Displaying text, titles, and Pandas DataFrames
- Visualizing numerical data using line charts
- Implementing text inputs, sliders, and select boxes
- Uploading and processing CSV files

### 2. Iris Flower Classification Application

An interactive machine learning application that predicts Iris flower species based on four numerical input features.

**Input Features:**

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

**Output Classes:**

- Iris Setosa
- Iris Versicolor
- Iris Virginica

**Implementation:**

- Loading the built-in Iris dataset using Scikit-learn
- Preparing data using Pandas
- Implementing Streamlit data caching
- Training a Random Forest Classifier
- Collecting input through sidebar sliders
- Converting user inputs into a DataFrame with matching feature names
- Displaying interactive classification results

## Technologies Used

- Python 3.12
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Visual Studio Code
- Jupyter Notebook
- Conda

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Running the Applications

Basic Streamlit application:

```bash
streamlit run app.py
```

Interactive widgets application:

```bash
streamlit run widgets.py
```

Iris classification application:

```bash
streamlit run classification.py
```

The applications are accessible locally at:

http://localhost:8501

## Learning Outcomes

- Develop interactive web applications using Python.
- Implement data visualization and user input components.
- Process uploaded CSV files.
- Integrate machine learning models with web applications.
- Utilize caching to reduce redundant data-loading operations.
- Generate interactive classification predictions.
- Build foundational skills for developing Generative AI applications using Streamlit.

---

[Back to Main Repository](../README.md)
