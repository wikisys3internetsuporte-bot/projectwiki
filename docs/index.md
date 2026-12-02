# Início

Bem-vindo à Wiki Corporativa da SYS3 — migrada para MkDocs como prova de conceito.

Esta documentação foi organizada por áreas operacionais (Atendimento, Cadastro, Valores, Ocorrências, Financeiro, Operações Técnicas, Qualidade) para facilitar a consulta.

Observações:
- As páginas originais exportadas do Google Sites permanecem em HTML na raiz para referência (não foram alteradas).
- Assets (imagens) serão referenciadas dos diretórios existentes em ASSETS/ até migração final.

Principais atalhos:
- Atendimento: /atendimento/
- Cadastro e Contratos: /cadastro-contratos/
- Planos, Serviços e Equipamentos: /valores-servicos-equipamentos/

Últimas decisões de arquitetura:
- `preview-cadastro.html` → base para Cadastro e Contratos
- `preview-planos.html` → base para Planos (fixos/gamer) e Promoções
- `links-e-monitoramento` → Grafana e alertas (Operações Técnicas)

Responsáveis por área devem atualizar a seção Governança para registrar owners e periodicidade de revisão.

----

_Nota técnica:_ Para visualizar localmente: instale `mkdocs` e `mkdocs-material`, então execute `mkdocs serve` na raiz do projeto.
