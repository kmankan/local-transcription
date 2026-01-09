# Ralph Agent Instructions

## Overview

Ralph is an autonomous AI agent loop that runs Claude Code repeatedly until all PRD items are complete. Each iteration is a fresh instance with clean context. Memory persists via git history, `progress.txt`, and `prd.json`.

## Project: Local Real-Time Transcription

Building a real-time voice transcription engine for macOS that:
- Listens for a global hotkey
- Captures audio from microphone
- Streams audio to a local ASR model (Parakeet or Whisper)
- Types transcribed text at cursor position in real-time

## Commands

```bash
# Install dependencies
uv sync

# Run the transcription service
uv run python main.py

# Run with a specific config
uv run python main.py --config config.yaml

# Test individual modules
uv run python -m src.audio       # Test mic capture
uv run python -m src.hotkey      # Test hotkey detection
uv run python -m src.injector    # Test text injection

# Run tests
uv run pytest

# Run typecheck
uv run pyright
```

## Key Files

- `main.py` - Main coordinator / event loop
- `config.yaml` - User configuration (model, hotkey, audio settings)
- `src/audio.py` - Microphone capture with streaming buffer
- `src/transcriber.py` - Model loading and streaming inference
- `src/hotkey.py` - Global hotkey listener (macOS)
- `src/injector.py` - Text injection at cursor position
- `src/models/base.py` - Abstract base class for model backends
- `src/models/parakeet.py` - NVIDIA Parakeet TDT backend
- `src/models/whisper.py` - OpenAI Whisper backend

## Architecture

```
┌─────────────┐     ┌─────────────┐     ┌──────────────┐     ┌──────────────┐
│   Hotkey    │────▶│    Audio    │────▶│  Transcriber │────▶│   Injector   │
│  Listener   │     │   Capture   │     │  (Streaming) │     │ (Type text)  │
└─────────────┘     └─────────────┘     └──────────────┘     └──────────────┘
       │                   │                    │                    │
       └───────────────────┴────────────────────┴────────────────────┘
                                    │
                              ┌─────▼─────┐
                              │   Main    │
                              │ Coordinator│
                              └───────────┘
```

## Patterns

- **Package manager**: Use `uv` for all Python operations (`uv add`, `uv run`, `uv sync`)
- **Audio format**: 16kHz mono, float32 samples
- **Config loading**: Use PyYAML, load from `config.yaml` in project root
- **macOS permissions**: App needs Accessibility + Microphone permissions
- **Module testing**: Each module should be runnable standalone with `python -m src.module`
- **Type hints**: Use type hints throughout, check with pyright

## Dependencies

Core dependencies (already in pyproject.toml):
- `nemo_toolkit[asr]` - For Parakeet model

Additional dependencies to add as needed:
- `sounddevice` - Audio capture
- `pynput` - Hotkey detection and text injection
- `pyyaml` - Config file parsing
- `numpy` - Audio buffer handling

## macOS Permissions

The app requires these permissions in System Settings > Privacy & Security:
- **Microphone** - for audio capture
- **Accessibility** - for global hotkeys and text injection

If permissions are missing, the app should print clear instructions on how to grant them.
