# Convenções de contribuição

Referência: https://github.com/iuricode/padroes-de-commits

Formato: `:emoji: tipo(escopo): descrição`. Usar shortcodes, escopo da atividade em minúsculas e descrição objetiva em português (verbo no presente).

| Tipo | Shortcode | Aplicação |
|---|---|---|
| init | `:tada:` | Inicialização |
| docs | `:books:` | Documentação |
| feat | `:sparkles:` | Script ou funcionalidade |
| fix | `:bug:` | Correção |
| test | `:test_tube:` | Testes |
| chore | `:wrench:` | Configuração |
| build | `:heavy_plus_sign:` | Dependências |
| security | `:lock:` | Proteção de dados |
| refactor | `:recycle:` | Refatoração |
| raw | `:card_file_box:` | Artefato de dados expressamente autorizado |

Trabalhar em `cc/trabalho-final`. Revisar `git diff --cached` antes de cada commit. O repositório é público inclusive nas branches. Não versionar dados individuais, segredos, conversas ou manuscritos não revisados. Não contornar o `.gitignore` para publicar dados. Não executar merge até revisão dos artefatos. Preservar versões anteriores e registrar decisões metodológicas, sem reescrever retrospectivamente a história.

Exemplo: `git commit -m ":books: docs(tf-a0.5): consolida histórico científico"`.
