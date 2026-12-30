# Ferramentas de manutenção dos 5 sites (MKT2027)

Guardadas em 19/11/2026. Rodam com os cinco repositórios clonados lado a lado em /home/claude
(robisonsouza, perito, depoimentoespecial, estudopsicossocial, assistente).

| Arquivo | O que faz |
|---|---|
| aud.py | Varredura: links internos quebrados, sitemap, canonical, h1, JSON-LD, termos vedados, WhatsApp diferente do oficial |
| td.py | Títulos e descrições: longos, curtos, repetidos |
| fixtd.py | Reescrita dos títulos e descrições fracos (19/11/2026) |
| links.py | Distribuição de links internos: artigos pouco citados recebem links de artigos do mesmo tema (parágrafo class="veja-tb") |
| presencial.py | Troca de "100% online, presencial apenas sob consulta" por "em todo o território nacional, online ou presencial" |
| capitais_c.py + cidades.py | Gerador das páginas de comarca do robisonsouza (só com fato local de fonte oficial) |
| estados_pe.py | Gerador das páginas de estado do perito (cadastro de peritos por tribunal) |
| fixnormas.py | Correções de leis e resoluções citadas (auditoria de 19/11/2026) |
| diagramas.json | Os 7 diagramas explicativos reutilizados nos artigos |
| diagramas_mais.py | Leva os diagramas a artigos publicados do mesmo tema (por título) |
| diagramas_cor.py | Acerta cores e títulos dos diagramas à paleta |
| completa_locais.py | Completa páginas de estado/cidade (fases, o que enviar, perguntas) |

Regras que estas ferramentas pressupõem: contato só pelo WhatsApp (11) 92088-2893; atuação "em todo o
território nacional, online ou presencial"; "condições de produção do relato", nunca "análise de
credibilidade" como método; só afirmar o que tem fonte oficial.
- Depois de rodar cidades.py (páginas de cidade novas), rodar completa_locais.py: acrescenta "O que enviar e o que é entregue" e a pergunta sobre prazo vencido (não repete se já existir).
- fila_jw/: originais (markdown) dos artigos sobre falsas acusações e saúde mental de quem é acusado (nov/2026). Regra: a Dra. Jamily Wenceslau aparece só como crédito do documentário, com link para o site dela; não usar quadro de "indicação" de advogado nos artigos.

## Vídeos novos (27/12/2026)
- `videos2027.py`: seção "Vídeos novos" nas páginas /videos/ dos cinco sites e as 13 histórias em `/web-stories/`. Para incluir vídeo: pôr o arquivo leve (720 px) e a capa em `assets/videos/2027/`, a fala em `videos2027_falas.json` e o nome em `V`, `LISTA` e `HIST`.
- `videos_site.py`: vídeo dentro dos artigos (publicados e na fila), só com o formato novo. Rodar depois de criar artigo novo.

## Auditoria diária: o que olhar além do básico (ordem do Robison, 28/12/2026: "tem algo mais a olhar?")
Rodar `python3 robisonsouza/scripts/manutencao/extra.py` em /home/claude e cumprir todo dia. O que puder, corrigir na mesma rodada, dentro dos limites da tarefa. Uma pessoa real tem de conseguir chegar ao WhatsApp em qualquer página.
9. No ar: abrir com WebFetch a página inicial e o artigo mais novo de cada site; se não abrir, avisar.
10. Celular e rapidez: imagem acima de 300 KB, imagem sem largura e altura, tabela ou vídeo que estoura a tela do celular.
11. Botões e contato: rodar `botoes.py` (todo botão com nome e destino que existe) e conferir WhatsApp, agenda e formulários em toda página de serviço e artigo. No sitemap, nenhum endereço repetido.
12. Imagens e vídeos: quebrados, sem descrição, sem capa, ou vídeo de tema diferente do artigo; imagem com pessoa ou criança identificável de caso real.
13. Artigos parecidos no mesmo site (lista "titulos parecidos"): não apagar; diferenciar o texto, 1 por dia.
14. Páginas sem nenhum link de outra página: ligar a 2 artigos do mesmo tema.
15. Links para fora: conferir 15 por dia, em rodízio, com WebFetch (lista em /tmp/ext.json); trocar os que não abrem.
16. Compartilhamento: título, descrição e imagem que aparecem no WhatsApp e nas redes.
17. Ética do CFP (Código de Ética, art. 20; Resolução CFP 003/2007; Nota Técnica CFP 1/2022): nome, "psicólogo" e CRP visíveis; sem preço como propaganda, sem promessa de resultado, sem autopromoção contra outros, sem dado de caso.
18. Privacidade: política de privacidade no ar e aviso nos formulários; nenhum nome de parte ou número de processo em segredo.
19. Buscas por IA: resposta direta no começo, autor, data, FAQ e llms.txt atualizados.
20. Segurança: página, script, link ou texto que nós não pusemos; cadeado (https) em tudo.
21. Acessibilidade: letra legível, contraste, títulos em ordem, botões com nome.
22. Leis e notícias novas do tema: se algo mudou, atualizar o artigo que trata disso, com a fonte oficial lida no dia.
Cliques, posições e páginas aceitas pelo Google são conferidos todo dia pela tarefa das 2h27; a reescrita das páginas antigas, pela das 5h20.

