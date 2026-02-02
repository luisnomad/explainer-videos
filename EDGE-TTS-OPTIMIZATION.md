# Optimizing edge-tts for Spanish Content

## Decision: Stick with edge-tts ✅

**Reasons:**
- ⚡ Fast generation (2-3s per section)
- 🎯 Good enough quality for production
- 🔧 Simple workflow
- 📦 Small file sizes

**Rejected: Chatterbox**
- ❌ Too slow (34s vs 26s per section)
- ❌ Still has pronunciation issues (H pronounced like English)
- ❌ Not worth the complexity

---

## Available Spanish Voices (Tested)

I've generated test samples with these voices:

### ✅ Working Voices

1. **es-ES-AlvaroNeural** (Male - Neutral Castilian) ← Current default
   - File: `voice-test-es_ES_AlvaroNeural.mp3`
   - Best for: Professional, neutral narration

2. **es-ES-ElviraNeural** (Female - Neutral Castilian)
   - File: `voice-test-es_ES_ElviraNeural.mp3`
   - Best for: Alternative female voice

3. **es-ES-XimenaNeural** (Female - News/Professional)
   - File: `voice-test-es_ES_XimenaNeural.mp3`
   - Best for: Documentary-style content

**Listen to all three and choose your favorite:**
```bash
afplay voice-test-es_ES_AlvaroNeural.mp3
afplay voice-test-es_ES_ElviraNeural.mp3
afplay voice-test-es_ES_XimenaNeural.mp3
```

---

## Addressing Your Reported Issues

### Issue 1: Random Unnatural Pauses

**Possible causes:**
- Markdown formatting confusing the TTS
- Long sentences without natural breaks
- Punctuation issues

**Solutions:**

#### A. Break long sentences in script.md
Instead of:
```markdown
La producción es fascinante y los datos son sorprendentes y todo esto sucede detrás de cámaras sin que nadie lo sepa.
```

Use:
```markdown
La producción es fascinante. Los datos son sorprendentes. Todo esto sucede detrás de cámaras, sin que nadie lo sepa.
```

#### B. Add natural pause markers
Use commas for short pauses:
```markdown
En este vídeo, vamos a desvelar los secretos.
```

#### C. Clean markdown better
The script already removes bold/italic markers, but we could improve it.

---

### Issue 2: Questions Not Read Correctly

**Problem:** Spanish questions (¿?) might not get proper intonation.

**Solution:** Use SSML prosody tags

The `generate-voiceovers.py` script already supports SSML. You can mark questions explicitly:

In your `script.md`, wrap questions:
```markdown
[question]¿Alguna vez te has preguntado qué hay detrás de Pasapalabra?[/question]
```

Then update the SSML conversion to handle this:
```python
# In generate-voiceovers.py, add to convert_to_ssml():
text = re.sub(
    r'\[question\]([^\[]+?)\[/question\]',
    r'<prosody pitch="+10%">\1</prosody>',
    text
)
```

**Or simpler:** Just ensure every question starts with ¿ and ends with ? properly.

---

### Issue 3: Accent Handling Issues

**Problem:** Accented vowels (á, é, í, ó, ú) might not be pronounced correctly.

**Solutions:**

#### A. Verify script.md encoding
Ensure the file is UTF-8 encoded:
```bash
file -I public/pasapalabra/script.md
```

Should show: `text/plain; charset=utf-8`

#### B. Test with different voices
Some voices might handle accents better than others. Try:
- es-ES-ElviraNeural
- es-ES-XimenaNeural

#### C. Use SSML phoneme hints (advanced)
For specific words that are mispronounced, you can add phonetic hints.

---

## Recommended Workflow

### 1. Choose Best Voice
Listen to the 3 test samples and pick one:
```bash
# Use your chosen voice
python generate-voiceovers.py pasapalabra --voice es-ES-ElviraNeural
```

### 2. Script Optimization
Review your `script.md` and:
- ✅ Break very long sentences
- ✅ Add commas for natural pauses
- ✅ Verify all accents are correct (á, é, í, ó, ú)
- ✅ Ensure questions start with ¿ and end with ?

### 3. Test & Iterate
Generate a few sections and listen:
```bash
python generate-voiceovers.py pasapalabra
```

If issues persist in specific sections, tweak those sections in `script.md`.

---

## Script Writing Best Practices (Reminder)

From your CLAUDE.md, these are already good practices:

### English words → Phonetic Spanish
- Claude → Clod
- Cursor → Córsor
- GitHub → Gítjab

### Numbers → Written out
- 2019 → dos mil diecinueve
- 300 → trescientos

### Technical terms → Translate when possible
- feature → funcionalidad
- bugs → errores
- workflow → flujo de trabajo

---

## Quick Test Commands

### Test single section with different voice:
```bash
# Create a test section
echo "## Test
¿Te has preguntado alguna vez cómo funciona? Es fascinante. Hoy vamos a descubrir los secretos más importantes." > test-script.md

# Test different voices (create mini comparison)
edge-tts --voice es-ES-AlvaroNeural --text "¿Te has preguntado alguna vez cómo funciona?" --write-media test-alvaro.mp3
edge-tts --voice es-ES-ElviraNeural --text "¿Te has preguntado alguna vez cómo funciona?" --write-media test-elvira.mp3
edge-tts --voice es-ES-XimenaNeural --text "¿Te has preguntado alguna vez cómo funciona?" --write-media test-ximena.mp3
```

---

## Next Steps

1. **Listen to voice samples** and choose your preferred voice
2. **Review `public/pasapalabra/script.md`** for any obvious issues
3. **Generate all voiceovers** with chosen voice:
   ```bash
   source .venv/bin/activate
   python generate-voiceovers.py pasapalabra --voice <chosen-voice>
   ```
4. **Listen to results** and note any problematic sections
5. **Tweak specific sections** in script.md if needed
6. **Regenerate only affected sections** (or all if needed)

---

## Final Recommendation

**Use edge-tts with es-ES-AlvaroNeural** (or your chosen voice)

This gives you:
- ✅ Fast workflow
- ✅ Good quality (with script optimization)
- ✅ Simple setup
- ✅ Multiple voice options

The issues you mentioned can likely be minimized with:
1. Better script formatting
2. Testing different voices
3. Minor text adjustments

**This is the pragmatic choice** - don't let perfect be the enemy of good!
