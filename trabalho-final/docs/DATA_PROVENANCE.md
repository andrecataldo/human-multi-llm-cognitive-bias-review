# Proveniência

Estado em 07/12/2026: aquisição, integridade e exclusão do Git confirmadas pelo pesquisador; homologação científica, ética e jurídica pendente.

| Campo | Valor |
|---|---|
| Candidato | PUPPET |
| Fonte | https://github.com/mitmedialab/llm-manipulation |
| Artigo | Shen et al. (2026), The Hidden Puppet Master: Predicting Human Belief Change in Manipulative LLM Dialogues — https://arxiv.org/abs/2603.20907 |
| Arquivo | hidden_puppet_master_dataset.csv |
| Revisão fixada | 999963ac73180178033d78a28f5eb247c20011bf |
| Data de aquisição | 07/12/2026 |
| Tamanho em bytes | 8580267 |
| Git Blob SHA-1 | 32adb15c0d8088d0b69a4f17abd47d41d2f79aee |
| SHA-256 | 6f5ac1b28de08c302abad8f25b2451df36d74006ab9b15e6dac6691722c0841d |
| Caminho local | data/raw/hidden_puppet_master_dataset.csv |
| Licença dos dados | Pendente |

## Histórico e evidências — TF-A3.2.2

- Baseline `ce3dee9`: metadados históricos registrados, aquisição e verificação pendentes.
- 07/12/2026: download direto do CSV da revisão fixada via raw.githubusercontent.com. Tamanho e Git Blob SHA-1 conferidos antes de gravar. SHA-256 calculado na aquisição.
- O pesquisador confirmou no terminal, após a gravação, `wc -c` = 8580267 e `sha256sum` igual ao hash acima. Nenhuma transformação foi aplicada.
- `git check-ignore -v` confirmou a regra `*.csv` em `trabalho-final/.gitignore`; `git ls-files -- data/raw/` listou apenas `data/raw/README.md`.
- As verificações locais acima foram informadas pelo pesquisador; não representam nova inspeção independente do CSV pelo assistente.
- Permissão de leitura exclusiva para o proprietário (`chmod 400`) aplicada localmente.

## Restrições

Preservar o arquivo bruto sem alterações. Derivados devem ser produzidos por scripts em `data/processed/`. Relatórios locais ficam em `results/audit/`, sem publicação automática. Não publicar dados individuais, transcrições ou identificadores. O acesso público e a identidade criptográfica não implicam autorização de reutilização nem validade científica.

## Pendências

Auditoria estrutural, reconciliação da unidade de análise e amostra, dicionário de dados, avaliação de licença e ética, originalidade e parecer de homologação. A auditoria local deve respeitar as condições institucionais aplicáveis; nenhuma análise substantiva antes de esclarecer autorização e adequação.
