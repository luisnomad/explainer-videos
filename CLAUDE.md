# Pasapalabra Video Generator

## Project Overview

This is a Remotion-based project designed to automatically generate video presentations from slides and scripts without manual coding. The project demonstrates how to turn static slides and a narrative script into a professional video presentation with voiceover and background music.

### Current Status
- **Phase**: Proof of Concept (PoC)
- **First Project**: `public/pasapalabra`
- **Future**: Can expand to multiple video projects in the `public/` folder

## Project Structure

```
public/
  pasapalabra/              # First video project (PoC)
    slides/                 # Numbered slide images
    voice/                  # Generated voice MP3s (from Chatterbox)
    script.md               # Narrative script (sections with headings)
    background.mp3          # Background music
  end_screen.png            # Shared end screen for all videos
```

## Video Generation Pipeline

### 1. Input Components
Each video project requires:
- **Slides**: Numbered image files in `slides/` folder
- **Script**: `script.md` with sections (each section starts with a heading)
- **Background Music**: `background.mp3` for ambient audio
- **End Screen**: Shared `end_screen.png` (displayed for 10 seconds)

### 2. Processing Flow
1. **Voice Generation**: Use Chatterbox to convert script sections to MP3 files
2. **Video Composition**: Remotion iterates through slides
3. **Audio Sync**: Each slide displays while corresponding voice MP3 plays
4. **Background Music**: Loops if video is longer than music duration
5. **End Screen**: 10-second display with 3-second fade to black
6. **Audio Fade**: Background music fades out with the end screen

## Remotion Skill

We utilize the Remotion skill located at:
`.claude/skills/remotion/SKILL.md`

This skill provides the necessary Remotion capabilities for video composition and rendering.

## edge-tts Voice Generation

This project uses **edge-tts** (Microsoft Azure TTS) for high-quality text-to-speech generation with native Spanish pronunciation.

**Key Features**:
- ✅ **Native Spanish pronunciation** (no English phonetics)
- ✅ **Multiple voices available** (male/female, different Spanish dialects)
- ✅ **High quality audio** (natural sounding)
- ✅ **Simple setup** (single pip install)
- ⚠️ **Requires internet connection** (uses Microsoft cloud services)

### Quick Start

```bash
# Activate the project's virtual environment
cd "/Volumes/SSD_Storage2TB/Users/luisnomad/Video Projects/pasapalabra"
source .venv/bin/activate

# Generate voiceovers
python generate-voiceovers.py pasapalabra
```

### Reproducible Setup (For New Environments)

```bash
# Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

The project includes [requirements.txt](requirements.txt) with all necessary dependencies:
The project includes [requirements.txt](requirements.txt) with all necessary dependencies:
- **edge-tts**: Microsoft Azure TTS (requires internet connection)

### Automated Voice Generation

This project includes **[generate-voiceovers.py](generate-voiceovers.py)**, a generic script that automates voice generation for any video project.

**Features**:
- Generic and reusable across multiple video projects
- Automatically parses any `public/{project}/script.md` file
- Generates voiceovers using Microsoft Edge TTS (native Spanish pronunciation)
- Saves as MP3 or WAV files
- Calculates exact durations for Remotion timing
- Outputs ready-to-use `voiceDurations` array

**Usage**:
```bash
# Basic usage (generates MP3 files with male Spanish voice)
python generate-voiceovers.py pasapalabra

# Use different voice (female)
python generate-voiceovers.py pasapalabra --voice es-ES-ElviraNeural

# Generate WAV files instead of MP3
python generate-voiceovers.py pasapalabra --format wav

