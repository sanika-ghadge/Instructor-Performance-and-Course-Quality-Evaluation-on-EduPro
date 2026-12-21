# Instructor Performance and Course Quality Evaluation on EduPro

## Project Overview

This project focuses on evaluating instructor performance and course quality on the EduPro online learning platform using data analytics.

The project analyzes instructor ratings, teaching experience, course ratings, expertise areas, and transaction records to understand teaching effectiveness and course quality.

An interactive Streamlit dashboard is developed to visualize the analysis and help users explore important performance metrics.

## Project Objectives

- Evaluate instructor performance based on ratings and teaching experience.
- Analyze course quality across different categories and levels.
- Compare instructor performance across expertise areas.
- Examine the relationship between teaching experience and instructor ratings.
- Identify important patterns and insights from the available dataset.
- Develop an interactive dashboard for data-driven analysis.

## Dataset Description

The project uses an Excel workbook named **EduPro Online Platform.xlsx**, which contains four sheets:

| Sheet Name | Description | Number of Records |
|---|---|---:|
| Users | User information | 3,000 |
| Teachers | Instructor information | 60 |
| Courses | Course information | 60 |
| Transactions | Transaction records | 10,000 |

### Important Dataset Columns

**Teachers:**
- TeacherID
- TeacherName
- Age
- Gender
- Expertise
- YearsOfExperience
- TeacherRating

**Courses:**
- CourseID
- CourseName
- CourseCategory
- CourseLevel
- CourseRating

**Transactions:**
- TransactionID
- CourseID
- TeacherID

The dashboard primarily uses the Teachers, Courses, and Transactions sheets.

## Technologies Used

- Python
- Pandas
- Streamlit
- Plotly
- OpenPyXL
- Statsmodels
- Jupyter Notebook
- Anaconda Navigator

## Data Analysis Methodology

The project follows these steps:

1. Data Loading – Importing Excel sheets using Pandas.
2. Data Inspection – Understanding dataset structure, columns, and records.
3. Data Cleaning – Checking missing values, duplicates, and data consistency.
4. Data Integration – Combining teacher, course, and transaction datasets using common IDs.
5. Exploratory Data Analysis (EDA) – Analyzing instructor ratings, teaching experience, course quality, and expertise.
6. Data Visualization – Creating charts and graphs to identify patterns.
7. Dashboard Development – Building an interactive Streamlit dashboard.

## Streamlit Dashboard Features

### 1. Key Performance Indicators (KPIs)
- Average Teacher Rating
- Average Course Rating
- Average Teaching Experience
- Total Transactions

### 2. Instructor Performance Leaderboard
Displays the top 10 instructors based on their teacher ratings.

### 3. Experience vs Teacher Rating
A scatter plot showing the relationship between teaching experience and instructor ratings, with expertise information and a trendline.

### 4. Course Quality Heatmap
Visualizes average course ratings across different course categories and course levels.

### 5. Expertise-wise Performance Comparison
Compares:
- Average Teacher Rating
- Average Years of Experience
- Number of Teachers

### 6. Course Category Performance
Analyzes average course ratings across different course categories.

### 7. Enrollment / Transaction Analysis
Displays transaction activity associated with instructors.

### 8. Interactive Filters
Users can filter dashboard results using:
- Instructor Expertise
- Course Category
- Course Level
- Teacher Rating Range
- Course Rating Range

## Key Performance Metrics

The dashboard provides important performance indicators to help understand instructor effectiveness and course quality.

The analysis focuses on:
- Instructor rating distribution
- Teaching experience and instructor rating relationship
- Course category performance
- Course quality by course level
- Expertise-wise instructor performance
- Transaction activity by instructor rating group

## How to Run the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
```

### Step 2: Navigate to the Project Folder

```bash
cd YOUR-REPOSITORY
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit Application

```bash
streamlit run app.py
```

The dashboard will open in your browser, usually at:

```text
http://localhost:8501
```

## Requirements

Create a `requirements.txt` file containing:

```text
streamlit
pandas
plotly
openpyxl
statsmodels
```

## Project Outcomes

- Provides insights into instructor performance.
- Helps evaluate course quality across categories and levels.
- Identifies patterns between teaching experience and instructor ratings.
- Enables expertise-wise performance comparisons.
- Provides an interactive dashboard for exploring analytics.
- Supports data-driven decisions for improving online learning quality.

## Recommendations

- Identify teaching practices associated with higher instructor ratings.
- Provide professional development opportunities for instructors.
- Review courses with comparatively lower ratings.
- Monitor course quality across categories and levels.
- Use learner feedback to improve teaching and course content.

## Future Scope

- Include detailed learner satisfaction analysis.
- Analyze course completion and engagement rates.
- Add time-based transaction analysis.
- Develop predictive models if sufficient data becomes available.
- Introduce additional instructor and course performance metrics.

## Important Notes

- Transaction records are treated as a proxy for enrollment activity.
- Correlation does not imply causation.
- The findings are based on the available dataset and its limitations.
- The Excel dataset must be available at the file path configured in `app.py`.

## Author 
**Sanika Ghadge**

**Thank You!**
