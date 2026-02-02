#!/usr/bin/env python3
"""
Test Spanish with Bodega voice - native Spanish speaker
"""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__) + '/qwen3-tts-apple-silicon')

from mlx_audio.tts.utils import load_model
from mlx_audio.tts.generate import generate_audio

test_text = "La inteligencia artificial está transformando la manera en que trabajamos y vivimos."

print("=" * 60)
print("Spanish Native - Bodega Voice Test")
print("=" * 60)
print(f"\nText: {test_text}")
print("\nLoading model...")

model_path = "qwen3-tts-apple-silicon/models/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit"
model = load_model(model_path)
print("✓ Model loaded")

print("\nGenerating with Bodega voice (native Spanish)...")
output_dir = "qwen3-tts-apple-silicon/outputs/bodega-test"
os.makedirs(output_dir, exist_ok=True)

# Try with Bodega voice and Spanish language
try:
    generate_audio(
        model=model,
        text=test_text,
        voice="Bodega",  # Native Spanish voice
        instruct="",  # No extra instruction needed for native voice
        speed=1.0,
        output_path=output_dir
    )
    
    output_file = os.path.join(output_dir, "audio_000.wav")
    if os.path.exists(output_file):
        final_path = "../spanish-bodega-native.wav"
        os.rename(output_file, final_path)
        size = os.path.getsize(final_path) / 1024
        print(f"\n✓ Generated: spanish-bodega-native.wav ({size:.1f} KB)")
        
        print("\n♪ Playing audio...")
        os.system(f'afplay "{final_path}"')
    else:
        print(f"\n✗ Output file not found")
        
except Exception as e:
    print(f"\n✗ Error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
