import streamlit as st
import pandas as pd
from datetime import datetime

from utils.loader import load_data
from utils.metrics import calculate_metrics
from utils.quality_checks import data_quality_report
from utils.recommendations import prepare_recommendations

from utils.charts import (
    placement_pie,
    degree_placement,
    gender_placement,
    cgpa_box,
    salary_distribution,
    internship_chart,
    project_chart,
    certification_chart,
    technical_vs_communication,
    aptitude_distribution,
    skill_gap_chart
)

# --------------------------------------------------

st.set_page_config(
    page_title="Placement Skill Gap Dashboard",
    page_icon="🎓",
    layout="wide"
)

# --------------------------------------------------

st.title("🎓 Placement Skill Gap Analytics Dashboard")
st.caption("College Placement Analytics & Recommendation Portal")

st.markdown("---")

# --------------------------------------------------
# Load Dataset
# --------------------------------------------------

df = load_data("data/Student_Placement_Skills_2025.csv")

# --------------------------------------------------
# Sidebar
# --------------------------------------------------

st.sidebar.title("🎓 Dashboard")

st.sidebar.markdown("### Dataset Information")

st.sidebar.write(f"Students : {len(df)}")

st.sidebar.write(f"Columns : {len(df.columns)}")

st.sidebar.write(
    f"Updated : {datetime.now().strftime('%d %b %Y')}"
)

st.sidebar.markdown("---")

st.sidebar.header("Filters")

degree = st.sidebar.multiselect(
    "Degree",
    sorted(df["Degree"].unique()),
    default=sorted(df["Degree"].unique())
)

gender = st.sidebar.multiselect(
    "Gender",
    sorted(df["Gender"].unique()),
    default=sorted(df["Gender"].unique())
)

placement = st.sidebar.multiselect(
    "Placement",
    sorted(df["Placement_Offer"].unique()),
    default=sorted(df["Placement_Offer"].unique())
)

age = st.sidebar.slider(
    "Age",
    int(df["Age"].min()),
    int(df["Age"].max()),
    (
        int(df["Age"].min()),
        int(df["Age"].max())
    )
)

filtered_df = df[
    (df["Degree"].isin(degree)) &
    (df["Gender"].isin(gender)) &
    (df["Placement_Offer"].isin(placement)) &
    (df["Age"].between(age[0], age[1]))
]

if filtered_df.empty:

    st.warning("No records found.")

    st.stop()

# --------------------------------------------------
# Recommendation Dataset
# --------------------------------------------------

recommendation_df = prepare_recommendations(
    filtered_df
)

metrics = calculate_metrics(filtered_df)

quality = data_quality_report(filtered_df)

# --------------------------------------------------
# Student Search
# --------------------------------------------------

st.sidebar.markdown("---")

st.sidebar.subheader("🔍 Search Student")

student = st.sidebar.text_input(
    "Enter Student ID"
)

if student:

    try:

        sid = int(student)

        result = recommendation_df[
            recommendation_df["Student_ID"] == sid
        ]

        if len(result):

            st.subheader("🎓 Student Details")

            st.dataframe(
                result,
                use_container_width=True
            )

            st.divider()

        else:

            st.sidebar.warning("Student not found.")

    except:

        st.sidebar.error("Invalid Student ID")

# ======================================================
# DATA QUALITY REPORT
# ======================================================

st.subheader("📋 Data Quality Report")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Rows", quality["Rows"])
c2.metric("Columns", quality["Columns"])
c3.metric("Missing Values", quality["Missing Values"])
c4.metric("Duplicate Rows", quality["Duplicate Rows"])

c5, c6, c7, c8 = st.columns(4)

c5.metric("Invalid CGPA", quality["Invalid CGPA"])
c6.metric("Invalid Technical", quality["Invalid Technical Scores"])
c7.metric("Invalid Communication", quality["Invalid Communication Scores"])
c8.metric("Invalid Aptitude", quality["Invalid Aptitude Scores"])

if quality["Negative Salary"] == 0:
    st.success("✅ Dataset passed all quality checks.")
else:
    st.error(
        f"Negative Salary Records : {quality['Negative Salary']}"
    )

st.divider()