## Auditoria diária, parte 2: fila de melhoria (28/12/2026, 21h, ordem do Robison: "não espere mais eu perguntar, faça")
Cumprir todo dia, na auditoria das 3h, sem perguntar, dentro do limite de 20 páginas publicadas por dia:
A. Lei em todo artigo: rodar `afere.py` (raiz /home/claude; cópia em scripts/manutencao). Artigo "sem base legal" recebe a seção "O que diz a lei", com texto próprio e link oficial (modelo: `base_legal.py`). Em 28/12 eram 31 e ficaram 0.
B. Vídeo no padrão novo: artigos publicados que só têm vídeo antigo do YouTube e cujo título casa com um tema de `videos_site.py` (R): 15 por dia, começando pelos mais acessados. Usar `poe()`; sem tema que case, deixar como está.
C. Páginas de estado com texto quase igual (medido em 28/12, trechos repetidos): depoimentoespecial: Mato Grosso e Mato Grosso do Sul 73%, Rio Grande do Norte e Rio Grande do Sul 72%, Paraíba e Vale do Paraíba 62%; estudopsicossocial: os mesmos pares 81%, 79% e 75%. Reescrever 3 por dia com fato local de fonte oficial (tribunal, varas, salas de depoimento especial), até ficar abaixo de 40%. MEDIDO às 21h06: são 55 páginas de estado e região (27 no depoimentoespecial e 28 no estudopsicossocial), 53 com mais de 60% do texto igual a outra. Fazer todas, 3 por dia, começando pelos 6 pares. Os outros 19 pares só têm título parecido: texto diferente (9% a 28%), não mexer no título.
D. Texto cortado: em cada site, `python3 scripts/check_texto_cortado.py --all .` e procurar reticências no meio de frase dentro do artigo ("auxiliar… de conflitos"). Em 28/12 eram 12 artigos no robisonsouza e perito; corrigidos. Um deles dizia que a guarda unilateral tira o poder familiar: errado, não tira.
E. Descrições (meta description) que terminam em reticências: 583 páginas em 28/12 (robisonsouza 252, perito 172, depoimentoespecial 102, estudopsicossocial 57). Reescrever junto, na mesma página que já for aberta para vídeo ou reescrita, com frase completa de 110 a 160 letras.
F. Leitura por inteiro: tarefa própria, até 225 páginas por dia (3 turmas, 3 vezes por dia, 25 por vez), de 28/12/2026 a 07/01/2027 (leitura.py). REGRA (Robison, 28/12/2026, 21h26: "nunca mais deixe chegar nessa situação"): artigo novo só é considerado pronto depois de lido por inteiro por um leitor diferente de quem escreveu. Todo dia, a auditoria das 3h roda `leitura.py situacao`; se "novos fora da lista" for maior que 0, incluir esses endereços no fim da turma A de leitura_ordem.json, ler por inteiro e corrigir no mesmo dia, antes da data de publicação. A auditoria das 3h não precisa ler; só conferir `leitura.py situacao`.
G. Uma vez por semana (segunda), sem custo, ordem do vídeo DhYup9poRnE: Search Console, posição 4 a 20 com mais de 15 exibições. Melhorar primeiro as páginas muito vistas e pouco clicadas. Em 28/12: pericia-forense-significado (1.380 exibições), exemplo-de-parecer-psicologico, guarda-compartilhada-como-funciona-15-dias, estudo-psicossocial-o-que-revela-e-como-usar e, no perito, o-que-e-avaliacao-psicossocial. Pergunta pesquisada vira resposta direta no começo da página. Conferir dados estruturados (data, autor, imagem) e se o quadro "Portal dedicado" aponta para o site do mesmo tema.

REGRAS DE 28/12/2026, 22h (Robison: "Tudo que corrigimos hoje aprenda para não errar de novo!"):
1. scripts/erros_conhecidos.py (igual nos 5 sites): erros já corrigidos que não podem voltar. Já ligado à publicação e ao qa_check. Todo erro novo entra ali no mesmo dia, nos 5 sites, com o que é certo.
2. Leitura por inteiro das 1.747 páginas: FEITA. As turmas A, B e C agora só leem artigo novo; sem página nova, encerrar.
3. Artigo novo na fila, nesta ordem: videos_todos.py, videos_relacionados.py, enriquece.py. Tabela mudou: quadros_refaz.py. Descrição mudou: cartoes.py.
4. O item B (15 vídeos por dia) está cumprido: todo artigo já tem o vídeo novo. Quando sair vídeo novo de um tema, pôr a regra dele em videos_todos.py e trocar nos artigos daquele tema.
5. Reconferir no planalto.gov.br 10 páginas por dia das que tiveram lei corrigida sem abrir a fonte oficial.

## Nada some das páginas (30/12/2026)
`scripts/nada_sumiu.py`, igual nos 5 sites: na publicação diária, devolve a versão anterior da página que perdeu vídeo, foto, WhatsApp, título, formulário, links ou texto; em todo envio, barra. Troca de propósito: endereço da página em `scripts/pode_mudar.txt`.
Registro da auditoria das 3h: `scripts/manutencao/registro-auditoria.md`, uma entrada por dia.
