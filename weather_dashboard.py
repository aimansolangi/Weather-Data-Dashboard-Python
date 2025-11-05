import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Set page title
st.set_page_config(page_title="Weather Data Dashboard", layout="wide")

# Title and intro
st.title("🌤️ Weather Data Dashboard")
st.write("Upload a CSV file containing weather data to visualize and analyze it easily.")

# File uploader
uploaded_file = st.file_uploader("Upload your weather CSV file", type=["csv"])

if uploaded_file is not None:
    # Read CSV
    df = pd.read_csv(uploaded_file)
    st.success("✅ File uploaded successfully!")

    # Show data preview
    st.subheader("📋 Data Preview")
    st.dataframe(df.head())

    # Show basic statistics
    st.subheader("📊 Data Summary")
    st.write(df.describe())

    # Choose columns for visualization
    numeric_cols = df.select_dtypes(['float64', 'int64']).columns.tolist()
    if len(numeric_cols) > 0:
        st.subheader("📈 Graphs")
        x_col = st.selectbox("Select X-axis column", options=df.columns)
        y_col = st.selectbox("Select Y-axis column", options=numeric_cols)

        # Choose chart type
        chart_type = st.radio("Select chart type:", ["Line Chart", "Bar Chart", "Scatter Plot"])

        # Plot chart
        fig, ax = plt.subplots(figsize=(8, 4))
        if chart_type == "Line Chart":
            ax.plot(df[x_col], df[y_col], color='skyblue', linewidth=2)
        elif chart_type == "Bar Chart":
            ax.bar(df[x_col], df[y_col], color='lightgreen')
        else:
            ax.scatter(df[x_col], df[y_col], color='coral')

        ax.set_xlabel(x_col)
        ax.set_ylabel(y_col)
        ax.set_title(f"{chart_type} of {y_col} vs {x_col}")
        st.pyplot(fig)
    else:
        st.warning("No numeric columns found for plotting!")
else:
    st.info("Please upload a CSV file to get started.")
