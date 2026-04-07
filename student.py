# The dataset 'StudentPerformanceFactors.csv' should be present in the same directory as this script.
# Expected columns include: [list the expected columns, e.g., 'gender', 'age', 'study_time', ...].
# Source: [briefly describe where the dataset comes from, e.g., "collected from school records" or "downloaded from Kaggle"].

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
import os

csv_path = 'StudentPerformanceFactors.csv'
if not os.path.isfile(csv_path):
	print(f"Error: File '{csv_path}' not found. Please check the file path.")
	exit(1)

df = pd.read_csv(csv_path)

# Initial inspection
print("--- Data Info ---")
df.info()
print("\n--- Missing Values ---")
print(df.isnull().sum())
print("\n--- Head of Data ---")
print(df.head())

# 1. Handle Missing Values
# Fill categorical missing values with the mode
for col in ['Teacher_Quality', 'Parental_Education_Level', 'Distance_from_Home']:
    df[col] = df[col].fillna(df[col].mode()[0])

# Verify cleaning
print("Missing values after cleaning:")
print(df.isnull().sum())

# 2. Basic Statistical Analysis
print("\n--- Summary Statistics (Numeric) ---")
print(df.describe())

print("\n--- Summary Statistics (Categorical) ---")
print(df.describe(include=['O']))

# 3. Visualization
sns.set(style="whitegrid")

# Figure 1: Distribution of Exam Scores
plt.figure(figsize=(10, 6))
sns.histplot(df['Exam_Score'], kde=True, color='teal')
plt.title('Distribution of Exam Scores')
plt.xlabel('Exam Score')
plt.ylabel('Frequency')
plt.savefig('exam_score_dist.png')
plt.close()

# Figure 2: Correlation Heatmap (Numeric features)
plt.figure(figsize=(12, 8))
numeric_cols = df.select_dtypes(include=['int64']).columns
correlation_matrix = df[numeric_cols].corr()
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Correlation Matrix of Student Performance Factors')
plt.savefig('correlation_heatmap.png')
plt.close()

# Figure 3: Hours Studied vs Exam Score (Scatter plot with Regression line)
plt.figure(figsize=(10, 6))
sns.regplot(x='Hours_Studied', y='Exam_Score', data=df, scatter_kws={'alpha':0.3}, line_kws={'color':'red'})
plt.title('Hours Studied vs Exam Score')
plt.xlabel('Hours Studied')
plt.ylabel('Exam Score')
plt.savefig('hours_vs_score.png')
plt.close()

# Figure 4: Family Income vs Exam Score (Box plot)
plt.figure(figsize=(10, 6))
sns.boxplot(x='Family_Income', y='Exam_Score', data=df, palette='Set2', order=['Low', 'Medium', 'High'])
plt.title('Family Income Impact on Exam Score')
plt.xlabel('Family Income')
plt.ylabel('Exam Score')
plt.savefig('income_vs_score.png')
plt.close()

# Save cleaned data
df.to_csv('Cleaned_StudentPerformanceFactors.csv', index=False)

