#!/usr/bin/env python3
"""
TTS Comparison Test Script
Compare Edge-TTS vs Qwen3-TTS output quality

Usage:
    python compare-tts.py
"""

import os
import sys
from datetime import datetime

# Test text samples (Spanish & English)
TEST_SAMPLES = {
    "spanish_short": "La inteligencia artificial está transformando la manera en que trabajamos y vivimos.",
    "spanish_medium": "En los últimos años, hemos visto avances increíbles en el campo de la inteligencia artificial. Estos desarrollos están cambiando industrias enteras y creando nuevas oportunidades.",
    "english_short": "Artificial intelligence is transforming the way we work and live.",
    "english_medium": "In recent years, we have seen incredible advances in the field of artificial intelligence. These developments are changing entire industries and creating new opportunities."
}

def print_header():
    print("=" * 60)
    print("TTS Comparison: Edge-TTS vs Qwen3-TTS")
    print("=" * 60)
    print()

def print_test_info():
    print("Test Samples:")
    print()
    for name, text in TEST_SAMPLES.items():
        print(f"  {name}:")
        print(f"    {text[:60]}...")
        print()

def generate_edge_tts(text, language="es-ES", voice=None):
    """Generate audio using Edge-TTS"""
    if voice is None:
        voice = "es-ES-AlvaroNeural" if language.startswith("es") else "en-US-GuyNeural"
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"edge-tts_{language}_{timestamp}.mp3"
    output_path = os.path.join("tts-comparison", filename)
    
    os.makedirs("tts-comparison", exist_ok=True)
    
    cmd = f'edge-tts --voice {voice} --text "{text}" --write-media "{output_path}"'
    
    print(f"Generating Edge-TTS: {voice}")
    print(f"  Output: {filename}")
    os.system(cmd)
    
    return output_path

def check_edge_tts():
    """Check if Edge-TTS is available"""
    result = os.system("which edge-tts > /dev/null 2>&1")
    return result == 0

def check_qwen3_tts():
    """Check if Qwen3-TTS is set up"""
    qwen_path = "/Volumes/SSD_Storage2TB/Users/luisnomad/Video Projects/pasapalabra/qwen3-test/qwen3-tts-apple-silicon"
    return os.path.exists(qwen_path)

def print_instructions():
    print()
    print("=" * 60)
    print("Test Instructions")
    print("=" * 60)
    print()
    
    print("1. Edge-TTS Test:")
    if check_edge_tts():
        print("   ✓ Edge-TTS is available")
        print()
        print("   Run this to test Spanish:")
        print('   edge-tts --voice es-ES-AlvaroNeural --text "La inteligencia artificial está transformando la manera en que trabajamos y vivimos." --write-media tts-comparison/edge-spanish.mp3')
        print()
        print("   Run this to test English:")
        print('   edge-tts --voice en-US-GuyNeural --text "Artificial intelligence is transforming the way we work and live." --write-media tts-comparison/english.mp3')
    else:
        print("   ✗ Edge-TTS not found")
        print("   Install: pip install edge-tts")
    
    print()
    print("2. Qwen3-TTS Test:")
    if check_qwen3_tts():
        print("   ✓ Qwen3-TTS directory found")
        print()
        print("   Run this:")
        print("   cd qwen3-test/qwen3-tts-apple-silicon")
        print("   source .venv/bin/activate")
        print("   python main.py")
        print()
        print("   Then select:")
        print("   - Model: 1 (Custom Voice) or 4 (Lite Custom Voice)")
        print("   - Speaker: Vivian (for Spanish) or Ryan (for English)")
        print("   - Enter test text from above")
    else:
        print("   ✗ Qwen3-TTS not set up yet")
        print("   Run: ./test-qwen3.sh")
    
    print()
    print("3. Compare Results:")
    print("   - Listen to both outputs")
    print("   - Rate quality, naturalness, pronunciation")
    print("   - Check generation time")
    print("   - Monitor CPU/RAM usage")
    
    print()
    print("=" * 60)

def main():
    print_header()
    print_test_info()
    
    # Create output directory
    os.makedirs("tts-comparison", exist_ok=True)
    
    # Test Edge-TTS if available
    if check_edge_tts():
        print("Testing Edge-TTS...")
        print()
        
        # Spanish test
        print("Generating Spanish sample...")
        generate_edge_tts(
            TEST_SAMPLES["spanish_short"],
            language="es-ES",
            voice="es-ES-AlvaroNeural"
        )
        print()
        
        # English test
        print("Generating English sample...")
        generate_edge_tts(
            TEST_SAMPLES["english_short"],
            language="en-US",
            voice="en-US-GuyNeural"
        )
        print()
        
        print("✓ Edge-TTS samples generated in tts-comparison/")
        print()
    else:
        print("⚠️  Edge-TTS not available. Install with: pip install edge-tts")
        print()
    
    # Print Qwen3-TTS instructions
    print_instructions()
    
    # Summary
    print()
    print("=" * 60)
    print("Comparison Checklist")
    print("=" * 60)
    print()
    print("Rate each on a scale of 1-5:")
    print()
    print("                    Edge-TTS    Qwen3-TTS")
    print("  Naturalness:      [ ]         [ ]")
    print("  Pronunciation:    [ ]         [ ]")
    print("  Emotion:          [ ]         [ ]")
    print("  Clarity:          [ ]         [ ]")
    print("  Speed:            [ ]         [ ]")
    print()
    print("  Overall Winner:   [ ]         [ ]")
    print()
    print("=" * 60)

if __name__ == "__main__":
    main()
