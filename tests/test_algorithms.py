# tests/test_algorithms.py

import pytest

from Quantum_lib.grover import GroverAlgorithm
from Quantum_lib.shor import ShorAlgorithm


def test_grover_2_qubits():
    # Para n=2 (N=4 estados), 1 iteração de Grover atinge 100% de probabilidade teórica
    target = 2
    grover = GroverAlgorithm(n=2)
    grover.set_target(target)
    grover.run(iterations=1)

    measured = [grover.measure() for _ in range(50)]
    assert all(m == target for m in measured), "Grover com n=2 e 1 iteração deve encontrar o alvo com probabilidade 1.0"

def test_grover_invalid_target():
    grover = GroverAlgorithm(n=2)
    with pytest.raises(ValueError):
        grover.set_target(10)

def test_shor_classical_even():
    shor = ShorAlgorithm(N=14)
    factors = shor.find_factors()
    assert factors is not None
    assert 2 in factors and 7 in factors

def test_shor_factoring_15():
    # Tenta fatorar 15 em no máximo 10 tentativas aleatórias
    shor = ShorAlgorithm(N=15)
    factors = None
    for _ in range(10):
        factors = shor.find_factors()
        if factors is not None:
            break
            
    assert factors is not None, "Algoritmo de Shor deve encontrar fatores para 15"
    assert (3 in factors or 5 in factors)
