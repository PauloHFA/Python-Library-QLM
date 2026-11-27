# __init__.py

"""
my_quantum_lib: Biblioteca para programação quântica.

Este pacote contém implementações de portas quânticas, qubits e algoritmos quânticos, como o algoritmo de Grover e o algoritmo de Shor.
"""

# Importando as classes de portas quânticas
from .gates import (
    CNOTGate,
    HadamardGate,
    PauliXGate,
    PauliYGate,
    PauliZGate,
    RotationXGate,
    RotationYGate,
    RotationZGate,
    SGate,
    SWAPGate,
    TGate,
)
from .grover import GroverAlgorithm
from .qubit import Qubit
from .shor import ShorAlgorithm

__all__ = [
    "CNOTGate",
    "GroverAlgorithm",
    "HadamardGate",
    "PauliXGate",
    "PauliYGate",
    "PauliZGate",
    "QuantumGate",
    "Qubit",
    "RotationXGate",
    "RotationYGate",
    "RotationZGate",
    "SGate",
    "SWAPGate",
    "ShorAlgorithm",
    "TGate",
    "ToffoliGate",
]
