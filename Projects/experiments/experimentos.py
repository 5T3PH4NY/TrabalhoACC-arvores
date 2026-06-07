import os
import sys
import time
import random
import csv

pasta_pai = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(pasta_pai)

from arvores.bst import BST
from arvores.avl import AVL
# from llrb import LLRB # Descomentar quando a equipe finalizar a LLRB

def gerar_chaves_insercao(n, cenario):
    """Gera a lista de chaves para inserção de acordo com os cenários I, II e III."""
    if cenario == 'aleatoria':
        chaves = list(range(1, n + 1))
        random.shuffle(chaves)
        return chaves
    elif cenario == 'crescente':
        return list(range(1, n + 1))
    elif cenario == 'decrescente':
        return list(range(n, 0, -1))

def gerar_chaves_busca(chaves_inseridas):
    """Cenário IV: Busca por elementos presentes e ausentes."""
    n = len(chaves_inseridas)
    # Metade das chaves presentes
    chaves_presentes = random.sample(chaves_inseridas, n // 2)
    # Metade das chaves ausentes (valores negativos garantem ausência)
    chaves_ausentes = [-x for x in range(1, (n // 2) + 1)] 
    
    chaves_busca = chaves_presentes + chaves_ausentes
    random.shuffle(chaves_busca)
    return chaves_busca

def executar_experimentos():
    arvores_para_testar = [
        ('BST', BST),
        ('AVL', AVL)
        # ('LLRB', LLRB)
    ]
    
    tamanhos = [1000, 5000, 10000, 50000, 100000]
    cenarios_insercao = ['aleatoria', 'crescente', 'decrescente']
    repeticoes = 10 
    
    resultados = []

    for nome_arvore, ClasseArvore in arvores_para_testar:
        for n in tamanhos:
            for cenario in cenarios_insercao:
                print(f"Processando {nome_arvore} | N={n} | Cenário: {cenario}")
                
                # Executar cada estrutura ao menos 10 vezes
                for rep in range(repeticoes):
                    # Preparação (não contabilizada no tempo)
                    chaves_inserir = gerar_chaves_insercao(n, cenario)
                    chaves_buscar = gerar_chaves_busca(chaves_inserir)
                    chaves_remover = chaves_inserir.copy()
                    random.shuffle(chaves_remover) # Cenário V: Remoções aleatórias
                    
                    arvore = ClasseArvore()
                    
                    # --- 1. INSERÇÃO ---
                    if hasattr(arvore, 'rotations'): arvore.rotations = 0
                    inicio = time.perf_counter()
                    for chave in chaves_inserir:
                        arvore.insert(chave)
                    tempo_insercao = time.perf_counter() - inicio
                    rotacoes_insercao = getattr(arvore, 'rotations', 0)
                    
                    # Altura máxima observada geralmente ocorre logo após todas as inserções
                    altura_maxima = arvore.height()
                    
                    # --- 2. BUSCA ---
                    if hasattr(arvore, 'rotations'): arvore.rotations = 0
                    inicio = time.perf_counter()
                    for chave in chaves_buscar:
                        arvore.search(chave)
                    tempo_busca = time.perf_counter() - inicio
                    rotacoes_busca = getattr(arvore, 'rotations', 0)

                    # --- 3. REMOÇÃO ---
                    if hasattr(arvore, 'rotations'): arvore.rotations = 0
                    inicio = time.perf_counter()
                    for chave in chaves_remover:
                        arvore.delete(chave)
                    tempo_remocao = time.perf_counter() - inicio
                    rotacoes_remocao = getattr(arvore, 'rotations', 0)
                    
                    # Altura final (após remover tudo deve ser -1, mas salvamos por completude)
                    altura_final = arvore.height()

                    # Armazenamento das métricas
                    resultados.append({
                        'Estrutura': nome_arvore,
                        'Tamanho_N': n,
                        'Cenario_Insercao': cenario,
                        'Repeticao': rep + 1,
                        'Tempo_Insercao': tempo_insercao,
                        'Tempo_Busca': tempo_busca,
                        'Tempo_Remocao': tempo_remocao,
                        'Rotacoes_Insercao': rotacoes_insercao,
                        'Rotacoes_Busca': rotacoes_busca,
                        'Rotacoes_Remocao': rotacoes_remocao,
                        'Altura_Maxima': altura_maxima,
                        'Altura_Final': altura_final
                    })

    # Salva todos os dados brutos (as médias e desvios serão calculados na hora de plotar)
    nome_arquivo = 'resultados_experimentos.csv'
    with open(nome_arquivo, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=resultados[0].keys())
        writer.writeheader()
        writer.writerows(resultados)
        
    print(f"\nExperimentos concluídos com sucesso! Dados exportados para '{nome_arquivo}'.")

if __name__ == "__main__":
    executar_experimentos()