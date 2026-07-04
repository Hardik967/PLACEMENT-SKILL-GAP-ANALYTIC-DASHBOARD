import plotly.express as px


def placement_pie(df):
    data = df["Placement_Offer"].value_counts().reset_index()
    data.columns = ["Placement", "Count"]

    return px.pie(
        data,
        names="Placement",
        values="Count",
        hole=0.45,
        title="Placement Distribution"
    )


def degree_placement(df):
    data = (
        df.groupby("Degree")["Placement_Offer"]
        .apply(lambda x: (x == "Yes").mean() * 100)
        .reset_index(name="Placement Rate")
    )

    return px.bar(
        data,
        x="Degree",
        y="Placement Rate",
        text_auto=".1f",
        title="Degree-wise Placement Rate"
    )


def gender_placement(df):
    data = (
        df.groupby("Gender")["Placement_Offer"]
        .apply(lambda x: (x == "Yes").mean() * 100)
        .reset_index(name="Placement Rate")
    )

    return px.bar(
        data,
        x="Gender",
        y="Placement Rate",
        text_auto=".1f",
        title="Gender-wise Placement Rate"
    )


def cgpa_box(df):
    return px.box(
        df,
        x="Placement_Offer",
        y="CGPA",
        title="CGPA vs Placement"
    )


def salary_distribution(df):
    placed = df[df["Placement_Offer"] == "Yes"]

    return px.histogram(
        placed,
        x="Salary_Offered_USD",
        nbins=20,
        title="Salary Distribution"
    )


# -------- NEW --------
def internship_success(df):

    data = (
        df.groupby("Internships_Count")["Placement_Offer"]
        .apply(lambda x: (x == "Yes").mean() * 100)
        .reset_index(name="Placement Rate")
    )

    return px.bar(
        data,
        x="Internships_Count",
        y="Placement Rate",
        text_auto=".1f",
        title="Placement Rate by Internship Count"
    )


# -------- Existing --------
def project_chart(df):

    data = (
        df.groupby("Projects_Count")
        .size()
        .reset_index(name="Students")
    )

    return px.bar(
        data,
        x="Projects_Count",
        y="Students",
        title="Projects Distribution"
    )


# -------- NEW --------
def certification_success(df):

    data = (
        df.groupby("Certifications_Count")["Placement_Offer"]
        .apply(lambda x: (x == "Yes").mean() * 100)
        .reset_index(name="Placement Rate")
    )

    return px.bar(
        data,
        x="Certifications_Count",
        y="Placement Rate",
        text_auto=".1f",
        title="Placement Rate by Certifications"
    )


def technical_vs_communication(df):

    return px.scatter(
        df,
        x="Technical_Skills_Score_100",
        y="Communication_Skills_Score_100",
        color="Placement_Offer",
        hover_data=["Student_ID"],
        title="Technical vs Communication Skills"
    )


def aptitude_distribution(df):

    return px.histogram(
        df,
        x="Aptitude_Test_Score_100",
        nbins=20,
        title="Aptitude Score Distribution"
    )


def skill_gap_chart(df):

    gap = (
        abs(
            df["Technical_Skills_Score_100"] -
            df["Communication_Skills_Score_100"]
        )
    )

    data = gap.value_counts().sort_index().reset_index()
    data.columns = ["Gap", "Students"]

    return px.bar(
        data,
        x="Gap",
        y="Students",
        title="Technical vs Communication Skill Gap"
    )