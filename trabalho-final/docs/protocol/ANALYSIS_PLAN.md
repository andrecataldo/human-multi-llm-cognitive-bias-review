# Plano de análise consolidado

TF-A8.5, 08/12/2026. Versão pública proposta, sem tabelas de resultados empíricos. Manuscrito SBC v0.6 aprovado pelo autor; código científico `ae4d85c`. A divulgação dos materiais empíricos permanece condicionada às autorizações aplicáveis.

Registro retrospectivo do plano implementado, não pré-registro. M1 foi especificado antes da inferência desta reanálise; extensão pós-hoc planejada após resultados principais. Fontes: manuscrito v0.6, plano TF-A5E, saídas do terminal e código do commit científico.

## Principal
M1: `magnitude ~ confidence10 + belief10 + I(belief10 ** 2) + C(condition)`. H0: coeficiente ajustado de confiança igual a zero; H1: diferente de zero. C1 referência. HC3, teste bilateral, alfa 0,05, IC 95% t. Descritivas e Spearman complementares. M2: mesma fórmula com atenção aprovada; M3: M1 + C(topic). Verificar valores ajustados fora de 0 a 100, resíduos, alavancagem, Cook > 4/n; não remover pontos automaticamente. Não inferir equivalência de não significância.

## Extensão exploratória
L0: confiança apenas; L1: confiança + crença + quadrado da crença; L2: M1. Comparação descritiva, IC HC3, sem novos testes de significância. E1 = M3 + I(confidence10 ** 2); E2 = E1 + C(trust); E3 = E2 + confidence10:C(trust). Testes F conjuntos do bloco acrescentado (1, 4, 4 coeficientes), HC3 e sensibilidade agrupada por afirmação, inferência aproximada. Holm separado para cada família de três testes. Não estimar mediação. Confiança em IA categórica 1 a 5, sem impor equidistância.

## Predição
Mesmos cinco splits GroupKFold por afirmação literal (strip), não garante independência semântica. Atributos prévios: crença inicial e quadrado, confiança em IA, condição, tema, confiança própria quando prevista. Nenhuma medida posterior como atributo. Pré-processamento dentro do treino. Referências constantes mediana e média de treino, Ridge alpha=1, RF sem e com confiança própria (250 árvores, profundidade 6, folha mínima 15, seed 20261208, `n_jobs=1`). Sem tuning, clipping ou validação externa. MAE OOF principal, RMSE e R² OOF complementares, métricas agrupadas sobre observações retidas, não replicações independentes por fold. Ganho incremental = MAE sem menos MAE com confiança. Incerteza das diferenças não estimada. Reportar todos os modelos previstos, sem seleção por significância/desempenho.
