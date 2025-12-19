"""
Example: Gravitational Singularity Simulation using Sephra.

Scenario:
    A particle moves towards a gravitational center (r -> 0).
    Classic Physics: Potential V = k/r -> Infinity (Crash/NaN at 0).
    Sephra Physics: V = k/r -> k↯ (Singularity with preserved mass info).

This script demonstrates how the simulation continues through the singularity
and allows us to calculate 'Work Done' exactly at the center.
"""

import sys
import os

# Ensure we can import the local sephra package
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sephra import SephraNumber, ESPER
from sephra import utils

def run_simulation():
    print("--- Starting Gravity Simulation ---\n")
    
    # Constants
    k = 100.0 # Gravitational constant * Mass (G*M)
    
    # Distance steps: 2.0 -> 1.0 -> 0.0 (Singularity) -> 1.0
    distances = [2.0, 1.0, 0.0, 1.0]
    
    print(f"Trajectory Plan (r): {distances}")
    
    # Convert to Sephra objects for safety
    r_vector = utils.to_sephra_array(distances)
    
    results = []
    
    print("\n[Calculating Potentials (V = k/r)]")
    for i, r in enumerate(r_vector):
        # --- The Critical Operation ---
        # In standard Python, k/0.0 would raise ZeroDivisionError.
        # In Sephra, it creates a state transition.
        potential = k / r
        
        results.append(potential)
        
        status = "SINGULARITY ⚠️" if potential.is_singular() else "Real"
        print(f"Step {i}: r={r} \t-> V={potential} \t[{status}]")

    # --- Analysis Phase ---
    print("\n[Analyzing Singularity Data]")
    
    # Find where the singularity happened
    sing_indices = utils.detect_singularities(results)
    
    for idx in sing_indices:
        singular_pot = results[idx] # This is 100.0↯
        
        print(f"Found Singularity at Step {idx}. Value: {singular_pot}")
        print("Attempting to recover source mass info...")
        
        # Recovering the 'k' constant using Zero Interaction
        # Logic: V * 0 = (k/0) * 0 = k
        recovered_k = singular_pot * 0
        
        print(f"Recovered Energy/Mass Constant: {recovered_k}")
        
        if recovered_k.real == k:
            print(">> SUCCESS: Information preserved perfectly inside singularity.")
        else:
            print(">> FAILURE: Information lost.")

if __name__ == "__main__":
    run_simulation()