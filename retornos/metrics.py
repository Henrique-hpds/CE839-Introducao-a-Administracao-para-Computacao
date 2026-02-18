import pandas as pd
import numpy as np

# 1) Ler o CSV salvo
dados = pd.read_csv("fechamento_60dias.csv")  # altere o nome se necessário

# 2) Converter a coluna de datas em índice (se existir)
if 'Date' in dados.columns:
    dados['Date'] = pd.to_datetime(dados['Date'])
    dados.set_index('Date', inplace=True)

# 3) Usar a coluna com o nome do ticker (ex: "AMER3.SA")
col_preco = dados.columns[0]       # pega o nome da 1ª coluna de dados numéricos
precos = dados[col_preco].dropna()

# 4) Calcular retornos
ret_discreto = precos.pct_change().dropna()
ret_continuo = np.log(precos / precos.shift(1)).dropna()

# 5) Estatísticas
ret_medio = ret_discreto.mean()
risco = ret_discreto.std()
volatilidade = ret_continuo.std()
coef_variacao = risco / ret_medio if ret_medio != 0 else np.nan

# 6) Mostrar resultados
print("📊 Últimos 5 registros dos dados e retornos calculados:")
print(pd.DataFrame({
    'Preço': precos,
    'Retorno Discreto': ret_discreto,
    'Retorno Contínuo': ret_continuo
}).tail())

print("\n📌 Métricas Estatísticas:")
print(f"Retorno médio diário (discreto): {ret_medio:.6f}")
print(f"Risco (desvio-padrão dos retornos discretos): {risco:.6f}")
print(f"Volatilidade (desvio-padrão log-retornos): {volatilidade:.6f}")
print(f"Coeficiente de variação: {coef_variacao:.6f}")

# 7) Interpretação simples
print("\n📌 Interpretação Risco x Retorno:")
if ret_medio > 0:
    print("→ A ação teve retorno médio positivo no período.")
else:
    print("→ A ação teve retorno médio negativo no período.")
print("→ Quanto maior o desvio-padrão, maior a oscilação de preços (risco).")
print("→ O coeficiente de variação mostra quanto risco é assumido para cada unidade de retorno.")