# ======================================================
# KPI DASHBOARD
# ======================================================

st.subheader("📊 Placement Overview")

k1, k2, k3, k4 = st.columns(4)

k1.metric(
    "Total Students",
    metrics["Total Students"]
)

k2.metric(
    "Placed Students",
    metrics["Placed Students"]
)

k3.metric(
    "Placement Rate",
    f"{metrics['Placement Rate']}%"
)

k4.metric(
    "Average CGPA",
    metrics["Average CGPA"]
)

k5, k6, k7, k8 = st.columns(4)

k5.metric(
    "Technical Score",
    metrics["Average Technical"]
)

k6.metric(
    "Communication Score",
    metrics["Average Communication"]
)

k7.metric(
    "Aptitude Score",
    metrics["Average Aptitude"]
)

avg_salary = metrics["Average Salary"]

if pd.isna(avg_salary):
    avg_salary = 0

k8.metric(
    "Average Salary",
    f"${avg_salary:,.0f}"
)

st.metric(
    "🏆 Highest Salary Offered",
    f"${metrics['Highest Salary']:,.0f}"
)

st.divider()

# ======================================================
# PLACEMENT OFFICER SUMMARY
# ======================================================

st.subheader("🎯 Placement Officer Summary")

ready = len(
    recommendation_df[
        recommendation_df["Risk Level"] == "Low"
    ]
)

medium = len(
    recommendation_df[
        recommendation_df["Risk Level"] == "Medium"
    ]
)

high = len(
    recommendation_df[
        recommendation_df["Risk Level"] == "High"
    ]
)

s1, s2, s3, s4 = st.columns(4)

with s1:
    st.success(f"Placement Ready\n\n{ready}")

with s2:
    st.warning(f"Need Training\n\n{medium}")

with s3:
    st.error(f"High Risk\n\n{high}")

with s4:
    st.info(
        f"Placement Rate\n\n{metrics['Placement Rate']}%"
    )

st.divider()

# ======================================================
# DASHBOARD INSIGHTS
# ======================================================

st.subheader("📌 Dashboard Insights")

placement_rate = (
    filtered_df.groupby("Degree")["Placement_Offer"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)

best_degree = placement_rate.idxmax()

best_rate = placement_rate.max()

skill_gap = (
    filtered_df["Technical_Skills_Score_100"] -
    filtered_df["Communication_Skills_Score_100"]
).abs().mean()

highest_salary = metrics["Highest Salary"]

st.info(
    f"""
### Key Insights

✅ Highest Placement Rate

**{best_degree}** leads with **{best_rate:.1f}%** placements.

---

📉 Average Skill Gap

Students have an average technical/communication gap of **{skill_gap:.1f}** points.

---

🚨 Students Requiring Immediate Attention

**{high} students** fall into the High Risk category.

---

💰 Highest Salary

Top package offered is **${highest_salary:,.0f}**.

---

### Recommended Actions

• Conduct communication workshops.

• Arrange aptitude preparation sessions.

• Encourage internships before placement season.

• Focus mentoring on High Risk students.
"""
)

st.divider()

# ======================================================
# DOWNLOAD FILTERED DATA
# ======================================================

csv = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    "⬇ Download Filtered Dataset",
    csv,
    "Filtered_Placement_Data.csv",
    "text/csv"
)

st.divider()

# ======================================================
# PLACEMENT ANALYTICS
# ======================================================

st.subheader("📈 Placement Analytics")

col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        placement_pie(filtered_df),
        use_container_width=True
    )

with col2:
    st.plotly_chart(
        degree_placement(filtered_df),
        use_container_width=True
    )

st.divider()

# ======================================================
# GENDER & CGPA ANALYSIS
# ======================================================

col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        gender_placement(filtered_df),
        use_container_width=True
    )

with col2:
    st.plotly_chart(
        cgpa_box(filtered_df),
        use_container_width=True
    )

st.divider()

# ======================================================
# SALARY ANALYTICS
# ======================================================

st.subheader("💰 Salary Analytics")

placed_students = filtered_df[
    filtered_df["Placement_Offer"] == "Yes"
]

