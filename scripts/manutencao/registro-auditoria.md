# Registro da auditoria diária das 3h

Mais nova em cima. Guardar os últimos 30 dias.

## 02/01/2027 (sábado), 3h07

Acesso: os cinco repositórios com envio liberado (a ferramenta add_repo não apareceu nesta sessão; os cinco já estavam clonados e atualizados). Pendências de ontem resolvidas primeiro: frases de bastidor (7 páginas), Resolução CNJ 667/2025 em mais 3 páginas e o endereço 1434 (ver item 15).
Ferramentas: aud.py, td.py, extra.py, afere.py, botoes.py (0 problemas), leitura.py situacao, qa_check (MANUAL_ISSUES=0 e DUPLICADOS_ENTRE_SITES=0 nos 5), revisao.py (tudo OK nos 4 que têm), qualidade_texto --fila (107, 106, 106, 106 e 106 lidos; 0 reprovados), nada_sumiu de 24 horas (54 páginas comparadas, 0 perderam algo), erros_conhecidos (0 nos 5).
Fluxos do GitHub: "Verificação de qualidade automática" bem nos 5. "Publicar artigo diario" bem em 4; no robisonsouza FALHOU à 1h09 (o artigo foi montado, mas o envio foi recusado porque outro envio, de artigos para a fila, entrou no mesmo minuto). CORRIGIDO: mandei publicar de novo às 3h13, terminou bem e o artigo de hoje abriu no ar (200) em seguida.