# List available Spanish voices
python generate-voiceovers.py --list-voices
```

**Output**:
- Audio files: `public/{project}/voice/1.mp3` through `N.mp3` (N = number of sections)
- Console displays durations for copying into Remotion composition
- Automatic file naming matching script sections

**Requires**:
- Internet connection (edge-tts uses Microsoft cloud services)
- Virtual environment with dependencies: `pip install -r requirements.txt`

### Best Practices for Script Writing

To ensure natural-sounding voiceovers with edge-tts:

**English Words and Technical Terms**:
- **Brand names and tools**: Use phonetic spelling in Spanish
  - Claude → Clod
  - Cursor → Córsor
  - Copilot → Copáilot
  - GPT-4 → yipití-for
  - GitHub → Gítjab
  - Slack → Eslác
  - v0 → vi-zero

- **Common tech terms**: Translate to Spanish when they sound better
  - feature → funcionalidad
  - runway → liquidez
  - backlog → lista de pendientes
  - sprints → iteraciones
  - bugs → errores
  - MVPs → productos mínimos viables
  - QA → pruebas
  - workflow → flujo de trabajo

- **Keep in phonetic English**: startup/startups → startaps (commonly used term)

**Numbers**: Always write out numbers in words to avoid unnatural pauses:
- 2019 → dos mil diecinueve
- 300 → trescientos
- 5 → cinco

**Rationale**: Edge-TTS reads Spanish text with Spanish phonetics. English words pronounced with Spanish sounds can sound awkward. Using phonetic spelling helps the TTS pronounce brand names correctly, while translating common terms makes the narration flow more naturally.

### Script Optimization Guide

For comprehensive guidance on writing TTS-optimized scripts, see **[OPTIMIZE-SCRIPTS.md](OPTIMIZE-SCRIPTS.md)**.

This guide covers:
- **Core principles** for writing scripts that sound natural when spoken
- **Specific rules** for Spanish TTS (numbers, punctuation, accents)
- **Common issues** and how to fix them (unnatural pauses, awkward phrasing)
- **Before/after examples** showing optimization techniques
- **Quality checklist** to review before generating voiceovers

**Key recommendations:**
1. **Write out ALL numbers** - Convert digits to Spanish words (1.200 → mil doscientos)
2. **One idea per sentence** - Break long compound sentences (>25 words)
3. **Remove ellipsis (...)** - Replace with proper punctuation (`:`, `.`, `,`)
4. **Proper Spanish punctuation** - Always use ¿? for questions, ¡! for exclamations
5. **Correct accents** - Verify all accented vowels (á, é, í, ó, ú)

**When to optimize:**
- Before generating voiceovers for a new project
- When TTS output sounds unnatural or has awkward pauses
- When numbers or percentages are mispronounced
- When questions lack proper intonation

### Voice File Output
Generated voice MP3 files are stored in:
`public/[project-name]/voice/`

## Creating a New Video Project

### Step-by-Step Guide

#### Prerequisites
- Slides prepared as numbered image files (e.g., `01.png`, `02.png`, etc.)
- Script written in Markdown with heading-based sections
- Background music in MP3 format
- **Virtual environment activated** (see Quick Start section)

#### Steps

1. **Create Project Folder**
   ```
   public/[project-name]/
   ```

2. **Add Required Files**
   - Create `slides/` folder and add numbered slide images
   - Create `script.md` with narrative (one section per slide)
   - Add `background.mp3` for ambient music
   - Create `voice/` folder (will contain generated MP3s)

3. **Generate Voice Files**
   
   **Activate virtual environment first**:
   ```bash
   cd "/Volumes/SSD_Storage2TB/Users/luisnomad/Video Projects/pasapalabra"
   source .venv/bin/activate
   ```
   
   **Then run the automated voiceover generation**:
   ```bash
   python generate-voiceovers.py {project-name}
   ```
   
   This will automatically:
   - Parse all sections from `public/{project-name}/script.md`
   - Generate voiceovers using edge-tts (native Spanish pronunciation)
   - Save as MP3 files (1.mp3, 2.mp3, etc.) in `public/{project-name}/voice/` folder
   - Display durations for Remotion configuration
   
   **Options**:
   - Use female voice: `--voice es-ES-ElviraNeural`
   - Generate WAV files: `--format wav`
   - List voices: `--list-voices`

4. **Ask About Watermark**
   
   **Before configuring the Remotion composition, ask the user:**
   > "¿Deseas añadir un watermark a este video?"
   
   **If the answer is YES:**
   - Add the watermark code to the Slide component (see Watermark Implementation section below)
   
   **If the answer is NO:**
   - Proceed without watermark modifications

5. **Configure Remotion Composition**
   - Update composition to point to new project folder
   - Verify slide count matches script sections
   - Test background music loop and fade

6. **Render Video**
   - Run Remotion render command, saving the result in the `renders` folder
   - Output video will include:
     - All slides with synchronized voiceover
     - Looping background music
     - 10-second end screen with fade to black
     - Background music fade-out
     - Optional watermark (if requested)

### File Naming Conventions
- **Slides**: `01.png`, `02.png`, `03.png`, etc.
- **Voice**: `1.mp3`, `2.mp3`, `3.mp3`, etc. (auto-generated, matches script sections)
- **Background**: Project-specific background music in the project folder:
  - Can be named `background.mp3` for simple projects
  - Or `background-{projectname}.mp3` for clarity (e.g., `background-genai.mp3`)
- **Script**: `script.md`
- **End Screen**: `end_screen.png` (shared across all projects)

## Technical Details

### End Screen Behavior
- **Duration**: 10 seconds total
- **Fade Effect**: Last 3 seconds fade to black
- **Music Fade**: Background music fades in sync with video fade
- **Reusability**: Same end screen used for all video projects

### Background Music
- **Format**: MP3
- **Behavior**: Loops automatically using `loop` prop in Remotion Audio component
- **Volume**: Set to 0.08 (8%) to not overpower voiceover narration
- **Fade Out**: Gradual fade during last 3 seconds of video (from 8% to 0%)

### Slide Transitions
- **Fade In**: 0.5 seconds at the start of each slide
- **Fade Out**: 0.5 seconds at the end of each slide
- **Effect**: Creates smooth crossfade transitions between slides
- **Implementation**: Uses Remotion's `interpolate` for opacity animation

### Watermark Implementation

When a user requests a watermark for a video project, add the following code to the Slide component:

**Exact Implementation (based on ai-divide project):**

```tsx
// Inside the Slide component, after opacity calculation:

// Watermark position rotates through corners
const cornerIndex = (slideNumber - 1) % 4;
const watermarkPosition = {
  0: { top: -2, left: 20 },      // top-left
  1: { top: -2, right: 20 },     // top-right
  2: { bottom: 1, left: 20 },    // bottom-left
  3: { bottom: 1, right: 20 },   // bottom-right
}[cornerIndex];

// Add this div inside AbsoluteFill, after the Img component:
<div
  style={{
    position: 'absolute',
    ...watermarkPosition,
    fontSize: 16,
    fontFamily: 'system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif',
    fontWeight: 300,
    color: 'black',
    opacity: opacity * 0.9,
    zIndex: 10,
  }}
>
  @luisnomad
</div>
```

**Key features:**
- **Rotating position**: Watermark cycles through all 4 corners across slides
- **Synced fading**: Watermark fades in/out with the slide (opacity * 0.9)
- **Subtle styling**: 16px, thin weight (300), 90% relative opacity, black color
- **Proper z-index**: Appears above slide image but below Audio component

**When to apply:**
- Only add watermark if user explicitly requests it during project setup
- Always ask: "¿Deseas añadir un watermark a este video?"
- Use exact same implementation for consistency across all projects that need watermarks

### Voice Synchronization
- Each slide remains visible for the duration of its corresponding voice MP3
- Slide transitions occur automatically after voice playback completes
- Voice files generated with edge-tts use natural Spanish pronunciation (es-ES-AlvaroNeural)

### End Screen
- **Duration**: 10 seconds
- **Fade Effect**: Last 3 seconds fade to black (opacity: 1 → 0)
- **File**: Shared `end_screen.png` for all video projects

## Implementation Details

### Remotion Composition Architecture

**Design Decision: Independent Compositions Per Project**

Each video project has its own complete set of components in [src/Composition.tsx](src/Composition.tsx). This architectural choice provides:
- **Customization**: Apply different styles, transitions, and effects per project
- **Isolation**: Changes to one project don't affect others
- **Flexibility**: Different fade times, volumes, or animation patterns per video
- **Maintainability**: Clear separation of concerns, easier to debug

**Example Structure:**
```tsx
// Pasapalabra Components
- PasapalabraSlide
- PasapalabraBackgroundMusic
- PasapalabraEndScreen
- PasapalabraVideo (main composition)

