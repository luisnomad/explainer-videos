# Qwen3-TTS Setup & Testing Guide

## Quick Summary

**Qwen3-TTS** is a brand new (5 days old) TTS solution optimized for Apple Silicon using MLX framework. It offers:
- ✅ **100% offline** (vs Edge-TTS which needs internet)
- ✅ **Optimized for M4** (40-50°C vs 80-90°C with PyTorch)
- ✅ **Native Spanish & English** support
- ✅ **Voice cloning & design** capabilities
- ✅ **Low resource usage** (2-3GB RAM for Lite, ~6GB for Pro)

Your Mac Mini M4 32GB is **perfect** for running the Pro models.

---

## Files Created

1. **[TTS_COMPARISON.md](TTS_COMPARISON.md)** - Complete analysis and comparison
2. **[test-qwen3.sh](test-qwen3.sh)** - Automated setup script
3. **[compare-tts.py](compare-tts.py)** - Side-by-side testing tool
4. This guide

---

## Quick Start (5 Minutes)

### Step 1: Run Setup Script
```bash
cd "/Volumes/SSD_Storage2TB/Users/luisnomad/Video Projects/pasapalabra"
./test-qwen3.sh
```

This will:
- Create `qwen3-test/` directory
- Clone the repository
- Set up Python environment
- Install dependencies
- Check ffmpeg

### Step 2: Download Model

**Choose ONE to start:**

**Option A: Lite Model (Faster, good for testing)**
- Visit: https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit
- Click "Download" (or use `git clone` with LFS)
- Place in: `qwen3-test/qwen3-tts-apple-silicon/models/`

**Option B: Pro Model (Best quality, recommended for final use)**
- Visit: https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit
- Click "Download"
- Place in: `qwen3-test/qwen3-tts-apple-silicon/models/`

### Step 3: Run Qwen3-TTS
```bash
cd qwen3-test/qwen3-tts-apple-silicon
source .venv/bin/activate
python main.py
```

### Step 4: Generate Test Audio

**For Spanish:**
- Select: `1` (Pro CustomVoice) or `4` (Lite CustomVoice)
- Speaker: `Vivian` (bright young female) or `Serena` (warm gentle)
- Text: "La inteligencia artificial está transformando la manera en que trabajamos y vivimos."

**For English:**
- Speaker: `Ryan` (dynamic male) or `Aiden` (sunny male)
- Text: "Artificial intelligence is transforming the way we work and live."

### Step 5: Compare with Edge-TTS

```bash
# Return to project root
cd "/Volumes/SSD_Storage2TB/Users/luisnomad/Video Projects/pasapalabra"

# Run comparison script
python compare-tts.py
```

This generates Edge-TTS samples for direct comparison.

---

## Model Download Options

### Quick Download (Recommended for Testing)

Visit HuggingFace links and click "Download":
- Lite: https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit
- Pro: https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit

### Command Line Download (Advanced)

```bash
# Install huggingface-cli
pip install huggingface_hub

# Download Lite model (~1.5GB)
huggingface-cli download mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit \
  --local-dir qwen3-test/qwen3-tts-apple-silicon/models/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit

# Or download Pro model (~3GB)
huggingface-cli download mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit \
  --local-dir qwen3-test/qwen3-tts-apple-silicon/models/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit
```

---

## Evaluation Criteria

When comparing outputs, rate each on 1-5 scale:

### Audio Quality
- [ ] **Naturalness** - Does it sound human?
- [ ] **Pronunciation** - Correct Spanish/English pronunciation?
- [ ] **Prosody** - Natural rhythm and intonation?
- [ ] **Clarity** - Clear audio, no artifacts?
- [ ] **Emotion** - Can express emotions naturally?

### Performance
- [ ] **Speed** - Generation time
- [ ] **Resource usage** - CPU temp, RAM usage
- [ ] **Reliability** - Any errors or crashes?

### Practical Factors
- [ ] **Ease of use** - How easy to generate?
- [ ] **Integration** - How easy to integrate into pipeline?
- [ ] **Offline capability** - Works without internet?

---

## Expected Results

### Qwen3-TTS Advantages
- **Better quality** - State-of-the-art model
- **Offline** - No internet needed
- **Customizable** - Voice design, emotion control
- **M4 optimized** - Runs cool and efficient

### Edge-TTS Advantages
- **Proven** - Already working in your pipeline
- **Simple** - One command to generate
- **Fast setup** - Already installed
- **Reliable** - Microsoft Azure backing

---

## Integration Path (If Qwen3-TTS Wins)

### Option 1: Separate Script
```bash
# Create new script: qwen3-generate-voiceovers.py
# Keep both engines available
```

### Option 2: Unified Script
```bash
# Modify generate-voiceovers.py
python generate-voiceovers.py ia-inteligencia --engine qwen3-tts
python generate-voiceovers.py ia-inteligencia --engine edge-tts
```

### Option 3: Hybrid Approach
- Use **Qwen3-TTS** for final production renders
- Use **Edge-TTS** for quick tests and previews
- Auto-fallback based on model availability

---

## Troubleshooting

### "Model not found"
- Ensure model folder name matches exactly
- Check path: `qwen3-test/qwen3-tts-apple-silicon/models/Qwen3-TTS-12Hz-X.XB-CustomVoice-8bit/`

### "mlx_audio not found"
```bash
cd qwen3-test/qwen3-tts-apple-silicon
source .venv/bin/activate  # Make sure venv is activated
pip install -r requirements.txt
```

### "ffmpeg not found"
```bash
brew install ffmpeg
```

### High CPU usage
- This is normal during generation
- M4 should handle it well (40-50°C)
- Use Lite model if Pro is too heavy

---

## Next Steps After Testing

### If Qwen3-TTS is Better
1. Download all needed models
2. Create integration script
3. Update CLAUDE.md documentation
4. Test with full ia-inteligencia project
5. Generate complete video

### If Edge-TTS Remains Better
1. Document findings in TTS_COMPARISON.md
2. Keep Edge-TTS as primary
3. Revisit Qwen3-TTS in 3-6 months
4. Watch for updates/improvements

### Hybrid Approach (Recommended)
1. Keep both engines installed
2. Use Qwen3-TTS for quality
3. Use Edge-TTS for speed/convenience
4. Choose per-project based on needs

---

## Resources

- **Comparison Document**: [TTS_COMPARISON.md](TTS_COMPARISON.md)
- **Qwen3-TTS Repo**: https://github.com/kapi2800/qwen3-tts-apple-silicon
- **Original Qwen3**: https://github.com/QwenLM/Qwen3-TTS
- **HuggingFace Models**: https://huggingface.co/collections/Qwen/qwen3-tts
- **Edge-TTS**: https://github.com/rany2/edge-tts

---

## Summary

Your **Mac Mini M4 32GB** is ideal for Qwen3-TTS. The MLX framework is specifically designed for Apple Silicon and will give you:
- **2-3x faster** than standard PyTorch
- **3-5x less RAM** usage
- **40-50°C** CPU temps (vs 80-90°C)
- **100% offline** operation

**Recommended**: Test both, keep both, use best tool for each job. 🎤✨

---

## Quick Commands Reference

```bash
# Setup Qwen3-TTS
./test-qwen3.sh

# Run Qwen3-TTS
cd qwen3-test/qwen3-tts-apple-silicon && source .venv/bin/activate && python main.py

# Generate Edge-TTS sample
edge-tts --voice es-ES-AlvaroNeural --text "Texto de prueba" --write-media test.mp3

# Run comparison
python compare-tts.py

# Monitor resources (in separate terminal)
htop  # or Activity Monitor
```

Ready to start testing! 🚀
