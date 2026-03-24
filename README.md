# Parrot

Transcreve o áudio de vídeos usando o modelo Whisper da OpenAI e salva o resultado em Markdown.

## Requisitos

- Python 3.12+
- ffmpeg instalado no sistema

## Instalação

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Uso

```bash
source venv/bin/activate
python extract_rules.py caminho/do/video.mp4
```

A transcrição será salva em `TRANSCRICAO.md` na raiz do projeto.

## Observações

- O modelo utilizado é o `medium` do Whisper, configurado para português (`pt`)
- A transcrição pode levar alguns minutos dependendo do tamanho do vídeo
