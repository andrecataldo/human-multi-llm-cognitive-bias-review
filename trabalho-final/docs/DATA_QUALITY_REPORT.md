# Qualidade e reconciliação do PUPPET | versão metodológica

TF-A8.5, 08/12/2026. Versão pública proposta, sem tabelas de resultados empíricos. Manuscrito SBC v0.6 aprovado pelo autor; código científico `ae4d85c`. A divulgação dos materiais empíricos permanece condicionada às autorizações aplicáveis.

A auditoria estrutural (TF-A3.2.3) e a reconciliação (TF-A3.2.4) foram executadas localmente. Este resumo não inclui as contagens empíricas nem os valores derivados. As evidências integrais permanecem no acervo local do autor.

| Dimensão | Procedimento |
|---|---|
| Identidade | Tamanho, Git Blob SHA-1 e SHA-256 comparados à revisão fixada |
| Estrutura | Leitura CSV preservando campos e quebras de linha, inspeção de cabeçalho, registros, colunas e duplicatas integrais |
| Ausências | Contagem separada de vazios, espaços e possíveis marcadores lexicais; não equivale à ausência substantiva |
| Medidas | Conferência de tipos, finitude, escalas 0 a 100 e coerência entre diferenças de crença |
| Reconciliação | Mês UTC, condições, personalização, status, atenção e equivalência de campos candidatos |
| Seleção | Março UTC na análise principal e subconjunto com atenção aprovada na sensibilidade; junho fora do recorte |

## Limitações

Mês UTC não identifica o modelo de linguagem ou a coorte de forma independente. A correspondência com os critérios de elegibilidade e atenção do estudo original não foi confirmada. A semântica de `chat_count` não foi resolvida e o campo não foi usado para excluir observações. A unicidade de identificadores não demonstra independência. Não houve imputação. Divergências de contagem amostral e dispersão perante o artigo v6 foram registradas no relatório integral, sem causa demonstrada. Não se reivindica validação psicométrica, homologação científica ou autorização ética com base na auditoria.

Ver [proveniência](DATA_PROVENANCE.md), [dicionário](DATA_DICTIONARY.md), [guia de reprodução](../REPRODUCIBILITY.md) e [restrições](ETHICS_AND_LICENSE.md). Os scripts geram relatórios locais em `results/audit/`; não publicar essas saídas automaticamente.
