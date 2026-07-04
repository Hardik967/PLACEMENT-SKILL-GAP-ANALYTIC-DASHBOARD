import pandas as pd


def calculate_metrics(df):

    placed = df[df["Placement_Offer"] == "Yes"]

    metrics = {

        "Total Students": len(df),

        "Placed Students": len(placed),

        "Placement Rate":
            round(len(placed) / len(df) * 100, 2),

        "Average CGPA":
            round(df["CGPA"].mean(), 2),

        "Average Technical":
            round(df["Technical_Skills_Score_100"].mean(), 2),

        "Average Communication":
            round(df["Communication_Skills_Score_100"].mean(), 2),

        "Average Aptitude":
            round(df["Aptitude_Test_Score_100"].mean(), 2),

        "Average Salary":
            round(placed["Salary_Offered_USD"].mean(), 2),

        "Highest Salary":
            placed["Salary_Offered_USD"].max()
    }

    return metrics