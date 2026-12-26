# Rotina diária do Lupa do Real

Blog: lupadoreal.blogspot.com (Blogger, id 859424218758288328). Script: `python3 rotina.py` (sem argumento mostra a ajuda).

## Quantidade

**3 artigos por semana: segunda, quarta e sexta, às 8h** (decisão do usuário em 24/12/2026, depois da recusa do AdSense). Vale acima de qualquer outro texto, inclusive a skill e os trechos abaixo que falam em 2 por dia ou 17h. Próximo artigo: segunda, 28/12/2026. Prefira pauta com algo próprio do blog: conta pronta, tabela feita por nós, calculadora.

## AdSense (recusa de 23/12/2026)

Status "Requer atenção": conteúdo de baixo valor e anúncios em telas sem conteúdo do editor. Não pedir revisão sem o OK do usuário. Plano aprovado em 24/12: menor ritmo, menu completo (feito 24/12, em Layout > Páginas; lista em `calculadoras/menu.json`), calculadoras próprias (pasta `calculadoras/`; rescisão no ar desde 24/12 em `/p/calculadora-rescisao.html`, id 4084153136203657944, atualizar com as tabelas de 2027 em janeiro), link do Desenrola corrigido em 24/12 (`desenrola-3-0.html`, com redirecionamento do `blog-post.html`), página Sobre com dados reais do usuário (feita 24/12, fonte em `paginas/sobre.html`), buscar leitores. Tudo é mostrado antes de publicar. Junção de artigos: medida em 24/12, sem par realmente repetido (o maior foi rescisão x pedir demissão, 0,44); não juntar.
Conferir o status em https://www.google.com/adsense/ e Sites. Ao publicar post, conferir sempre o endereço no ar.

## Modelos

| Função | Modelo | Como roda |
|---|---|---|
| Editor-chefe, SEO e publicação | Opus 5.6 (modelo da conversa) | conversa principal |
| Redator | `opus` (Opus 5.6) | 1 agente por artigo |
| Verificador de fatos | `sonnet` (Sonnet 5.6) | 1 agente por artigo, nunca quem escreveu |
| Verificador de desempate | `opus` | só se o veredito for PENDENTE ou houver divergência |
| Testador de links | `haiku` (Haiku 5.5) | 1 agente para o lote do dia |
| Pesquisador de pautas | `sonnet` | só com menos de 10 pautas livres |
| Analista de crescimento | `sonnet` | 1 vez por mês |
| Capa, limites, âncoras, partes, registro | nenhum | `capa.py` e `rotina.py` |

Use os apelidos (`opus`, `sonnet`, `haiku`), que acompanham a versão mais nova. Fable não é usado.

## 1. Produzir
1. `git pull`. Artigos em `fila/` entram primeiro.
2. `rotina.py pautas`: escolha as próximas pela ordem. Pule sazonais vencidas ou cuja data de publicar ainda não chegou, e as que dependem de dado oficial não divulgado (ex.: calendário do INSS). Em aviso PARECIDO, só siga se o artigo responder outra busca; senão, pule. Varie as categorias do dia.
3. `rotina.py preparar NN:ordem:slug ...` gera `/home/claude/blog/redator-NN.txt` e `verificador-NN.txt`. O agente recebe só o caminho do arquivo.
4. Redatores em paralelo. Cada artigo pronto vai logo ao seu Verificador.
5. Capa: `capa.py` com o meta.json, saída em `lupadoreal/capas/`; olhe a imagem. Commit e push.
6. Depois dos verificadores: 1 testador de links (`roteiros/links.txt`, trocando {NNS}). Corrija o que estiver quebrado.
7. `rotina.py checar NN...` tem de dar OK em todos. `previa.py` gera as prévias.

## 2. Aprovar
Uma mensagem só: títulos, palavra-chave, uma linha de cada, horários 8h e 17h, e as prévias. Fechar com "Responda OK para agendar os 2, ou diga qual mudar." Nada é publicado sem o OK do dia.

## 3. Publicar (conversa principal, navegador na nuvem)
1. `rotina.py partes NN...` mostra número de partes, linha final e metadados.
2. Janela 1040x992. Lista de posts, snapshot com find "Nova postagem", clique, snapshot com find "textbox" (filter interactive).
3. Cole uma parte por chamada de browser_type, nunca em browser_batch. A última linha do editor tem de bater com a do script.
4. Título, Marcador (Enter), Link permanente personalizado, Descrição da pesquisa: em lotes de browser_batch.
5. Publicada em: Definir data e hora, Enter, Tab. O campo usa UTC (BRT + 3h): 8h = 11:00 e 17h = 20:00. Nunca digite hora que já passou. Os horários perdidos saem com 1h de intervalo.
6. Confira data e hora na caixa "Publicar postagem?" antes de Confirmar.
7. Tela de login: parar e avisar (Assumir controle). Nunca pedir nem digitar senha.
8. No fim: 2 Programadas do dia, 0 rascunhos, 0 duplicados.

## 4. Fechar
`rotina.py registrar AAAA-MM-DD NN:ordem ...`, commit, push, tabela ao usuário. Conferir o primeiro post no ar (capa e Fontes) depois das 8h.

Agente cortado por limite de uso: retomar com SendMessage, sem recomeçar.

## Indexação e permissões (23/12/2026)

- Search Console: usar a propriedade `sc-domain:lupadoreal.blogspot.com`. Sitemap enviado em 23/12 e processado (57 páginas); não reenviar.
- "Solicitar indexação" deu erro 3 vezes pelo navegador na nuvem (página inicial e calendario-inss-2027); a página usa reCAPTCHA. Não insistir nem contornar: se o usuário quiser, ele pede pelo celular.
- Em 23/12 o Google já tinha detectado a página inicial e calendario-inss-2027, sem indexar. O USUÁRIO acompanha a indexação pessoalmente (decisão de 23/12, 08:40): não conferir nem reportar, só se ele pedir.
- Cartões de permissão: só o usuário muda o modo, no seletor da caixa de texto (Automático). Bloqueios repetidos fazem o app voltar a perguntar a cada passo: não repetir ação bloqueada e juntar passos em menos chamadas.

## Corrigir artigo já publicado (só com OK do usuário)

1. Abrir `https://www.blogger.com/blog/post/edit/859424218758288328/POSTID` (achar o id em `/blog/posts/859424218758288328?q=palavra`).
2. Clicar em Localizar e buscar com uma regex que junte todos os trechos: `/trecho 1|trecho 2|trecho 3/`.
3. Digitar o texto novo no editor (troca a seleção), apertar Ctrl+G (vai ao próximo), digitar, e assim por diante, num único browser_batch. Com dois trechos na mesma linha, conferir na tela cada seleção (funcionou em 26/12 no artigo 01, que é uma linha só).
4. Conferir na tela, clicar em Atualizar, esperar "Alterações salvas" e abrir o artigo no ar. Não mexer em link nem data de publicação.
5. Copiar a versão corrigida para `artigos/`.

Aplicado em 24/12/2026: salário mínimo oficial de R$ 1.743 nos artigos 02, 06, 08, 11, 19 e 57.

Aplicado em 26/12/2026 (OK do usuário): artigos 28 (limites de 2027), 13 e 43 (Desenrola 3.0 aprovado pelo Congresso, sanção até 11/01/2027) e 01 (prazo do 13º já passou).
