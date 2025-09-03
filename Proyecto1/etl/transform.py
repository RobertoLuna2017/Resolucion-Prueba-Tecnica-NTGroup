import pandas as pd

def transform_data(df: pd.DataFrame):
    """Transforma el dataset en companies y charges."""
    print(" Iniciando transformación...")

    # Renombrar columnas
    df = df.rename(columns={
        "name": "company_name",
        "paid_at": "updated_at"
    })

    # Conversión de tipos
    df["amount"] = df["amount"].round(2)
    df["created_at"] = pd.to_datetime(df["created_at"], errors="coerce")
    df["updated_at"] = pd.to_datetime(df["updated_at"], errors="coerce")

    # Companies
    companies_df = df[["company_id", "company_name"]].drop_duplicates().reset_index(drop=True)

    # Charges
    charges_df = df.drop(columns=["company_name"]).reset_index(drop=True)

    print(f"Transformación completada: {companies_df.shape[0]} companies, {charges_df.shape[0]} charges")
    return companies_df, charges_df

