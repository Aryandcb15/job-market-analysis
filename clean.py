import pandas as pd
import re

df = pd.read_csv('DataAnalyst.csv')

# Drop unnamed column
df = df.drop(columns=['Unnamed: 0'])

# Clean salary - extract min and max
df['Salary Estimate'] = df['Salary Estimate'].str.replace('(Glassdoor est.)', '', regex=False).str.strip()
df['Salary Min'] = df['Salary Estimate'].str.extract(r'\$(\d+)K').astype(float) * 1000
df['Salary Max'] = df['Salary Estimate'].str.extract(r'-\$(\d+)K').astype(float) * 1000
df['Salary Avg'] = (df['Salary Min'] + df['Salary Max']) / 2

# Detect skills in job description
skills = ['Python', 'SQL', 'Tableau', 'Excel', 'Power BI', 'R', 'Machine Learning', 'AWS']
for skill in skills:
    df[skill] = df['Job Description'].str.contains(skill, case=False).astype(int)

# Clean rating
df['Rating'] = pd.to_numeric(df['Rating'], errors='coerce')
df = df[df['Rating'] > 0]

df.to_csv('jobs_clean.csv', index=False)
print("Done! Shape:", df.shape)
print(df[skills].sum().sort_values(ascending=False))