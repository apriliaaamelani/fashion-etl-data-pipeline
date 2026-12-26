import unittest
from utils.extract import extract_products
import pandas as pd

class TestExtract(unittest.TestCase):

    def setUp(self):
        """Mengeksekusi ekstraksi data sekali untuk seluruh test agar efisien."""
        self.df = extract_products()

    def test_extract_return_type(self):
        """Pastikan output berupa pandas DataFrame."""
        self.assertIsInstance(self.df, pd.DataFrame)

    def test_extract_not_empty(self):
        """Pastikan hasil ekstraksi tidak kosong."""
        self.assertGreater(len(self.df), 0, "DataFrame hasil ekstraksi kosong.")

    def test_extract_columns_exist(self):
        """Pastikan semua kolom penting tersedia."""
        expected_columns = {"title", "price", "rating", "colors", "size", "gender", "timestamp"}
        self.assertTrue(expected_columns.issubset(self.df.columns))

    def test_extract_column_types(self):
        """Pastikan kolom-kolom numerik memiliki tipe data yang sesuai."""
        self.assertTrue(pd.api.types.is_numeric_dtype(self.df["price"]), "Kolom 'price' bukan numerik.")
        self.assertTrue(pd.api.types.is_numeric_dtype(self.df["rating"]), "Kolom 'rating' bukan numerik.")
        self.assertTrue(pd.api.types.is_numeric_dtype(self.df["colors"]), "Kolom 'colors' bukan numerik.")

if __name__ == '__main__':
    unittest.main()
