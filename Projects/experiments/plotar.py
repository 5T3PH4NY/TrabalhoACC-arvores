import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 1. Configurações de caminhos
# Define a pasta onde os gráficos serão salvos
pasta_saida = 'charts'
if not os.path.exists(pasta_saida):
    os.makedirs(pasta_saida)
    print(f"Pasta '{pasta_saida}' criada com sucesso.")

# Caminho para o CSV (mantendo a lógica de busca que usamos antes)
caminho_csv = os.path.join(os.path.dirname(__file__), '..', 'results', 'resultados_experimentos.csv')

# 2. Carregar dados
try:
    df = pd.read_csv(caminho_csv)
except FileNotFoundError:
    print(f"Erro: Arquivo não encontrado em {caminho_csv}")
    exit()

sns.set_theme(style="whitegrid")

def plotar_resultados(df):
    # Gráfico 1: Tempo de Inserção
    plt.figure(figsize=(10, 6))
    sns.barplot(data=df, x='Tamanho_N', y='Tempo_Insercao', hue='Estrutura')
    plt.title('Tempo Médio de Inserção por Estrutura')
    plt.savefig(os.path.join(pasta_saida, 'tempo_insercao.png'))
    
    # Gráfico 2: Rotações
    plt.figure(figsize=(10, 6))
    sns.barplot(data=df, x='Tamanho_N', y='Rotacoes_Insercao', hue='Estrutura')
    plt.title('Total de Rotações durante Inserção')
    plt.savefig(os.path.join(pasta_saida, 'rotacoes_insercao.png'))
    
    # Gráfico 3: Altura Final
    plt.figure(figsize=(10, 6))
    sns.boxplot(data=df, x='Tamanho_N', y='Altura_Final', hue='Estrutura')
    plt.title('Distribuição da Altura Final')
    plt.savefig(os.path.join(pasta_saida, 'altura_arvore.png'))
    
    print(f"Gráficos salvos na pasta '{pasta_saida}/'.")

if __name__ == "__main__":
    plotar_resultados(df)