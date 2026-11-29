# Regras do Ecos da Escritura

Leia este arquivo inteiro antes de mudar qualquer coisa no site. Todas as regras do projeto ficam
aqui, na mesma pasta do `index.html`. Regra nova combinada com o dono do site entra aqui também.

Site: https://adrianodesenv.github.io/ecos-da-escritura/ · repositório `adrianodesenv/ecos-da-escritura`.

## Público

O site é feito para crianças e idosos de igreja presbiteriana. Tudo precisa ser simples de ler e de
tocar: letra grande, botões grandes, frases curtas, nada escondido em menu.

## Texto bíblico: sempre a ARA

- **Todo trecho bíblico usa a Almeida Revista e Atualizada (ARA, 2ª edição, Sociedade Bíblica do
  Brasil)**, a tradução usada na Igreja Presbiteriana. Isso vale para o campo `text` de cada texto
  em `P`, para o `verse` de cada explicação em `EP` e para qualquer citação entre aspas dentro das
  explicações e do "Em palavras simples".
- Nunca escreva versículo de memória. Busque o texto da ARA na fonte e copie as palavras exatas.
  Fonte usada: Bíblia Online (`https://www.bibliaonline.com.br/ara/<livro>/<capítulo>`).
- Pode encurtar o trecho, mas só cortando versículos ou pedaços inteiros, marcando o corte com ` … `.
  Nunca troque, junte ou "melhore" palavras da ARA.
- A referência (`ref`) lista exatamente os versículos que aparecem no trecho.
- Depois de mexer em qualquer texto bíblico, rode `python3 scripts/conferir_ara.py`. Ele baixa a ARA
  e confere se cada pedaço do site aparece igual na tradução. Só publique com zero diferenças.
- O rodapé do site credita a ARA e a Sociedade Bíblica do Brasil. A SBB permite citar até 500
  versículos sem pedir autorização, com o crédito. Se o site passar disso, avise o dono antes.

## Como os textos se ligam

- Cada texto é uma entrada em `P` com `ref`, `short`, `t` (`old` = antes de Jesus, `new` = depois),
  `title`, `text` e `simple`. `prev`/`next` ligam partes do mesmo trecho.
- Frase amarela: `[frase do versículo|id-do-outro-texto]` dentro de `text`. A frase precisa ser
  palavra por palavra da ARA.
- Ligação sem frase (mesmo momento ou mesmo tema): entrada em `REL` com uma nota curta.
- Todo texto novo entra também em `ORDER_OLD` ou `ORDER_NEW` (na ordem dos livros da Bíblia), em
  pelo menos um tema de `THEMES` e em `KW`.
- `KW`: duas palavras-chave tiradas do próprio versículo, separadas por ` · `, com até 24
  caracteres no total. Elas aparecem nos balões do mapa e do grafo, como prévia.

## Textos de explicação

- "Em palavras simples" (`simple`): poucas frases, palavras do dia a dia, explicando termos antigos
  (hissopo, primícias, aguilhão…). Sem jargão de teologia.
- Toda pergunta de "Como era na época" e "Fora da Bíblia" termina com `resumo` ("Em resumo"), que
  conclui a resposta e não só repete o contexto.
- "Fora da Bíblia" (`group: "fontes"`) sempre traz `source` com a obra e o trecho (ex.: Josefo,
  Guerra dos Judeus 6.438; Talmud Babilônico, Sanhedrin 43a). Na dúvida, diga que é dúvida; não
  invente fonte.
- Não use emoji nem menção a IA em nenhum texto do site.

## Telas e navegação

- São quatro telas separadas, e uma não interfere na outra: Textos, Mapa completo, Como era na época
  e Fora da Bíblia. Só o botão da tela aberta fica preenchido na barra.
- Cada tela tem a própria busca e procura só no próprio conteúdo: versículos (com "Liga com"), mapa
  (dentro do tema), explicações da época, explicações e fontes de fora da Bíblia.
- O mapa sempre abre em "Todos", sem balões apagados; o tema se escolhe ali.
- O cartão do texto mostra "Voltar para o texto anterior" com o nome do texto de onde a pessoa veio.
- Não voltar com "Seu caminho" nem com os passos 1-2-3 no topo (o dono pediu para remover).

## Antes de publicar

1. `node scripts/validar.js` — confere ligações, ordem, temas, palavras-chave e explicações.
2. `python3 scripts/conferir_ara.py` — confere o texto bíblico contra a ARA.
3. Abrir no navegador (ou Chrome headless) e olhar as telas mexidas, no tema claro e no escuro.
4. Commit em português, sem emoji e sem assinatura de IA, com a conta `adrianodesenv`; push na
   `main` publica o site pelo GitHub Pages em cerca de um minuto.
