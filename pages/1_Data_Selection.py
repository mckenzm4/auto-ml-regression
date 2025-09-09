import streamlit as st
import pandas as pd
from src.data_loader import load_dataset

uploaded_file = st.file_uploader(
    "Upload Data", type=["csv", "xls", "xlsx"]
)

df = load_dataset(uploaded_file)

st.markdown("*Data Preview*👇")
st.dataframe(df, hide_index = True)

columns = df.dtypes.to_frame(name="Data Type").reset_index().rename(columns={"index": "Column"})
columns['Keep'] = True
columns['Target'] = False

columns = st.data_editor(
    columns,
    column_config = {
        "Keep": st.column_config.CheckboxColumn(
            "Keep Column?",
            help="Selet the columns to *keep* for the regression analysis.",
        ),
        "Target": st.column_config.CheckboxColumn(
            "Target Variable",
            help="Select *only one* **target variable** for the regression analysis.",
        )
    },
    disabled=["widgets"],
    hide_index=True
)

target_count = columns['Target'].sum()

if target_count == 0:
    st.write("Select a Target Variable")
elif target_count == 1:
    st.write("you good mein")
else:
    st.write("more than 1 target")


