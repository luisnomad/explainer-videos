#!/usr/bin/env python3
"""
Test Spanish with male voice (Uncle_Fu)
"""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__) + '/qwen3-tts-apple-silicon')

from mlx_audio.tts.utils import load_model
import soundfile as sf

test_text = "¡Hola! Bienvenidos a España. Es un placer estar aquí."

print("=" * 60)
print("Spanish Test - Male Voice (Uncle_Fu)")
print("=" * 60)
print(f"\nText: {test_text}")
print("\nLoading model...")

model_path = "qwen3-tts-apple-silicon/models/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit"
model = load_model(model_path)
print("✓ Model loaded")

print("\nGenerating with:")
print("  Voice: Uncle_Fu (male)")
print("  Language: Spanish (explicit)")
print("  Instruction: Castilian Spanish")
print()

try:
    results = list(model.generate_custom_voice(
        text=test_text,
        speaker="Uncle_Fu", 
        language="Spanish",
        instruct="Habla con un acento castellano claro y profesional, voz masculina"
    ))
    
    if results and len(results) > 0:
        result = results[0]
        
        output_path = "../spanish-uncle-fu-male.wav"
        
        if hasattr(result, 'audio') and hasattr(result, 'sample_rate'):
            sf.write(output_path, result.audio, result.sample_rate)
            size = os.path.getsize(output_path) / 1024
            
            print(f"✓ Generated: spanish-uncle-fu-male.wav ({size:.1f} KB)")
            print(f"  Duration: {result.audio_duration}")
            print(f"  Processing time: {result.processing_time_seconds:.2f}s")
            
            print("\n♪ Playing audio...")
            os.system(f'afplay "{output_path}"')
        
except Exception as e:
    print(f"\n✗ Error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
