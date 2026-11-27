# tests/test_gates.py

import math

import numpy as np

from Quantum_lib.gates import (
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
    ToffoliGate,
)


def check_unitary(matrix):
    """Verifica se U^dagger @ U == I"""
    identity = np.eye(matrix.shape[0], dtype=complex)
    adjoint = np.conj(matrix.T)
    product = np.dot(adjoint, matrix)
    return np.allclose(product, identity)

def test_single_qubit_gates_unitarity():
    gates = [
        HadamardGate.get_matrix(),
        PauliXGate.get_matrix(),
        PauliYGate.get_matrix(),
        PauliZGate.get_matrix(),
        TGate.get_matrix(),
        SGate.get_matrix(),
        RotationXGate.get_matrix(math.pi / 3),
        RotationYGate.get_matrix(math.pi / 4),
        RotationZGate.get_matrix(math.pi / 6),
    ]
    for gate in gates:
        assert check_unitary(gate), f"A matriz da porta {gate} deve ser unitária"

def test_multi_qubit_gates_unitarity():
    cnot = CNOTGate.get_matrix()
    toffoli = ToffoliGate.get_matrix()
    swap = SWAPGate.get_matrix()

    assert cnot.shape == (4, 4)
    assert check_unitary(cnot), "CNOT deve ser unitária"

    assert toffoli.shape == (8, 8)
    assert check_unitary(toffoli), "Toffoli deve ser unitária"

    assert swap.shape == (4, 4)
    assert check_unitary(swap), "SWAP deve ser unitária"

def test_pauli_x_flips():
    state_0 = np.array([1, 0], dtype=complex)
    state_1 = PauliXGate.apply(PauliXGate.get_matrix(), state_0)
    assert np.allclose(state_1, [0, 1]), "X|0⟩ deve ser |1⟩"

    state_back = PauliXGate.apply(PauliXGate.get_matrix(), state_1)
    assert np.allclose(state_back, [1, 0]), "X|1⟩ deve ser |0⟩"

def test_cnot_behavior():
    # Base computacional de 2 qubits: |00>, |01>, |10>, |11>
    ket_00 = np.array([1, 0, 0, 0], dtype=complex)
    ket_10 = np.array([0, 0, 1, 0], dtype=complex)
    ket_11 = np.array([0, 0, 0, 1], dtype=complex)

    assert np.allclose(CNOTGate.apply(ket_00), ket_00), "CNOT|00⟩ deve ser |00⟩"
    # |10> (controle=1, alvo=0) deve virar |11>
    assert np.allclose(CNOTGate.apply(ket_10), ket_11), "CNOT|10⟩ deve ser |11⟩"

def test_swap_behavior():
    ket_01 = np.array([0, 1, 0, 0], dtype=complex)
    ket_10 = np.array([0, 0, 1, 0], dtype=complex)

    assert np.allclose(SWAPGate.apply(ket_01), ket_10), "SWAP|01⟩ deve ser |10⟩"
