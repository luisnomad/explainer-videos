#!/usr/bin/env python3
"""
Final Spanish test with explicit language parameter
"""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__) + '/qwen3-tts-apple-silicon')

from mlx_audio.tts.utils import load_model

test_text = "¡Hola! Bienvenidos a España. Es un placer estar aquí."

print("=" * 60)
print("Final Spanish Test - Explicit Language Parameter")
print("=" * 60)
print(f"\nText: {test_text}")
print("\nLoading model...")

model_path = "qwen3-tts-apple-silicon/models/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit"
model = load_model(model_path)
print("✓ Model loaded")

print("\nGenerating with:")
print("  Voice: Vivian")
print("  Language: Spanish (explicit)")
print("  Instruction: Castilian Spanish with z/c distinction")
print()

try:
    results = list(model.generate_custom_voice(
        text=test_text,
        speaker="Vivian", 
        language="Spanish",  # MANDATORY: Stops the English phonetic mapping
        instruct="Habla con un acento castellano muy claro, marcando la distinción entre la ese y la zeta."
    ))
    
    if results and len(results) > 0:
        result = results[0]
        
        # Save the audio
        import soundfile as sf
        output_path = "../spanish-vivian-explicit-lang.wav"
        
        # Handle GenerationResult object
        if hasattr(result, 'audio') and hasattr(result, 'sample_rate'):
            audio = result.audio
            sr = result.sample_rate
            
            sf.write(output_path, audio, sr)
            size = os.path.getsize(output_path) / 1024
            
            print(f"✓ Generated: spanish-vivian-explicit-lang.wav ({size:.1f} KB)")
            print(f"  Sample rate: {sr} Hz")
            print(f"  Duration: {result.audio_duration}")
            print(f"  Real-time factor: {result.real_time_factor:.2f}x")
            print(f"  Processing time: {result.processing_time_seconds:.2f}s")
            print(f"  Peak memory: {result.peak_memory_usage:.2f}GB")
            
            print("\n♪ Playing audio...")
            os.system(f'afplay "{output_path}"')
        else:
            print(f"✗ Unexpected result format: {type(result)}")
            print(f"  Result: {result}")
    else:
        print("✗ No results generated")
        
except Exception as e:
    print(f"\n✗ Error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
print("Now compare with Edge-TTS...")
print("=" * 60)
