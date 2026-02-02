# Voice Model Comparison & Decision Log

**Date:** February 2, 2026
**Hardware:** Mac Mini M4 (32GB RAM)
**Target Language:** Spanish (Castilian) & English
**Objective:** Find the most natural-sounding local or cloud voice model for video production.

---

## 🏆 Final Decision: Edge-TTS

We have decided to stick with **Edge-TTS** (powered by Microsoft Azure Cognitive Services) as the production voice engine.

**Why?**
*   **Superior Quality:** It provides the most natural prosody, intonation, and native accent handling out of the box.
*   **Reliability:** It just works. No dependency hell, no hardware compatibility issues.
*   **Speed:** Generates long scripts in seconds.
*   **Multilingual:** Handles mixed English/Spanish text seamlessly without heavy configuration.

---

## 🧪 Models Tested

We performed an in-depth comparison of three primary contenders. Here is the summary of our findings:

### 1. Edge-TTS (Winner)
*   **Type:** Cloud-based (Reverse-engineered API)
*   **Pros:**
    *   State-of-the-art neural voice quality (Microsoft standard).
    *   Perfect Castilian Spanish accent (`es-ES-AlvaroNeural`, `es-ES-ElviraNeural`).
    *   Zero local hardware load.
*   **Cons:**
    *   Requires internet connection.
    *   Occasional unnatural pauses (mitigated by script punctuation optimization).

### 2. Kokoro-82M (v1.0)
*   **Type:** Local Open-Weights (82M parameters)
*   **Findings:**
    *   **Installation:** Easy setup in Python 3.10 clean environment.
    *   **English:** Excellent quality, near-human.
    *   **Spanish:** Disappointing. Sounded robotic and flat compared to Edge-TTS. The "phonemization" for Spanish seems less mature than for English.
*   **Verdict:** Discarded due to poor Spanish naturalness.

### 3. Chatterbox v2 (Resemble AI)
*   **Type:** Local Neural TTS
*   **Findings:**
    *   **Installation:** Extremely difficult on Mac Silicon (M-series).
        *   Required patching `torch` to handle MPS (Metal Performance Shaders) issues.
        *   Standard "pip install" downloads an English-only tokenizer, breaking Spanish pronunciation.
    *   **Performance:**
        *   **MPS Error:** Hit a hard `65,536 channel` limit on Apple GPU, forcing us to fall back to CPU.
        *   **Speed:** Very slow on CPU (~1-2 mins per section).
    *   **Quality:** even with the "Multilingual" model and Castilian settings (`language_id="es"`, `cfg_weight=0.0`), the result did not surpass the crispness and flow of Edge-TTS.
*   **Verdict:** Discarded due to complexity, slowness, and lack of significant quality upside over the baseline.

---

## 📝 Best Practices Moving Forward

To get the best out of **Edge-TTS**, we will focus on **Script Optimization**:

1.  **Punctuation:** Use commas `,` strategically to control breathing and pacing.
2.  **Phonetics:** For English words inside Spanish text, use the `<lang xml:lang="en-US">` SSML tags if necessary (though our current scripts handle this well).
3.  **Consistency:** Stick to `es-ES-AlvaroNeural` for the host voice to maintain brand identity.
