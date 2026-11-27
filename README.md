# Python-Library-QLM (Quantum Library)

[![CI/CD Pipeline](https://github.com/PauloHFA/Python-Library-QLM/actions/workflows/ci.yml/badge.svg)](https://github.com/PauloHFA/Python-Library-QLM/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)

Uma biblioteca Python leve e modular desenvolvida para a simulação de operações de **computação quântica**, implementação de portas lógicas quânticas, manipulação de qubits baseada em vetores de estado (`statevector`) e execução de algoritmos quânticos fundamentais para aprendizado, experimentação e pesquisa.

---

## 🔬 Fundamentos de Computação Quântica na Biblioteca

### 1. O Qubit e Vetores de Estado
Diferente da computação clássica onde o bit assume estritamente 0 ou 1, um **qubit** (bit quântico) pode existir em uma **superposição** linear de estados base $|0\rangle$ e $|1\rangle$:

$$|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$$

Onde $\alpha$ e $\beta$ são números complexos que representam as amplitudes de probabilidade. A condição fundamental de normalização exige que a soma das probabilidades seja igual a 1:

$$|\alpha|^2 + |\beta|^2 = 1$$

Na biblioteca, o estado do qubit é representado internamente utilizando vetores complexos do NumPy (`np.complex128`), garantindo precisão matemática e suporte a operações lineares.

### 2. Medição e Colapso da Função de Onda
Quando realizamos uma medição em um qubit no estado $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$:
* O resultado observado é `0` com probabilidade $|\alpha|^2$.
* O resultado observado é `1` com probabilidade $|\beta|^2$.
* **Colapso Quântico**: No momento da medição, o estado quântico sofre um colapso irreversível para o autovestado correspondente ao resultado medido (`|0⟩` ou `|1⟩`). Medições subsequentes no mesmo qubit retornarão deterministicamente o estado colapsado.

### 3. Portas Quânticas como Operadores Unitários
As operações quânticas (portas) são representadas por matrizes **unitárias** $U$ ($U^\dagger U = I$). Quando uma porta é aplicada a um qubit, a transformação linear é dada por:

$$|\psi'\rangle = U |\psi\rangle$$

Para sistemas com múltiplos qubits, a aplicação simultânea ou o espaço de estados combinado é construído utilizando o **Produto de Kronecker** ($\otimes$), permitindo simular portas emaranhadoras e circuitos com múltiplos registradores.

---

## ⚙️ Instalação

Clone o repositório e instale o pacote em modo editável junto com as dependências (NumPy):

```bash
git clone https://github.com/PauloHFA/Python-Library-QLM.git
cd Python-Library-QLM
pip install -e .
```

---

## 📚 Referência de Portas Quânticas

### Portas de 1 Qubit
* **`HadamardGate` (H)**: Cria superposição uniforme a partir de estados computacionais.
  $$\frac{1}{\sqrt{2}} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$$
* **`PauliXGate` (X / NOT)**: Inverte os estados $|0\rangle$ e $|1\rangle$ (equivalente à porta NOT clássica).
  $$\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$$
* **`PauliYGate` (Y)**: Rotação no eixo Y com operador complexo.
  $$\begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix}$$
* **`PauliZGate` (Z)**: Inverte a fase do estado $|1\rangle$.
  $$\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$$
* **`TGate` & `SGate`**: Portas de rotação de fase ($T = \pi/4$, $S = \pi/2$).
* **`RotationXGate` / `RotationYGate` / `RotationZGate`**: Portas de rotação parametrizadas $R_x(\theta)$, $R_y(\theta)$, $R_z(\theta)$.

### Portas Multi-Qubit
* **`CNOTGate` (Controlled-NOT)**: Inverte o qubit alvo se e somente se o qubit de controle for $|1\rangle$ (Matriz $4 \times 4$).
* **`SWAPGate`**: Troca o estado de dois qubits (Matriz $4 \times 4$).
* **`ToffoliGate` (CCNOT)**: Porta controlada por dois qubits com inversão no alvo (Matriz $8 \times 8$).

---

## 🚀 Algoritmos Quânticos Implementados

### 1. Algoritmo de Grover (`GroverAlgorithm`)
Algoritmo quântico que realiza uma busca não estruturada em um espaço de $N = 2^n$ itens com complexidade de tempo de $O(\sqrt{N})$, uma aceleração quadrática em relação à busca clássica $O(N)$.
* Utiliza superposição inicial uniforme via $H^{\otimes n}$, o Oráculo de marcação do estado alvo e o operador de difusão de Grover: $H^{\otimes n}(2|0\rangle\langle0| - I)H^{\otimes n}$.

### 2. Algoritmo de Shor (`ShorAlgorithm`)
Algoritmo quântico para fatoração eficiente de números inteiros em tempo polinomial. A biblioteca implementa a sub-rotina de busca de período modular ($a^r \equiv 1 \pmod N$) e extração de fatores primos via Máximo Divisor Comum (GCD).

---

## 💻 Exemplo de Uso Prático

```python
from Quantum_lib import Qubit, HadamardGate

# 1. Criando e manipulando um Qubit individual
qubit = Qubit()
print("Estado inicial:", qubit.state)  # [1.+0.j, 0.+0.j] (|0⟩)

# Aplicando a porta Hadamard para gerar superposição
qubit.apply_hadamard()
print("Após Hadamard (Superposição):", qubit.state)

# Realizando a medição (colapsa o estado para 0 ou 1)
resultado = qubit.measure()
print("Resultado da medição colapsada:", resultado)

# 2. Aplicando portas diretamente via matrizes unitárias
state = [1.0, 0.0]  # |0⟩
h_matrix = HadamardGate.get_matrix()
new_state = HadamardGate.apply(h_matrix, state)
print("Vetor transformado:", new_state)
```

---

## 🧪 Executando os Testes

O projeto utiliza `pytest` para testes unitários abrangentes cobrindo portas, qubits e algoritmos:

```bash
pytest
```

---

## 📄 Licença

Distribuído sob a licença **MIT**. Veja o arquivo `LICENSE` para mais detalhes.
