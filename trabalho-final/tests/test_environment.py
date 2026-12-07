"""Testes de validação do ambiente científico.

Projeto: Comunicação Científica - PPGI/UNIRIO
Atividade: TF-A0.6.6.6
Dados: exclusivamente sintéticos.
"""

import hashlib

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pytest
import seaborn as sns
import statsmodels.api as sm
from scipy import stats


def test_numpy_operations():
    """TEST-01: operações numéricas."""
    values = np.array([1, 2, 3, 4, 5])

    assert np.sum(values) == 15
    assert np.mean(values) == pytest.approx(3.0)
    assert np.median(values) == pytest.approx(3.0)


def test_pandas_dataframe():
    """TEST-02: manipulação de DataFrames."""
    df = pd.DataFrame({
        "before": [20, 40, 60],
        "after": [30, 50, 65],
    })

    df["delta"] = df["after"] - df["before"]

    assert len(df) == 3
    assert df["delta"].tolist() == [10, 10, 5]


def test_scipy_correlation():
    """TEST-03: correlação de Pearson."""
    x = np.array([1, 2, 3, 4, 5])
    y = np.array([2, 4, 6, 8, 10])

    result = stats.pearsonr(x, y)

    assert result.statistic == pytest.approx(1.0)
    assert result.pvalue < 0.05


def test_scipy_paired_test():
    """TEST-04: teste t pareado."""
    before = np.array([20, 30, 40, 50, 60])
    after = np.array([25, 37, 46, 58, 69])

    result = stats.ttest_rel(after, before)

    assert result.statistic > 0
    assert result.pvalue < 0.05


def test_statsmodels_regression():
    """TEST-05: regressão linear OLS."""
    x = np.arange(1, 11, dtype=float)
    y = 2 + 3 * x

    model = sm.OLS(y, sm.add_constant(x)).fit()

    assert model.params[0] == pytest.approx(2.0)
    assert model.params[1] == pytest.approx(3.0)
    assert model.rsquared == pytest.approx(1.0)


def test_matplotlib_chart(tmp_path):
    """TEST-06: geração de gráfico."""
    output = tmp_path / "matplotlib_test.png"

    fig, ax = plt.subplots()
    ax.plot([1, 2, 3], [2, 4, 6])
    fig.savefig(output)
    plt.close(fig)

    assert output.exists()
    assert output.stat().st_size > 0


def test_seaborn_chart(tmp_path):
    """TEST-07: visualização estatística."""
    output = tmp_path / "seaborn_test.png"

    df = pd.DataFrame({
        "confidence": [20, 40, 60, 80],
        "delta": [15, 10, 5, 2],
    })

    fig, ax = plt.subplots()

    sns.scatterplot(
        data=df,
        x="confidence",
        y="delta",
        ax=ax,
    )

    fig.savefig(output)
    plt.close(fig)

    assert output.exists()
    assert output.stat().st_size > 0


def test_sha256_integrity():
    """TEST-08: integridade criptográfica."""
    content = b"abc"

    expected = (
        "ba7816bf8f01cfea414140de5dae2223"
        "b00361a396177a9cb410ff61f20015ad"
    )

    assert hashlib.sha256(content).hexdigest() == expected


def test_pandas_csv_roundtrip(tmp_path):
    """TEST-09: leitura e escrita de CSV."""
    output = tmp_path / "synthetic_data.csv"

    original = pd.DataFrame({
        "id": [1, 2, 3],
        "confidence": [20, 40, 60],
    })

    original.to_csv(output, index=False)
    recovered = pd.read_csv(output)

    pd.testing.assert_frame_equal(original, recovered)


def test_random_seed_reproducibility():
    """TEST-10: reprodutibilidade numérica."""
    rng_a = np.random.default_rng(42)
    rng_b = np.random.default_rng(42)

    values_a = rng_a.normal(size=100)
    values_b = rng_b.normal(size=100)

    np.testing.assert_array_equal(values_a, values_b)
