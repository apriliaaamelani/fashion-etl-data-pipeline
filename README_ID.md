# 🔄 Fashion E-Commerce ETL Data Pipeline

Pipeline rekayasa data **Extract, Transform, Load (ETL)** yang otomatis dan modular, dibangun menggunakan Python untuk mengumpulkan data katalog produk fashion melalui web scraping, membersihkan dan menstandardisasi data produk, serta menyimpan hasilnya ke dalam file CSV lokal dan **Google Sheets**. Proyek ini dilengkapi dengan pengujian unit menggunakan `pytest` dengan tingkat **test coverage sebesar 72%**.

---

## 📖 Gambaran Umum

Data katalog e-commerce yang dikumpulkan dari sumber web sering kali memiliki berbagai permasalahan, seperti judul produk yang tidak valid, rating yang tidak sesuai, data duplikat, serta satuan mata uang yang tidak konsisten.

Proyek ini mengimplementasikan alur kerja ETL tiga tahap yang dirancang untuk menangani permasalahan tersebut.

1. **Extract (`utils/extract.py`):** Mengambil data produk dari maksimal **50 halaman web** [Fashion Studio](https://fashion-studio.dicoding.dev) menggunakan `requests` dan `BeautifulSoup4`. Proses ini mencakup penyaringan data tidak valid seperti `"Unknown Product"` dan rating `"Invalid"`, serta penambahan waktu ekstraksi dalam format ISO-8601.

2. **Transform (`utils/transform.py`):** Menghapus data duplikat berdasarkan atribut utama produk, mengonversi harga dari **USD ke IDR** (`1 USD = 16.000 IDR`), menyesuaikan tipe data numerik dan string, menghapus spasi berlebih, serta menghapus baris data yang tidak lengkap.

3. **Load (`utils/load.py`):** Menyimpan data yang telah dibersihkan ke dalam file CSV berformat UTF-8 (`products.csv`) dan mengunggahnya ke **Google Sheets** melalui API `gspread` menggunakan autentikasi Google Service Account.

---

## 🏗️ Arsitektur ETL

```text
       Sumber Data Web (50 Halaman — Fashion Studio)
                             │
                             ▼
             [1. EXTRACT — utils/extract.py]
              • HTTP Requests dan Parsing HTML
              • Penyaringan Data Tidak Valid
              • Penambahan Timestamp ISO-8601
                             │
                             ▼
           [2. TRANSFORM — utils/transform.py]
              • Penghapusan Duplikat Multi-Kolom
              • Konversi Mata Uang (USD → IDR)
              • Validasi Tipe Data
              • Penghapusan Data Kosong
                             │
                ┌────────────┴────────────┐
                │                         │
                ▼                         ▼
      [3a. LOAD — CSV Lokal]   [3b. LOAD — Google Sheets]
          products.csv            Google Sheets API
                                      (gspread)
```

---

## 📂 Struktur Repository

```text
fashion-etl-data-pipeline/
├── test/
│   ├── test_extract.py     # Pengujian web scraping dan parsing HTML
│   ├── test_transform.py   # Pengujian deduplikasi, konversi, dan validasi data
│   └── test_load.py        # Pengujian ekspor CSV dan simulasi Google Sheets
│
├── utils/
│   ├── extract.py          # Pengambilan dan parsing data produk
│   ├── transform.py        # Pembersihan dan standardisasi data
│   └── load.py             # Penyimpanan data ke CSV dan Google Sheets
│
├── .gitignore              # Mengecualikan kredensial, cache, dan laporan coverage
├── main.py                 # Pengendali utama alur ETL
├── products.csv            # Contoh hasil data yang telah dibersihkan
├── requirements.txt        # Daftar dependensi Python
└── README.md               # Dokumentasi proyek
```

---

## 🛠️ Teknologi yang Digunakan

| Kategori | Teknologi |
|---|---|
| Bahasa Pemrograman | Python |
| Web Scraping | Requests, BeautifulSoup4 |
| Pengolahan Data | Pandas |
| Integrasi Cloud | gspread |
| Autentikasi | Google Auth |
| Platform Cloud | Google Sheets & Drive APIs |
| Framework Pengujian | Pytest |
| Pengukuran Cakupan Pengujian | Pytest-Cov |
| Test Coverage | 72% |

---

## 📊 Skema Data (Hasil Transformasi)

| Kolom | Tipe Data | Deskripsi |
|---|---|---|
| `title` | String | Nama produk yang telah dibersihkan dari data tidak valid |
| `price` | Float | Harga produk yang telah dikonversi dari USD ke IDR |
| `rating` | Float | Rating produk yang telah divalidasi dalam rentang 1,0–5,0 |
| `colors` | Integer | Jumlah variasi warna produk yang tersedia |
| `size` | String | Ukuran produk (contoh: S, M, L, XL, XXL) |
| `gender` | String | Segmentasi target produk (Men, Women, Unisex) |
| `timestamp` | String | Waktu ekstraksi data dalam format ISO-8601 |

---

## ✨ Fitur Utama

- Web scraping otomatis dari beberapa halaman.
- Arsitektur ETL yang modular.
- Penyaringan data tidak valid dan tidak lengkap.
- Deteksi dan penghapusan data duplikat.
- Konversi mata uang USD ke IDR.
- Validasi tipe data dan standardisasi skema.
- Penyimpanan data ke dua tujuan.
- Integrasi Google Sheets API.
- Autentikasi Google Service Account.
- Pengujian unit otomatis menggunakan Pytest.
- Test coverage sebesar 72%.

---

## 🚀 Cara Menjalankan Proyek

### 1. Clone Repository

```bash
git clone https://github.com/apriliaaamelani/fashion-etl-data-pipeline.git
cd fashion-etl-data-pipeline
```

### 2. Instal Dependensi

```bash
pip install -r requirements.txt
```

### 3. Konfigurasi Google Sheets

*Opsional jika ingin menyimpan data ke Google Sheets.*

Letakkan file kredensial JSON Google Cloud Service Account pada direktori utama proyek dengan nama `credentials.json` atau gunakan environment variable.

**Windows PowerShell:**

```powershell
$env:GOOGLE_APPLICATION_CREDENTIALS="path/to/your/credentials.json"
```

**Linux / macOS:**

```bash
export GOOGLE_APPLICATION_CREDENTIALS="path/to/your/credentials.json"
```

Bagikan Google Sheets tujuan kepada alamat email Service Account dan berikan akses **Editor**.

> **Catatan Keamanan:** Jangan mengunggah file kredensial Google Service Account ke repository publik.

### 4. Jalankan Pipeline ETL

```bash
python main.py
```

### 5. Jalankan Unit Test dan Periksa Coverage

```bash
pytest --cov=utils
```

---

## 🧪 Pengujian dan Penjaminan Kualitas

Proyek ini dilengkapi dengan pengujian unit otomatis untuk memastikan setiap tahapan ETL berjalan sesuai dengan fungsinya.

| Modul Pengujian | Cakupan Pengujian |
|---|---|
| `test_extract.py` | Web scraping, parsing HTML, dan penyaringan data tidak valid |
| `test_transform.py` | Deduplikasi, konversi mata uang, dan validasi skema |
| `test_load.py` | Ekspor CSV dan simulasi unggahan Google Sheets |

**Hasil Test Coverage: 72%**

---

## 📤 Tujuan Penyimpanan Data

### 1. Penyimpanan CSV Lokal

Data produk yang telah dibersihkan dan terstruktur disimpan dalam file:

```text
products.csv
```

### 2. Google Sheets

Data hasil transformasi diunggah ke Google Sheets melalui API `gspread` menggunakan autentikasi Google Service Account.

---

## 👩‍💻 Penulis

**Aprilia Melani** — AI & Machine Learning Engineer