import os
import pandas as pd
import gspread
from google.oauth2.service_account import Credentials

def load_to_csv(df, output_path="products.csv"):
    """
    Simpan DataFrame ke file CSV lokal.
    """
    try:
        if df.empty:
            raise ValueError("DataFrame kosong. Tidak ada data untuk disimpan.")
        
        # Buat folder jika path mengandung direktori
        if os.path.dirname(output_path):
            os.makedirs(os.path.dirname(output_path), exist_ok=True)

        df.to_csv(output_path, index=False, encoding='utf-8-sig')
        print(f"[✓] Data berhasil disimpan di: {output_path}")
    except ValueError as ve:
        print(f"[ERROR] {ve}")
    except Exception as e:
        print(f"[ERROR] Gagal menyimpan data ke CSV: {e}")

def load_to_gsheet(df, spreadsheet_name="Fashion data", sheet_name="Sheet1", creds_path="favorable-tree-459404-q6-6d1d5d61a947.json"):

    """
    Simpan DataFrame ke Google Sheets menggunakan kredensial dari file JSON.
    """
    try:
        if df.empty:
            raise ValueError("DataFrame kosong. Tidak ada data untuk disimpan di Google Sheets.")

        # Setup credentials dan client
        scope = ["https://www.googleapis.com/auth/spreadsheets", "https://www.googleapis.com/auth/drive"]
        creds = Credentials.from_service_account_file(creds_path, scopes=scope)
        client = gspread.authorize(creds)

        # Buka atau buat spreadsheet
        try:
            sheet = client.open(spreadsheet_name)
        except gspread.SpreadsheetNotFound:
            print(f"[INFO] Spreadsheet '{spreadsheet_name}' tidak ditemukan. Membuat baru...")
            sheet = client.create(spreadsheet_name)

        # Buka atau buat worksheet
        try:
            worksheet = sheet.worksheet(sheet_name)
        except gspread.WorksheetNotFound:
            print(f"[INFO] Worksheet '{sheet_name}' tidak ditemukan. Membuat baru...")
            worksheet = sheet.add_worksheet(title=sheet_name, rows="1000", cols="20")

        # Bersihkan worksheet dan upload data
        worksheet.clear()
        data = [df.columns.tolist()] + df.values.tolist()
        worksheet.update("A1", data)

        print(f"[✓] Data berhasil disimpan di Google Sheets: '{spreadsheet_name}' -> '{sheet_name}'")

    except Exception as e:
        print(f"[ERROR] Gagal menyimpan data ke Google Sheets: {e}")
