import yfinance as yf
import pandas as pd

# Código do ativo na B3 com ".SA"
ticker = "AMER3.SA"

# Baixar dados dos últimos 60 dias úteis
dados = yf.download(ticker, period="90d", interval="1d")  # 90 dias corridos garantem ~60 úteis

# Considerar só dias úteis (já vem filtrado), pegar os últimos 60
fechamentos_60d = dados['Close'].tail(60)

print(fechamentos_60d)

fechamentos_60d.to_csv("fechamento_60dias.csv", index=True)

