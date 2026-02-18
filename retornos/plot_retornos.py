#!/usr/bin/env python3
"""Plota retornos diários discretos e contínuos a partir de 'fechamento_60dias.csv'.

Gera 'retornos_diarios.png' no mesmo diretório.
"""
from pathlib import Path
import sys
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def load_prices(csv_path: Path) -> pd.Series:
    if not csv_path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {csv_path}")
    df = pd.read_csv(csv_path)
    if df.shape[1] < 2:
        raise ValueError("CSV precisa ter pelo menos 2 colunas: data e preços")

    # assumir primeira coluna como data e segunda como preço
    date_col = df.columns[0]
    value_col = df.columns[1]
    df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
    df = df.dropna(subset=[date_col])
    df = df.sort_values(by=date_col)
    series = df.set_index(date_col)[value_col].dropna()
    return series


def compute_returns(prices: pd.Series):
    ret_discreto = prices.pct_change().dropna()
    ret_continuo = np.log(prices / prices.shift(1)).dropna()
    return ret_discreto, ret_continuo


def plot_returns(dates, ret_discreto, ret_continuo, out_path: Path):
    plt.style.use('seaborn-v0_8')
    fig, axes = plt.subplots(2, 1, figsize=(12, 8), sharex=True)

    axes[0].axhline(0, color='k', lw=0.6, alpha=0.6)
    axes[0].plot(dates, ret_discreto, marker='o', ms=4, lw=1)
    axes[0].set_title('Retorno Diário Discreto (pct change)')
    axes[0].set_ylabel('Retorno')
    axes[0].grid(alpha=0.3)

    axes[1].axhline(0, color='k', lw=0.6, alpha=0.6)
    axes[1].plot(dates, ret_continuo, marker='o', ms=4, lw=1, color='C1')
    axes[1].set_title('Retorno Diário Contínuo (log returns)')
    axes[1].set_ylabel('Retorno')
    axes[1].grid(alpha=0.3)

    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(out_path, dpi=150)
    print(f"Gráfico salvo em: {out_path}")


def main():
    csv_file = Path(__file__).with_name('fechamento_60dias.csv')
    try:
        prices = load_prices(csv_file)
    except Exception as e:
        print(f"Erro ao carregar preços: {e}")
        sys.exit(2)

    ret_discreto, ret_continuo = compute_returns(prices)

    out_path = Path(__file__).with_name('retornos_diarios.png')
    plot_returns(ret_discreto.index, ret_discreto.values, ret_continuo.values, out_path)


if __name__ == '__main__':
    main()
