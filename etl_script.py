import pandas as pd
import random

# --- ETAPA 1: EXTRAÇÃO (Extract) ---
# Lendo os dados do arquivo CSV
try:
    df = pd.read_csv('clientes.csv')
    print("✅ [Extract] Dados carregados com sucesso!")
except FileNotFoundError:
    print("❌ Erro: Arquivo 'clientes.csv' não encontrado.")
    exit()

# --- ETAPA 2: TRANSFORMAÇÃO (Transform) ---
# Aqui é onde a mágica acontece. Vamos gerar mensagens personalizadas
# baseadas nos dados do usuário (simulando o papel da IA).

def gerar_mensagem_marketing(usuario):
    """
    Gera uma mensagem personalizada baseada no nível da conta e limite.
    """
    nome = usuario['nome'].split()[0] # Pega apenas o primeiro nome
    limite = usuario['limite_credito']
    conta = usuario['tipo_conta']

    if conta == 'Platinum':
        return f"Olá {nome}! Como cliente Platinum, você tem investimentos exclusivos disponíveis. Aproveite seu limite de R$ {limite}."
    elif conta == 'Gold':
        return f"Oi {nome}, vimos que você é Gold! Que tal aumentar seu limite de R$ {limite} migrando para o Platinum?"
    else:
        return f"Olá {nome}, use seu cartão com sabedoria para aumentar seu limite atual de R$ {limite} e virar Gold!"

# Aplicando a transformação linha por linha
print("🔄 [Transform] Gerando mensagens de marketing...")
df['mensagem_ia'] = df.apply(gerar_mensagem_marketing, axis=1)

# --- ETAPA 3: CARREGAMENTO (Load) ---
# Salvando o resultado em um novo arquivo, pronto para ser enviado
df.to_csv('clientes_processados.csv', index=False)
print("💾 [Load] Arquivo 'clientes_processados.csv' salvo com sucesso!")

# Exibindo uma prévia do resultado final no console
print("\n--- Resultado Final ---")
print(df[['id', 'nome', 'mensagem_ia']])