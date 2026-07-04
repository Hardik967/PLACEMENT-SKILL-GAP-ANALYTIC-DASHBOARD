import pandas as pd
import streamlit as st

REQUIRED_COLUMNS = [
    "Student_ID",
    "Gender",
    "Age",
    "Degree",
    "CGPA",
    "Internships_Count",
    "Projects_Count",
    "Certifications_Count",
    "Technical_Skills_Score_100",
    "Communication_Skills_Score_100",
    "Aptitude_Test_Score_100",
    "Placement_Offer",
    "Salary_Offered_USD"
]


@st.cache_data
def load_data(path):
    try:
        df = pd.read_csv(path)

        missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]

        if missing:
            st.error(f"Missing Columns : {missing}")
            st.stop()

        return df

    except FileNotFoundError:
        st.error("Dataset not found.")
        st.stop()

    except pd.errors.EmptyDataError:
        st.error("Dataset is empty.")
        st.stop()

    except Exception as e:
        st.error(f"Error : {e}")
        st.stop()