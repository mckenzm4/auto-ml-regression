import pandas as pd

def load_dataset(uploaded_file):

    file_name = uploaded_file.name
    ext = file_name.split(".")[-1].lower()

    if ext == "csv":
        return pd.read_csv(uploaded_file)
    elif ext in ["xls", "xlsx"]:
        return pd.read_excel(uploaded_file)
    elif ext == "parquet":
        return pd.read_parquet(uploaded_file)
    elif ext == "json":
        return pd.read_json(uploaded_file)