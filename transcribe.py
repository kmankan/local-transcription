#!/usr/bin/env python3
"""Local voice transcription using NVIDIA Parakeet TDT."""

import argparse
import sys
from pathlib import Path

import nemo.collections.asr as nemo_asr


def transcribe(audio_path: str, timestamps: bool = False) -> None:
    """Transcribe an audio file."""
    path = Path(audio_path)
    if not path.exists():
        print(f"Error: File not found: {audio_path}", file=sys.stderr)
        sys.exit(1)

    print("Loading model...")
    model = nemo_asr.models.ASRModel.from_pretrained("nvidia/parakeet-tdt-0.6b-v3")

    print(f"Transcribing {audio_path}...")
    output = model.transcribe([str(path)], timestamps=timestamps)

    if timestamps:
        for stamp in output[0].timestamp["segment"]:
            print(f"{stamp['start']:.2f}s - {stamp['end']:.2f}s : {stamp['segment']}")
    else:
        print(output[0].text)


def main():
    parser = argparse.ArgumentParser(description="Transcribe audio using Parakeet TDT")
    parser.add_argument("audio_file", help="Path to audio file (.wav or .flac, 16kHz mono)")
    parser.add_argument("-t", "--timestamps", action="store_true", help="Include timestamps")
    args = parser.parse_args()

    transcribe(args.audio_file, args.timestamps)


if __name__ == "__main__":
    main()
