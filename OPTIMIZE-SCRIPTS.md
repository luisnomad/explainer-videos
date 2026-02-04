# Script Optimization Guide for TTS

This guide provides best practices for writing and optimizing scripts for Text-to-Speech (TTS) engines, specifically edge-tts with Spanish voices.

---

## Core Principles

### 1. Write for the Ear, Not the Eye

TTS engines read text literally. What looks good on screen may sound awkward when spoken.

**Bad (visual):**
```
Ganó 1.816.000€ (43% → Hacienda)... ¡increíble!
```

**Good (spoken):**
```
Ganó un millón ochocientos dieciséis mil euros. Hacienda se llevó el cuarenta y tres por ciento. ¡Increíble!
```

### 2. One Idea Per Sentence

Long compound sentences with multiple clauses confuse TTS pacing.

**Bad:**
```
Los concursantes viajan a Madrid, pernoctan en hoteles, pasan largas jornadas
en el plató, y deben estudiar muchas horas cada día.
```

**Good:**
```
Los concursantes viajan a Madrid. Pernoctan en hoteles. Pasan largas jornadas
en el plató. Y deben estudiar muchas horas cada día.
```

### 3. Numbers Always Written Out

TTS engines struggle with numbers, causing unnatural pauses and rhythm issues.

---

## Specific Rules for Spanish Scripts

### Rule 1: Write Out All Numbers

| ❌ Don't | ✅ Do |
|---------|-------|
| 1.200 euros | mil doscientos euros |
| 2-3 días | dos o tres días |
| 2025 | dos mil veinticinco |
| 19% | diecinueve por ciento |
| 43,5% | cuarenta y tres coma cinco por ciento |

**Large numbers:** Simplify when possible
- 1.816.000 euros → "un millón ochocientos dieciséis mil euros" OR "casi dos millones de euros"
- 345.040 euros → "trescientos cuarenta y cinco mil euros" OR "unos trescientos cincuenta mil euros"

### Rule 2: Remove or Replace Ellipsis (...)

Ellipsis causes awkward pauses in TTS.

| ❌ Don't | ✅ Do |
|---------|-------|
| y lo más importante... el premio | y lo más importante: el premio |
| Prepárate... ¡te sorprenderá! | Prepárate. ¡Te sorprenderá! |
| son 3 días... aunque a veces 4 | son tres días, aunque a veces cuatro |

**Alternatives to ellipsis:**
- Use `:` (colon) for dramatic pause before important info
- Use `.` (period) for a clean break
- Use `,` (comma) for a short natural pause
- Remove entirely if not needed

### Rule 3: Break Long Compound Sentences

**Identify long sentences:**
- More than 20-25 words
- Multiple commas (3+)
- Multiple clauses with "y", "pero", "aunque", "porque"

**How to break them:**

**Before:**
```
Los concursantes deben viajar a Madrid desde sus ciudades de origen, pernoctar
en hoteles, y pasar largas jornadas en los estudios de Atresmedia en San
Sebastián de los Reyes.
```

**After:**
```
Los concursantes deben viajar a Madrid desde sus ciudades de origen. Pernoctan
en hoteles. Y pasan largas jornadas en los estudios de Atresmedia en San
Sebastián de los Reyes.
```

### Rule 4: Punctuate for Natural Pauses

Use punctuation to guide TTS pacing:

- **Period (.)**: Full stop, new thought
- **Comma (,)**: Brief pause, same thought
- **Colon (:)**: Introduce explanation or list
- **Question marks (¿?)**: ALWAYS use both in Spanish
- **Exclamation (¡!)**: ALWAYS use both in Spanish

**Avoid:**
- Em-dash (—) - TTS may ignore or pause awkwardly
- Parentheses (text) - Can confuse TTS rhythm
- Semicolon (;) - Use period instead

### Rule 5: Question Intonation

Always use opening ¿ and closing ? for questions.

✅ **Good:**
```
¿Alguna vez te has preguntado qué hay detrás de Pasapalabra?
```

❌ **Bad:**
```
Alguna vez te has preguntado qué hay detrás de Pasapalabra?
```

### Rule 6: Accents and Diacritics

Ensure all Spanish accents are correct. TTS uses them for pronunciation.

**Common words:**
- más (more) vs mas (but)
- sí (yes) vs si (if)
- él (he) vs el (the)
- tú (you) vs tu (your)

### Rule 7: English Words in Spanish Text

When English words appear in Spanish text, use phonetic Spanish spelling when a translation would sound unnatural or forced. If a natural translation exists, use it, otherwise use the phonetic Spanish spelling.

| ❌ English Spelling | ✅ Phonetic Spanish |
|--------------------|---------------------|
| GitHub | Gítjab |
| workflow | flujo de trabajo (translate) |
| feature | funcionalidad (translate) |
| startups | startaps |

Some examples of words that shouldn't be translated:
- Claude → Cláude
- ChatGPT → ChatGPT
- Perplexity → Perpléxity

