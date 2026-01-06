import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Marks Analysis", layout="wide")

st.title("📊 Student Marks Analysis App")

# File uploader
uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file is not None:
    # Read CSV
    df = pd.read_csv(uploaded_file)

    st.subheader("📄 Uploaded Data")
    st.dataframe(df)

    # Subject filter
    st.sidebar.header("🔍 Filter Options")
    subjects = df["Subject"].unique()
    selected_subject = st.sidebar.selectbox("Select Subject", ["All"] + list(subjects))

    if selected_subject != "All":
        df = df[df["Subject"] == selected_subject]

    # Statistics
    st.subheader("📈 Statistics")

    col1, col2, col3 = st.columns(3)

    with col1:
        avg_marks = df.groupby("Subject")["Marks"].mean()
        st.write("### 📊 Average Marks")
        st.dataframe(avg_marks)

    with col2:
        highest = df.loc[df["Marks"].idxmax()]
        st.write("### 🏆 Highest Marks")
        st.write(highest)

    with col3:
        lowest = df.loc[df["Marks"].idxmin()]
        st.write("### 🔻 Lowest Marks")
        st.write(lowest)

    # Bar chart
    st.subheader("📊 Marks Bar Chart")
    chart_data = df.groupby("Name")["Marks"].sum()
    st.bar_chart(chart_data)

else:
    st.info("👆 Please upload a CSV file to continue")