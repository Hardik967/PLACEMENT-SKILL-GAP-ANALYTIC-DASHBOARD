import pandas as pd


def data_quality_report(df):

    report = {}

    report["Rows"] = len(df)

    report["Columns"] = len(df.columns)

    report["Missing Values"] = int(df.isnull().sum().sum())

    report["Duplicate Rows"] = int(df.duplicated().sum())

    report["Invalid CGPA"] = int(
        ((df["CGPA"] < 0) | (df["CGPA"] > 10)).sum()
    )

    report["Invalid Technical Scores"] = int(
        ((df["Technical_Skills_Score_100"] < 0) |
         (df["Technical_Skills_Score_100"] > 100)).sum()
    )

    report["Invalid Communication Scores"] = int(
        ((df["Communication_Skills_Score_100"] < 0) |
         (df["Communication_Skills_Score_100"] > 100)).sum()
    )

    report["Invalid Aptitude Scores"] = int(
        ((df["Aptitude_Test_Score_100"] < 0) |
         (df["Aptitude_Test_Score_100"] > 100)).sum()
    )

    report["Negative Salary"] = int(
        (df["Salary_Offered_USD"] < 0).sum()
    )

    return report