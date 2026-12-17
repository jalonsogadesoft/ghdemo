import unittest 

from src.pricing import calculate_total 

  

  

class PricingTests(unittest.TestCase): 

    def test_base(self): 

        self.assertEqual(calculate_total(2, 10), 20.0) 

  

    def test_discount(self): 

        self.assertEqual(calculate_total(2, 10, 10), 18.0) 

  

    def test_negative_units(self): 

        with self.assertRaises(ValueError): 

            calculate_total(-1, 10) 

  

  

if __name__ == "__main__": 

    unittest.main() 
