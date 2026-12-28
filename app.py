
import os

import streamlit as st
import pandas as pd

from dotenv import load_dotenv

from agent.agent import run_agent

from tools.clean_data import clean_dataset
from tools.validate_data import validate_dataset

from utils.reports import generate_report



load_dotenv()



st.set_page_config(
    page_title="AI Dataset Quality Agent",
    page_icon="🧹",
    layout="wide"
)



st.title("AI Dataset Quality & Cleaning Agent")

st.write(
    "An AI-powered agent that identifies dataset problems "
    "and recommends suitable cleaning operations."
)

st.info(
    "Upload a CSV file to start the analysis. "
    "You can approve or reject the suggested cleaning operations."
)




uploaded_file = st.file_uploader(
    "Upload your CSV dataset",
    type=["csv"]
)


if uploaded_file is not None:

    try:

        original_df = pd.read_csv(uploaded_file)

    except Exception as error:

        st.error(f"Unable to read CSV: {error}")
        st.stop()


    
    st.subheader("1. Dataset Preview")

    st.write("Total Rows:", len(original_df))

    st.write("Total Columns:", len(original_df.columns))

    st.dataframe(
        original_df.head(10),
        use_container_width=True
    )


    

    if st.button(
        "Run AI Agent",
        type="primary"
    ):

        with st.spinner("Agent is analysing the dataset..."):

            result = run_agent(original_df)

            st.session_state["original_df"] = original_df.copy()

            st.session_state["inspection"] = result["inspection"]

            st.session_state["issues"] = result["issues"]

            st.session_state["decision"] = result["decision"]

            st.session_state["analysis_done"] = True

            st.session_state["cleaning_done"] = False


    

    if st.session_state.get("analysis_done", False):

        inspection = st.session_state["inspection"]

        issues = st.session_state["issues"]

        decision = st.session_state["decision"]


        st.divider()

        st.subheader("2. Dataset Inspection")


        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Rows",
            inspection["rows"]
        )

        col2.metric(
            "Total Columns",
            inspection["columns"]
        )

        col3.metric(
            "Duplicate Rows",
            inspection["duplicate_rows"]
        )


        st.write("Missing Values")

        missing_df = pd.DataFrame(
            list(inspection["missing_values"].items()),
            columns=["Column", "Missing Values"]
        )

        st.dataframe(
            missing_df,
            use_container_width=True
        )


        

        st.subheader("3. Detected Issues")

        for issue in issues:

            st.warning(issue)


        

        st.divider()

        st.subheader("4. AI Agent Decisions")

        st.caption(
            "Decision source: " + decision["source"]
        )

        st.write(decision["explanation"])


        if decision["actions"]:

            st.write("Approve the operations you want to perform:")

            selected_actions = []

            for index, action in enumerate(decision["actions"]):

                label = (
                    action["tool"]
                    + " - "
                    + action["reason"]
                )

                approved = st.checkbox(
                    label,
                    value=True,
                    key=f"action_{index}"
                )

                if approved:

                    selected_actions.append(
                        action["tool"]
                    )


            

            st.warning(
                "Review the selected operations before cleaning. "
                "Standardizing text converts values to title case."
            )

            if st.button("Approve and Clean Dataset"):

                with st.spinner("Cleaning the dataset..."):

                    cleaned_df, action_log = clean_dataset(
                        st.session_state["original_df"].copy(),
                        selected_actions
                    )

                    validation = validate_dataset(
                        st.session_state["original_df"],
                        cleaned_df
                    )

                    report = generate_report(
                        validation,
                        action_log
                    )

                    st.session_state["cleaned_df"] = cleaned_df

                    st.session_state["action_log"] = action_log

                    st.session_state["validation"] = validation

                    st.session_state["report"] = report

                    st.session_state["cleaning_done"] = True


        else:

            st.success(
                "The agent did not recommend any cleaning operations."
            )


    

    if st.session_state.get("cleaning_done", False):

        st.divider()

        st.subheader("5. Cleaning Results")


        for action in st.session_state["action_log"]:

            st.success(action)


        

        validation = st.session_state["validation"]

        st.subheader("6. Validation Results")


        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Rows Before",
            validation["rows_before"]
        )

        col2.metric(
            "Rows After",
            validation["rows_after"]
        )

        col3.metric(
            "Duplicates After",
            validation["duplicates_after"]
        )


        st.write("Missing Values After Cleaning")

        missing_after_df = pd.DataFrame(
            list(validation["missing_after"].items()),
            columns=["Column", "Missing Values"]
        )

        st.dataframe(
            missing_after_df,
            use_container_width=True
        )


       

        cleaned_df = st.session_state["cleaned_df"]

        st.subheader("7. Cleaned Dataset")

        st.dataframe(
            cleaned_df.head(20),
            use_container_width=True
        )


        

        csv_data = cleaned_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "Download Cleaned CSV",
            data=csv_data,
            file_name="cleaned_dataset.csv",
            mime="text/csv"
        )


    

        report = st.session_state["report"]

        st.download_button(
            "Download Cleaning Report",
            data=report,
            file_name="cleaning_report.txt",
            mime="text/plain"
        )

else:

    st.info(
        "Please upload a CSV file to begin."
    )
