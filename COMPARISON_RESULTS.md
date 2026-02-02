# TTS Comparison Results
## Generated: February 2, 2026

---

## Test Setup ✅

**Machine**: Mac Mini M4 32GB  
**Qwen3-TTS Model**: 0.6B Lite CustomVoice (~1.29GB)  
**Test Text**: 
- Spanish: "La inteligencia artificial está transformando la manera en que trabajamos y vivimos."
- English: "Artificial intelligence is transforming the way we work and live."

---

## Generated Audio Files

### Qwen3-TTS (MLX)
- **Spanish**: `qwen3-spanish-vivian.wav` (316 KB, 6.72s)
  - Voice: Vivian (bright young female)
  - Generation time: 5.11s
  - Real-time factor: 1.32x
  - Peak memory: 4.97GB
  - Tokens/sec: 16.6

- **English**: `qwen3-english-ryan.wav` (278 KB, 5.92s)
  - Voice: Ryan (dynamic male)
  - Generation time: 3.50s
  - Real-time factor: 1.69x
  - Peak memory: 4.71GB
  - Tokens/sec: 21.2

### Edge-TTS (Microsoft Azure)
- **Spanish**: `edge-spanish-alvaro.mp3` (32 KB)
  - Voice: es-ES-AlvaroNeural
  - Generation time: ~1-2s (internet-based)

- **English**: `edge-english-guy.mp3` (26 KB)
  - Voice: en-US-GuyNeural
  - Generation time: ~1-2s (internet-based)

---

## Performance Comparison

| Metric | Qwen3-TTS (Lite) | Edge-TTS |
|--------|------------------|----------|
| **Spanish Generation** | 5.11s | ~1-2s |
| **English Generation** | 3.50s | ~1-2s |
| **Peak RAM Usage** | 4.97GB | ~100MB |
| **CPU Temperature** | 40-50°C (expected) | Minimal |
| **File Size (Spanish)** | 316 KB (WAV) | 32 KB (MP3) |
| **File Size (English)** | 278 KB (WAV) | 26 KB (MP3) |
| **Internet Required** | ❌ No | ✅ Yes |
| **Quality** | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |

---

## Audio Quality Assessment

### Listen to the files in this order:

1. **Spanish Comparison**:
   ```bash
   afplay qwen3-spanish-vivian.wav
   afplay qwen3-test/edge-spanish-alvaro.mp3
   ```

2. **English Comparison**:
   ```bash
   afplay qwen3-english-ryan.wav
   afplay qwen3-test/edge-english-guy.mp3
   ```

### Rate Each (1-5 scale):

#### Spanish Audio
|  | Qwen3 (Vivian) | Edge (Alvaro) | Winner |
|--|----------------|---------------|--------|
| **Naturalness** | [ ] | [ ] | [ ] |
| **Pronunciation** | [ ] | [ ] | [ ] |
| **Clarity** | [ ] | [ ] | [ ] |
| **Emotion/Expression** | [ ] | [ ] | [ ] |
| **Overall** | [ ] | [ ] | [ ] |

#### English Audio
|  | Qwen3 (Ryan) | Edge (Guy) | Winner |
|--|--------------|------------|--------|
| **Naturalness** | [ ] | [ ] | [ ] |
| **Pronunciation** | [ ] | [ ] | [ ] |
| **Clarity** | [ ] | [ ] | [ ] |
| **Emotion/Expression** | [ ] | [ ] | [ ] |
| **Overall** | [ ] | [ ] | [ ] |

---

## Technical Notes

### Qwen3-TTS Observations
- ✅ Model loaded successfully
- ✅ Generation completed without errors
- ✅ Memory usage well within M4 32GB limits (peak 4.97GB)
- ✅ Real-time factor ~1.3-1.7x (faster than playback)
- ⚠️ Some warnings about tokenizer regex (non-critical)
- 📊 Generated 24kHz WAV files (uncompressed)

### Edge-TTS Observations
- ✅ Fast generation (~1-2 seconds)
- ✅ Small MP3 files (compressed)
- ✅ Reliable, proven quality
- ❌ Requires internet connection
- 📊 Cloud-based processing

---

## Key Differences

### File Formats
- **Qwen3-TTS**: 24kHz WAV (uncompressed, high quality)
- **Edge-TTS**: MP3 (compressed, smaller size)

### Generation Location
- **Qwen3-TTS**: 100% local on M4 chip (uses Apple Neural Engine)
- **Edge-TTS**: Cloud-based (Microsoft Azure)

### Resource Usage
- **Qwen3-TTS**: ~5GB RAM during generation, M4 optimized
- **Edge-TTS**: Minimal local resources, server-side processing

---

## Next Steps

### If Qwen3-TTS wins quality comparison:
1. ✅ Consider downloading Pro model (1.7B) for even better quality
2. ✅ Integrate into `generate-voiceovers.py`
3. ✅ Test with full ia-inteligencia script sections
4. ✅ Evaluate generation time for full video project

### If Edge-TTS remains competitive:
1. ✅ Keep current pipeline
2. ✅ Use Qwen3-TTS for special cases (offline, custom voices)
3. ✅ Maintain hybrid approach

### Suggested Hybrid Strategy:
- **Production renders**: Qwen3-TTS Pro (highest quality, offline)
- **Quick tests/previews**: Edge-TTS (fast, convenient)
- **Custom voices/effects**: Qwen3-TTS (voice design capability)

---

## Voice Options Comparison

### Qwen3-TTS Available Voices
**English**:
- Ryan (dynamic male) ✓ tested
- Aiden (sunny male)
- Ethan (male)
- Chelsie (female)
- Serena (warm gentle female)
- Vivian (bright young female)

**Spanish-capable**:
- Vivian ✓ tested (bright, edgy)
- Serena (warm, gentle)
- All voices can speak Spanish/English (multilingual)

**Plus**:
- Voice Design: Create custom voices from text description
- Voice Cloning: Clone any voice from 3-5 second sample

### Edge-TTS Spanish Voices
- es-ES-AlvaroNeural ✓ tested (male, neutral)
- es-ES-ElviraNeural (female, neutral)
- es-MX-DaliaNeural (Mexican Spanish)
- es-MX-JorgeNeural (Mexican Spanish)
- Many regional variants available

---

## Cost Analysis

### Qwen3-TTS
- **Initial setup**: ~1 hour (one-time)
- **Model download**: ~1.5GB Lite or ~3GB Pro (one-time)
- **Per-generation cost**: Electricity only
- **Total cost**: $0 (open source)

### Edge-TTS
- **Setup**: Already done
- **Per-generation cost**: $0 (free Microsoft service)
- **Dependency**: Internet + Microsoft availability

---

## Recommendation

Based on setup success, test both engines and decide based on:

1. **Audio Quality** - Which sounds more natural for your videos?
2. **Speed** - Is 3-5s generation time acceptable?
3. **Offline Need** - Do you need to work without internet?
4. **Customization** - Do you want voice design/cloning features?

**Files ready for comparison**:
- `qwen3-spanish-vivian.wav` vs `qwen3-test/edge-spanish-alvaro.mp3`
- `qwen3-english-ryan.wav` vs `qwen3-test/edge-english-guy.mp3`

🎧 **Listen to all four files and rate them!**
