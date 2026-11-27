# tests/test_qubit.py

import math

import numpy as np

from Quantum_lib.qubit import Qubit


def test_create_qubit():
    qubit = Qubit()
    assert np.allclose(qubit.state, [1, 0]), "O qubit deve ser inicializado no estado |0⟩"

def test_apply_hadamard():
    qubit = Qubit()
    qubit.apply_hadamard()
    expected = np.array([1 / math.sqrt(2), 1 / math.sqrt(2)])
    assert np.allclose(qubit.state, expected), "O estado deve estar em superposição uniforme após Hadamard"

def test_measure_pure_state():
    qubit = Qubit()
    measurements = [qubit.measure() for _ in range(100)]
    assert all(m == 0 for m in measurements), "Medir |0⟩ deve sempre retornar 0"
    assert np.allclose(qubit.state, [1, 0]), "O estado deve permanecer colapsado em |0⟩"

def test_measure_superposition_and_collapse():
    qubit = Qubit()
    qubit.apply_hadamard()
    res = qubit.measure()
    assert res in (0, 1), "A medição deve retornar 0 ou 1"
    
    # O estado deve colapsar após a medição
    if res == 0:
        assert np.allclose(qubit.state, [1, 0]), "Após medir 0, o estado deve colapsar para |0⟩"
    else:
        assert np.allclose(qubit.state, [0, 1]), "Após medir 1, o estado deve colapsar para |1⟩"
        
    # Medições subsequentes devem retornar o mesmo valor com 100% de probabilidade
    assert qubit.measure() == res, "Medições repetidas no mesmo estado colapsado devem ser determinísticas"

def test_measure_distribution():
    results = []
    for _ in range(500):
        q = Qubit()
        q.apply_hadamard()
        results.append(q.measure())
    zeros = results.count(0)
    ones = results.count(1)
    # Com 500 amostras, a probabilidade 0.5 deve ter proporção balanceada
    assert 180 <= zeros <= 320, f"Distribuição inesperada: {zeros} zeros, {ones} uns"

def test_reset():
    qubit = Qubit()
    qubit.apply_hadamard()
    qubit.reset()
    assert np.allclose(qubit.state, [1, 0]), "O qubit deve ser resetado para o estado |0⟩"
