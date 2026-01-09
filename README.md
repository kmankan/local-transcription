# Local Transcription

Real-time voice-to-text transcription that runs entirely on your Mac. Press a hotkey, speak, and watch your words appear at the cursor.

## Features

- **Real-time streaming** - Words appear as you speak, not after you stop
- **Works everywhere** - Global hotkey works from any application
- **Types at cursor** - Transcribed text is injected wherever your cursor is
- **Fully local** - No internet required, no data sent anywhere
- **Multiple models** - Choose between speed and accuracy with swappable backends

## Supported Models

| Model | Size | Speed | Quality | Use Case |
|-------|------|-------|---------|----------|
| `nvidia/parakeet-tdt-0.6b-v3` | 2.5GB | Fast (GPU) | Excellent | Best overall with NVIDIA GPU |
| `openai/whisper-large-v3` | 3GB | Slow | Excellent | Best quality, slower |
| `openai/whisper-medium` | 1.5GB | Medium | Good | Balanced |
| `openai/whisper-small` | 460MB | Fast | Decent | Good for CPU |
| `openai/whisper-base` | 140MB | Very Fast | Basic | Low resource usage |
| `openai/whisper-tiny` | 75MB | Fastest | Basic | Minimal footprint |

## Installation

```bash
# Clone the repo
git clone <repo-url>
cd local_transcription

# Install dependencies
uv sync
```

## Usage

```bash
# Start the transcription service
uv run python main.py
```

Default hotkey: `Cmd+Shift+Space`

1. Press the hotkey to start listening (you'll see a status indicator)
2. Speak naturally
3. Watch text appear in real-time at your cursor
4. Press the hotkey again to stop

## Configuration

Edit `config.yaml` to customize:

```yaml
# Choose your model
model: "nvidia/parakeet-tdt-0.6b-v3"

# Change the hotkey
hotkey: "cmd+shift+space"

# Audio settings
audio:
  sample_rate: 16000
  chunk_duration_ms: 100
```

## Requirements

- macOS (tested on Ventura+)
- Python 3.12+
- For Parakeet: NVIDIA GPU recommended (works on CPU but slower)
- ~3-6GB disk space depending on model choice

## Permissions

On first run, macOS will prompt for:
- **Microphone access** - to capture your voice
- **Accessibility access** - to detect hotkeys and type text

Grant these in System Settings > Privacy & Security.

## Development

```bash
# Install dev dependencies
uv sync

# Run tests
uv run pytest

# Test individual modules
uv run python -m src.audio      # Test mic capture
uv run python -m src.hotkey     # Test hotkey detection
```

## License

MIT
