#!/usr/bin/env python3
"""
Qwen3-TTS Test - Generate Spanish sample
"""
import sys
import os

# Add the parent directory to path to import mlx_audio
sys.path.insert(0, os.path.dirname(__file__) + '/qwen3-tts-apple-silicon')

try:
    from mlx_audio.tts.utils import load_model
    from mlx_audio.tts.generate import generate_audio
except ImportError as e:
    print(f"Error importing mlx_audio: {e}")
    print("Make sure you're in the virtual environment:")
    print("  source qwen3-tts-apple-silicon/.venv/bin/activate")
    sys.exit(1)

# Test text (same as Edge-TTS comparison)
test_text = "La inteligencia artificial está transformando la manera en que trabajamos y vivimos."

print("=" * 60)
print("Qwen3-TTS Spanish Test")
print("=" * 60)
print(f"\nText: {test_text}")
print("\nLoading model...")

model_path = "qwen3-tts-apple-silicon/models/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit"

try:
    model = load_model(model_path)
    print("✓ Model loaded successfully")
except Exception as e:
    print(f"✗ Error loading model: {e}")
    sys.exit(1)

print("\nGenerating audio with Serena (Spanish voice)...")
print("This may take 10-30 seconds...")

output_dir = "qwen3-tts-apple-silicon/outputs/test"
os.makedirs(output_dir, exist_ok=True)

try:
    # Generate with Serena voice (warm, gentle - Chinese native but multilingual)
    # Using Spanish instruction to help with proper pronunciation
    generate_audio(
        model=model,
        text=test_text,
        voice="Serena",
        instruct="Habla con voz natural y clara, pronunciando correctamente en español",
        speed=1.0,
        output_path=output_dir
    )
    
    # The output file will be in output_dir/audio_000.wav
    output_file = os.path.join(output_dir, "audio_000.wav")
    
    if os.path.exists(output_file):
        # Move to comparison directory
        final_path = "../qwen3-spanish-serena.wav"
        os.rename(output_file, final_path)
        print(f"\n✓ Audio generated successfully!")
        print(f"  Output: {final_path}")
        print(f"  Size: {os.path.getsize(final_path) / 1024:.1f} KB")
        
        # Play the audio
        print("\n♪ Playing audio...")
        os.system(f'afplay "{final_path}"')
    else:
        print(f"\n✗ Expected output file not found: {output_file}")
        
except Exception as e:
    print(f"\n✗ Error generating audio: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n" + "=" * 60)
print("Test complete!")
print("=" * 60)
