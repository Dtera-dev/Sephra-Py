"""
Unit Tests for Basic Operations in Sephra.
Run this using: python -m unittest tests/test_basic.py
"""

import unittest
import sys
import os

# Add the parent directory to sys.path to import the package
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sephra.core import SephraNumber, ESPER

class TestSephraBasic(unittest.TestCase):

    def test_initialization(self):
        """Test if numbers are initialized correctly."""
        z = SephraNumber(5, 2)
        self.assertEqual(z.real, 5)
        self.assertEqual(z.esper, 2)
        self.assertTrue(z.is_singular())
        
        r = SephraNumber(10, 0)
        self.assertTrue(r.is_pure_real())

    def test_global_esper(self):
        """Test the usage of the global ESPER constant."""
        z = 5 + 2 * ESPER
        self.assertEqual(z.real, 5)
        self.assertEqual(z.esper, 2)

    def test_addition_subtraction(self):
        """Test standard vector-like addition."""
        z1 = SephraNumber(2, 3)
        z2 = SephraNumber(4, 1)
        
        res_add = z1 + z2
        self.assertEqual(res_add.real, 6)
        self.assertEqual(res_add.esper, 4)
        
        res_sub = z1 - z2
        self.assertEqual(res_sub.real, -2)
        self.assertEqual(res_sub.esper, 2)

    def test_multiplication_logic(self):
        """Test the specialized multiplication rules."""
        # 1. Standard Mixed Multiplication
        # (2 + 3↯) * (4 + 1↯) 
        # Real: 2*4 = 8
        # Esper: (2*1) + (3*4) + (3*1) = 2 + 12 + 3 = 17
        z1 = SephraNumber(2, 3)
        z2 = SephraNumber(4, 1)
        prod = z1 * z2
        self.assertEqual(prod.real, 8)
        self.assertEqual(prod.esper, 17)

    def test_zero_interaction_principle(self):
        """Test the Core feature: 0 * a↯ = a"""
        singular_val = SephraNumber(0, 50) # 50↯
        
        # Multiply by scalar 0
        recovered = 0 * singular_val
        
        # Should return Real 50 (stored in esper part of a pure real object? No, defined as Real Number)
        # In implementation: returns Sephra(50, 0)
        self.assertEqual(recovered.real, 50)
        self.assertEqual(recovered.esper, 0)
        self.assertTrue(recovered.is_pure_real())

    def test_division_singularity(self):
        """Test division by zero creating a singularity."""
        val = 10
        # 10 / 0 -> 10↯
        res = val / SephraNumber(0)
        
        self.assertEqual(res.real, 0)
        self.assertEqual(res.esper, 10)
        self.assertTrue(res.is_singular())

if __name__ == '__main__':
    unittest.main()