**When to translate vs. phoneticize:**
- **Brand names/proper nouns:** Use phonetic Spanish (Claude → Cláude)
- **Common tech terms:** Translate if natural Spanish exists (feature → funcionalidad)
- **Well-known borrowed words:** Use phonetic Spanish (startup → startap)


### Rule 8: Add Natural Breathing Pauses

TTS engines need explicit punctuation to create natural pauses. Long sentences without commas sound breathless and robotic.

**The goal is natural-sounding speech, not choppy disconnected sentences.**

| ❌ Breathless | ✅ Natural with Commas |
|--------------|-------------------|
| Incluso los medios tradicionales tienen líneas editoriales clarísimas que sesgan su cobertura hacia una corriente política concreta. | Incluso los medios tradicionales tienen líneas editoriales clarísimas, que sesgan su cobertura hacia una corriente política concreta. |
| Es importante que entiendas que la desinformación no es un fenómeno nuevo sino algo que siempre ha existido. | Es importante que entiendas que la desinformación no es un fenómeno nuevo, sino algo que siempre ha existido. |
| Las redes sociales no funcionan con dinero funcionan con atención. | Las redes sociales no funcionan con dinero, funcionan con atención. |

**Key strategy:** 
- **Use commas (,)** to add natural breathing pauses within sentences
- **Only use periods (.)** when you genuinely want to end a thought and start a new one
- Read it out loud: where would you naturally pause to breathe? Add a comma there
- Avoid breaking sentences into fragments - maintain natural flow

**Common places to add commas:**
- Before conjunctions in compound sentences: "X, y Y" / "X, pero Y" / "X, porque Y"
- After introductory phrases: "Ante este panorama, ¿qué puedes hacer?"
- To separate items in a list: "inmigración, política, salud, seguridad"
- Around clarifying phrases: "La desinformación, que siempre ha existido, ahora es más visible"

---

## Automated Script Optimization Process

### Step 1: Parse Script

