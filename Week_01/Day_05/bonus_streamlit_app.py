import streamlit as st
import pandas as pd

st.title("Employee Compensation and Workforce Dashboard")
st.write("Week 1 - Day 5 Bonus Challenge: Interactive Chart Display")

df = pd.read_csv("clean_data.csv")
st.dataframe(df.head(20))

col1, col2 = st.columns(2)
with col1:
    st.subheader("Average Monthly Income by Department")
    st.image("reports/figures/1_bar_avg_salary_dept.png")
with col2:
    st.subheader("Monthly Income Distribution")
    st.image("reports/figures/2_histogram_salary_dist.png")
