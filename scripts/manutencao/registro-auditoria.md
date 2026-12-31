# Registro da auditoria diária das 3h

Mais nova em cima. Guardar os últimos 30 dias.

## 31/12/2026 (quinta), 3h07

Acesso: os cinco repositórios com envio liberado. Pendência de ontem: não havia entrada anterior neste registro.
Ferramentas: aud.py, td.py, extra.py, afere.py, botoes.py, leitura.py, qa_check (MANUAL_ISSUES=0 e DUPLICADOS_ENTRE_SITES=0 nos 5), revisao.py (tudo OK nos 4 que têm), qualidade_texto --fila (46 lidos e 0 reprovados em cada site), nada_sumiu de 24 horas (1.501 páginas comparadas, 0 perderam algo), check_texto_cortado (0).
Fluxos do GitHub: "Publicar artigo diario" e "Verificação de qualidade automática" terminaram bem nos 5 sites.

1. Artigo do dia: feito. Os de 30/12 e de 31/12 saíram nos 5 sites. Fila: 46 em cada site.
2. Base legal: feito pelas ferramentas (afere.py sem "sem base legal"; avisos de "Perito do TJ", "reconhecido pelo CFP", "9/2018" e "garanto resultado" lidos um a um: todos corretos no contexto). Leitura artigo por artigo: não feita hoje.
3. Português, títulos e descrições: CORRIGIDO em 20 histórias (web-stories) com descrição abaixo de 110 letras (meta, og e JSON-LD). Sem título ou descrição repetidos.
4. Links internos: feito, 0 quebrados nas páginas e na fila. CORRIGIDO no llms.txt: robisonsouza (/lei-da-guarda-compartilhada-2021/) e perito (/contato/).
5. Contato: feito. Só (11) 92088-2893; nenhum número ou endereço antigo.
6. Frases proibidas: feito, nenhuma ("gratuita" só aparece para justiça gratuita, 180, CVV e cadastro de peritos).
7. Google: feito. Sitemap sem endereço repetido e sem página faltando, canonical, h1 único, JSON-LD válido; noindex só nas páginas de obrigado e inscrito; artigo de hoje no sitemap, posts.json, blog e feed dos 5.
8. Melhorias maiores: nenhuma hoje (o limite de 20 páginas foi usado nas descrições).
9. No ar: feito às 3h20, direto no servidor: página inicial e artigo de hoje dos 5 sites abriram (200), com o WhatsApp certo. O WebFetch só abriu cópia guardada de parte das páginas.
10. Celular: feito em 17 páginas de amostra em tela de 390 px: nada estoura a tela; texto do artigo com 16 px ou mais. Nenhuma imagem acima de 300 KB nem sem medidas.
11. WhatsApp, agenda e formulários: feito. botoes.py com 0 problemas em 9.481 botões; nenhuma página sem WhatsApp.
12. Imagens e vídeos: feito pela ferramenta (0 quebrada, 0 sem descrição, 0 artigo sem vídeo). Tema do vídeo: não conferido hoje.
13. Artigos parecidos: conferido. 25 pares só têm o título parecido; o texto em comum mede no máximo 29%. Nada a diferenciar.
14. Páginas sem link de outra: 0.
15. Links para outros sites: NÃO CONFERIDO. Tentei 9 da vez (TJMG, CNJ, TJRN, TJRO e atosoficiais do CFP): o WebFetch pediu autorização ou os sites recusaram o robô; o servidor daqui não alcança sites de fora. Nenhum link trocado sem prova. Amanhã recomeça pelos mesmos.
16. Compartilhamento: feito, 0 página sem og:image; as 20 histórias ficaram com a descrição nova também no cartão.
17. CFP: nome, psicólogo e CRP em todos os artigos; sem promessa de resultado. DEPENDE DO ROBISON: há valor em reais em 236 páginas publicadas (172 no estudopsicossocial, 31 no robisonsouza, 22 no perito, 8 no assistente, 3 no depoimentoespecial), em parte com "R$ 5.400,00" e "em até 12 vezes", e a página inicial do robisonsouza mostra avaliações do Google. Recomendo conferir com o art. 20 do Código de Ética e a Nota Técnica CFP 1/2022 antes de manter; mudar isso passa de 20 páginas e é decisão dele.
18. Privacidade: política no ar nos 5 sites. Nome de parte ou processo: busca por leitura não feita hoje.
19. Buscas por IA: autor, data e FAQ em todos os artigos; llms.txt com 2 links consertados.
20. Segurança: feito. Scripts de fora só cdn.ampproject.org (histórias); https em tudo, menos 4 links para www8.tjmg.jus.br (o tribunal publica em http; não consegui abrir para trocar).
21. Acessibilidade: h1 único, títulos em ordem e botões com nome em todas as páginas. Contraste: não medido hoje.
22. Leis e notícias: busca feita hoje. PL 2.812/2022 (revoga a Lei 12.318) segue no Senado, como os artigos já dizem; Resolução Conjunta CNJ/CNMP 16/2026 e Resolução CFP 61/2025 já estão nos sites. Nada novo a atualizar.

Pendente para amanhã:
- 9 histórias ainda com descrição curta: depoimentoespecial (o-caminho-do-relato, depoimento-especial-antecipado, depoimento-especial-assistente-tecnico, escuta-e-depoimento-especial), robisonsouza (acusado-pode-ter-assistente, revisao-criminal-assistente-tecnico), perito (questionar-a-pericia-criminal), assistente (saiu-o-laudo-e-agora, perito-nomeado-e-agora).
- Item 15 (links de fora), começando por www8.tjmg.jus.br.
- Exige mudar script (não posso): scripts/temas.py gera /temas/ com descrição de 92 letras (depoimentoespecial e estudopsicossocial) e o título de 69 letras de /temas/acusacoes-em-instituicoes/ (robisonsouza); scripts/manutencao/videos2027.py guarda as descrições curtas das histórias e as devolve se for rodado de novo. Recomendação: alongar os textos dentro dos dois scripts.

Complemento da vigia, 31/12, 5h (item 15): os 3 documentos do TJMG usados nas páginas de Minas Gerais e Belo Horizonte foram achados na busca e lidos (cópia guardada): Portaria Conjunta 823/PR/2019, Provimento 369/2019 e Resolução 729/2013. Correspondem ao que as páginas dizem deles; não trocar. A busca também mostra https://atos.tjro.jus.br/detalhar/694. Continuam sem conferir: CNJ, TJRN, os PDFs do TJRO e atosoficiais (CFP). COMO CONFERIR: primeiro WebSearch com allowed_domains do site e o nome do ato; depois WebFetch no endereço que a busca devolver (não pede autorização).

Fila: 46 artigos em cada um dos 5 sites, 1 por dia, de 01/01/2027 a 15/02/2027. Nenhum site com menos de 20.
