# Ambiente Computacional e Reprodutibilidade

## 1. Identificação

- Projeto: Comunicação Científica - PPGI/UNIRIO
- Pesquisador: André Cataldo
- Atividade: TF-A0.6
- Data da validação: 07/12/2026
- Versão do documento: 1.0
- Status: ambiente validado localmente

## 2. Ambiente de execução

| Componente | Versão |
|---|---|
| Sistema operacional | Ubuntu 24.04.5 LTS |
| Kernel | Linux 7.0.0-43-generic |
| Arquitetura | x86_64 |
| GLIBC | 2.39 |
| Python | 3.11.9 |
| Ambiente virtual | venv (.venv na raiz do repositório) |

## 3. Dependências diretas

| Biblioteca | Versão |
|---|---|
| pandas | 3.1.2 |
| numpy | 2.4.6 |
| scipy | 1.17.1 |
| statsmodels | 0.15.0 |
| matplotlib | 3.11.2 |
| seaborn | 0.13.2 |
| jupyterlab | 4.6.7 |
| ipykernel | 7.4.0 |
| pytest | 9.2.0 |
| ruff | 0.17.6 |

## 4. Gerenciamento de dependências

- requirements.txt: 10 dependências diretas com versões fixadas.
- requirements.lock.txt: snapshot de 115 pacotes instalados,
  incluindo dependências transitivas e ferramentas de instalação.
- Nenhuma divergência entre as dependências diretas e o snapshot.
- Nenhum conflito reportado pelo pip check.

## 5. Reconstrução do ambiente

A partir da raiz do repositório, utilizando Python 3.11.9:

​```bash
python3.11 -m venv .venv
source .venv/bin/activate
cd trabalho-final
python -m pip install -r requirements.lock.txt
python -m pip check
​```

A reconstrução integral em um ambiente independente ainda não foi
testada. O snapshot não contém hashes dos pacotes e não constitui
um lockfile multiplataforma.

## 6. Validação funcional

Script: scripts/validate_environment.py

Resultado observado:

- Bibliotecas verificadas: 10
- Importações aprovadas: 10
- Falhas: 0
- Status: SUCCESS

## 7. Testes automatizados

Arquivo: tests/test_environment.py

| Teste | Resultado |
|---|---|
| Operações numéricas | PASSED |
| Manipulação de DataFrames | PASSED |
| Correlação de Pearson | PASSED |
| Teste t pareado | PASSED |
| Regressão linear OLS | PASSED |
| Geração de gráficos Matplotlib | PASSED |
| Visualização Seaborn | PASSED |
| Integridade SHA-256 | PASSED |
| Leitura e escrita de CSV | PASSED |
| Reprodutibilidade com seed | PASSED |

Resultado: 10 testes aprovados em 2,11 segundos.

Todos os testes foram executados exclusivamente com dados sintéticos.

## 8. Qualidade estática

Ferramenta: Ruff 0.17.6

Resultado observado: All checks passed!

## 9. Comandos de validação

​```bash
python -m pip check
python scripts/validate_environment.py
python -m pytest tests/test_environment.py -v
python -m ruff check scripts/ tests/
​```

## 10. Governança e reprodutibilidade científica

- Código e documentação versionados no Git.
- Dependências computacionais registradas.
- Dados originais preservados sem alteração.
- Integridade dos datasets verificada por SHA-256.
- Transformações de dados realizadas por scripts reproduzíveis.
- Sementes aleatórias registradas quando aplicáveis.
- Dados individuais não publicados sem autorização.
- Resultados científicos vinculados às versões dos dados e do código.

## 11. Limitações

A validação computacional não comprova:

- A qualidade científica do dataset.
- A validade das hipóteses de pesquisa.
- A adequação dos métodos estatísticos ao dataset definitivo.
- A originalidade da contribuição científica.
- A autorização ética ou jurídica para reutilização dos dados.
- A reprodução integral em outra plataforma computacional.

Esses aspectos deverão ser avaliados nas atividades metodológicas
subsequentes.
