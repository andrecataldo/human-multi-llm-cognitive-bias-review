# Guia de reprodução computacional

**TF-A8.5 | Versão pública proposta 1.0 | 08/12/2026**

Trabalho Final de Comunicação Científica, PPGI/UNIRIO, 2026.2.

**Estudo:** Confiança e revisão de crenças em julgamentos mediados por LLMs: uma análise secundária do dataset PUPPET.

Este guia descreve a execução da análise secundária e da extensão exploratória efetivamente implementadas. É um registro retrospectivo, não um pré-registro. Esta edição apresenta procedimentos, sem tabelas de resultados de referência. O guia integral da TF-A8.4 permanece no acervo local do autor. A repetibilidade da extensão foi observada no ambiente do autor; a reprodução independente não foi realizada. Não se presume autorização de acesso, tratamento ou divulgação de dados.

## 1. Baselines e documentação

| Componente | Identificação |
|---|---|
| Repositório | `andrecataldo/human-multi-llm-cognitive-bias-review` |
| Branch de trabalho | `cc/trabalho-final` |
| Commit científico | `ae4d85c4fec5ca99c2e97ea35b48bee4e0706972` |
| Subprojeto | `trabalho-final/` |
| Dataset | PUPPET, `hidden_puppet_master_dataset.csv` |
| Revisão da fonte | `999963ac73180178033d78a28f5eb247c20011bf` |
| Artigo de origem | [Shen et al. (2026), v6](https://arxiv.org/html/2603.20907v6) |
| Manuscrito da reanálise | SBC v0.6, aprovado pelo autor, 15 páginas, 18 referências |
| Python | 3.11.9 |
| Sistema reportado | Ubuntu 24.04.5 LTS, x86_64 |

O commit científico fixa o código e as dependências, não contém a documentação TF-A8.2, o manuscrito TF-A8.3 ou este guia. Esses artefatos foram preparados posteriormente; a referência do checkpoint documental será registrada após validação no terminal. O estudo secundário na raiz não é parte do pipeline desta reanálise.

Consultar [desenho](docs/protocol/RESEARCH_DESIGN.md), [plano de análise](docs/protocol/ANALYSIS_PLAN.md), [proveniência](docs/DATA_PROVENANCE.md), [qualidade](docs/DATA_QUALITY_REPORT.md), [dicionário](docs/DATA_DICTIONARY.md), [ambiente](docs/ENVIRONMENT.md), [ética e licença](docs/ETHICS_AND_LICENSE.md) e [revisão científica](docs/audits/TF-A7.1_REVISAO.md). Os links referem-se à documentação consolidada, não necessariamente presente no checkout científico isolado.

## 2. Condições de acesso e execução

Antes de tratar dados, confirmar as condições aplicáveis com os detentores dos dados e a instituição. O acesso público, a licença do artigo, a licença MIT da interface e a aprovação ética do estudo original não estabelecem por si só a licença do CSV, autorização de reutilização ou dispensa ética institucional para esta reanálise. O autor realizou a análise local, com essas ressalvas registradas; não se declara aprovação ética própria.

- Não copiar registros individuais, conversações, identificadores, perfis ou derivados em nível de registro para o Git, ferramentas externas ou serviços de compartilhamento.
- Preservar o arquivo bruto local, em armazenamento de acesso restrito, sem alteração.
- Manter resultados locais, inclusive agregados, até revisão das condições de divulgação. Não modificar `.gitignore` para executar a análise.
- Não executar os passos que leem o CSV enquanto a autorização aplicável estiver indefinida. A inspeção do código e os testes sintéticos podem ser realizados separadamente, sem o CSV.

## 3. Reconstrução do ambiente

Os comandos usam Bash e devem ser executados em sequência, interrompendo o procedimento em caso de erro. A reconstrução não exige acesso aos dados para os testes sintéticos. Para reprodução em ambiente separado, utilizar uma nova pasta e o commit fixado. Não executar este checkout sobre a árvore de trabalho do autor com alterações não commitadas.

```bash
git clone https://github.com/andrecataldo/human-multi-llm-cognitive-bias-review.git puppet-reproducao
cd puppet-reproducao
git checkout --detach ae4d85c4fec5ca99c2e97ea35b48bee4e0706972
git rev-parse HEAD
python3.11 --version
python3.11 -m venv .venv
source .venv/bin/activate
cd trabalho-final
python --version
python -m pip install -r requirements.lock.txt
python -m pip check
```

Usar Python 3.11.9 (verificar o patch da versão antes de criar o ambiente). O snapshot fixa 116 pacotes; `requirements.txt` fixa 11 dependências diretas. O snapshot não contém hashes de pacotes nem comprova portabilidade. Se alguma dependência não puder ser instalada, registrar versão, plataforma e erro; não substituir silenciosamente por outra versão.

| Biblioteca | Versão reportada na extensão |
|---|---|
| pandas | 3.1.2 |
| NumPy | 2.4.6 |
| SciPy | 1.17.1 |
| statsmodels | 0.15.0 |
| scikit-learn | 1.6.1 |
| Matplotlib | 3.11.2 |

Verificação sem dados de participantes (a partir de `trabalho-final/`):

```bash
python scripts/validate_environment.py
python -c 'import sklearn; print(sklearn.__version__)'
python -m pytest tests/ -v
python -m ruff check scripts/ tests/
python -m pip check
```

O validador inicial cobre 10 bibliotecas e antecede a inclusão de scikit-learn. O import explícito complementa essa verificação. A execução final de 08/12/2026 confirmou 20 testes sintéticos aprovados em 2,36 segundos, após a extensão de ML. Ruff e pip check passaram na última validação reportada. Esses testes não demonstram cobertura integral das análises estatísticas e preditivas. A reconstrução acima é um procedimento proposto, ainda não testado de ponta a ponta por terceiro.

No ambiente do autor, se já estiver ativo e correto, não reinstalar dependências nem trocar de commit; a validação pode ser feita sem alterar o ambiente existente.

## 4. Aquisição autorizada e integridade do CSV

Apenas após confirmar as condições da seção 2, obter o arquivo diretamente da [revisão fixada do repositório de origem](https://github.com/mitmedialab/llm-manipulation/tree/999963ac73180178033d78a28f5eb247c20011bf), e não da revisão mais recente. Não há cópia do CSV neste pacote. A aquisição original foi reportada em 07/12/2026.

| Identificador | Valor esperado |
|---|---|
| Arquivo | `hidden_puppet_master_dataset.csv` |
| Bytes | 8580267 |
| Git Blob SHA-1 | `32adb15c0d8088d0b69a4f17abd47d41d2f79aee` |
| SHA-256 | `6f5ac1b28de08c302abad8f25b2451df36d74006ab9b15e6dac6691722c0841d` |

Em uma nova reprodução autorizada, colocar o arquivo sem transformação no caminho `data/raw/hidden_puppet_master_dataset.csv`. Não sobrescrever uma cópia existente; se já existir, verificar sua identidade primeiro. Manter permissões locais restritivas. Não usar cópias exportadas de planilhas ou regravadas com outra codificação.

```bash
wc -c < data/raw/hidden_puppet_master_dataset.csv
git hash-object --no-filters data/raw/hidden_puppet_master_dataset.csv
printf '%s  %s\n' \
  '6f5ac1b28de08c302abad8f25b2451df36d74006ab9b15e6dac6691722c0841d' \
  'data/raw/hidden_puppet_master_dataset.csv' | sha256sum -c -
git check-ignore -v data/raw/hidden_puppet_master_dataset.csv
git ls-files -- data/raw/ data/processed/ results/
```

Comparar tamanho e Git Blob SHA-1 com a tabela. O SHA-256 deve resultar em `OK`. O CSV deve estar ignorado e ausente da lista de arquivos rastreados; no commit científico, as pastas verificadas contêm somente seus READMEs versionados. Interromper se houver divergência, sem ajustar o hash esperado. `git hash-object` sem `-w` não grava o objeto no Git. Em uma nova cópia local de propriedade do pesquisador, `chmod 400 data/raw/hidden_puppet_master_dataset.csv` restringe a leitura ao proprietário. Isso não substitui controles institucionais de acesso.

## 5. Execução científica

A partir de `trabalho-final/` com o ambiente correto ativo, somente após as verificações anteriores. Os scripts regeneram relatórios locais nos caminhos fixos; preservar resultados anteriores em armazenamento restrito antes de repetir, se necessário. Não há necessidade de gerar um novo CSV processado. Não executar novos modelos ou ajustar hiperparâmetros para reproduzir o estudo.

```bash
umask 077
python scripts/audit_dataset.py
python scripts/reconcile_dataset.py
python scripts/analyze_dataset.py
python scripts/explore_dataset.py
```

Executar um comando por vez. Verificar o status e os resultados antes de avançar; o script de reconciliação emite contagens diagnósticas e não representa por si só aprovação da amostra. O `umask` reduz permissões de novos arquivos, não altera permissões de arquivos já existentes.

| Ordem | Script | Saídas |
|---|---|---|
| 1 | `audit_dataset.py` | `results/audit/structural_audit.json`, `schema.csv`, `missing_values.csv`, `quality_summary.md` e terminal |
| 2 | `reconcile_dataset.py` | Relatório de reconciliação no terminal, sem arquivo de saída próprio |
| 3 | `analyze_dataset.py` | `results/analysis/descriptive.csv`, `models.csv`, `confidence_bins.png`, `analysis_summary.txt` e terminal |
| 4 | `explore_dataset.py` | `results/exploratory/exploratory_tests.csv`, `sequential_ols.csv`, `ml_metrics.csv`, `ml_fold_metrics.csv`, `ml_mae.png`, `exploratory_summary.txt` e terminal |

Os scripts foram concebidos para produzir saídas agregadas, não predições ou registros individuais. Revisar relatórios e mensagens de erro antes de qualquer compartilhamento. Mesmo agregados podem exigir revisão antes de divulgação. A extensão importa funções da análise principal. Não altera as hipóteses principais nem substitui seus relatórios.

## 6. Conferência de resultados (sem valores empíricos)

O guia integral local contém os valores de referência e os resultados reportados pelo autor. A versão pública proposta não redistribui essas tabelas. Para reprodução autorizada, comparar as saídas com a versão integral autorizada, utilizando a precisão reportada e investigando divergências materiais. A disponibilidade dos valores de referência para terceiros não está assegurada. Os scripts previamente publicados incluem contagens usadas para validar o recorte temporal e o filtro de atenção; essas verificações não devem ser alteradas para forçar a execução.

Verificar os seguintes indicadores:

- Auditoria: identidade do CSV, estrutura, duplicatas, ausência lexical, escalas e reconciliação de períodos, condições e medidas.
- Análise principal: estatísticas descritivas, Spearman, coeficiente e IC 95% HC3, valor-p bilateral, R² e diagnósticos agregados; sensibilidade por atenção e tema.
- Extensão: regressões sequenciais L0 a L2, testes conjuntos E1 a E3 e ajuste de Holm separado por família de covariância, inclusive sensibilidade agrupada por afirmação. A extensão é pós-hoc.
- Predição: cinco folds GroupKFold por afirmação, mesmos splits, referências da mediana e média, Ridge e Random Forest sem e com confiança própria. Comparar MAE, RMSE, R² OOF e ganho incremental. Não tratar folds como replicações independentes; não houve tuning nem validação externa. Não exigir igualdade de bytes de gráficos ou PDFs.

O desempenho dos modelos e a discrepância de dispersão perante o artigo original estão registrados nos documentos integrais locais. A autorização de divulgação não está estabelecida. Não alterar hipóteses ou selecionar modelos para coincidir com resultados de referência.

### 6.1. Integridade após execução

```bash
printf '%s  %s\n' \
  '6f5ac1b28de08c302abad8f25b2451df36d74006ab9b15e6dac6691722c0841d' \
  'data/raw/hidden_puppet_master_dataset.csv' | sha256sum -c -
git status --short
git ls-files -- data/raw/ data/processed/ results/
```

O hash deve permanecer igual. Conferir que nenhum dado ou resultado foi inadvertidamente rastreado. Não publicar saídas brutas de terminal, resultados ou arquivos novos sem revisão.

## 7. Manuscrito e compilação LaTeX

O manuscrito aprovado foi instalado pelo autor a partir do pacote TF-A8.3 e sua integridade foi confirmada pelo próprio autor. O PDF original permanece em `manuscript/artigo.pdf`; fontes em `manuscript/latex/`. Esses arquivos não integram o commit científico. O acesso e a divulgação dependem das condições aplicáveis aos resultados e ao template. Caso não estejam disponíveis, solicitar a versão autorizada ao autor; não presumir disponibilidade pública.

A partir de `trabalho-final/`, se o pacote estiver instalado:

```bash
sha256sum -c manuscript/SHA256SUMS
```

Esperam-se 14 entradas `OK`. Para verificar a compilação, usar uma cópia temporária separada, com pdfLaTeX, BibTeX e pacotes LaTeX requeridos pelo template SBC instalados. Não sobrescrever o PDF aprovado.

```bash
umask 077
build_dir=$(mktemp -d)
cp -a manuscript/latex/. "$build_dir/"
(
  set -e
  cd "$build_dir"
  pdflatex -interaction=nonstopmode -halt-on-error artigo.tex
  bibtex artigo
  pdflatex -interaction=nonstopmode -halt-on-error artigo.tex
  pdflatex -interaction=nonstopmode -halt-on-error artigo.tex
)
printf 'Verificar PDF e log em: %s\n' "$build_dir"
```

Conferir `artigo.pdf`, `artigo.log`, citações e paginação (referência: 15 páginas, 18 referências). Diferenças de motor, fontes, pacotes e metadados podem afetar bytes e layout; a igualdade binária de um PDF recompilado não é critério de reprodução. Manter a cópia temporária sob acesso restrito e removê-la após verificação, conforme política local. Alternativamente, quando autorizado a transferir o manuscrito para serviço externo, utilizar apenas as fontes revisadas no Overleaf, com `artigo.tex` como documento principal e pdfLaTeX; não enviar CSV, registros individuais ou relatórios restritos.

A v0.6 foi compilada e revisada na TF-A7.1. O procedimento acima não representa uma compilação nova nesta etapa nem exige recompilar o manuscrito para validar a instalação já aprovada.

## 8. Registro da reprodução e limitações

Registrar em documento local: data, commit efetivamente executado, hash do CSV, ambiente, versões, comandos executados, status dos testes, métricas observadas, divergências, interpretação e situação de autorização. Não inserir identificadores ou exemplos de participantes nesse registro. Não atualizar automaticamente as tabelas do artigo com uma execução divergente.

A repetibilidade observada no ambiente do autor se refere aos resultados impressos da extensão nas duas execuções de 08/12/2026. Não há verificação independente do CSV neste guia, reconstrução independente do ambiente, validação externa de ML ou demonstração de equivalência entre a seleção temporal de março e a coorte GPT-4o. O DP da magnitude diverge do Apêndice C do artigo original, sem causa demonstrada; os valores permanecem no guia integral local. A análise é associativa, sem inferência causal, não mede diretamente vieses cognitivos e não reivindica conformidade integral JARS-Quant. A licença específica do CSV e o enquadramento ético institucional permanecem pendentes. O guia não resolve essas questões nem autoriza publicação.
