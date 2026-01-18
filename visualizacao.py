import pandas as pd
import matplotlib.pyplot as plt

# 1. Carregar o arquivo processado
try:
    df = pd.read_csv('clientes_processados.csv')
    print("✅ Dados carregados com sucesso!")
except FileNotFoundError:
    print("❌ Erro: O arquivo 'clientes_processados.csv' não existe. Rode o etl_script.py primeiro.")
    exit()

# 2. Processar os dados para o gráfico
# Contamos quantas vezes cada tipo de conta aparece
contagem = df['tipo_conta'].value_counts()

# 3. Criar o Gráfico de Barras
plt.figure(figsize=(8, 6)) # Define o tamanho da imagem
barras = plt.bar(contagem.index, contagem.values, color=['#a8a8a8', '#ffd700', '#e5e4e2'])

# Personalização (Títulos e Cores)
plt.title('Distribuição de Clientes por Tipo de Conta')
plt.xlabel('Tipo de Conta')
plt.ylabel('Quantidade de Clientes')
plt.grid(axis='y', linestyle='--', alpha=0.5)

# Adicionar o número em cima de cada barra
for barra in barras:
    altura = barra.get_height()
    plt.text(barra.get_x() + barra.get_width()/2., altura,
             f'{int(altura)}',
             ha='center', va='bottom')

# 4. Salvar o gráfico como imagem
plt.savefig('grafico_contas.png')
print("📊 Gráfico salvo como 'grafico_contas.png'!")