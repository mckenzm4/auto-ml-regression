import streamlit as st
from src.data_loader import load_dataset

uploaded_file = st.file_uploader(
    "Upload Data", type=["csv", "xls", "xlsx"]
)



df = load_dataset(uploaded_file)

st.write(df)