"""
Unit Tests for Mathematical Functions.
"""

import unittest
import math
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sephra.core import SephraNumber, ESPER
import sephra.math_func as smath

class TestSephraMath(unittest.TestCase):

    def test_sin_function(self):
        """Test sin(a + b↯) = sin(a) + b*cos(a)↯"""
        # sin(0 + 1↯) -> sin(0) + 1*cos(0)↯ -> 0 + 1↯
        z = 0 + 1 * ESPER
        res = smath.sin(z)
        
        self.assertEqual(res.real, 0)
        self.assertEqual(res.esper, 1.0) # cos(0) = 1

    def test_exp_function(self):
        """Test exp(a + b↯)"""
        # exp(0 + 1↯) -> exp(0) + 1*exp(0)↯ -> 1 + 1↯
        z = 0 + 1 * ESPER
        res = smath.exp(z)
        
        self.assertEqual(res.real, 1.0)
        self.assertEqual(res.esper, 1.0)
        
    def test_chain_rule(self):
        """Test a composite function: sin(x^2) via chain rule logic."""
        # Let's emulate d/dx sin(x^2) at x=2
        # Standard derivative: 2x cos(x^2) -> at 2: 4 cos(4)
        
        # In Sephra: Set z = 2 + 1↯ (1↯ indicates we are taking derivative w.r.t this var)
        z = 2 + 1 * ESPER
        
        # Step 1: z^2
        z_sq = smath.power(z, 2) 
        # Real: 4, Esper: 1 * (2*2) = 4  -> 4 + 4↯
        
        # Step 2: sin(z_sq)
        # Real: sin(4)
        # Esper: 4 * cos(4)
        res = smath.sin(z_sq)
        
        self.assertAlmostEqual(res.real, math.sin(4))
        self.assertAlmostEqual(res.esper, 4 * math.cos(4))

if __name__ == '__main__':
    unittest.main()