#!/usr/bin/env python3
"""
Transcribe audio/video files to text using OpenAI Whisper (local, free).

Usage:
    python3 transcribe.py <input_file> [-o output.txt] [--language auto]

Supports: .mp3 .wav .m4a .ogg .flac .mp4 .mov .webm .mkv
Video files are auto-converted to audio via ffmpeg.
"""

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

VIDEO_EXTS = {".mp4", ".mov", ".webm", ".mkv", ".avi", ".flv"}
AUDIO_EXTS = {".mp3", ".wav", ".m4a", ".ogg", ".flac", ".aac", ".wma"}


def ensure_whisper():
    try:
        import whisper  # noqa: F401
    except ImportError:
        print("Installing openai-whisper...")
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "openai-whisper", "--break-system-packages", "-q"]
        )


def ensure_ffmpeg():
    if subprocess.run(["which", "ffmpeg"], capture_output=True).returncode != 0:
        print("Installing ffmpeg...")
        subprocess.check_call(["apt-get", "update", "-qq"], capture_output=True)
        subprocess.check_call(["apt-get", "install", "-y", "-qq", "ffmpeg"], capture_output=True)


def extract_audio(video_path: str, output_path: str) -> str:
    """Extract audio from video file."""
    ensure_ffmpeg()
    subprocess.check_call([
        "ffmpeg", "-i", video_path, "-vn", "-acodec", "pcm_s16le",
        "-ar", "16000", "-ac", "1", output_path, "-y", "-loglevel", "error"
    ])
    return output_path


def transcribe(input_file: str, language: str = "auto", model_size: str = "base") -> str:
    """Transcribe audio/video file to text."""
    ensure_whisper()
    import whisper

    input_path = Path(input_file)
    ext = input_path.suffix.lower()

    # Handle video files
    audio_file = input_file
    tmp_audio = None
    if ext in VIDEO_EXTS:
        print(f"Extracting audio from video: {input_path.name}")
        tmp_audio = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
        audio_file = extract_audio(input_file, tmp_audio.name)
    elif ext not in AUDIO_EXTS:
        print(f"Warning: Unknown extension '{ext}', attempting transcription anyway.")

    print(f"Loading Whisper model ({model_size})...")
    model = whisper.load_model(model_size)

    print("Transcribing...")
    options = {}
    if language != "auto":
        options["language"] = language

    result = model.transcribe(audio_file, **options)

    # Cleanup temp file
    if tmp_audio:
        Path(tmp_audio.name).unlink(missing_ok=True)

    detected_lang = result.get("language", "unknown")
    print(f"Detected language: {detected_lang}")

    return result["text"]


def main():
    parser = argparse.ArgumentParser(description="Transcribe audio/video to text")
    parser.add_argument("input", help="Input audio or video file")
    parser.add_argument("-o", "--output", help="Output text file (default: stdout)")
    parser.add_argument("--language", default="auto", help="Language code or 'auto' (default: auto)")
    parser.add_argument("--model", default="base", choices=["tiny", "base", "small", "medium", "large"],
                        help="Whisper model size (default: base)")
    args = parser.parse_args()

    text = transcribe(args.input, language=args.language, model_size=args.model)

    if args.output:
        Path(args.output).write_text(text, encoding="utf-8")
        print(f"Transcript saved to: {args.output}")
    else:
        print("\n--- TRANSCRIPT ---")
        print(text)


if __name__ == "__main__":
    main()
