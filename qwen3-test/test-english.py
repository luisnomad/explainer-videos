#!/usr/bin/env python3
"""
Qwen3-TTS English Test
"""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__) + '/qwen3-tts-apple-silicon')

from mlx_audio.tts.utils import load_model
from mlx_audio.tts.generate import generate_audio

test_text = "Artificial intelligence is transforming the way we work and live."

print("=" * 60)
print("Qwen3-TTS English Test")
print("=" * 60)
print(f"\nText: {test_text}")
print("\nLoading model...")

model_path = "qwen3-tts-apple-silicon/models/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit"
model = load_model(model_path)
print("✓ Model loaded")

print("\nGenerating audio with Ryan (English voice)...")
output_dir = "qwen3-tts-apple-silicon/outputs/test-en"
os.makedirs(output_dir, exist_ok=True)

generate_audio(
    model=model,
    text=test_text,
    voice="Ryan",
    instruct="Speak with a confident, friendly, and enthusiastic tone - natural and engaging",
    speed=1.0,
    output_path=output_dir
)

output_file = os.path.join(output_dir, "audio_000.wav")
if os.path.exists(output_file):
    final_path = "../qwen3-english-ryan.wav"
    os.rename(output_file, final_path)
    print(f"\n✓ Output: {final_path}")
    print(f"  Size: {os.path.getsize(final_path) / 1024:.1f} KB")
    print("\n♪ Playing audio...")
    os.system(f'afplay "{final_path}"')

print("\n" + "=" * 60)
