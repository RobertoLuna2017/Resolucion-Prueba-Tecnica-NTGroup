import pandas as pd

def extract_data(input_path: str) -> pd.DataFrame:
    """Lee el archivo CSV original."""
    print(f" Extrayendo datos desde {input_path}...")
    df = pd.read_csv(input_path)
    print(f" Datos extraídos: {df.shape[0]} filas, {df.shape[1]} columnas")
    return df

