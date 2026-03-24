#!/usr/bin/env python3
"""
Transcreve o áudio de um vídeo e salva o texto.
Uso: python extract_rules.py caminho/do/video.mp4
"""

import sys
import subprocess
import tempfile
import os
import whisper


def extract_audio(video_path: str, audio_path: str) -> None:
    print("Extraindo áudio do vídeo...")
    subprocess.run(
        ["ffmpeg", "-i", video_path, "-q:a", "0", "-map", "a", audio_path, "-y"],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def transcribe_audio(audio_path: str) -> str:
    print("Transcrevendo áudio com Whisper (isso pode levar alguns minutos)...")
    model = whisper.load_model("medium")
    result = model.transcribe(audio_path, language="pt")
    return result["text"]


def main():
    if len(sys.argv) < 2:
        print("Uso: python extract_rules.py caminho/do/video.mp4")
        sys.exit(1)

    video_path = sys.argv[1]

    if not os.path.exists(video_path):
        print(f"Arquivo não encontrado: {video_path}")
        sys.exit(1)

    output_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "TRANSCRICAO.md",
    )

    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tmp:
        audio_path = tmp.name

    try:
        extract_audio(video_path, audio_path)
        transcript = transcribe_audio(audio_path)

        with open(output_path, "w", encoding="utf-8") as f:
            f.write("# Transcrição do Vídeo\n\n")
            f.write(transcript)

        print(f"\nTranscrição salva em: {output_path}")
    finally:
        os.unlink(audio_path)


if __name__ == "__main__":
    main()
