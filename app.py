
import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="EduPro Analytics Dashboard",
    page_icon="📚",
    layout="wide"
)

# --------------------------------
# LOAD EXCEL DATA
# --------------------------------

file_path = r"C:\Users\nathu\Downloads\EduPro Online Platform.xlsx"

@st.cache_data
def load_data(path):
    teachers = pd.read_excel(path, sheet_name="Teachers")
    courses = pd.read_excel(path, sheet_name="Courses")
    transactions = pd.read_excel(path, sheet_name="Transactions")
    return teachers, courses, transactions

try:
    teachers, courses, transactions = load_data(file_path)

except Exception as e:
    st.error(f"Excel Loading Error: {e}")
    st.stop()

# --------------------------------
# DASHBOARD TITLE
# --------------------------------

st.title("📚 EduPro Analytics Dashboard")
st.subheader(
    "Instructor Performance and Course Quality Evaluation"
)

st.markdown("---")

# --------------------------------
# SIDEBAR FILTERS
# --------------------------------

st.sidebar.title("🔎 Dashboard Filters")

# Expertise Filter
expertise_options = sorted(
    teachers["Expertise"].dropna().unique().tolist()
)

selected_expertise = st.sidebar.multiselect(
    "Select Instructor Expertise",
    expertise_options,
    default=expertise_options
)

# Course Category Filter
category_options = sorted(
    courses["CourseCategory"].dropna().unique().tolist()
)

selected_category = st.sidebar.multiselect(
    "Select Course Category",
    category_options,
    default=category_options
)

# Course Level Filter
level_options = sorted(
    courses["CourseLevel"].dropna().unique().tolist()
)

selected_level = st.sidebar.multiselect(
    "Select Course Level",
    level_options,
    default=level_options
)

# Teacher Rating Slider
teacher_rating_range = st.sidebar.slider(
    "Teacher Rating Range",
    min_value=1.0,
    max_value=5.0,
    value=(1.0, 5.0),
    step=0.1
)

# Course Rating Slider
course_rating_range = st.sidebar.slider(
    "Course Rating Range",
    min_value=1.0,
    max_value=5.0,
    value=(1.0, 5.0),
    step=0.1
)

# --------------------------------
# APPLY FILTERS
# --------------------------------

filtered_teachers = teachers[
    (teachers["Expertise"].isin(selected_expertise)) &
    (teachers["TeacherRating"] >= teacher_rating_range[0]) &
    (teachers["TeacherRating"] <= teacher_rating_range[1])
].copy()

filtered_courses = courses[
    (courses["CourseCategory"].isin(selected_category)) &
    (courses["CourseLevel"].isin(selected_level)) &
    (courses["CourseRating"] >= course_rating_range[0]) &
    (courses["CourseRating"] <= course_rating_range[1])
].copy()

# Filter transactions according to selected teachers and courses
filtered_transactions = transactions[
    transactions["TeacherID"].isin(filtered_teachers["TeacherID"]) &
    transactions["CourseID"].isin(filtered_courses["CourseID"])
].copy()

st.sidebar.markdown("---")
st.sidebar.write("Filters applied successfully!")

# --------------------------------
# KPI SECTION
# --------------------------------

