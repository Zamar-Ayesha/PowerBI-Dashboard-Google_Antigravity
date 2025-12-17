import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3
import os
from datetime import datetime

def run_etl():
    # --- EXTRACT ---
    print("Extracting data...")
    try:
        df = pd.read_csv('employees_raw.csv')
    except FileNotFoundError:
        print("Error: employees_raw.csv not found. Run generate_data.py first.")
        return

    # --- TRANSFORM ---
    print("Transforming data...")
    # Handle missing values: Fill missing performance scores with the median
    df['PerformanceScore'] = df['PerformanceScore'].fillna(df['PerformanceScore'].median())
    
    # Calculate Tenure
    df['JoinDate'] = pd.to_datetime(df['JoinDate'])
    now = pd.Timestamp.now()
    df['TenureYears'] = ((now - df['JoinDate']).dt.days / 365.25).round(1)
    
    # Salary Band
    def categorize_salary(salary):
        if salary < 70000: return 'Low'
        elif salary < 120000: return 'Medium'
        else: return 'High'
    
    df['SalaryBand'] = df['Salary'].apply(categorize_salary)
    
    # --- LOAD ---
    print("Loading data...")
    df.to_csv('employees_clean.csv', index=False)
    
    # Load to SQLite
    conn = sqlite3.connect('company_data.db')
    df.to_sql('employees', conn, if_exists='replace', index=False)
    conn.close()
    
    # --- VISUALIZE ---
    print("Generating visualizations...")
    os.makedirs('dashboard_report', exist_ok=True)
    sns.set_style("whitegrid")  # Set seaborn style (note: there is no 'seaborn' style anymore in recent versions, use whitegrid or darkgrid)
    
    # 1. Salary Distribution
    plt.figure(figsize=(10, 6))
    sns.histplot(data=df, x='Salary', hue='Department', element="step", stat="density", common_norm=False)
    plt.title('Salary Distribution by Department')
    plt.xlabel('Salary ($)')
    plt.savefig('dashboard_report/salary_distribution.png')
    plt.close()
    
    # 2. Department Headcount
    plt.figure(figsize=(10, 6))
    dept_counts = df['Department'].value_counts().reset_index()
    dept_counts.columns = ['Department', 'Count'] # Fix potential renaming issue if pandas version differs
    sns.barplot(data=dept_counts, x='Department', y='Count', palette='viridis')
    plt.title('Headcount by Department')
    plt.ylabel('Number of Employees')
    plt.savefig('dashboard_report/dept_headcount.png')
    plt.close()
    
    # 3. Performance vs Salary
    plt.figure(figsize=(10, 6))
    sns.boxplot(data=df, x='PerformanceScore', y='Salary', palette='coolwarm')
    plt.title('Salary Distribution by Performance Score')
    plt.savefig('dashboard_report/salary_vs_performance.png')
    plt.close()

    print("ETL and Visualization complete. Check 'employees_clean.csv', 'company_data.db' and 'dashboard_report/' folder.")

if __name__ == "__main__":
    run_etl()
