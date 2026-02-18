#!/usr/bin/env python3
"""Gerar gráfico a partir de `fechamento_60dias.csv`.

Lê o CSV no mesmo diretório, plota a série temporal da primeira coluna de preços
encontrada (após a coluna de datas) e salva `fechamento_60dias.png`.
"""
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def main(csv_path: Path):
	if not csv_path.exists():
		print(f"Arquivo não encontrado: {csv_path}")
		sys.exit(2)

	# Ler CSV e converter primeira coluna para datetime
	df = pd.read_csv(csv_path)
	if df.shape[1] < 2:
		print("CSV precisa ter pelo menos 2 colunas: Date e uma série de preços")
		sys.exit(2)

	# assumir que a primeira coluna é a data
	date_col = df.columns[0]
	df[date_col] = pd.to_datetime(df[date_col], errors="coerce")
	df = df.dropna(subset=[date_col])
	df = df.sort_values(by=date_col)

	# escolher a primeira série numérica (coluna 1)
	value_col = df.columns[1]

	plt.figure(figsize=(10, 5))
	plt.plot(df[date_col], df[value_col], marker="o", lw=1)
	plt.title(f"Série: {value_col}")
	plt.xlabel(date_col)
	plt.ylabel(value_col)
	plt.grid(alpha=0.3)
	plt.tight_layout()

	out_path = csv_path.with_suffix("").name + ".png"
	plt.savefig(out_path, dpi=150)
	print(f"Gráfico salvo em: {out_path}")


if __name__ == "__main__":
	csv_file = Path(__file__).with_name("fechamento_60dias.csv")
	main(csv_file)

