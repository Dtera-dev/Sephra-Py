"""
Core module for the Sephra Number System.
This module defines the fundamental class 'SephraNumber' and the unit singularity 'ESPER'.
It implements the arithmetic rules defined in the Sephra paper, including:
1. State transition on division by zero.
2. The Zero Interaction Principle (Reversibility).
3. Non-associative multiplication logic.
"""

import math

class SephraNumber:
    """
    Represents a number in the Sephra extended system (S = R U Q0).
    Structure: z = a + b↯
    
    Attributes:
        real (float): The Real component (R).
        esper (float): The Sephra component (Q0), representing the singular coefficient.
    """

    def __init__(self, real, esper=0.0):
        """
        Initialize a SephraNumber.
        
        Args:
            real (float or SephraNumber): The real part, or another Sephra object.
            esper (float): The esper part (coefficient of ↯). Default is 0.
        """
        if isinstance(real, SephraNumber):
            # Cloning or promoting an existing SephraNumber
            self.real = real.real
            self.esper = real.esper + esper
        else:
            self.real = float(real)
            self.esper = float(esper)

    def is_singular(self):
        """Returns True if the number has a non-zero esper component (belongs to Q0)."""
        return self.esper != 0

    def is_pure_real(self):
        """Returns True if the number belongs strictly to R (no esper part)."""
        return self.esper == 0

    def _is_exact_zero(self, value):
        """Helper to check for exact zero (critical for the interaction principle)."""
        return value == 0.0

    # ----------------------------------------------------------------
    # Arithmetic Operations
    # ----------------------------------------------------------------

    def __add__(self, other):
        """
        Addition: (a + b↯) + (c + d↯) = (a+c) + (b+d)↯
        """
        if not isinstance(other, SephraNumber):
            other = SephraNumber(other)
        return SephraNumber(self.real + other.real, self.esper + other.esper)

    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        """
        Subtraction: (a + b↯) - (c + d↯) = (a-c) + (b-d)↯
        """
        if not isinstance(other, SephraNumber):
            other = SephraNumber(other)
        return SephraNumber(self.real - other.real, self.esper - other.esper)

    def __rsub__(self, other):
        other = SephraNumber(other)
        return other - self

    def __mul__(self, other):
        """
        Multiplication Logic (The Core of Sephra).
        
        Implements:
        1. Zero Interaction Principle: 0_R * (a + b↯) = b
           (Multiplying a singular number by Real Zero recovers the payload).
        2. Generalized Multiplication: (a + b↯) * (c + d↯)
        """
        # --- Pre-processing Inputs ---
        if not isinstance(other, SephraNumber):
            # Check for Interaction: Sephra * Real_Zero
            if self._is_exact_zero(other):
                # 0 * (a + b↯) -> b (Returns the payload as a Real number)
                return SephraNumber(self.esper, 0.0)
            other = SephraNumber(other)

        # --- Zero Interaction Logic (Recovery) ---
        
        # Case A: self is Real Zero (0 + 0↯), other is Sephra
        if self.real == 0 and self.esper == 0:
            # 0 * (c + d↯) = d (Recovery)
            return SephraNumber(other.esper, 0.0)
            
        # Case B: other is Real Zero (0 + 0↯), self is Sephra
        if other.real == 0 and other.esper == 0:
            # (a + b↯) * 0 = b (Recovery)
            return SephraNumber(self.esper, 0.0)

        # --- Standard Sephra Multiplication ---
        # Formula: (a + b↯) * (c + d↯) = ac + (ad + bc + bd)↯
        # Note: The term (b*d) stays in the esper domain (Singularity Closure).
        
        new_real = self.real * other.real
        new_esper = (self.real * other.esper) + \
                    (self.esper * other.real) + \
                    (self.esper * other.esper)
                    
        return SephraNumber(new_real, new_esper)

    def __rmul__(self, other):
        """
        Right Multiplication (e.g., 5 * z).
        Crucial for the syntax: 0 * z (Recovery).
        """
        # Check if the left-hand operand is primitive zero
        if not isinstance(other, SephraNumber) and self._is_exact_zero(other):
            # Zero Interaction: 0 * (a + b↯) = b
            return SephraNumber(self.esper, 0.0)
            
        if not isinstance(other, SephraNumber):
            other = SephraNumber(other)
            
        return other.__mul__(self)

    def __truediv__(self, other):
        """
        Division Logic (Exception Handling).
        
        Logic:
        1. If denominator is 0: State Transition to Q0 (Singular).
           a / 0 -> a↯
        2. Else: Standard division.
        """
        if not isinstance(other, SephraNumber):
            val = float(other)
            if self._is_exact_zero(val):
                # CRITICAL: Division by Zero leads to State Transition.
                # The Real value 'a' becomes the Esper payload 'a'.
                return SephraNumber(0.0, self.real)
            return SephraNumber(self.real / val, self.esper / val)
        
        # Division by a Sephra object
        if other.real == 0 and other.esper == 0:
            # Division by Sephra Zero (0 + 0↯) behaves like Real Zero
            return SephraNumber(0.0, self.real)
        
        # If denominator has an esper part, it requires Sephra Calculus (Limit theory).
        # For this framework version 1.0, we treat it as scalar division if strictly real.
        if other.esper != 0:
             # For now, we raise error for complex division to keep consistency strict
             # unless we implement the conjugate method later.
            raise NotImplementedError("Division by a full Sephra number (non-scalar) is reserved for v1.1")
            
        return SephraNumber(self.real / other.real, self.esper / other.real)

    def __rtruediv__(self, other):
        """
        Right Division Logic (e.g., 10 / z).
        Handles cases where a primitive number is divided by a Sephra object.
        """
        # Convert numerator to float
        if isinstance(other, SephraNumber):
            return NotImplemented
        
        numerator = float(other)

        # Case 1: Division by Zero (self is 0 + 0↯)
        if self.real == 0 and self.esper == 0:
            # CRITICAL: State Transition
            # 10 / 0 -> 10↯
            # The numerator becomes the Esper payload.
            return SephraNumber(0.0, numerator)

        # Case 2: Division by Singular Number (e.g., 10 / 5↯)
        # This implies 10 / (5 * 1/0) -> 2 * 0 -> 0? 
        # Or inverse singularity? For v1.0, we restrict this.
        if self.esper != 0:
            raise NotImplementedError("Division by a singular number (Inverse Sephra) is reserved for v1.1")

        # Case 3: Standard Division (e.g., 10 / 2)
        return SephraNumber(numerator / self.real, 0.0)
    
    # ----------------------------------------------------------------
    # Comparison and Representation
    # ----------------------------------------------------------------

    def __eq__(self, other):
        """
        Equality Check.
        Sephra(1, 0) != Sephra(1, 1).
        """
        if not isinstance(other, SephraNumber):
            return self.real == other and self.esper == 0
        return self.real == other.real and self.esper == other.esper

    def __repr__(self):
        """
        Console representation using Unicode ↯.
        """
        if self.esper == 0:
            return f"{self.real}"
        elif self.real == 0:
            return f"{self.esper}↯"
        else:
            sign = "+" if self.esper >= 0 else "-"
            return f"({self.real} {sign} {abs(self.esper)}↯)"
        
    # ----------------------------------------------------------------
    # Additional Algebraic Operations (Required for v1.0.0)
    # ----------------------------------------------------------------

    def __neg__(self):
        """
        Negation Logic (-z).
        Formula: -(a + b↯) = -a + (-b)↯
        """
        return SephraNumber(-self.real, -self.esper)

    def __abs__(self):
        """
        Absolute value (Magnitude).
        Note: In Sephra, this returns the magnitude of the Real part,
        as defined in Paper Section 3.3 (Norm Definition).
        |a + b↯| = |a|
        """
        return abs(self.real)

    def __pow__(self, power):
        """
        Power Operation (z ** n).
        Formula derived from Taylor Series/Binomial expansion for first order:
        (a + b↯)^n = a^n + [n * a^(n-1) * b]↯
        
        Args:
            power (int, float): The exponent (must be scalar for v1.0).
        """
        if isinstance(power, SephraNumber):
            # Sephra^Sephra is advanced calculus (v2.0 feature)
            raise NotImplementedError("Sephra exponentiation is reserved for v2.0")

        # Case: 0^0 or similar edge cases -> standard python behavior
        if self.real == 0 and self.esper == 0:
            return SephraNumber(0.0 ** power)

        # Calculate Real Part: a^n
        try:
            new_real = math.pow(self.real, power)
        except ValueError:
            # Handle domain errors (e.g., negative base to fractional power)
            # Retain standard Python behavior for Real part errors
            raise ValueError("Math domain error in power operation")

        # Calculate Esper Part: Derivative Rule -> n * a^(n-1) * b
        # Optimization: n * (a^n / a) * b
        if self.real != 0:
            derivative_factor = power * math.pow(self.real, power - 1)
            new_esper = derivative_factor * self.esper
        else:
            # If real part is 0 (e.g., (0 + 2↯)^2)
            # This requires higher order analysis.
            # For v1.0 linear approximation:
            # If power > 1, the first order term vanishes -> 0↯
            # If power = 1, it stays -> b↯
            if power == 1:
                new_esper = self.esper
            else:
                new_esper = 0.0 # Higher order terms are truncated in this model
                
        return SephraNumber(new_real, new_esper)

# --- Global Definitions ---
# The fundamental unit of singularity.
ESPER = SephraNumber(0.0, 1.0)