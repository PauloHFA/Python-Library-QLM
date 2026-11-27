# Quantum_lib/gates.py

import math

import numpy as np


class QuantumGate:  
    """Classe base para portas quânticas baseadas em NumPy."""

    @staticmethod
    def apply(matrix, state):
        """Aplica uma porta quântica representada por uma matriz ao estado do qubit ou vetor."""
        matrix = np.array(matrix, dtype=complex)
        state = np.array(state, dtype=complex)
        return np.dot(matrix, state)

class HadamardGate(QuantumGate):
    """Classe que representa a porta Hadamard (H)."""
    
    @staticmethod
    def get_matrix():
        """Retorna a matriz da porta Hadamard."""
        inv_sqrt2 = 1.0 / math.sqrt(2)
        return np.array([
            [inv_sqrt2, inv_sqrt2],
            [inv_sqrt2, -inv_sqrt2]
        ], dtype=complex)

class PauliXGate(QuantumGate):
    """Classe que representa a porta Pauli-X (NOT quântico)."""
    
    @staticmethod
    def get_matrix():
        """Retorna a matriz da porta Pauli-X."""
        return np.array([
            [0, 1],
            [1, 0]
        ], dtype=complex)

class PauliYGate(QuantumGate):
    """Classe que representa a porta Pauli-Y."""
    
    @staticmethod
    def get_matrix():
        """Retorna a matriz da porta Pauli-Y."""
        return np.array([
            [0, -1j],
            [1j, 0]
        ], dtype=complex)

class PauliZGate(QuantumGate):
    """Classe que representa a porta Pauli-Z."""
    
    @staticmethod
    def get_matrix():
        """Retorna a matriz da porta Pauli-Z."""
        return np.array([
            [1, 0],
            [0, -1]
        ], dtype=complex)

class CNOTGate:
    """Classe que representa a porta CNOT (Controlled-NOT) de 2 qubits."""
    
    @staticmethod
    def get_matrix():
        """Retorna a matriz 4x4 da porta CNOT."""
        return np.array([
            [1, 0, 0, 0],
            [0, 1, 0, 0],
            [0, 0, 0, 1],
            [0, 0, 1, 0]
        ], dtype=complex)

    @staticmethod
    def apply(state_vector):
        """Aplica a matriz CNOT a um vetor de estado de 2 qubits (dimensão 4)."""
        matrix = CNOTGate.get_matrix()
        return np.dot(matrix, np.array(state_vector, dtype=complex))

class ToffoliGate:
    """Classe que representa a porta Toffoli (CCNOT) de 3 qubits."""
    
    @staticmethod
    def get_matrix():
        """Retorna a matriz 8x8 da porta Toffoli."""
        mat = np.eye(8, dtype=complex)
        # Inverte os últimos dois estados |110> (6) e |111> (7)
        mat[6, 6] = 0
        mat[6, 7] = 1
        mat[7, 6] = 1
        mat[7, 7] = 0
        return mat

    @staticmethod
    def apply(state_vector):
        """Aplica a porta Toffoli a um vetor de estado de 3 qubits (dimensão 8)."""
        matrix = ToffoliGate.get_matrix()
        return np.dot(matrix, np.array(state_vector, dtype=complex))

class TGate(QuantumGate):
    """Classe que representa a porta T (Phase rotation)."""
    
    @staticmethod
    def get_matrix():
        """Retorna a matriz da porta T."""
        return np.array([
            [1, 0],
            [0, np.exp(1j * math.pi / 4)]
        ], dtype=complex)

class SGate(QuantumGate):
    """Classe que representa a porta S."""
    
    @staticmethod
    def get_matrix():
        """Retorna a matriz da porta S."""
        return np.array([
            [1, 0],
            [0, 1j]
        ], dtype=complex)

class RotationXGate(QuantumGate):
    """Classe que representa a porta de rotação em torno do eixo X (Rx)."""
    
    @staticmethod
    def get_matrix(theta):
        """Retorna a matriz da porta Rx para o ângulo θ."""
        c = math.cos(theta / 2)
        s = math.sin(theta / 2)
        return np.array([
            [c, -1j * s],
            [-1j * s, c]
        ], dtype=complex)

class RotationYGate(QuantumGate):
    """Classe que representa a porta de rotação em torno do eixo Y (Ry)."""
    
    @staticmethod
    def get_matrix(theta):
        """Retorna a matriz da porta Ry para o ângulo θ."""
        c = math.cos(theta / 2)
        s = math.sin(theta / 2)
        return np.array([
            [c, -s],
            [s, c]
        ], dtype=complex)

class RotationZGate(QuantumGate):
    """Classe que representa a porta de rotação em torno do eixo Z (Rz)."""
    
    @staticmethod
    def get_matrix(theta):
        """Retorna a matriz da porta Rz para o ângulo θ."""
        return np.array([
            [np.exp(-0.5j * theta), 0],
            [0, np.exp(0.5j * theta)]
        ], dtype=complex)

class SWAPGate:
    """Classe que representa a porta SWAP de 2 qubits."""
    
    @staticmethod
    def get_matrix():
        """Retorna a matriz 4x4 da porta SWAP."""
        return np.array([
            [1, 0, 0, 0],
            [0, 0, 1, 0],
            [0, 1, 0, 0],
            [0, 0, 0, 1]
        ], dtype=complex)

    @staticmethod
    def apply(state_vector):
        """Aplica a porta SWAP a um vetor de estado de 2 qubits."""
        matrix = SWAPGate.get_matrix()
        return np.dot(matrix, np.array(state_vector, dtype=complex))
