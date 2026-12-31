# Jovens e Justiça: como publicar um artigo novo
1. Ler no Projeto claude/publico-jovens.md (regras, temas feitos e que faltam).
2. Criar aqui textos_AAAAMMDD.py no formato de textos.py (dicionário A: slug -> video, tit até 65, h1, desc até 155, resumo, sec, faq com 5 perguntas; `zap` opcional). `video` é o nome de um vídeo que já está em assets/social/videos-2027/ (o mais próximo do tema) ou um novo.
3. Conferir cada lei na fonte oficial, com um leitor diferente de quem escreveu.
4. Na pasta scripts/manutencao/jovens: `python3 publica.py textos_AAAAMMDD PASTA` (PASTA só vale para vídeo novo, em /mnt/user-data/outputs/PASTA). Faz página, capa, blog, mapa do site, temas e página de vídeos.
5. `python3 scripts/qualidade_texto.py` com alto(): nenhum aviso. Olhar a página no computador e no celular. Depois as travas do site e o envio (envia6.sh, ou commit + push).
6. Depois de publicado, apagar o que for temporário e marcar o tema no documento do Projeto.
Precisa de: Pillow, playwright com Chrome e a pasta robisonsouza em /home/claude. fichas_jov.py guarda título, base e descrição dos vídeos.