if len(placed_students) > 0:

    left, right = st.columns([2, 1])

    with left:

        st.plotly_chart(
            salary_distribution(filtered_df),
            use_container_width=True
        )

    with right:

        st.metric(
            "Average Salary",
            f"${placed_students['Salary_Offered_USD'].mean():,.0f}"
        )

        st.metric(
            "Highest Salary",
            f"${placed_students['Salary_Offered_USD'].max():,.0f}"
        )

        st.metric(
            "Lowest Salary",
            f"${placed_students['Salary_Offered_USD'].min():,.0f}"
        )

else:

    st.warning("No placed students found.")

st.divider()

# ======================================================
# EXPERIENCE ANALYTICS
# ======================================================

st.subheader("💼 Experience Analytics")

col1, col2 = st.columns(2)

with col1:

    st.plotly_chart(
        internship_chart(filtered_df),
        use_container_width=True
    )

with col2:

    st.plotly_chart(
        project_chart(filtered_df),
        use_container_width=True
    )

st.info(
"""
This section helps placement officers understand
student practical exposure through internships
and academic projects.
"""
)

st.divider()

# ======================================================
# CERTIFICATION ANALYTICS
# ======================================================

st.subheader("📜 Certification Analytics")

st.plotly_chart(
    certification_chart(filtered_df),
    use_container_width=True
)

st.info(
"""
Students with more certifications generally
demonstrate stronger learning initiative and
better placement readiness.
"""
)

st.divider()

# ======================================================
# SKILL GAP ANALYTICS
# ======================================================

st.subheader("🎯 Skill Gap Analytics")

skill_df = recommendation_df.copy()

skill_df["Skill Gap"] = (
    skill_df["Technical_Skills_Score_100"] -
    skill_df["Communication_Skills_Score_100"]
).abs()

left, right = st.columns([2, 1])

with left:

    st.plotly_chart(
        skill_gap_chart(skill_df),
        use_container_width=True
    )

with right:

    st.metric(
        "Average Skill Gap",
        f"{skill_df['Skill Gap'].mean():.2f}"
    )

    st.metric(
        "Maximum Skill Gap",
        f"{skill_df['Skill Gap'].max():.2f}"
    )

    st.metric(
        "Minimum Skill Gap",
        f"{skill_df['Skill Gap'].min():.2f}"
    )

st.info(
"""
Students with a higher skill gap require balanced
training in both technical and communication skills.
Reducing this gap can improve placement readiness.
"""
)

st.divider()

# ======================================================
# TECHNICAL VS COMMUNICATION
# ======================================================

st.subheader("📊 Technical vs Communication Skills")

st.plotly_chart(
    technical_vs_communication(skill_df),
    use_container_width=True
)

st.divider()

# ======================================================
# APTITUDE ANALYSIS
# ======================================================

st.subheader("🧠 Aptitude Test Analysis")

st.plotly_chart(
    aptitude_distribution(skill_df),
    use_container_width=True
)

st.divider()

# ======================================================
# CALCULATE OVERALL SCORE
# ======================================================

skill_df["Overall Score"] = (
    skill_df["CGPA"] * 10 +
    skill_df["Technical_Skills_Score_100"] +
    skill_df["Communication_Skills_Score_100"] +
    skill_df["Aptitude_Test_Score_100"]
) / 4

# ======================================================
# TOP 10 STUDENTS
# ======================================================

st.subheader("🏆 Top 10 Placement Ready Students")

top_students = (
    skill_df
    .sort_values(
        "Overall Score",
        ascending=False
    )
    .head(10)
)

st.dataframe(

    top_students[
        [
            "Student_ID",
            "Degree",
            "CGPA",
            "Technical_Skills_Score_100",
            "Communication_Skills_Score_100",
            "Aptitude_Test_Score_100",
            "Overall Score"
        ]
    ],

    use_container_width=True,
    height=350
)

st.divider()

# ======================================================
# BOTTOM 10 STUDENTS
# ======================================================

st.subheader("📉 Students Needing Improvement")

bottom_students = (
    skill_df
    .sort_values(
        "Overall Score",
        ascending=True
    )
    .head(10)
)