// Gen-AI Components
- GenAISlide
- GenAIBackgroundMusic  
- GenAIEndScreen
- GenAIVideo (main composition)
```

### Component Structure (Per Project)

Each project composition includes:

1. **Slide Component**: Individual slides with fade in/out transitions
   - Opacity interpolation: `[0, fadeInDuration, durationInFrames - fadeOutDuration, durationInFrames] → [0, 1, 1, 0]`
   - Synchronized audio playback for each slide
   - Project-specific paths: `{project}/slides/{number}.png` and `{project}/voice/{number}.mp3`

2. **Background Music Component**: Looping background audio
   - Uses `loop` prop for automatic looping
   - Volume interpolation for fade out: `[fadeOutStart * fps, totalDuration * fps] → [0.08, 0]`
   - Plays throughout entire video duration
   - Project-specific path: `{project}/background.mp3` or `{project}/background-{project}.mp3`

3. **End Screen Component**: Final 10-second display
   - Fade to black in last 3 seconds
   - Black background behind fading image
   - Shared across all projects: `end_screen.png`

4. **Main Composition**: Sequences all elements
   - Slides arranged sequentially based on voice durations
   - Background music plays from start to finish
   - End screen appears after last slide

### Voice Duration Configuration

After generating voiceovers with `generate-voiceovers.py`, the script outputs a ready-to-use `voiceDurations` array.

**Example for Pasapalabra project:**
```typescript
export const PasapalabraVideo: React.FC = () => {
  const { fps } = useVideoConfig();
  
  const voiceDurations = useMemo(
    () => [
      26.52, // Slide 1: Los Secretos de Producción de Pasapalabra
      41.78, // Slide 2: El Ritmo de Grabación
      54.89, // Slide 3: Un Día en el Plató
      45.43, // Slide 4: El Sistema de Pagos Diarios
      47.38, // Slide 5: El Gran Premio
      73.15, // Slide 6: La Fiscalidad
      47.11, // Slide 7: ¿Dejar el Trabajo para Concursar?
      45.31, // Slide 8: Curiosidades de Producción
      63.77, // Slide 9: Conclusión
    ],
    []
  );
  // ... rest of composition
};
```

**Example for Gen-AI project:**
```typescript
export const GenAIVideo: React.FC = () => {
  const { fps } = useVideoConfig();
  
  const voiceDurations = useMemo(
    () => [
      69.38,  // Slide 1: Inteligencia Artificial Generativa
      62.42,  // Slide 2: ¿Qué es la IA Generativa?
      68.54,  // Slide 3: Generación de Imágenes
      65.71,  // Slide 4: Generación de Video
      72.02,  // Slide 5: Generación Musical
      72.43,  // Slide 6: El Factor Creatividad
      62.04,  // Slide 7: Limitaciones Actuales
      64.30,  // Slide 8: El Futuro
      60.22,  // Slide 9: Conclusión
    ],
    []
  );
  // ... rest of composition
};
```

Also register each composition in [src/Root.tsx](src/Root.tsx):

```typescript
export const RemotionRoot: React.FC = () => {
  // Pasapalabra: 445.34 seconds (slides) + 10 seconds (end screen) = 455.34 seconds
  // At 30 fps = 13,660 frames
  const pasapalabraDurationInFrames = 13660;

  // Gen-AI: 597.07 seconds (slides) + 10 seconds (end screen) = 607.07 seconds
  // At 30 fps = 18,212 frames
  const genAIDurationInFrames = 18212;

  return (
    <>
      <Composition
        id="Pasapalabra"
        component={PasapalabraVideo}
        durationInFrames={pasapalabraDurationInFrames}
        fps={30}
        width={1920}
        height={1080}
      />
      <Composition
        id="GenAI"
        component={GenAIVideo}
        durationInFrames={genAIDurationInFrames}
        fps={30}
        width={1920}
        height={1080}
      />
    </>
  );
};
```

## Future Expansion

### Adding New Video Projects

This project is designed to scale with independent compositions:

1. **Create project folder structure** in `public/`:
   ```
   public/
     new-project/
       slides/          # Numbered slide images (1.png, 2.png, etc.)
       voice/           # Generated voice files (created by script)
       script.md        # Narrative script with ## sections
       background.mp3   # Background music
   ```

2. **Generate voiceovers**:
   ```bash
   python generate-voiceovers.py new-project
   ```

3. **Create dedicated components** in [src/Composition.tsx](src/Composition.tsx):
   - `NewProjectSlide`
   - `NewProjectBackgroundMusic`
   - `NewProjectEndScreen`
   - `NewProjectVideo` (main composition)

4. **Register composition** in [src/Root.tsx](src/Root.tsx):
   ```typescript
   <Composition
     id="NewProject"
     component={NewProjectVideo}
     durationInFrames={calculatedFrames}
     fps={30}
     width={1920}
     height={1080}
   />
   ```

### Benefits of Independent Compositions

- **Style customization**: Each project can have unique transitions, effects, and timing
- **Volume control**: Adjust background music volume independently per project
- **Animation flexibility**: Different fade durations, slide transitions, or effects
- **Isolation**: Changes or bugs in one project don't affect others
- **Parallel development**: Multiple people can work on different projects simultaneously

## Benefits

- **No Manual Coding**: Create videos by organizing files
- **Consistent Quality**: Standardized structure ensures uniform output
- **Scalable**: Easy to add new video projects
- **Automated**: Minimal manual intervention required
- **Professional**: High-quality output with music and voiceover

## Next Steps

### Current Status (2 Projects Implemented)

✅ **Pasapalabra Project Complete**
- 9 voice files generated with edge-tts
- Independent composition with custom components
- Background music: `pasapalabra/background.mp3`
- Total duration: ~7.6 minutes (13,660 frames at 30fps)

✅ **Gen-AI Project Complete**
- 9 voice files generated with edge-tts
- Independent composition with custom components
- Background music: `gen-ai/background-genai.mp3`
- Total duration: ~10 minutes (18,212 frames at 30fps)

### Production Workflow

1. **Preview in Remotion Studio**:
   ```bash
   npm run dev
   ```
   Then select the composition you want to preview

2. **Render video** (once timings are confirmed):
   ```bash
   npm run build
   npx remotion render <composition-id> output.mp4
   ```
   Example:
   ```bash
   npx remotion render GenAI gen-ai-video.mp4
   npx remotion render Pasapalabra pasapalabra-video.mp4
   ```

3. **Iterate and refine** based on preview results

## Additional Documentation

- **[OPTIMIZE-SCRIPTS.md](OPTIMIZE-SCRIPTS.md)** - Comprehensive guide for writing TTS-optimized scripts (numbers, punctuation, sentence structure)
- **[generate-voiceovers.py](generate-voiceovers.py)** - Generic voice generation script (works with any project)
- **[requirements.txt](requirements.txt)** - Project dependencies (edge-tts)
- **[chatterbox-install-issues.md](chatterbox-install-issues.md)** - Archived: Why we switched from Chatterbox to edge-tts

## Technology Stack

- **Video Generation**: Remotion (React-based)
- **Voice Synthesis**: edge-tts (Microsoft Azure, native Spanish pronunciation)
- **Audio Format**: MP3 (can also generate WAV)
- **Script Format**: Markdown with heading-based sections
- **Python**: 3.9+ (tested with 3.14 on macOS)
