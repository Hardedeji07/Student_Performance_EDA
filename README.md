# Student_Performance_EDA
This dataset contains 6,607 records of students, detailing various factors that influence their final exam scores. It is a multivariate dataset consisting of 20 features, including academic habits, socioeconomic status, and school environments.


📊 Data Dictionary
The data is categorized into three main types of features:

Academic Factors: * Hours_Studied: Number of hours spent studying per week.

Attendance: Percentage of classes attended.

Tutoring_Sessions: Number of additional tutoring sessions attended per month.

Previous_Scores: Performance in prior examinations.

Socioeconomic & Environmental Factors:

Family_Income: Categorized as Low, Medium, or High.

Parental_Education_Level: High School, College, or Postgraduate.

Access_to_Resources: Availability of educational materials (High, Medium, Low).

School_Type: Public vs. Private institutions.

Lifestyle & Behavioral Factors:

Sleep_Hours: Average hours of sleep per night.

Physical_Activity: Average hours of exercise per week.

Motivation_Level: Student's self-reported motivation (Low, Medium, High).

🛠️ Data Preprocessing
To ensure the integrity of the statistical analysis, the following steps were taken:

Handling Missing Values: Missing entries in Teacher_Quality, Parental_Education_Level, and Distance_from_Home were handled using Mode Imputation to preserve the distribution of categorical variables.

Normalization/Formatting: Column names were standardized, and categorical strings were verified for consistency.

Feature Selection: Identified key numerical drivers for correlation analysis.

💡 Key Insights from the Data
The Power of Effort: A strong positive correlation exists between Hours_Studied and Exam_Score.

Prior Success: Previous_Scores serve as a significant predictor for current performance, suggesting that academic momentum is real.

Attendance Matters: High attendance rates are consistently linked to scores above the 75th percentile.

Resource Gap: Students with "High" Access_to_Resources and "High" Family_Income show less variance in scores, indicating a more stable academic environment.

📂 File Structure
StudentPerformanceFactors.csv: The original raw dataset.