The `generate-voiceovers.py` script already parses `script.md` by sections (## headers).

Each section becomes one audio file.

### Step 2: Clean Markdown

The script removes visual formatting:
- Bold markers (\*\*text\*\*)
- Italic markers (\*text\*)
- Links ([text](url))
- List markers (-, 1.)
- Code markers (\`code\`)

### Step 3: Manual Optimization Checklist

Before generating voiceovers, review your script:

- [ ] All numbers written out in words
- [ ] No ellipsis (...) remain
- [ ] Sentences are 20-25 words or less
- [ ] Questions use ¿ and ?
- [ ] Exclamations use ¡ and !
- [ ] All accents correct (á, é, í, ó, ú)
- [ ] English words converted to phonetic Spanish or translated
- [ ] No em-dashes or parentheses
- [ ] Commas used for natural pauses

### Step 4: Test Generation

Generate 1-2 sections and listen:

```bash
python generate-voiceovers.py <project> --sections 1,2
```

Listen for:
- Unnatural pauses
- Numbers read awkwardly
- Questions lacking intonation
- Mispronounced words

### Step 5: Iterate

If issues found:
1. Identify problematic text in script.md
2. Apply optimization rules
3. Regenerate affected sections
4. Test again

---

## Future Automation: Script Optimizer Tool

### Concept

Create `optimize-script.py` to automatically apply optimization rules:

```bash
# Create optimized version without overwriting original
python optimize-script.py public/pasapalabra/script.md --output script-optimized.md
```

### What it would do:

1. **Convert numbers to words**
   - Regex pattern: `\d+` → Spanish number words
   - Handle percentages: `\d+%` → "X por ciento"
   - Handle ranges: `\d+-\d+` → "X o Y" / "entre X y Y"

2. **Remove ellipsis**
   - Replace `...` with `:` or `.` based on context

3. **Flag long sentences**
   - Report sentences >25 words
   - Suggest break points (before "y", "pero", "aunque")

4. **Validate Spanish punctuation**
   - Check all questions have ¿ and ?
   - Check all exclamations have ¡ and !

5. **Check accent marks**
   - Flag common words missing accents
   - Verify UTF-8 encoding

### Implementation Priority

**Phase 1 (Manual):**
- Follow this guide manually
- Use SCRIPT-OPTIMIZATION-SUGGESTIONS.md for specific project

**Phase 2 (Semi-automated):**
- Create number conversion helper
- Create sentence length analyzer

**Phase 3 (Fully automated):**
- Complete script optimizer tool
- Integrate into voice generation pipeline

---

## Voice Selection Guidelines

Different voices handle content differently. Test multiple voices:

### Available Spanish Voices (edge-tts)

1. **es-ES-AlvaroNeural** (Male - Neutral Castilian)
   - Best for: General content, professional narration
   - Tone: Neutral, clear

2. **es-ES-ElviraNeural** (Female - Neutral Castilian)
   - Best for: Alternative to male voice
   - Tone: Warm, professional

3. **es-ES-XimenaNeural** (Female - News/Professional)
   - Best for: Documentary-style, informative content
   - Tone: Authoritative, news-anchor style

### Testing Voices

```bash
# Generate test samples with different voices
python test-spanish-voices.py

# Or use specific voice for full project
python generate-voiceovers.py <project> --voice es-ES-ElviraNeural
```

Listen for:
- Question intonation quality
- Number pronunciation accuracy
- Natural pacing and rhythm
- Accent handling

---

## Examples: Before & After

### Example 1: Numbers

**Before:**
```
El premio era de 1.816.000 euros, y Hacienda se quedó con el 43%.
```

**After:**
```
El premio era de un millón ochocientos dieciséis mil euros. Y Hacienda se quedó
con el cuarenta y tres por ciento.
```

### Example 2: Long Sentence

**Before:**
```
Los concursantes viajan a Madrid, pernoctan en hoteles, pasan largas jornadas
en el plató, estudian muchas horas al día, y deben compatibilizar todo esto
con sus trabajos.
```

**After:**
```
Los concursantes viajan a Madrid. Pernoctan en hoteles. Pasan largas jornadas
en el plató. Estudian muchas horas al día. Y deben compatibilizar todo esto
con sus trabajos.
```

### Example 3: Ellipsis

**Before:**
```
Y ahora viene lo importante... el dinero. Hacienda se lleva... ¡casi la mitad!
```

**After:**
```
Y ahora viene lo importante: el dinero. Hacienda se lleva casi la mitad.
```

### Example 4: Mixed Issues

**Before:**
```
En 2025, el salario mínimo es de 1.184€... mientras que los concursantes ganan
1.200€ por programa, lo cual es un 1,35% más.
```

**After:**
```
En dos mil veinticinco, el salario mínimo es de mil ciento ochenta y cuatro euros.
Mientras que los concursantes ganan mil doscientos euros por programa. Lo cual es
un uno coma treinta y cinco por ciento más.
```

---

## Quality Checklist

Before finalizing your script, verify:

### Structure
- [ ] Each section has clear ## header
- [ ] Sections are logical units (2-3 minutes each)
- [ ] Flow is natural and conversational

### Formatting
- [ ] All numbers written in words
- [ ] No ellipsis (...) remain
- [ ] No em-dashes (—)
- [ ] No parentheses for asides

### Spanish Rules
- [ ] Questions use ¿ and ?
- [ ] Exclamations use ¡ and !
- [ ] All accents correct (á, é, í, ó, ú)
- [ ] English words phoneticized or translated

### Sentences
- [ ] Most sentences under 25 words
- [ ] One main idea per sentence
- [ ] Natural pause points (commas, periods)

### TTS Testing
- [ ] Generated 1-2 test sections
- [ ] Listened for issues
- [ ] Fixed any awkward pronunciation
- [ ] Tested with chosen voice

---

## Quick Reference

### Number Conversion

| Number | Spanish Words |
|--------|---------------|
| 1-10 | uno, dos, tres, cuatro, cinco, seis, siete, ocho, nueve, diez |
| 11-15 | once, doce, trece, catorce, quince |
| 16-19 | dieciséis, diecisiete, dieciocho, diecinueve |
| 20-29 | veinte, veintiuno, veintidós... veintinueve |
| 30-90 | treinta, cuarenta, cincuenta, sesenta, setenta, ochenta, noventa |
| 100 | cien (before noun), ciento (before number) |
| 200-900 | doscientos, trescientos, cuatrocientos, quinientos, seiscientos, setecientos, ochocientos, novecientos |
| 1.000 | mil |
| 1.000.000 | un millón |

### Percentage Phrases

- 19% → diecinueve por ciento
- 43,5% → cuarenta y tres coma cinco por ciento
- entre 43% y 47% → entre el cuarenta y tres y el cuarenta y siete por ciento

### Time Expressions

- 2-3 días → dos o tres días
- 10 minutos → diez minutos
- 3 programas → tres programas
- 2025 → dos mil veinticinco

---

## Troubleshooting Common Issues

### TTS pauses randomly
**Likely cause:** Long sentence or unclear punctuation
**Fix:** Break into shorter sentences with clear periods

### Numbers sound awkward
**Likely cause:** Numbers not written out
**Fix:** Convert all numbers to Spanish words

### Questions sound flat
**Likely cause:** Missing opening ¿
**Fix:** Ensure all questions use ¿ and ?

### Words mispronounced
**Likely cause:** Missing accents or English spelling
**Fix:** Add correct accents (á, é, í, ó, ú) or phoneticize English words

### Voice sounds rushed
**Likely cause:** Too many clauses in one sentence
**Fix:** Break into multiple sentences with periods

### Unnatural emphasis
**Likely cause:** Ellipsis or em-dash
**Fix:** Replace with colon, comma, or period

---

## Summary

**Three Golden Rules:**
1. **Write out all numbers** - No exceptions
2. **One idea per sentence** - Keep it simple
3. **Remove ellipsis** - Use proper punctuation

**Follow these rules and your TTS quality will improve dramatically!**
