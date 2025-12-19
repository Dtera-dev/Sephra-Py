"""
Sephra Utilities Module.
Version: 1.0.0

Provides helper functions for batch processing and data conversion.
This allows users to work with lists/arrays of data, simulating vector operations.
"""

from .core import SephraNumber

def to_sephra_array(data):
    """
    Converts a standard Python list (float/int) into a list of SephraNumbers.
    
    Args:
        data (list): List of numbers e.g., [1.0, 0.0, 5.5]
        
    Returns:
        list[SephraNumber]: List of Sephra objects.
    """
    return [SephraNumber(x) for x in data]

def apply_function(func, array):
    """
    Applies a Sephra math function (like sin, exp) to an entire array.
    
    Args:
        func (callable): Function from sephra.math_func
        array (list): List of SephraNumbers
        
    Returns:
        list: Transformed list.
    """
    return [func(x) for x in array]

def detect_singularities(array):
    """
    Scans an array and returns indices of singular elements.
    Useful for debugging large datasets.
    
    Returns:
        list[int]: Indices where is_singular() is True.
    """
    indices = []
    for idx, item in enumerate(array):
        if isinstance(item, SephraNumber) and item.is_singular():
            indices.append(idx)
    return indices

def clean_data(array):
    """
    Converts pure Real Sephra numbers back to Python floats,
    but keeps Singular numbers as Sephra objects.
    
    Useful for exporting data to other libraries (like Matplotlib).
    """
    result = []
    for item in array:
        if isinstance(item, SephraNumber):
            if item.is_pure_real():
                result.append(item.real)
            else:
                result.append(item) # Keep singularity wrapper
        else:
            result.append(item)
    return result