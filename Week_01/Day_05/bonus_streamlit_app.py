# Week 1 - Day 5: Employee Data Analysis & Visualisation

## How to Run This Project
1. Activate the virtual environment:
   `powershell
   & d:\YOHO\YOHO_FDE_Training\.venv\Scripts\Activate.ps1
   `
2. Install dependencies:
   `powershell
   pip install -r requirements.txt
   `
3. Run 	ask1_data_cleaning.ipynb to clean employees_1480.csv and save clean_data.csv.
4. Run 	ask2_exploratory_analysis.ipynb for summary stats, correlations, and department budget merges.
5. Run 	ask3_five_visualisations.ipynb to generate the 5 charts in eports/figures/ and view the summary report (	ask3_five_visualisations.html).
6. (Bonus) Launch the Streamlit dashboard:
   `powershell
   streamlit run bonus_streamlit_app.py
   `
"@ | Out-File -FilePath README.md -Encoding utf8

# 4. Write the Bonus Streamlit app displaying two charts
@"
import streamlit as st
import pandas as pd

st.title("Employee Compensation & Workforce Dashboard")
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
