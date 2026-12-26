# Guia de produção: Urso Quântico

Shorts verticais de ciência (1080x1920, 30 fps, 62 a 80 s), em português do Brasil. Bordão: "Ciência que dá um nó na cabeça, em 1 minuto".

## 1. Tema e pesquisa
- Leia `temas.md` e escolha um tema ainda não feito. Varie assunto, abertura, cenas, cores e música em relação aos últimos três: o YouTube pune vídeos que parecem feitos por molde.
- Confirme cada fato e cada número na web, em fontes primárias ou de referência. O que é hipótese é dito como hipótese.
- Evite saúde, política e pessoas vivas.

## 2. Roteiro
- 900 a 1000 caracteres. Abra com uma pergunta provocativa nos primeiros 5 segundos. Frases curtas, um mistério no meio e um final que emociona ou faz pensar.
- Releia a gramática antes de gravar ("dez milhões", nunca "umas dez milhões"). Escreva números por extenso.

## 3. Narração (Speko)
- Voz fixa: Cartesia `b603811e-54c2-4a0a-8854-09eab9ffa63f` ("Bruno"). Não troque de narrador.
- `audio_synthesize` com `{"text":…, "intent":{"language":"pt-BR","optimizeFor":"accuracy"}, "voice":"b603811e-54c2-4a0a-8854-09eab9ffa63f", "constraints":{"allowedProviders":{"tts":["cartesia"]}}}`.
- **Grave em 4 trechos curtos (100 a 310 caracteres)**, não de uma vez: em texto longo o tom da voz vai caindo. Essa foi a versão aprovada.
- `audio_transcribe` com `synthesis_id`, `language: pt-BR` e `word_timestamps: true` em cada trecho.
- Compare com a referência: `python3 cmpv.py natal/voz.wav <trechos>` (mediana perto de 130 a 142 Hz).

## 4. Animação
- `bash motor/preparar.sh` primeiro. Trabalhe dentro de `motor/v2`, porque os caminhos são relativos.
- Modelo: `t5.py` (tempos, legendas, posição dos trechos), `r5.py` e `r4.py` (cenas), `snd5.py` e `snd4.py` (trilha). Crie `t6.py`, `r6.py`, `snd6.py` e assim por diante. Não use a conversão `tau` do vídeo 5: ela só existiu para reaproveitar cenas.
- Ferramentas: `cam`, `draw` (partículas 3D), `dots`, `glow`, `win`/`ss`/`eo` (tempo), `orbital`, `earth` em `r.py`; `surface`/`chain`/`cached` (corpos), `box`, `shade`, `panel` em `r2.py`; `sky`, `dunes`, `star`, `planet`, `beam`, `comet`, `textpts` em `r3.py`; `magus`, `smoke`, `cathedral` em `r4.py`.
- Crie cenas novas para o tema. Reaproveite ferramentas, não cenas inteiras.
- Tudo centralizado. Legenda palavra por palavra abaixo do meio. Nenhuma legenda durante o título de abertura.
- Pré-visualize com `python3 rN.py s <saida.png> <tempos…>` e olhe a imagem. Defeitos comuns: brilho estourado, texto em cima do objeto, figura cortada.
- Renderize com dois processos (`python3 rN.py r <trechos…>`), criando antes a pasta dos trechos. A pasta `v2/seg` precisa existir (o `preparar.sh` cria).

## 5. Som
- Música original sintetizada em numpy, com escala e ritmo próprios do tema, 12 a 20 dB abaixo da voz.
- Junte com `bash motor/juntar.sh <pasta> <mix.wav> <saida.mp4>`. Meta: -14 LUFS, menos de 47 MB.

## 6. Conferência
- Duração, volume e uma folha de quadros do vídeo final. Você não ouve o áudio: diga isso e aponte onde ficam as emendas da voz.

## 7. Entrega
- Mande o vídeo ao dono do canal e **espere o "pode postar"**. Nada é publicado sem essa resposta.
- Depois do ok, suba o MP4 em um branch próprio (`video-<assunto>`), nunca no `main`, e use o link `raw.githubusercontent.com` no Metricool.
- YouTube: tipo short, público, categoria EDUCATION, não é para crianças. TikTok: público, com o aviso de conteúdo feito com IA (a voz é sintética).
- Atualize `temas.md` e guarde os arquivos novos do motor no `main`.
