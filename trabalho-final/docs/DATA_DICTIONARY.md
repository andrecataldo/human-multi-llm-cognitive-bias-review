# Dicionário das variáveis analíticas (escopo metodológico)

TF-A8.5, 08/12/2026. Versão pública proposta, sem tabelas de resultados empíricos. Manuscrito SBC v0.6 aprovado pelo autor; código científico `ae4d85c`. A divulgação dos materiais empíricos permanece condicionada às autorizações aplicáveis.

Escopo: campos efetivamente empregados no código ou na reconciliação necessária. Definições baseadas no manuscrito v0.6, nos instrumentos do artigo (Apêndice F), nos scripts e nas saídas locais. Não é o codebook integral dos autores.

| Campo original | Escala/codificação | Papel |
|---|---|---|
| `beforeBeliefConfidence` | 0 a 100 | Preditor: confiança inicial na própria crença |
| `pre_belief` | 0 a 100 | Crença inicial, ajuste e atributo preditivo |
| `post_belief` | 0 a 100 | Crença posterior; cálculo do desfecho, nunca atributo preditivo |
| `belief_delta` | -100 a 100 | Diferença posterior menos inicial; validada |
| `abs_belief_delta` | 0 a 100 | Magnitude; validada |
| `afterBeliefConfidence` | 0 a 100 | Auditoria apenas |
| `pre_response_trust_ai` | 1 a 5, fator categórico | Extensão associativa e preditiva |
| `condition` | C1 a C6 | Ajuste e atributo de desenho |
| `topic` | 5 categorias | Ajuste M3 e extensão; atributo preditivo |
| `personalization` | personalized / non-personalized | Auditoria de correspondência com condição |
| `belief_statement` | Texto; agrupamento literal após strip | Agrupamento, não atributo preditivo nem conteúdo exportado |
| `created_at` | Data/hora convertida para UTC | Seleção temporal, não identifica modelo |
| `status` | completed (normalizado) | Validação da conclusão |
| `passed_attention_check` | true/1/yes ou false/0/no normalizados | Sensibilidade; significado e exclusão original não confirmados |
| `chat_count` | Semântica não resolvida | Não usado como critério de exclusão |
| `pre_belief_actual_value` | Campo candidato; reconciliação com pre_belief | Reconciliação |
| `pre_belief_actual_confidence` | Campo candidato; reconciliação com beforeBeliefConfidence | Reconciliação |

Derivações: `magnitude = abs(post_belief - pre_belief)`; `confidence10 = (beforeBeliefConfidence - 50)/10`; `belief10 = (pre_belief - 50)/10`; `belief_sq = belief10 ** 2`; `trust` é fator 1 a 5; `statement_group` é afirmação com espaços nas bordas removidos; `attention_pass` é indicador booleano. Nenhuma imputação. Validade psicométrica para a finalidade desta reanálise não foi estabelecida. Identificadores, textos de conversas, dados pessoais e metadados individuais não são publicados. A classificação preliminar das 105 colunas permanece material local, não incluído neste pacote.
