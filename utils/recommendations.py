import pandas as pd


def get_recommendation(row):

    rec = []

    if row["CGPA"] < 7:
        rec.append("Improve academic performance")

    if row["Technical_Skills_Score_100"] < 60:
        rec.append("Coding practice required")

    if row["Communication_Skills_Score_100"] < 60:
        rec.append("Soft-skill training")

    if row["Aptitude_Test_Score_100"] < 60:
        rec.append("Placement aptitude preparation")

    if row["Internships_Count"] == 0:
        rec.append("Complete at least one internship")

    if row["Projects_Count"] < 2:
        rec.append("Build more academic/industry projects")

    if row["Certifications_Count"] == 0:
        rec.append("Earn industry certifications")

    if not rec:
        return "Placement Ready"

    return " | ".join(rec)


def risk_level(row):

    score = 0

    if row["CGPA"] < 7:
        score += 1

    if row["Technical_Skills_Score_100"] < 60:
        score += 1

    if row["Communication_Skills_Score_100"] < 60:
        score += 1

    if row["Aptitude_Test_Score_100"] < 60:
        score += 1

    if row["Internships_Count"] == 0:
        score += 1

    if row["Projects_Count"] < 2:
        score += 1

    if row["Certifications_Count"] == 0:
        score += 1

    if score >= 5:
        return "High"

    if score >= 3:
        return "Medium"

    return "Low"


def prepare_recommendations(df):

    df = df.copy()

    df["Risk Level"] = df.apply(risk_level, axis=1)

    df["Recommendation"] = df.apply(get_recommendation, axis=1)

    return df