# Quantum_lib/grover.py

import numpy as np

from .gates import HadamardGate


class GroverAlgorithm:
    """Classe que implementa o algoritmo de Grover para busca em um espaço de estados de n qubits."""
    
    def __init__(self, n):
        """
        Inicializa o algoritmo de Grover.
        :param n: Número de qubits
        """
        self.n = n
        self.dim = 2 ** n
        self.target_state = None
        self.state = None
    
    def initialize(self):
        """Inicializa os qubits em superposição igual uniforme (|s⟩)."""
        # Inicia no estado |0...0⟩
        self.state = np.zeros(self.dim, dtype=complex)
        self.state[0] = 1.0 + 0j

        # Aplica Hadamard a todos os qubits (H^{\otimes n})
        h_single = HadamardGate.get_matrix()
        h_n = h_single
        for _ in range(self.n - 1):
            h_n = np.kron(h_n, h_single)
            
        self.state = np.dot(h_n, self.state)

    def set_target(self, target):
        """
        Define o estado alvo para a busca.
        :param target: Estado alvo (inteiro representando o índice do estado)
        """
        if target < 0 or target >= self.dim:
            raise ValueError("O estado alvo deve estar dentro do espaço de estados.")
        self.target_state = target
    
    def oracle(self):
        """Implementa o oráculo que inverte o sinal do estado alvo."""
        if self.target_state is None:
            raise ValueError("O estado alvo não foi definido.")
        self.state[self.target_state] = -self.state[self.target_state]

    def diffusion_operator(self):
        r"""Aplica a operação de difusão de Grover: H^{\otimes n} (2|0><0| - I) H^{\otimes n}."""
        h_single = HadamardGate.get_matrix()
        h_n = h_single
        for _ in range(self.n - 1):
            h_n = np.kron(h_n, h_single)
            
        # 1. Aplica H^{\otimes n}
        self.state = np.dot(h_n, self.state)
        
        # 2. Inversão em torno do estado |0...0⟩ (2|0><0| - I)
        self.state[1:] = -self.state[1:]
        
        # 3. Aplica H^{\otimes n} novamente
        self.state = np.dot(h_n, self.state)

    def grover_iteration(self):
        """Executa uma iteração do algoritmo de Grover."""
        self.oracle()
        self.diffusion_operator()

    def run(self, iterations):
        """Executa o algoritmo de Grover por um número específico de iterações."""
        self.initialize()
        for _ in range(iterations):
            self.grover_iteration()

    def measure(self):
        """Mede o estado final dos qubits com base nas probabilidades."""
        probabilities = np.abs(self.state) ** 2
        probabilities /= np.sum(probabilities)  # Garante soma 1
        return int(np.random.choice(range(self.dim), p=probabilities))
