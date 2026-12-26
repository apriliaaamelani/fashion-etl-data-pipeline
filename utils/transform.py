import pandas as pd

def transform_data(df):
    try:
        if df.empty:
            raise ValueError("Data kosong. Tidak ada data untuk diproses.")

        # Drop duplikat berdasarkan kombinasi kolom penting
        df = df.drop_duplicates(subset=["title", "price", "rating", "colors", "size", "gender"])

        # Konversi harga dari USD ke IDR
        df["price"] = df["price"].apply(lambda x: x * 16000 if pd.notnull(x) else None)

        # Pastikan semua kolom numerik valid
        df["rating"] = df["rating"].apply(lambda x: float(x) if pd.notnull(x) else None)
        df["colors"] = df["colors"].apply(lambda x: int(x) if pd.notnull(x) else None)

        # Pastikan kolom string dibersihkan
        df["size"] = df["size"].astype(str).str.strip()
        df["gender"] = df["gender"].astype(str).str.strip()
        df["title"] = df["title"].astype(str).str.strip()

        # Hapus baris jika ada data yang kosong
        df = df.dropna(subset=["title", "price", "rating", "colors", "size", "gender"])

        print("[✓] Transformasi data berhasil.")
        return df

    except Exception as e:
        print(f"[ERROR] Gagal melakukan transformasi data: {e}")
        return pd.DataFrame()
