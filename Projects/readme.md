# Trabalho Prático 02 - Árvores Binárias de Busca

Este projeto implementa e analisa o desempenho de estruturas de árvores: **BST** (Árvore Binária de Busca) e **AVL**.

## Estrutura de Pastas
- `/arvores/`: Código fonte das estruturas.
- `/experiments/`: Scripts de coleta (`experimentos.py`) e plotagem (`plotar.py`).
- `/results/`: Dados brutos (`.csv`).
- `/charts/`: Gráficos gerados.

## Como Executar
1. **Configurar Ambiente:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install pandas matplotlib seaborn

2. **Gerar Experimentos**
    ```bash
   python experiments/experimentos.py

3. **Gerar Graficos**
    ```bash
   python experiments/plotar.py
   