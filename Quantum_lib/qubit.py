# Quantum_lib/qubit.py

import math
import random

import numpy as np


class Qubit:
    """Classe que representa um qubit e seu estado quântico."""

    def __init__(self, state=None):
        """Inicializa o qubit no estado |0⟩ ou em um estado personalizado."""
        if state is not None:
            self.state = np.array(state, dtype=complex)
            self._normalize()
        else:
            self.state = np.array([1.0 + 0j, 0.0 + 0j], dtype=complex)

    def _normalize(self):
        """Normaliza o vetor de estado para garantir que a soma das probabilidades seja 1."""
        norm = np.linalg.norm(self.state)
        if norm > 0:
            self.state = self.state / norm

    def apply_gate(self, matrix):
        """Aplica uma matriz unitária (porta quântica) ao estado do qubit."""
        matrix = np.array(matrix, dtype=complex)
        self.state = np.dot(matrix, self.state)
        self._normalize()
        return self.state

    def apply_hadamard(self):
        """Aplica a porta Hadamard (H) ao qubit."""
        h_matrix = np.array([
            [1 / math.sqrt(2), 1 / math.sqrt(2)],
            [1 / math.sqrt(2), -1 / math.sqrt(2)]
        ], dtype=complex)
        return self.apply_gate(h_matrix)

    def measure(self):
        """
        Mede o estado do qubit, colapsando o vetor de estado para |0⟩ ou |1⟩
        com base nas probabilidades quanticas (|alpha|^2, |beta|^2).
        Retorna 0 ou 1.
        """
        prob_zero = float(abs(self.state[0]) ** 2)
        result = 0 if random.random() < prob_zero else 1
        
        # Colapso de estado quântico
        if result == 0:
            self.state = np.array([1.0 + 0j, 0.0 + 0j], dtype=complex)
        else:
            self.state = np.array([0.0 + 0j, 1.0 + 0j], dtype=complex)
            
        return result

    def reset(self):
        """Reseta o qubit para o estado fundamental |0⟩."""
        self.state = np.array([1.0 + 0j, 0.0 + 0j], dtype=complex)
