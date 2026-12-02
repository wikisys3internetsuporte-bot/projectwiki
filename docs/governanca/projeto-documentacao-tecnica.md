# Documentação Técnica do Projeto Wiki SYS3

## 1. Objetivo
Este projeto tem como objetivo migrar a wiki corporativa da SYS3 do Google Sites para MkDocs, preservando e reorganizando o conteúdo operacional, criando uma base navegável, versionável e publicável via GitHub Pages.

## 2. Stack e arquitetura
- Gerador estático: MkDocs
- Tema: Material for MkDocs
- Linguagem de conteúdo: Markdown
- Estilo customizado: docs/stylesheets/extra.css
- Ajustes de interface: docs/javascripts/ui-fixes.js
- Deploy: GitHub Actions + peaceiris/actions-gh-pages
- Publicação: GitHub Pages (gh-pages)

## 3. Estrutura principal criada/manipulada
### Arquivos de configuração
- mkdocs.yml: configuração principal do site, navegação, tema, assets, site_url, CSS/JS extras e extensões markdown.
- 
equirements.txt: dependências mínimas (mkdocs, mkdocs-material).
- .gitignore: exclusão de site/, caches Python, ambientes locais e diretórios de editor.

### CI/CD
- .github/workflows/mkdocs-deploy.yml
  - dispara em push para main/master e workflow_dispatch;
  - instala dependências;
  - executa mkdocs build --clean;
  - publica ./site em gh-pages;
  - permissões explícitas: contents: write e pages: write.

### Customizações de front-end
- docs/stylesheets/extra.css
  - paleta SYS3 com header preto, barra azul, botão/realce laranja e cartão central claro;
  - tipografia Inter;
  - ajustes responsivos;
  - layout da busca colapsável;
  - refinamentos de sidebar, headings, tabelas e admonitions.
- docs/javascripts/ui-fixes.js
  - oculta títulos duplicados do tema;
  - corrige duplicação entre sidebar e H1;
  - implementa comportamento da busca (abrir, focar, submeter, fechar com ESC/click fora);
  - o menu hamburger foi testado e removido da implementação atual.

### Assets
- docs/assets/images/logo.png
- docs/assets/images/favicon.png
Esses arquivos foram copiados para dentro de docs/ para garantir persistência no build.

### Conteúdo Markdown principal
Foi criada a estrutura inicial da documentação em docs/, incluindo seções como:
- tendimento/
- cadastro-contratos/
- alores-servicos-equipamentos/
- ocorrencias-os/
- inanceiro-cobranca/
- operacoes-tecnicas/
- qualidade-processos/
- 
eferencias-internas/
- governanca/

## 4. Migração de HTML para Markdown
### Origem
Foram identificados arquivos HTML exportados do Google Sites em:
- WIKI - SYS3 INTERNET/PUBLISHED/
- WIKI - SYS3 INTERNET/DRAFT/

### Script criado
- migrate_html.py
  - percorre os diretórios acima;
  - extrai o conteúdo de <body>;
  - remove script e style;
  - converte HTML em Markdown com markdownify;
  - grava arquivos em docs/imported_html/.

### Resultado atual
- 64 arquivos HTML convertidos para Markdown.
- Os arquivos gerados estão em docs/imported_html/.

### Limitações atuais da migração
- links internos ainda apontam para .html em vários casos;
- imagens referenciadas nos HTMLs ainda não foram todas movidas/ajustadas para docs/assets/;
- alguns nomes vieram com acentuação corrompida do export original.

## 5. Deploy e GitHub Pages
### Repositório remoto
- https://github.com/wikisys3internetsuporte-bot/projectwiki.git

### Branches e publicação
- branch de desenvolvimento/publicação: main
- branch gerada para Pages: gh-pages
- GitHub Pages configurado para publicar de gh-pages em /(root)

### Ajustes realizados no deploy
- Inicialmente o deploy falhava com erro 403 para github-actions[bot];
- a correção foi habilitar em GitHub: **Settings > Actions > General > Workflow permissions > Read and write permissions**;
- após isso, o workflow passou a conseguir publicar em gh-pages.

## 6. Build e validação
### Build local
Comando utilizado:
`ash
mkdocs build --clean
`

### Resultado
- O build local foi concluído com sucesso.
- Há warnings relacionados a links .html e imagens ainda não migradas.

## 7. Arquivos criados ou alterados até agora
### Criados
- 
equirements.txt
- .gitignore
- .github/workflows/mkdocs-deploy.yml
- docs/stylesheets/extra.css
- docs/javascripts/ui-fixes.js
- docs/assets/images/logo.png
- docs/assets/images/favicon.png
- múltiplos .md em docs/
- docs/imported_html/*.md
- migrate_html.py
- docs/governanca/projeto-documentacao-tecnica.md

### Alterados
- mkdocs.yml
- várias páginas Markdown da estrutura principal

## 8. Pendências conhecidas
1. Corrigir links internos importados de .html para rotas Markdown/MkDocs.
2. Migrar/copiar imagens referenciadas nos HTMLs para docs/assets/ e ajustar caminhos.
3. Integrar o conteúdo importado à navegação principal, se desejado.
4. Revisar encoding/títulos de alguns arquivos importados.
5. Refinar responsividade e UX da busca em produção.

## 9. Recomendações para continuidade
- Executar um pós-processamento automático nos arquivos de docs/imported_html/ para corrigir links.
- Consolidar o conteúdo importado dentro da estrutura definitiva de navegação, em vez de manter uma seção paralela.
- Fazer QA visual em produção após cada lote de migração.
- Padronizar nomenclaturas/acentuação de arquivos e títulos.

## 10. Histórico resumido das ações executadas
- Criação da base MkDocs e estrutura inicial de páginas.
- Implementação do tema visual SYS3 via CSS.
- Ajustes de UX com JavaScript para busca e títulos duplicados.
- Configuração do workflow de deploy para GitHub Pages.
- Inicialização do repositório Git local e push para GitHub.
- Correção de permissões de Actions para viabilizar deploy em gh-pages.
- Inclusão de site_url no projeto.
- Conversão inicial de HTML exportado para Markdown.

## 11. Status atual
O projeto está funcional, com deploy configurado em GitHub Pages, estrutura principal criada e uma importação inicial dos conteúdos HTML já convertida para Markdown. O próximo foco técnico recomendado é saneamento da migração (links e assets) e integração do conteúdo importado à navegação final.
