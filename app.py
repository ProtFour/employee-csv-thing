import streamlit as st
import pandas as pd

st.title("📊Employee Dashboard")
st.divider()

st.subheader("📂Upload Employee Data")
uploadedFile = st.file_uploader("Insert your employee data (CSV only)",type=["csv"])

if uploadedFile is not None:
    df = pd.read_csv(uploadedFile)
    print(df)
    st.write(f"{len(df)} employees")
    st.subheader("📓Complete Employee Dataset")
    st.dataframe(df)
    st.divider()

    st.subheader("📉Attendance Summary")
    st.write("Employee count for each job:")
    deptCounts = df['Department'].value_counts()
    st.write(deptCounts)
    st.write("Average attendance:")
    attCounts = df['Attendance'].mean()
    st.write(attCounts)
    st.divider()

    st.subheader("⚠️Employees with Low Attendance")
    lowAtt = df[df['Attendance'] < 75]
    st.dataframe(lowAtt)
    st.subheader("🚨 Irregular Employees")
    irrAtt = df[df['Status'] == 'Irregular']
    st.dataframe(irrAtt)