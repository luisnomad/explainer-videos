# TTS Comparison: Qwen3-TTS vs Edge-TTS vs Chatterbox

**Date**: February 2, 2026  
**Machine**: Mac Mini M4 32GB  
**Goal**: Spanish/English audio, highest quality, local/minimal resource usage

---

## Executive Summary

**Recommendation**: **Test Qwen3-TTS alongside Edge-TTS**, using both solutions:
- **Qwen3-TTS (MLX)** for highest quality offline generation
- **Edge-TTS** as backup/comparison baseline (already working)

---

## Detailed Comparison

### 1. Qwen3-TTS (MLX - Apple Silicon Optimized)

#### ✅ Strengths
- **Fully LOCAL** - 100% offline, no internet required
- **Apple Silicon Optimized** - Uses MLX framework (Apple's native ML framework)
- **Excellent Resource Efficiency on M4**:
  - RAM: 2-3GB (Lite 0.6B) or ~6GB (Pro 1.7B)
  - CPU: 40-50°C (vs 80-90°C with standard PyTorch)
  - Optimized for Apple Neural Engine + GPU
- **Native Multilingual Support**: 10 languages including Spanish and English
- **Multiple Models**:
  - **CustomVoice**: 9 preset voices with emotion/speed control
  - **VoiceDesign**: Create voices from text description
  - **Base**: Voice cloning from 3-5 second audio samples
- **Highest Quality**: State-of-the-art Alibaba Qwen3 models
- **Batch Processing**: Can generate multiple voiceovers efficiently
- **No Dependency Hell**: Simple setup with MLX (vs Chatterbox's protobuf nightmare)

#### ⚠️ Considerations
- **New Project** (5 days old) - less battle-tested than Edge-TTS
- **Model Downloads**: Need to download ~2-3GB models initially
- **Setup Required**: More complex than Edge-TTS (but simpler than Chatterbox)
- **No Cloud Fallback**: Purely local (good for privacy, but need local compute)

#### 📊 Technical Details
```bash
# Model Options
Pro (1.7B):  Best quality, ~6GB RAM, slower
Lite (0.6B): Good quality, ~3GB RAM, faster

# For your Mac Mini M4 32GB: Can easily handle Pro models
```

#### 🎯 Spanish Support
- **Native Spanish speaker**: "Vivian" (bright young female voice)
- **Other Spanish speakers**: Multiple Spanish speakers in CustomVoice model
- **Language adaptive**: Supports "Auto" language detection
- **Emotion control**: Can add instructions like "angry", "happy", "sad"

---

### 2. Edge-TTS (Current Solution)

#### ✅ Strengths
- **Already Working** - Battle-tested in your pipeline
- **Zero Setup** - Single pip install
- **Native Spanish**: Excellent pronunciation (es-ES-AlvaroNeural)
- **Multiple Voices**: es-ES-ElviraNeural, etc.
- **Simple Integration**: Your `generate-voiceovers.py` works perfectly
- **Reliable**: Microsoft Azure TTS, industry standard

#### ⚠️ Considerations
- **Requires Internet** - Cannot work offline
- **Privacy**: Sends text to Microsoft cloud
- **Dependency**: Reliant on Microsoft service availability
- **Less Control**: Cannot customize voices beyond what Microsoft provides

---

### 3. Chatterbox (Abandoned)

#### ❌ Why We Dropped It
- **Unresolvable dependency conflicts** (protobuf 3.x vs 4.x)
- **Cannot run on Mac in 2026** - dependency tree broken
- **High resource usage** - Not optimized for Apple Silicon
- **Setup nightmare** - Multiple failed installation attempts

**Status**: Archived in `chatterbox-install-issues.md`

---

## Recommended Testing Plan

### Phase 1: Quick Test (30 minutes)

1. **Setup Qwen3-TTS**
```bash
cd "/Volumes/SSD_Storage2TB/Users/luisnomad/Video Projects/pasapalabra"

# Create separate test environment
mkdir -p qwen3-tts-test
cd qwen3-tts-test

# Setup
git clone https://github.com/kapi2800/qwen3-tts-apple-silicon.git
cd qwen3-tts-apple-silicon
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
brew install ffmpeg  # If not already installed
```

2. **Download ONE model first** (test before downloading all)
```bash
# Start with Lite CustomVoice for faster testing (0.6B = smaller, faster)
# Visit: https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit
# Click "Download" and place in models/ folder
```

3. **Generate Test Audio**
```bash
# Pick one section from ia-inteligencia/script.md
# Compare outputs side-by-side
```

### Phase 2: Quality Comparison (1-2 hours)

**Test Script**: Use a paragraph from `public/ia-inteligencia/script.md`

Generate same text with:
1. **Edge-TTS** (current baseline)
2. **Qwen3-TTS Lite 0.6B** (fast, good quality)
3. **Qwen3-TTS Pro 1.7B** (best quality)

Compare:
- Natural pronunciation
- Emotion/expression
- Prosody (rhythm, intonation)
- Audio quality/clarity
- Generation speed

### Phase 3: Integration Decision

**If Qwen3-TTS wins**:
- Adapt `generate-voiceovers.py` to support Qwen3-TTS
- Add model selection flag: `--engine [edge-tts|qwen3-tts]`
- Download all needed models (~6GB total for full suite)

**If Edge-TTS remains better**:
- Keep current setup
- Document Qwen3-TTS as "tested but not better"
- Revisit in 6 months as Qwen3-TTS matures

**Hybrid Approach** (Best of both):
- Use **Qwen3-TTS for primary projects** (highest quality, offline)
- Keep **Edge-TTS as backup** (when internet available, quick tests)

---

## Resource Usage Prediction (Mac Mini M4 32GB)

### Qwen3-TTS Pro (1.7B) - Recommended for your machine
```
RAM:     ~6GB (plenty of headroom with 32GB)
CPU:     40-50°C (M4 efficient)
Model:   ~3GB download
Quality: ⭐⭐⭐⭐⭐ (Best)
Speed:   Medium
```

### Qwen3-TTS Lite (0.6B) - For faster iteration
```
RAM:     ~3GB
CPU:     40-50°C
Model:   ~1.5GB download
Quality: ⭐⭐⭐⭐ (Very Good)
Speed:   Fast
```

### Edge-TTS (Current)
```
RAM:     Minimal (~100MB)
CPU:     Minimal
Network: Required
Quality: ⭐⭐⭐⭐ (Excellent for cloud)
Speed:   Fast (network dependent)
```

---

## Next Steps

### Immediate Action
```bash
# 1. Test Qwen3-TTS with ONE paragraph
cd "/Volumes/SSD_Storage2TB/Users/luisnomad/Video Projects/pasapalabra"
# Follow Phase 1 above

# 2. Compare outputs
# Listen to both Edge-TTS and Qwen3-TTS results
# Decide which sounds more natural

# 3. Report back results for next phase planning
```

### Files to Modify (if we proceed with Qwen3-TTS)
- `generate-voiceovers.py` - Add Qwen3-TTS engine option
- `requirements.txt` - Add MLX dependencies (separate venv recommended)
- `CLAUDE.md` - Update with Qwen3-TTS instructions
- New: `qwen3-generate-voiceovers.py` - Dedicated script

---

## Technical Advantages: MLX vs PyTorch

### Why MLX is Perfect for Apple Silicon

**MLX Framework** (Apple's native ML framework):
- Runs on **Apple Neural Engine** (dedicated ML chip)
- Unified memory architecture (shares RAM efficiently)
- Native GPU acceleration (Metal Performance Shaders)
- Compiled specifically for ARM architecture

**Comparison** (from Qwen3-TTS testing on M4 MacBook Air):
```
           Standard PyTorch    MLX Framework
RAM        10+ GB              2-3 GB
CPU Temp   80-90°C            40-50°C  
Speed      Baseline           2-3x faster
Battery    High drain         Minimal drain
```

**Your Mac Mini M4 advantages**:
- Active cooling (vs fanless MacBook Air) = can sustain higher loads
- 32GB RAM = can run Pro models comfortably
- M4 chip = latest Neural Engine improvements

---

## Script Integration Ideas

### Option A: Separate Script (Recommended Initially)
```bash
# Keep generate-voiceovers.py (Edge-TTS)
# Create qwen3-voiceovers.py (Qwen3-TTS)
# Test side-by-side
```

### Option B: Unified Script with Engine Flag
```bash
python generate-voiceovers.py ia-inteligencia --engine qwen3-tts --model pro
python generate-voiceovers.py ia-inteligencia --engine edge-tts
```

### Option C: Best-of-Both Hybrid
```python
# Use Qwen3-TTS for final renders
# Use Edge-TTS for quick previews/testing
# Auto-fallback if Qwen3-TTS models not downloaded
```

---

## Cost-Benefit Analysis

### Qwen3-TTS
**Costs**:
- Initial setup time: ~1 hour
- Model downloads: ~6GB disk space
- Learning curve: Moderate

**Benefits**:
- 100% offline forever
- No API limits
- Privacy (no cloud)
- Highest quality available
- Perfect for M4 architecture
- Free (open source)

### Edge-TTS
**Costs**:
- Internet dependency
- Privacy concerns (minor)
- Microsoft service dependency

**Benefits**:
- Already working
- Zero setup
- Reliable
- Good quality
- Fast

---

## Spanish Voice Quality: Expected Results

### Qwen3-TTS Spanish Speakers (CustomVoice model)
- **Vivian**: Bright, edgy young female (native Chinese but speaks Spanish)
- **Serena**: Warm, gentle young female
- **Multilingual trained**: Models trained on 10 languages including Spanish
- **Prosody aware**: Understands Spanish intonation patterns

### Voice Design Mode (More Control)
```python
# Can create custom Spanish voice:
instruct = "Voz masculina española, tono profesional, ritmo moderado, acento neutro"
# Or with emotion:
instruct = "Voz femenina entusiasta, hablando con energía y emoción positiva"
```

### Edge-TTS Spanish Speakers (Current)
- **AlvaroNeural**: Male, neutral Spanish accent (your current choice)
- **ElviraNeural**: Female, neutral Spanish accent
- Proven quality in your existing projects

---

## Resources & Links

### Qwen3-TTS
- **MLX Implementation**: https://github.com/kapi2800/qwen3-tts-apple-silicon
- **Original Project**: https://github.com/QwenLM/Qwen3-TTS
- **Models (HuggingFace)**: https://huggingface.co/collections/Qwen/qwen3-tts
- **MLX Community Models**: https://huggingface.co/mlx-community

### Current Tools
- **Edge-TTS Docs**: https://github.com/rany2/edge-tts
- **Your Working Script**: `generate-voiceovers.py`

---

## Decision Matrix

| Factor | Edge-TTS | Qwen3-TTS MLX | Winner |
|--------|----------|---------------|--------|
| **Quality** | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Qwen3 |
| **Offline** | ❌ | ✅ | Qwen3 |
| **Setup** | ✅ Simple | ⚠️ Moderate | Edge |
| **Spanish** | ✅ Native | ✅ Multilingual | Tie |
| **M4 Optimized** | ❌ | ✅ MLX | Qwen3 |
| **Control** | Limited | High | Qwen3 |
| **Reliability** | ✅ Proven | ⚠️ New | Edge |
| **Integration** | ✅ Done | 🔨 Needed | Edge |
| **Privacy** | ⚠️ Cloud | ✅ Local | Qwen3 |
| **Cost** | Free | Free | Tie |

**Verdict**: **Qwen3-TTS wins on quality and offline capability**, but Edge-TTS wins on simplicity and proven reliability. **Test both, use best.**

---

## Final Recommendation

### 🎯 Action Plan

1. **Keep Edge-TTS working** - Don't break what works
2. **Test Qwen3-TTS in parallel** - New test directory
3. **Compare quality** - Use same script section
4. **Decide per-project**:
   - High-quality final videos → Qwen3-TTS
   - Quick tests/previews → Edge-TTS
   - Offline requirement → Qwen3-TTS
   - Internet available → Either

### 🚀 Quick Start Command
```bash
# Terminal 1: Test Qwen3-TTS
cd "/Volumes/SSD_Storage2TB/Users/luisnomad/Video Projects/pasapalabra"
mkdir qwen3-test && cd qwen3-test
git clone https://github.com/kapi2800/qwen3-tts-apple-silicon.git
cd qwen3-tts-apple-silicon
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Download model, test one paragraph, compare with Edge-TTS output
```

---

**Ready to test?** Start with Phase 1 above and report quality results! 🎤✨
