# Scripts científicos

TF-A8.5, 08/12/2026. Versão pública proposta, sem tabelas de resultados empíricos. Manuscrito SBC v0.6 aprovado pelo autor; código científico `ae4d85c`. A divulgação dos materiais empíricos permanece condicionada às autorizações aplicáveis.

Executar a partir de `trabalho-final/` com ambiente ativo e CSV original local, somente se as condições aplicáveis permitirem. Não modificar o bruto.

| Script | Finalidade |
|---|---|
| `validate_environment.py` | Validação inicial do ambiente |
| `audit_dataset.py` | Integridade e perfil estrutural agregado |
| `reconcile_dataset.py` | Reconciliação temporal, condições, atenção e medidas |
| `analyze_dataset.py` | Análise principal e sensibilidades |
| `explore_dataset.py` | Extensão exploratória e predição, reutiliza prepare da análise principal |

Código congelado em `ae4d85c4fec5ca99c2e97ea35b48bee4e0706972`. Resultados locais em `results/`, ignorados pelo Git. A execução não comprova autorização ética ou validade científica. Consultar o [guia de reprodução](../REPRODUCIBILITY.md). A versão integral, com resultados de referência, permanece local.
