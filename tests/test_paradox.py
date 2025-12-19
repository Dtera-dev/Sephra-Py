"""
Scientific Validation Tests: Paradox Resolution.
This module strictly tests the logical consistency of the Sephra system
against known mathematical fallacies.
"""

import unittest
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sephra.core import SephraNumber, ESPER

class TestParadoxResolution(unittest.TestCase):

    def test_fallacy_one_equals_two(self):
        """
        Refutes the fallacy:
        1. 0 * 1 = 0
        2. 0 * 2 = 0
        3. implies 1 = 2 (if division by zero cancels out)
        
        Sephra Proof:
        1/0 -> 1↯
        2/0 -> 2↯
        1↯ != 2↯
        """
        val_one = 1
        val_two = 2
        
        # In standard math, dividing by zero crashes.
        # In Sephra, it produces state transition.
        res_one = val_one / SephraNumber(0) # 1↯
        res_two = val_two / SephraNumber(0) # 2↯
        
        # The system must distinguish these two singularities
        self.assertNotEqual(res_one, res_two)
        self.assertEqual(res_one.esper, 1)
        self.assertEqual(res_two.esper, 2)
        
        print(f"\nParadox Test Passed: {res_one} != {res_two}")

    def test_information_preservation(self):
        """
        Tests if we can recover the original numbers after passing through singularity.
        Process: Number -> Divide by 0 -> Singularity -> Multiply by 0 -> Recovery
        """
        original_a = 42.0
        original_b = 99.0
        
        # Step 1: Enter Singularity
        sing_a = original_a / SephraNumber(0)
        sing_b = original_b / SephraNumber(0)
        
        # Step 2: Interaction (Recovery)
        rec_a = 0 * sing_a
        rec_b = 0 * sing_b
        
        # Step 3: Verification
        self.assertEqual(rec_a.real, original_a)
        self.assertEqual(rec_b.real, original_b)
        self.assertNotEqual(rec_a, rec_b)

    def test_cancellation_law_violation(self):
        """
        Ensures strict handling of cancellation.
        If a * 0 = b * 0, it does NOT imply a = b in Sephra.
        """
        a = SephraNumber(5, 0)
        b = SephraNumber(7, 0)
        zero = SephraNumber(0, 0)
        
        res_a = a * zero # -> 0
        res_b = b * zero # -> 0
        
        # Results are equal (both are zero)
        self.assertEqual(res_a, res_b)
        
        # But origins are not equal
        self.assertNotEqual(a, b)
        
        # This confirms that the mapping is non-injective for multiplication by zero,
        # justifying why standard cancellation fails, but Reversibility (via interaction) works.

if __name__ == '__main__':
    unittest.main()