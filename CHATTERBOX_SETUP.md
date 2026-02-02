# Chatterbox TTS Setup Guide

## ✅ Working Configuration

This setup is based on a **proven working installation** from another project.

- **Python**: 3.9.6 (macOS system Python)
- **PyTorch**: 2.6.0 (with MPS support for Apple Silicon)
- **Chatterbox**: Original version from Resemble AI (not chatterbox-v2)
- **Key advantage**: No dependency conflicts (protobuf 6.31.1 + onnx 1.18.0 work together)

## Installation Steps

### 1. Create Python 3.9 Virtual Environment

```bash
# Use system Python 3.9 (comes with macOS)
python3.9 -m venv chatterbox_env

# Activate the environment
source chatterbox_env/bin/activate
```

### 2. Install Dependencies

```bash
# Install all dependencies from the working configuration
pip install -r chatterbox-requirements.txt
```

**Note**: The installation will take several minutes as it downloads PyTorch (~2GB) and ML models.

### 3. Verify Installation

```bash
python -c "import torch; print('PyTorch:', torch.__version__); import chatterbox; print('Chatterbox: OK')"
```

Expected output:
```
PyTorch: 2.6.0
Chatterbox: OK
```

### 4. Test MPS (Apple Silicon GPU) Support

```bash
python -c "import torch; print('MPS available:', torch.backends.mps.is_available())"
```

Expected output:
```
MPS available: True
```

## Usage

### Generate Spanish Voiceover

```python
import torch
import torchaudio as ta
from chatterbox.tts import ChatterboxTTS

# Use MPS (Apple Silicon GPU) if available
device = "mps" if torch.backends.mps.is_available() else "cpu"

# Load model (this will download models on first run)
model = ChatterboxTTS.from_pretrained(device=device)

# Generate speech
text = "Hola, este es un ejemplo de texto en español."
wav = model.generate(text, exaggeration=2.0, cfg_weight=0.5)

# Save to file
ta.save("output.wav", wav, model.sr)
```

### With Custom Voice Reference

```python
# Use a reference audio file to clone a voice
AUDIO_PROMPT_PATH = "reference_voice.wav"
wav = model.generate(
    text, 
    audio_prompt_path=AUDIO_PROMPT_PATH,
    exaggeration=2.0,
    cfg_weight=0.5
)
ta.save("output.wav", wav, model.sr)
```

## Troubleshooting

### "No module named 'torch'"
- Make sure you activated the virtual environment: `source chatterbox_env/bin/activate`

### "python3.9: command not found"
- Check available Python versions: `ls /usr/bin/python*`
- macOS Monterey and later include Python 3.9 by default
- If not available, install via Homebrew: `brew install python@3.9`

### MPS not available
- Ensure you're running on Apple Silicon (M1/M2/M3/M4)
- Update macOS to Ventura or later for best MPS support

### Models not downloading
- Check internet connection (models download from Hugging Face)
- Models cache in: `~/.cache/huggingface/`

## Converting to MP3

Chatterbox generates WAV files, which work perfectly with Remotion. If you need MP3 format for other purposes, convert using ffmpeg:

```bash
# Install ffmpeg if needed
brew install ffmpeg

# Convert WAV to MP3
ffmpeg -i output.wav -codec:a libmp3lame -qscale:a 2 output.mp3
```

**Note**: The `generate-voiceovers.py` script generates WAV files directly, no conversion needed.

## Project-Specific Script

See [generate-voiceovers.py](generate-voiceovers.py) for the script that generates all 9 voiceover WAV files from [public/pasapalabra/script.md](public/pasapalabra/script.md).

## Differences from Chatterbox-v2

This setup uses the **original Chatterbox** (Resemble AI), not chatterbox-v2:

| Feature | Original (This Setup) | Chatterbox-v2 |
|---------|----------------------|---------------|
| Repository | resemble-ai/chatterbox | devnen/chatterbox-v2 |
| Dependencies | ✅ Compatible (2026) | ❌ Conflicts (protobuf) |
| Installation | ✅ Works on Apple Silicon | ❌ Failed after 3 hours |
| Python Version | 3.9.6 | 3.11+ required |
| Protobuf | 6.31.1 (latest) | <3.20 required |

## Alternative: Use Existing Installation

If you already have the working installation at:
```
/Volumes/SSD_Storage2TB/Users/luisnomad/Projects/automation/youtube_radio/
```

You can use it directly instead of creating a new environment:

```bash
cd "/Volumes/SSD_Storage2TB/Users/luisnomad/Video Projects/pasapalabra"
source "/Volumes/SSD_Storage2TB/Users/luisnomad/Projects/automation/youtube_radio/n8n_env/bin/activate"
python generate-voiceovers.py
```
