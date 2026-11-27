# Quantum_lib/shor.py

import math
import random


class ShorAlgorithm:
    """Classe que implementa o Algoritmo de Shor para fatoração de números inteiros."""

    def __init__(self, N):
        """
        Inicializa o Algoritmo de Shor.
        :param N: Número a ser fatorado.
        """
        self.N = N
        self.a = 2
        self.period = 1

    def choose_a(self):
        """Escolhe um número aleatório 'a' tal que 1 < a < N e gcd(a, N) = 1."""
        while True:
            self.a = random.randint(2, self.N - 1)
            if math.gcd(self.a, self.N) == 1:
                break

    def find_period_classical(self, max_period=1000):
        """Método auxiliar robusto para encontrar o período r tal que a^r ≡ 1 (mod N)."""
        for r in range(1, max_period):
            if pow(self.a, r, self.N) == 1:
                return r
        return None

    def quantum_period_finding(self):
        """
        Simulação do sub-rotina de busca de período (Quantum Period Finding).
        Utiliza o método eficiente para encontrar o período r.
        """
        return self.find_period_classical()

    def find_factors(self):
        """Fatoriza o número N utilizando o Algoritmo de Shor."""
        if self.N % 2 == 0:
            return 2, self.N // 2

        self.choose_a()
        g = math.gcd(self.a, self.N)
        if g > 1:
            return g, self.N // g

        self.period = self.quantum_period_finding()
        if self.period is None or self.period % 2 != 0:
            return None  # Requer nova tentativa com outro 'a'

        # Fatores candidatos
        half_period = int(self.period // 2)
        term = pow(self.a, half_period, self.N)
        
        if term == self.N - 1:
            return None  # Caso trivial (-1 ≡ N-1 mod N)

        factor1 = math.gcd(int(term - 1), self.N)
        factor2 = math.gcd(int(term + 1), self.N)

        factors = [f for f in (factor1, factor2) if f > 1 and f < self.N]
        return factors if factors else None
