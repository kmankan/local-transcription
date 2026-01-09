# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Real-time voice transcription engine for macOS. Press a hotkey to activate listening, speak, and have your words transcribed and typed at the cursor position in real-time. Runs entirely locally with no external API calls.

## Key Features

- Real-time streaming transcription (words appear as you speak)
- Global hotkey activation (works from any app)
- Types transcribed text directly at cursor position
- Swappable model backends (Parakeet, Whisper variants)
- Configurable via YAML

## Commands

```bash
# Install dependencies
uv sync

# Run the transcription service
uv run python main.py

# Run with a specific config
uv run python main.py --config config.yaml

# Test audio capture
uv run python -m src.audio

# Test transcription only (from file)
uv run python transcribe.py <audio_file>
```

## Architecture

```
src/
  audio.py        - Microphone capture with streaming buffer
  transcriber.py  - Model loading and streaming inference
  hotkey.py       - Global hotkey listener (macOS)
  injector.py     - Text injection at cursor position
  models/         - Model backend implementations
    base.py       - Abstract base class for models
    parakeet.py   - NVIDIA Parakeet TDT backend
    whisper.py    - OpenAI Whisper backend
main.py           - Main coordinator / event loop
config.yaml       - User configuration
transcribe.py     - Simple CLI for file transcription
```

## Technical Details

- Python 3.12+ with uv package manager
- NeMo Toolkit for Parakeet ASR
- Audio: 16kHz mono, captured via sounddevice
- Hotkey detection via pynput (requires macOS Accessibility permissions)
- Text injection via pynput (requires macOS Accessibility permissions)

## macOS Permissions Required

The app needs these permissions in System Settings > Privacy & Security:
- **Microphone** - for audio capture
- **Accessibility** - for global hotkeys and text injection

## Configuration

Edit `config.yaml` to change:
- Model selection (parakeet, whisper-tiny, whisper-base, etc.)
- Hotkey binding
- Audio settings
- Output behavior
