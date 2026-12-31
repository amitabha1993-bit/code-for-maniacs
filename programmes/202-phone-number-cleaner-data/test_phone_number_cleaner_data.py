import unittest
from phone_number_cleaner_data import clean_phone, clean_many
class T(unittest.TestCase):
    def test_clean(self): self.assertEqual(clean_phone("098765-43210"),"+919876543210")
    def test_bad(self): self.assertEqual(clean_many(["123"])["errors"],["123"])
if __name__=="__main__": unittest.main()
