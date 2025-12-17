import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_data(num_records=1000):
    np.random.seed(42)
    random.seed(42)

    departments = ['Sales', 'Engineering', 'HR', 'Marketing', 'Finance', 'Operations']
    roles = ['Associate', 'Senior', 'Lead', 'Manager', 'Director']
    locations = ['New York', 'San Francisco', 'London', 'Bangalore', 'Remote']
    
    data = []
    
    start_date = datetime(2015, 1, 1)
    
    for i in range(num_records):
        emp_id = 1000 + i
        dept = random.choice(departments)
        role = random.choice(roles)
        loc = random.choice(locations)
        
        # Salary logic based on role
        base_salary = {
            'Associate': 50000,
            'Senior': 80000,
            'Lead': 110000,
            'Manager': 130000,
            'Director': 180000
        }
        salary = int(np.random.normal(base_salary[role], 10000))
        
        # Join date
        days_offset = random.randint(0, 365 * 8)
        join_date = start_date + timedelta(days=days_offset)
        
        # Performance score (1-5)
        perf_score = np.random.choice([1, 2, 3, 4, 5], p=[0.05, 0.1, 0.4, 0.3, 0.15])
        
        # Introduce some missing values
        if random.random() < 0.02:
            perf_score = np.nan
            
        data.append([emp_id, f"Employee_{i}", dept, role, salary, join_date, perf_score, loc])

    df = pd.DataFrame(data, columns=['ID', 'Name', 'Department', 'Role', 'Salary', 'JoinDate', 'PerformanceScore', 'Location'])
    df.to_csv('employees_raw.csv', index=False)
    print(f"Generated employees_raw.csv with {num_records} records.")

if __name__ == "__main__":
    generate_data()