st.dataframe(

    bottom_students[
        [
            "Student_ID",
            "Degree",
            "CGPA",
            "Technical_Skills_Score_100",
            "Communication_Skills_Score_100",
            "Aptitude_Test_Score_100",
            "Risk Level"
        ]
    ],

    use_container_width=True,
    height=350
)

st.divider()

# ======================================================
# STUDENT RECOMMENDATIONS
# ======================================================

st.subheader("💡 Student Recommendations")

st.dataframe(
    recommendation_df[
        [
            "Student_ID",
            "Degree",
            "CGPA",
            "Technical_Skills_Score_100",
            "Communication_Skills_Score_100",
            "Aptitude_Test_Score_100",
            "Risk Level",
            "Recommendation"
        ]
    ],
    use_container_width=True,
    height=450
)

st.divider()

# ======================================================
# HIGH RISK STUDENTS
# ======================================================

st.subheader("🚨 High Risk Students")

high_risk = recommendation_df[
    recommendation_df["Risk Level"] == "High"
].sort_values(
    by=[
        "CGPA",
        "Technical_Skills_Score_100"
    ]
)

if len(high_risk):

    st.dataframe(

        high_risk[
            [
                "Student_ID",
                "Degree",
                "CGPA",
                "Technical_Skills_Score_100",
                "Communication_Skills_Score_100",
                "Aptitude_Test_Score_100",
                "Recommendation"
            ]
        ],

        use_container_width=True,
        height=400
    )

else:

    st.success("No High Risk Students Found.")

st.divider()

# ======================================================
# RISK LEVEL SUMMARY
# ======================================================

st.subheader("📌 Risk Level Summary")

risk_summary = (
    recommendation_df["Risk Level"]
    .value_counts()
    .reset_index()
)

risk_summary.columns = [
    "Risk Level",
    "Students"
]

import plotly.express as px

risk_chart = px.pie(

    risk_summary,

    names="Risk Level",

    values="Students",

    hole=0.45,

    title="Student Risk Distribution"

)

st.plotly_chart(
    risk_chart,
    use_container_width=True
)

st.divider()

# ======================================================
# DOWNLOAD REPORT
# ======================================================

recommendation_csv = recommendation_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(

    "⬇ Download Recommendation Report",

    recommendation_csv,

    "Student_Recommendation_Report.csv",

    "text/csv"

)

st.divider()

# ======================================================
# METRIC DICTIONARY
# ======================================================

with st.expander("📖 Metric Dictionary"):

    st.markdown("""

### Placement Rate

**Formula**

Placed Students ÷ Total Students × 100

**Source**

Placement_Offer

**Decision**

Measures overall placement performance.

---

### Technical Score

Average Technical Skills Score

**Decision**

Indicates coding and technical readiness.

---

### Communication Score

Average Communication Skills Score

**Decision**

Measures interview readiness.

---

### Aptitude Score

Average Aptitude Test Score

**Decision**

Measures quantitative and logical ability.

---

### Skill Gap

Absolute difference between Technical and Communication scores.

**Decision**

Helps identify students needing balanced skill development.

---

### Risk Level

Calculated using:

- CGPA
- Technical Skills
- Communication Skills
- Aptitude
- Internships
- Projects
- Certifications

**Decision**

Prioritizes students for placement training.

""")

st.divider()

# ======================================================
# DASHBOARD SUMMARY
# ======================================================

st.subheader("📋 Dashboard Summary")

st.info(
f"""
### Placement Dashboard Summary

• Total Students : **{metrics['Total Students']}**

• Placed Students : **{metrics['Placed Students']}**

• Placement Rate : **{metrics['Placement Rate']}%**

• Average Technical Score : **{metrics['Average Technical']}**

• Average Communication Score : **{metrics['Average Communication']}**

• Average Aptitude Score : **{metrics['Average Aptitude']}**

• High Risk Students : **{len(high_risk)}**

• Highest Salary : **${metrics['Highest Salary']:,.0f}**

• Average Skill Gap : **{skill_df['Skill Gap'].mean():.2f}**
"""
)

st.divider()

# ======================================================
# FOOTER
# ======================================================

st.caption(
f"""
Placement Skill Gap Analytics Dashboard

Built using Python • Streamlit • Pandas • Plotly

Dataset Size : {len(df)} Students

"""
)