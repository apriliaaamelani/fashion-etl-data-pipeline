import unittest
import pandas as pd
import os
from utils.load import load_to_csv

class TestLoad(unittest.TestCase):
    def test_load_to_csv(self):
        df = pd.DataFrame([{
            "title": "Shirt",
            "price": 160000,
            "rating": 4.5,
            "colors": 2,
            "size": "L",
            "gender": "Male",
            "timestamp": "2025-05-06T10:00:00"
        }])
        output_path = "tests/test_output.csv"
        load_to_csv(df, output_path)
        
        # Cek file berhasil dibuat
        self.assertTrue(os.path.exists(output_path))
        
        # Cek isi file
        saved_df = pd.read_csv(output_path)
        self.assertEqual(saved_df.shape[0], 1)
        self.assertIn("title", saved_df.columns)

        # Hapus file hasil test
        if os.path.exists(output_path):
            os.remove(output_path)

if __name__ == '__main__':
    unittest.main()
