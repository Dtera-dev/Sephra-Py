"""
Sephra Mathematical Functions Module (Standard Library).
Version: 1.0.0

This module implements the standard mathematical functions for the Sephra system
using the First-Order Taylor Expansion (Automatic Differentiation) principle.

Fundamental Formula:
    f(a + b↯) = f(a) + [b * f'(a)]↯

Where:
    - a is the Real component.
    - b is the Esper (Singular) component.
    - f'(a) is the derivative of the function at a.
"""

import math
from .core import SephraNumber

def _apply_chain_rule(z, func, deriv_func):
    """
    Helper function to apply the chain rule logic safely.
    
    Args:
        z (SephraNumber or float): The input number.
        func (callable): The math function (e.g., math.sin).
        deriv_func (callable): The derivative function (e.g., math.cos).
    """
    if not isinstance(z, SephraNumber):
        return func(z)

    # 1. Compute new Real part: f(a)
    try:
        new_real = func(z.real)
    except ValueError as e:
        # Re-raise standard math errors (e.g., sqrt(-1))
        raise ValueError(f"Sephra Math Domain Error: {e}")

    # 2. Compute new Esper part: b * f'(a)
    # Note: If z is pure real (esper=0), logic holds (0 * deriv = 0).
    derivative_at_a = deriv_func(z.real)
    new_esper = z.esper * derivative_at_a

    return SephraNumber(new_real, new_esper)

# ----------------------------------------------------------------
# Trigonometric Functions
# ----------------------------------------------------------------

def sin(z):
    """
    Sine function.
    Derivative: cos(x)
    """
    return _apply_chain_rule(z, math.sin, math.cos)

def cos(z):
    """
    Cosine function.
    Derivative: -sin(x)
    """
    return _apply_chain_rule(z, math.cos, lambda x: -math.sin(x))

def tan(z):
    """
    Tangent function.
    Derivative: 1 + tan^2(x)
    """
    def _tan_deriv(x):
        return 1 + math.tan(x)**2
    return _apply_chain_rule(z, math.tan, _tan_deriv)

# ----------------------------------------------------------------
# Exponential & Logarithmic Functions
# ----------------------------------------------------------------

def exp(z):
    """
    Exponential function (e^x).
    Derivative: e^x
    """
    return _apply_chain_rule(z, math.exp, math.exp)

def log(z, base=math.e):
    """
    Logarithm function.
    Derivative of ln(x): 1/x
    Derivative of log_b(x): 1 / (x * ln(b))
    """
    if not isinstance(z, SephraNumber):
        return math.log(z, base)

    if z.real <= 0:
        raise ValueError("Logarithm domain error: Real part must be positive.")

    new_real = math.log(z.real, base)
    
    # Derivative calculation
    if base == math.e:
        deriv = 1.0 / z.real
    else:
        deriv = 1.0 / (z.real * math.log(base))
        
    new_esper = z.esper * deriv
    return SephraNumber(new_real, new_esper)

def log10(z):
    """Base-10 Logarithm."""
    return log(z, 10)

def sqrt(z):
    """
    Square Root.
    Derivative: 1 / (2 * sqrt(x))
    """
    if not isinstance(z, SephraNumber):
        return math.sqrt(z)

    if z.real < 0:
        raise ValueError("Math domain error: Square root of negative real part.")

    new_real = math.sqrt(z.real)
    
    # Handle singularity at 0 for derivative
    if new_real == 0:
        if z.esper == 0:
            new_esper = 0.0
        else:
            # sqrt(0 + b↯) involves fractional powers of singularity.
            # This moves beyond linear algebra into fractional calculus.
            # For v1.0, we represent this as a new type of singularity or raise limitation.
            # Decision: Return 0 with warning or raise error?
            # Ideally: raise ValueError("Derivative undefined at 0")
            # But let's handle gracefully for now:
            raise ValueError("Singularity at zero for square root derivative in v1.0")
    else:
        new_esper = z.esper * (1.0 / (2.0 * new_real))

    return SephraNumber(new_real, new_esper)