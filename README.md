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


For this analysis, I used the Student Performance Factors dataset. This dataset contains information on various academic, socioeconomic, and lifestyle factors affecting students' exam scores.1. Data CleaningThe dataset was inspected for missing values and inconsistencies:Missing Values: Categorical features such as Teacher_Quality, Parental_Education_Level, and Distance_from_Home had small amounts of missing data (approx. 1% each). These were filled using the Mode (the most frequent value) of each column to maintain the dataset size.Duplicates: The dataset was checked for duplicates, and no significant issues were found.Final Result: A clean dataset with 6,607 records and 20 features was produced.2. Statistical AnalysisBasic statistics provide a quick look at the "average" student profile:Exam Scores: The average exam score is $67.24$, with a standard deviation of $3.89$. Scores range from $55$ to $101$.Study Habits: On average, students study for about $20$ hours and sleep $7$ hours.Attendance: Average attendance is roughly $80\%$.Categorical Trends: Most students in this dataset attend public schools, have internet access, and come from families with "Low" to "Medium" income levels.3. Key Findings and VisualizationsA. Score DistributionThe distribution of exam scores is approximately normal (bell-shaped), centered around $67$. This suggests a consistent grading scale across the student population.B. Correlation PatternsThe correlation heatmap reveals which factors are most closely tied to academic success.Hours Studied: Shows a strong positive correlation with exam scores ($r \approx 0.45$).Attendance: There is a significant positive relationship between attending class and high scores.Previous Scores: Past performance is one of the strongest predictors of current exam results.C. Impact of Study TimeThe scatter plot below confirms that as Hours Studied increases, the Exam Score tends to rise linearly. This is one of the most influential controllable factors in student success.D. Socioeconomic FactorsThe box plot of Family Income shows that while students from all backgrounds can achieve high scores, those from high-income families tend to have a slightly higher median score and less variance, potentially due to better access to resources.Data FilesThe cleaned version of the dataset is available for further use:Cleaned_StudentPerformanceFactors.csv (contains the imputed values and is ready for machine learning).
