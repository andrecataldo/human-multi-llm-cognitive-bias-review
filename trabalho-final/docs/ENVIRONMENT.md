# Ambiente computacional

TF-A8.5, 08/12/2026. Versão pública proposta, sem tabelas de resultados empíricos. Manuscrito SBC v0.6 aprovado pelo autor; código científico `ae4d85c`. A divulgação dos materiais empíricos permanece condicionada às autorizações aplicáveis.

Ubuntu 24.04.5 LTS, x86_64, Python 3.11.9, `.venv` na raiz do repositório (validação inicial reportada em 07/12). Extensão de 08/12 informou pandas 3.1.2, NumPy 2.4.6, SciPy 1.17.1, statsmodels 0.15.0, scikit-learn 1.6.1, Matplotlib 3.11.2. As versões da primeira análise não foram verificadas separadamente.

`requirements.txt`: 11 dependências diretas fixadas; `requirements.lock.txt`: 116 linhas com versões fixadas, confirmadas no commit `ae4d85c4fec5ca99c2e97ea35b48bee4e0706972`. Snapshot do ambiente existente, não lock multiplataforma com hashes. Não houve reconstrução independente. `pip check` e Ruff passaram após a correção de imports. Validação final em 08/12/2026: 20 testes sintéticos aprovados em 2,36 segundos, após a instalação de scikit-learn 1.6.1. `validate_environment.py` e testes iniciais foram escritos antes da extensão; não se presume que cubram ML.

Execução a partir de `trabalho-final/`, com ambiente ativo. O [guia de reconstrução e execução](../REPRODUCIBILITY.md) está consolidado; a versão integral com resultados de referência permanece local. Não alterar as dependências fixadas sem registrar a mudança. Não incluir ambiente virtual no Git.
