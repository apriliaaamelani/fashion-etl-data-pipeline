import unittest
import pandas as pd
from utils.transform import transform_data

class TestTransform(unittest.TestCase):
    def test_transform_specific_data(self):
        sample_data = [
    {
        "title": "T-Shirt",
        "price": 10.0,
        "rating": 4.5,
        "colors": 3,
        "size": "M",
        "gender": "Unisex",
        "timestamp": "2025-05-06T12:00:00"
    }
]

        df = pd.DataFrame(sample_data)
        result = transform_data(df)

        self.assertFalse(result.empty, "Data hasil transformasi kosong.")
        self.assertIn("title", result.columns, "Kolom 'title' tidak ditemukan setelah transformasi.")
        self.assertGreater(result.iloc[0]["price"], 1000, "Harga belum ditransformasi ke satuan yang benar.")

if __name__ == '__main__':
    unittest.main()
