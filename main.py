from utils.extract import extract_products
from utils.transform import transform_data
from utils.load import load_to_csv, load_to_gsheet

if __name__ == "__main__":
    print("Mulai proses ETL...")

    # Extract
    df_raw = extract_products(pages=50)
    print(f"Extracted {len(df_raw)} rows.")

    # Transform
    df_clean = transform_data(df_raw)
    print(f"Transformed data: {len(df_clean)} rows remaining.")

    # Load
    load_to_csv(df_clean)
    load_to_gsheet(df_clean)

    print("ETL selesai.")
