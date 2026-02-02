#!/usr/bin/env python3
"""
Test Spanish with native speaker simulation using instruct parameter
"""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__) + '/qwen3-tts-apple-silicon')

from mlx_audio.tts.utils import load_model
from mlx_audio.tts.generate import generate_audio

# Spanish test text
test_text = "La inteligencia artificial está transformando la manera en que trabajamos y vivimos."

print("=" * 60)
print("Spanish Native Speaker Test")
print("=" * 60)
print(f"\nText: {test_text}")
print("\nLoading model...")

model_path = "qwen3-tts-apple-silicon/models/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit"
model = load_model(model_path)
print("✓ Model loaded")

# Test different voices and instructions
tests = [
    {
        "name": "Vivian - Neutral Spanish",
        "voice": "Vivian",
        "instruct": "",  # No instruction
        "file": "spanish-vivian-neutral.wav"
    },
    {
        "name": "Serena - Native Spanish speaker style",
        "voice": "Serena",
        "instruct": "Voz femenina española nativa, clara y profesional",
        "file": "spanish-serena-native.wav"
    },
    {
        "name": "Vivian - Slower, clearer Spanish",
        "voice": "Vivian",
        "instruct": "Habla despacio y con claridad perfecta en español",
        "speed": 0.85,
        "file": "spanish-vivian-slow.wav"
    }
]

for i, test in enumerate(tests, 1):
    print(f"\n[{i}/{len(tests)}] Testing: {test['name']}")
    print(f"  Voice: {test['voice']}")
    print(f"  Instruction: {test.get('instruct', 'None')}")
    
    output_dir = f"qwen3-tts-apple-silicon/outputs/spanish-test-{i}"
    os.makedirs(output_dir, exist_ok=True)
    
    try:
        generate_audio(
            model=model,
            text=test_text,
            voice=test["voice"],
            instruct=test.get("instruct", ""),
            speed=test.get("speed", 1.0),
            output_path=output_dir
        )
        
        output_file = os.path.join(output_dir, "audio_000.wav")
        if os.path.exists(output_file):
            final_path = f"../{test['file']}"
            os.rename(output_file, final_path)
            size = os.path.getsize(final_path) / 1024
            print(f"  ✓ Generated: {test['file']} ({size:.1f} KB)")
        else:
            print(f"  ✗ Failed to generate")
    except Exception as e:
        print(f"  ✗ Error: {e}")

print("\n" + "=" * 60)
print("All tests complete! Files generated:")
print("=" * 60)
for test in tests:
    print(f"  - {test['file']}")

print("\nPlay them with:")
for test in tests:
    print(f"  afplay {test['file']}")
print("=" * 60)
