import pandas as pd

def load_to_csv(companies_df: pd.DataFrame, charges_df: pd.DataFrame, output_dir="data"):
    """Exporta las tablas a CSV para carga en base de datos."""
    companies_path = f"{output_dir}/companies.csv"
    charges_path = f"{output_dir}/charges.csv"

    companies_df.to_csv(companies_path, index=False)
    charges_df.to_csv(charges_path, index=False)

    print(f" Datos exportados:\n - {companies_path}\n - {charges_path}")

