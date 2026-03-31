import streamlit as st
import pandas as pd

# Title
st.title("Employee Payroll Management System")

# Initialize session state
if "employees" not in st.session_state:
    st.session_state.employees = []

# Sidebar for input
st.sidebar.header("Add Employee Details")

name = st.sidebar.text_input("Employee Name")
emp_id = st.sidebar.text_input("Employee ID")
basic_salary = st.sidebar.number_input("Basic Salary", min_value=0.0)
allowances = st.sidebar.number_input("Allowances", min_value=0.0)
deductions = st.sidebar.number_input("Deductions", min_value=0.0)

# Salary calculation
def calculate_salary(basic, allow, deduct):
    return basic + allow - deduct

# Add employee button
if st.sidebar.button("Add Employee"):
    net_salary = calculate_salary(basic_salary, allowances, deductions)
    
    employee = {
        "ID": emp_id,
        "Name": name,
        "Basic Salary": basic_salary,
        "Allowances": allowances,
        "Deductions": deductions,
        "Net Salary": net_salary
    }
    
    st.session_state.employees.append(employee)
    st.sidebar.success("Employee Added Successfully!")

# Display employees
st.header("Payroll Data")

if st.session_state.employees:
    df = pd.DataFrame(st.session_state.employees)
    st.dataframe(df)

    # Download option
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button("Download Payroll as CSV", csv, "payroll.csv", "text/csv")
else:
    st.info("No employee records available.")