st.header("📊 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

avg_teacher_rating = filtered_teachers["TeacherRating"].mean()
avg_course_rating = filtered_courses["CourseRating"].mean()
avg_experience = filtered_teachers["YearsOfExperience"].mean()
total_enrollments = len(filtered_transactions)

col1.metric(
    "Average Teacher Rating",
    f"{avg_teacher_rating:.2f}" if pd.notna(avg_teacher_rating) else "N/A"
)

col2.metric(
    "Average Course Rating",
    f"{avg_course_rating:.2f}" if pd.notna(avg_course_rating) else "N/A"
)

col3.metric(
    "Average Experience",
    f"{avg_experience:.2f} Years" if pd.notna(avg_experience) else "N/A"
)

col4.metric(
    "Total Transactions",
    f"{total_enrollments:,}"
)

st.markdown("---")

# --------------------------------
# 1. INSTRUCTOR PERFORMANCE LEADERBOARD
# --------------------------------

st.header("🏆 Instructor Performance Leaderboard")

if not filtered_teachers.empty:

    top_teachers = filtered_teachers.sort_values(
        "TeacherRating",
        ascending=False
    ).head(10)

    fig1 = px.bar(
        top_teachers.sort_values("TeacherRating"),
        x="TeacherRating",
        y="TeacherName",
        orientation="h",
        color="TeacherRating",
        text_auto=".2f",
        title="Top 10 Instructors by Teacher Rating"
    )

    st.plotly_chart(fig1, use_container_width=True)

    st.dataframe(
        top_teachers[
            ["TeacherName", "Expertise",
             "YearsOfExperience", "TeacherRating"]
        ],
        use_container_width=True,
        hide_index=True
    )

else:
    st.warning("No instructors available for selected filters.")

# --------------------------------
# 2. EXPERIENCE VS RATING SCATTER PLOT
# --------------------------------

st.markdown("---")
st.header("📈 Experience vs Teacher Rating")

if not filtered_teachers.empty:

    fig2 = px.scatter(
        filtered_teachers,
        x="YearsOfExperience",
        y="TeacherRating",
        color="Expertise",
        hover_name="TeacherName",
        title="Teaching Experience vs Teacher Rating",
        trendline="ols"
    )

    st.plotly_chart(fig2, use_container_width=True)

else:
    st.warning("No data available for Experience Analysis.")

# --------------------------------
# 3. COURSE QUALITY HEATMAP
# --------------------------------

st.markdown("---")
st.header("🔥 Course Quality Heatmap")

if not filtered_courses.empty:

    heatmap_data = filtered_courses.pivot_table(
        index="CourseCategory",
        columns="CourseLevel",
        values="CourseRating",
        aggfunc="mean"
    )

    fig3 = px.imshow(
        heatmap_data,
        text_auto=".2f",
        aspect="auto",
        color_continuous_scale="RdYlGn",
        labels={
            "x": "Course Level",
            "y": "Course Category",
            "color": "Average Rating"
        },
        title="Average Course Rating: Category vs Level"
    )

    st.plotly_chart(fig3, use_container_width=True)

else:
    st.warning("No course data available for Heatmap.")

# --------------------------------
# 4. EXPERTISE-WISE PERFORMANCE
# --------------------------------

st.markdown("---")
st.header("🎯 Expertise-wise Performance Comparison")

if not filtered_teachers.empty:

    expertise_data = (
        filtered_teachers
        .groupby("Expertise", as_index=False)
        .agg(
            Average_Teacher_Rating=("TeacherRating", "mean"),
            Average_Experience=("YearsOfExperience", "mean"),
            Number_of_Teachers=("TeacherID", "nunique")
        )
        .sort_values("Average_Teacher_Rating", ascending=False)
    )

    fig4 = px.bar(
        expertise_data,
        x="Expertise",
        y="Average_Teacher_Rating",
        color="Average_Teacher_Rating",
        text_auto=".2f",
        title="Average Teacher Rating by Expertise"
    )

    st.plotly_chart(fig4, use_container_width=True)

    st.dataframe(
        expertise_data,
        use_container_width=True,
        hide_index=True
    )

else:
    st.warning("No expertise data available.")

# --------------------------------
# 5. COURSE CATEGORY PERFORMANCE
# --------------------------------

st.markdown("---")
st.header("📚 Course Category Performance")

if not filtered_courses.empty:

    category_rating = (
        filtered_courses
        .groupby("CourseCategory", as_index=False)
        ["CourseRating"].mean()
        .sort_values("CourseRating", ascending=False)
    )

    fig5 = px.bar(
        category_rating,
        x="CourseCategory",
        y="CourseRating",
        color="CourseRating",
        text_auto=".2f",
        title="Average Course Rating by Category"
    )

    st.plotly_chart(fig5, use_container_width=True)

else:
    st.warning("No category data available.")

# --------------------------------
# 6. ENROLLMENT ANALYSIS
# --------------------------------

st.markdown("---")
st.header("🎓 Enrollment Analysis")

if not filtered_transactions.empty:

    enrollment_data = (
        filtered_transactions
        .groupby("TeacherID")
        .size()
        .reset_index(name="Transactions")
    )

    enrollment_data = enrollment_data.merge(
        filtered_teachers[
            ["TeacherID", "TeacherName", "TeacherRating"]
        ],
        on="TeacherID",
        how="left"
    )

    enrollment_data = enrollment_data.sort_values(
        "Transactions",
        ascending=False
    )

    fig6 = px.bar(
        enrollment_data.head(10),
        x="TeacherName",
        y="Transactions",
        color="TeacherRating",
        text="Transactions",
        title="Top 10 Instructors by Transaction Count"
    )

    st.plotly_chart(fig6, use_container_width=True)

else:
    st.warning("No transaction data available for selected filters.")

# --------------------------------
# FOOTER
# --------------------------------

st.markdown("---")

st.success(
    "EduPro Analytics Dashboard Loaded Successfully!"
)

st.caption(
    "Instructor Performance and Course Quality Evaluation | EduPro"
)
