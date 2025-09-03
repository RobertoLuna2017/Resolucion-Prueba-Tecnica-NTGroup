from etl.extract import extract_data
from etl.transform import transform_data
from etl.load import load_to_csv

INPUT_FILE = "data/data_prueba_tecnica.csv"
OUTPUT_DIR = "data"

def run_etl():
    # Extract
    df = extract_data(INPUT_FILE)

    # Transform
    companies_df, charges_df = transform_data(df)

    # Load
    load_to_csv(companies_df, charges_df, OUTPUT_DIR)

if __name__ == "__main__":
    print(" Iniciando proceso ETL...")
    run_etl()
    print(" ETL completado con éxito")

