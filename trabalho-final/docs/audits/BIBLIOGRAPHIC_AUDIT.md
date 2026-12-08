# TF-A7.1 | Matriz de auditoria bibliográfica

Data: 08/12/2026. Base: `bibliografia/referencias.bib` da v0.5, conferida durante a revisão v0.6. Verificação dirigida de identidade bibliográfica (título, autoria, ano e identificador quando disponível) e pertinência à afirmação. Não equivale à leitura integral, busca de todas as erratas ou validação exaustiva de cada campo. Links abaixo identificam as fontes consultadas ou seus DOI. A grafia e iniciais dos autores seguem a referência já utilizada quando não houve divergência demonstrada.

| Chave | Fonte de conferência | Função e limite | Parecer |
|---|---|---|---|
| amershi2019 | [Microsoft Research](https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/), [DOI](https://doi.org/10.1145/3290605.3300233) | Diretrizes de interação; não constitui teste de viés de confirmação. | Identidade conferida |
| barbosa2021 | [PUC-Rio](https://www.inf.puc-rio.br/blog/noticia/livro-de-simone-barbosa-trata-de-interacao-humano-computador-e-ux/), [USP](https://uspaberta.ime.usp.br/disciplinas/SCC0560) | Conceitos de IHC; título, coautores e ano compatíveis com registro institucional; edição integral não reconsultada. | Identidade conferida |
| breiman2001 | [Springer](https://doi.org/10.1023/A:1010933404324) | Fundamento de Random Forest, não superioridade universal. | Identidade conferida |
| cameron2015 | [Universidade da Califórnia](https://escholarship.org/uc/item/1jq5d0pq) | Covariância agrupada e cautela com poucos grupos. | DOI 10.3368/jhr.50.2.317 acrescentado |
| hoerl1970 | [Taylor & Francis](https://doi.org/10.1080/00401706.1970.10488634) | Regressão Ridge. | Identidade conferida |
| holm1979 | [National Diet Library](https://ndlsearch.ndl.go.jp/en/books/R100000136-I1572543024862166272) | Correção sequencial de múltiplos testes. | Título, ano e páginas conferidos |
| kim2025 | [Princeton](https://collaborate.princeton.edu/en/publications/fostering-appropriate-reliance-on-large-language-models-the-role-/) | Explicações e uso de respostas corretas e incorretas; inconsistências não tratadas como intervenção isolada. | Identidade conferida |
| lee2004 | [PubMed](https://pubmed.ncbi.nlm.nih.gov/15151155/) | Confiança em automação distinta de uso efetivo. | Identidade conferida |
| mackinnon1985 | [RePEc](https://ideas.repec.org/a/eee/econom/v29y1985i3p305-325.html) | Covariância HC3; não soluciona dependência ou especificação. | Identidade conferida |
| nickerson1998 | [DOI](https://doi.org/10.1037/1089-2680.2.2.175) | Definição do viés de confirmação, não inferência a partir da magnitude isolada. | Identidade conferida |
| parasuraman1997 | [Sage](https://doi.org/10.1518/001872097778543886) | Uso, mau uso, desuso e abuso da automação. | Identidade conferida |
| pareek2026 | [ACM](https://doi.org/10.1145/3772318.3791157) | Estudo qualitativo sobre pistas de transparência e confiança; não demonstra efeito causal de fontes independentes. | Identidade conferida |
| sklearnGroup2026 | [Documentação 1.6.1](https://scikit-learn.org/1.6/modules/generated/sklearn.model_selection.GroupKFold.html) | Grupos não sobrepostos por partição; ano da referência de acesso. | Versão e método conferidos |
| sharma2024 | [ACM](https://doi.org/10.1145/3613904.3642459) | Consultas confirmatórias em busca conversacional; título editorial usa Effect no singular. | Identidade conferida |
| shen2026 | [arXiv v6](https://arxiv.org/html/2603.20907v6) | Origem dos dados, instrumentos, amostras, previsão e consentimento. A declaração COLM e nomes expandidos seguem README dos autores. | Versão v6 conferida; limitações de reconciliação registradas localmente |
| song2025 | [ACM](https://doi.org/10.1145/3757633) | Influência social de múltiplos agentes; não demonstra independência informacional. | Identidade conferida |
| tejeda2022 | [Springer](https://doi.org/10.1007/s42113-022-00157-y) | Estratégias latentes de reliance, distinção entre decisão independente e assistida; não é evidência direta de viés no PUPPET. | Identidade conferida |
| tversky1974 | [PubMed](https://pubmed.ncbi.nlm.nih.gov/17835457/) | Heurísticas e ancoragem; não autoriza diagnóstico pela mera estabilidade de crenças. | Identidade conferida |

## Limites

Os 18 itens foram localizados em registros bibliográficos ou documentação da versão pertinente. Não se afirma ineditismo global nem auditoria integral de todos os textos, suplementos e erratas. O estilo `sbc.bst` foi preservado byte a byte e nem sempre imprime DOI no PDF; os identificadores existentes permanecem no BibTeX. As fontes de projeto (IHC e T11) são identificadas como antecedentes acadêmicos, não como publicações indexadas. Confirmar com o autor e o professor a forma de citação desses trabalhos não publicados caso o artigo seja divulgado fora da disciplina.
