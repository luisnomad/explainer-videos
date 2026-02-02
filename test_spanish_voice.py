#!/usr/bin/env python3
"""
Test Spanish voice generation with Chatterbox TTS.
"""

import torch
import torchaudio as ta
from chatterbox.tts import ChatterboxTTS

# Detect device (Mac with M1/M2/M3/M4)
device = "mps" if torch.backends.mps.is_available() else "cpu"
print(f"Using device: {device}")

# Patch torch.load for MPS
map_location = torch.device(device)
torch_load_original = torch.load

def patched_torch_load(*args, **kwargs):
    if 'map_location' not in kwargs:
        kwargs['map_location'] = map_location
    return torch_load_original(*args, **kwargs)

torch.load = patched_torch_load

print("Loading Chatterbox TTS model...")
model = ChatterboxTTS.from_pretrained(device=device)
print("✓ Model loaded")

# Test Spanish text
spanish_text = """
¿Alguna vez te has preguntado qué hay detrás de uno de los concursos más exitosos de la televisión española? 
En este vídeo vamos a desvelar los secretos que nunca te han contado sobre Pasapalabra.
"""

print("\nGenerating Spanish speech...")
wav = model.generate(
    spanish_text.strip(),
    exaggeration=0.3,  # Much lower for neutral tone
    cfg_weight=3.0     # Higher for better quality/stability
)

output_path = "public/pasapalabra/voice/test_spanish.wav"
ta.save(output_path, wav, model.sr)
print(f"✓ Saved to: {output_path}")
print(f"✓ Sample rate: {model.sr} Hz")
print(f"✓ Duration: {wav.shape[-1] / model.sr:.2f} seconds")
print("\nTest complete! Listen to the file to verify Spanish pronunciation.")