1. Artigo do dia: feito. O de 01/01 e o de 02/01 estão nos 5 sites (no robisonsouza, depois de publicar de novo). Fila: 107 em quatro sites e 108 no assistente.
2. Base legal: afere.py sem "sem base legal"; avisos ("09/2018", "Perito do TJ", "reconhecido", "garante") lidos um a um, todos corretos no contexto, inclusive na fila (os "9/2018" da fila são a Lei 13.709/2018 e a frase que diz que a Res. CFP 9/2018 foi substituída pela 31/2022). Próximo artigo de cada site lido nas citações. Conferido na fonte hoje: reportagem do STJ de 17/10/2021 (REsp 1.111.624 e RHC 58.442, assistente) e o acórdão do AgInt no AREsp 2.584.449/MG, que transcreve o AgInt no AREsp 2.312.038/RJ (robisonsouza): conferem. CPC, CPP, ECA e Lei 13.431 desses artigos: não reabertos no planalto hoje (o planalto não abre daqui).
3. Português, títulos e descrições: CORRIGIDO em 7 páginas publicadas as frases de bastidor ("não conseguimos abrir o texto", "não lemos o texto dela nesta revisão"): perito (Mato Grosso do Sul, Amazonas, Rio Grande do Norte e Tocantins) e estudopsicossocial (Sergipe, Rio Grande do Norte e Tocantins). Ficou só a orientação ao leitor de conferir o texto em vigor; nenhuma regra nova foi afirmada. "Não localizamos norma..." foi mantido onde informa o leitor. Títulos e descrições: só os 3 que dependem de script (abaixo).
4. Links internos: feito, 0 quebrados nas páginas, na fila e no llms.txt.
5. Contato: feito. Só (11) 92088-2893, nas páginas e na fila.
6. Frases proibidas: feito, nenhuma ("gratuita" só para justiça gratuita, Disque 100, 180 e CVV).
7. Google: sitemap sem repetido e sem página faltando, canonical e h1 único em todas. ERRO NOVO, CORRIGIDO: aspas sem escape na descrição deixavam o JSON-LD ilegível em 3 artigos da fila (robisonsouza 061; assistente 074 e 081) e o cartão de compartilhar quebrado em 5 (mais depoimentoespecial 060 e 071). Procurei nos 5 sites: páginas publicadas sem o erro. Padrão acrescentado em scripts/erros_conhecidos.py, igual nos 5, testado (0 falso alarme em todas as páginas; pega o erro).
8. Melhorias maiores: 3 (item 22).
9. No ar: feito depois das 3h20, direto no servidor: página inicial e artigo de hoje dos 5 sites abriram (200), com o WhatsApp certo. O WebFetch abriu a página inicial do robisonsouza (cópia guardada).
10. Celular: nenhuma imagem acima de 300 KB nem sem medidas. Tela de 390 px: não medida hoje.
11. WhatsApp, agenda e formulários: feito. botoes.py com 0 problemas; nenhuma página sem WhatsApp.
12. Imagens e vídeos: feito pela ferramenta (0 quebrada, 0 sem descrição, 0 artigo sem vídeo). Tema do vídeo: não conferido hoje.
13. Artigos parecidos: 26 pares só com título parecido (10 no depoimentoespecial e 16 no estudopsicossocial). Texto em comum não medido de novo hoje; nada diferenciado.
14. Páginas sem link de outra: 0.
15. Links para outros sites: 15 da vez. ABRIRAM e conferem (9): PDF da Resolução Conjunta CNJ/CNMP 16/2026, página do CNMP do mesmo ato, PDF da Res. CNJ 667/2025, atos.cnj.jus.br/atos/detalhar/4514, manual do CNJ de depoimento especial para povos e comunidades tradicionais (2022), Res. CFP 8/2010 (arts. 2º, 7º, 8º e 10), Res. CFP 6/2019 comentada (arts. 13 e 14), Referências Técnicas do CFP para varas de família (2019) e Cartilha de Avaliação Psicológica (2022). NÃO ABRIRAM para o robô (6): 4 notícias de www.cnj.jus.br (a busca mostra que existem, com o mesmo título), atos.tjrn.jus.br/atos/detalhar/5644 (a busca confirma: Resolução nº 39, de 25/10/2023) e atos.tjro.jus.br/detalhar/694 (o site recusa). atos.cnj.jus.br/atos/detalhar/2309, 2310, 3110 e 2234 também não abriram.
   ENDEREÇO 1434, DECIDIDO: a Resolução CNJ 667, de dezembro de 2025, está em atos/detalhar/6595; um ato de junho de 2026 não pode ter o número 1434. TROCADO pelo PDF oficial, lido hoje (https://atos.cnj.jus.br/files/original222104202606146a2f29501f5b8.pdf), só o endereço do link, sem mudar texto nem data: nos 44 artigos da fila e nas 10 páginas publicadas mais ligadas (robisonsouza: /depoimento-especial/, /quesitos-para-assistente-tecnico-psicologico/, /laudo-psicologico-para-processo-judicial/, /falsas-acusacoes-o-olhar-da-psicologia-forense/, /perito-x-assistente-tecnico/, /assistente-tecnico-criminal/; depoimentoespecial: /o-que-e-depoimento-especial/, /analise-de-entrevista-forense/, /escuta-especializada/, /blog/quesitos-em-depoimento-especial/). Faltam 167 publicadas.
16. Compartilhamento: 0 página sem og:image; corrigido o cartão dos 5 artigos da fila do item 7.
17. CFP: nome, psicólogo e CRP em todos os artigos e páginas; sem promessa de resultado. ACHADO: 29 histórias (web-stories) trazem o nome, mas não o CRP (robisonsouza 5, perito 5, depoimentoespecial 7, estudopsicossocial 3, assistente 9). Não corrigido hoje: o limite de 20 páginas já estava usado. Continua dependendo do Robison a decisão de 31/12 sobre valores em reais e avaliações do Google (não repetido o aviso).
18. Privacidade: política no ar (200) nos 5. Busca por nome de parte ou número de processo: não refeita hoje.
19. Buscas por IA: llms.txt no ar e sem link quebrado nos 5; artigos com autor, data e FAQ.
20. Segurança: scripts de fora só cdn.ampproject.org; quadros só do Google (mapa) e do YouTube; http só nos 7 links do www8.tjmg.jus.br já conferidos. Comparação do que está no ar com o repositório: não refeita hoje.
21. Acessibilidade: h1 único em todas; botões com nome (botoes.py). Contraste: não medido hoje; continua a recomendação de ontem (mudar cor é aparência).
22. Leis e notícias: busca feita hoje, nada novo além do que já está nos sites. Resolução CNJ 667/2025, lida hoje no PDF oficial (arts. 1º, 2º, 3º, 14 e 18), levada a mais 3 páginas, com texto diferente em cada uma e data de modificação 02/01/2027: robisonsouza /estudo-social-x-estudo-psicossocial-a-diferenca-que-poucos-explicam/, perito /estudo-psicossocial-na-visao-do-perito-judicial-como-e-conduzido/ e estudopsicossocial /o-que-e-estudo-social-no-processo-de-guarda/. A notícia do CNJ sobre a "nova política" das equipes não abriu: não citada.

Páginas publicadas alteradas hoje: 20 (7 frases de bastidor, 3 com a Resolução 667 e 10 trocas de endereço). Limite de 20 respeitado. Fila: 49 artigos (44 trocas de endereço e 5 com aspas).
Leitura por inteiro: leitura.py situacao mostrava 30 artigos novos fora da lista (números 111 a 116 da fila de cada site); incluídos no fim da turma A de leitura_ordem.json. Agora: 2.095 na lista, 1.884 lidos, 211 por ler, 0 fora da lista.

Pendente para amanhã:
- Item 15: trocar o endereço 1434 em mais 20 páginas publicadas por dia (faltam 167), pela ordem das mais ligadas, e em todo artigo novo da fila. O endereço volta enquanto não for trocado em scripts/manutencao/linka_normas.py, linha 10 (é script: conversa principal). Quando as publicadas chegarem a 0, acrescentar "atos/detalhar/1434" em scripts/erros_conhecidos.py (antes disso reprovaria as páginas no ar).
- Item 17: pôr "Psicólogo, CRP 06/156275" nas 29 histórias, até 20 por dia; o texto das histórias vem de scripts/manutencao/videos2027.py, que também precisa receber o CRP (script: conversa principal).
- Item 15: notícias de www.cnj.jus.br e atos.cnj.jus.br/atos/detalhar (2309, 2310, 3110, 2234) continuam sem abrir para o robô.
- Exige mudar script (não posso): scripts/temas.py (descrição de 92 letras em /temas/ do depoimentoespecial e do estudopsicossocial; título de 69 letras de /temas/acusacoes-em-instituicoes/ no robisonsouza).
- Exige mudar aparência (não posso): contraste dos links (item 21 de 01/01).
- Publicação: o envio automático do robisonsouza pode falhar de novo quando artigos entram na fila no mesmo minuto. Recomendação: "git pull --rebase" antes do "git push" em .github/workflows/publicar-diario.yml (é fluxo: conversa principal).
- Achado pela vigia das 4h56 (item 12): o artigo de 02/01 do assistente (/blog/entrevista-com-a-psicologa-do-juizo-o-que-o-advogado-pode-orientar-ao-cliente/) traz o vídeo "parecer-as-cinco-partes", fora do tema. Trocar por um do mesmo tema (sugestão: "assistente-acompanha-a-pericia", depois de ver se combina com o texto).
- Medido pela vigia das 4h56: os 5 artigos de hoje em tela de 390 px não estouram (item 10); mapa do site no ar igual ao repositório nos 5 (item 20); só 2 números de processo, os mesmos 2 do assistente já conferidos em 01/01 (item 18). Continuam sem conferir hoje: texto em comum (13), nome de parte por leitura (18) e contraste (21).

Fila: robisonsouza, perito, depoimentoespecial e estudopsicossocial com 107 artigos cada, 1 por dia, de 03/01/2027 a 19/04/2027; assistente com 108, até 20/04/2027. Nenhum site com menos de 20.

## 01/01/2027 (sexta), 3h07

Acesso: os cinco repositórios com envio liberado. Pendência de ontem resolvida primeiro: as 9 histórias com descrição curta foram completadas.
Ferramentas: aud.py, td.py, extra.py, afere.py, botoes.py, leitura.py situacao (1.780 lidos, 0 novos fora da lista), qa_check (MANUAL_ISSUES=0 e DUPLICADOS_ENTRE_SITES=0 nos 5), revisao.py (tudo OK nos 4 que têm), qualidade_texto --fila (45, 45, 45, 45 e 46 lidos; 0 reprovados), nada_sumiu de 24 horas (502 páginas comparadas, 0 perderam algo), check_texto_cortado (0).
Fluxos do GitHub: "Publicar artigo diario" e "Verificação de qualidade automática" terminaram bem nos 5 sites.

1. Artigo do dia: feito. Os de 31/12 e de 01/01 saíram nos 5 sites. Fila: 45 em quatro sites e 46 no assistente.
2. Base legal: afere.py sem "sem base legal"; avisos ("09/2018", "Perito do TJSP", "reconhecido CFP", "garanto") lidos um a um, corretos no contexto, inclusive em 3 artigos da fila. Nos 5 artigos de hoje li todas as citações; conferi na fonte, hoje, a Resolução Conjunta CNJ/CNMP 16/2026 (art. 5º, § 6º, e art. 14) e a Resolução CFP 08/2010 (arts. 2º, 7º, 8º e 10): conferem. CPC, CPP, Código Civil e Decreto 9.603 dos artigos de hoje: não reabertos no planalto hoje.
3. Português, títulos e descrições: CORRIGIDO em 9 histórias (web-stories) com descrição abaixo de 110 letras (meta, og e JSON-LD): robisonsouza 2, perito 1, depoimentoespecial 4, assistente 2. Sem título ou descrição repetidos. Restam só os 3 que dependem de script (ver pendências).
4. Links internos: feito, 0 quebrados nas páginas, na fila e no llms.txt.
5. Contato: feito. Só (11) 92088-2893; nenhum número ou endereço antigo.
6. Frases proibidas: feito, nenhuma.
7. Google: feito. Sitemap, canonical, h1 único e JSON-LD sem erro; artigo de hoje no sitemap, posts.json, blog e feed dos 5; noindex só nas páginas de obrigado e inscrito.
8. Melhorias maiores: 2 (ver item 22).
9. No ar: feito às 3h25, direto no servidor: página inicial e artigo de hoje dos 5 sites abriram (200), com o WhatsApp certo. O WebFetch não abriu os sites (pediu autorização).
10. Celular: 9 páginas em tela de 390 px (os 5 artigos de hoje, as 2 páginas alteradas e 2 páginas iniciais): nada estoura a tela. Nenhuma imagem acima de 300 KB nem sem medidas.
11. WhatsApp, agenda e formulários: feito. botoes.py com 0 problemas; nenhuma página sem WhatsApp.
12. Imagens e vídeos: feito pela ferramenta (0 quebrada, 0 sem descrição, 0 artigo sem vídeo). Tema do vídeo: não conferido hoje.
13. Artigos parecidos: 25 pares só com título parecido, como ontem; nenhum artigo novo entrou na lista. Nada a diferenciar.
14. Páginas sem link de outra: 0.
15. Links para outros sites: 8 abertos hoje e conferem com o que as páginas dizem: atos.cnj.jus.br/atos/detalhar/4514 (Res. CNJ 454/2022) e 4960 (Res. CNJ 487/2023); atos.tjrn.jus.br/atos/detalhar/4492 (Res. TJRN 18/2023); notícia do CNJ sobre as equipes de Macapá; PDF da Resolução Conjunta CNJ/CNMP 16/2026; PDF compilado da Res. CNJ 232/2016; protocolo do CNJ de depoimento especial em ações de família (2024); diagnóstico do CNJ das equipes multidisciplinares (2025). NÃO ABRIRAM para o robô (a busca mostra que existem): atos.cnj.jus.br/atos/detalhar/1434, 2309 e 2310, atos.tjrn.jus.br (Res. 40/2023), a notícia do CNJ sobre Oiapoque e atosoficiais.com.br (CFP). Nenhum link trocado sem prova. Amanhã: seguir pelos links de www.cnj.jus.br (notícias de salas de depoimento especial) e atos.tjro.jus.br.
16. Compartilhamento: feito, 0 página sem og:image; as 9 histórias ficaram com a descrição nova também no cartão.
17. CFP: nome, psicólogo e CRP nos artigos; sem promessa de resultado. Continua DEPENDENDO DO ROBISON a decisão de ontem sobre valores em reais em 236 páginas e avaliações do Google na página inicial do robisonsouza (não repetido o aviso).
18. Privacidade: política no ar nos 5. Busca por número de processo e CPF: 2 números de processo no assistente, ambos de decisões públicas citadas como jurisprudência (TRF3 e TRT8), sem nome de parte.
19. Buscas por IA: autor, data e FAQ nos artigos de hoje; llms.txt sem link quebrado.
20. Segurança: feito. O que está no ar é igual ao repositório (página inicial, sitemap e llms.txt dos 5; a única diferença é a proteção de e-mail da Cloudflare). Scripts de fora só cdn.ampproject.org; http só nos 5 links do www8.tjmg.jus.br já conferidos.
21. Acessibilidade: h1 único, idioma, imagens com descrição e botões com nome em todas as páginas. Contraste MEDIDO hoje em 9 páginas: alguns links ficam abaixo de 4,5 para 1 (links de "leia também" com 4,17; no assistente, botões "pedir orçamento" e "falar no WhatsApp" do menu com 3,05 e links com 3,66; no rodapé do robisonsouza, 3,22). Corrigir é mudar cor (aparência): não fiz. Recomendação: escurecer um tom a cor desses links no CSS.
22. Leis e notícias: ACHADO E ATUALIZADO. Resolução CNJ nº 667, de 23/12/2025 (atuação das Equipes Técnicas Multiprofissionais nos tribunais de justiça e criação do Fonamulti), lida hoje em https://atos.cnj.jus.br/files/original14271720260108695fbec5582c8.pdf. Nenhum site citava. Acrescentado 1 parágrafo, com link, em estudopsicossocial /o-que-e-estudo-psicossocial/ e em perito /setor-tecnico-da-vara-de-familia-quem-avalia-seu-caso/ (data de modificação 01/01/2027). PL 2.812/2022 segue no Senado, como os artigos dizem. Resolução CFP 61/2025 já está nos sites.

Páginas publicadas alteradas hoje: 11 (9 histórias e 2 artigos). Limite de 20 respeitado.

Pendente para amanhã:
- Item 15: os endereços que não abriram hoje (lista acima).
- Item 22: levar a Resolução CNJ 667/2025 a mais 2 ou 3 páginas que tratam da equipe do juízo (robisonsouza /estudo-social-x-estudo-psicossocial-a-diferenca-que-poucos-explicam/, perito /estudo-psicossocial-na-visao-do-perito-judicial-como-e-conduzido/, estudopsicossocial /o-que-e-estudo-social-no-processo-de-guarda/). Notícias do CNJ de 2026 sobre a "nova política" das equipes e o Programa de Residência Psicossocial não abriram hoje: ler antes de citar.
- Exige mudar script (não posso): scripts/temas.py gera /temas/ com descrição de 92 letras (depoimentoespecial e estudopsicossocial) e o título de 69 letras de /temas/acusacoes-em-instituicoes/ (robisonsouza); scripts/manutencao/videos2027.py guarda as descrições curtas das histórias e as devolve se for rodado de novo. Recomendação: alongar os textos dentro dos dois scripts.
- Exige mudar aparência (não posso): contraste dos links do item 21.

Complemento da vigia, 01/01, 5h20:
- Item 12: o vídeo dos 5 artigos de hoje foi conferido e é do mesmo tema. As outras páginas não foram conferidas hoje.
- Item 15, A PROVAR PRIMEIRO AMANHÃ: 177 páginas no ar e 44 da fila ligam a Resolução Conjunta CNJ/CNMP 16/2026 a https://atos.cnj.jus.br/atos/detalhar/1434. Não há prova de que esse endereço seja dessa resolução: o número 1434 está fora da sequência (2309 e 2310 são de 2016) e a página recusa o robô. Também não há prova de que esteja errado: a busca o devolve junto com a resolução. Endereços provados hoje: https://www.cnmp.mp.br/portal/atos-e-normas/norma/13031/ (página do ato, vigente) e https://atos.cnj.jus.br/files/original222104202606146a2f29501f5b8.pdf (texto). Recomendação: trocar o 1434 pelo PDF do CNJ, só o endereço do link, sem mudar texto nem data: a fila de uma vez e as publicadas em até 20 por dia. Trocar também em scripts/manutencao/linka_normas.py, linha do 16/2026 (é script: conversa principal), senão o endereço volta.
- Item 15, TJRN: a busca confirma atos/detalhar/5643 = Resolução 40/2023 e 5644 = Resolução 39/2023, como as páginas dizem. O texto não abriu hoje.
- Item 3: frases de bastidor no ar, como "Não lemos o texto dela nesta revisão" e "não conseguimos ler a tabela". Ler a norma e completar, ou trocar por "confira o texto em vigor". Páginas: perito (Tocantins, Rio Grande do Norte e Amazonas) e estudopsicossocial (Rio Grande do Norte, Sergipe e Tocantins).

Fila: robisonsouza, perito, depoimentoespecial e estudopsicossocial com 45 artigos cada, 1 por dia, de 02/01/2027 a 15/02/2027; assistente com 46, até 16/02/2027. Nenhum site com menos de 20.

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
