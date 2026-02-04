---
description: Create a new video project following the updated pipeline (slides + script + voiceover)
---

# Create New Video Project Workflow

This workflow guides the creation of a new video project using the Remotion + edge-tts pipeline.

## 1. Setup Project Structure

1.  **Ask for Project Name**: If not already provided, ask the user for the `PROJECT_NAME` (kebab-case preferred, e.g., `awesome-video`).
2.  **Create Directories**:
    Run the following command (replace `${PROJECT_NAME}` with the actual name):
    ```bash
    mkdir -p public/${PROJECT_NAME}/slides public/${PROJECT_NAME}/voice
    ```
3.  **Create Script Template**:
    Create a file `public/${PROJECT_NAME}/script.md` with some placeholder content to get the user started:
    ```markdown
    # Slide 1 Title
    Welcome to the first slide. This is the narration script.

    # Slide 2 Title
    This is the second slide.
    ```

## 2. User Content Ingestion

1.  **Instructions**: specific instructions to the user:
    "Please populate the project files:
    1.  **Slides**: Put PNG images (`01.png`, `02.png`, etc.) in `public/${PROJECT_NAME}/slides/`.
    2.  **Script**: Edit `public/${PROJECT_NAME}/script.md` with your actual script. Ensure headers correspond to slides.
    3.  **Music**: Add a `background.mp3` to `public/${PROJECT_NAME}/`.
    
    **Type 'ready' when you have added these files.**"
2.  **Wait**: Stop and wait for user confirmation.

## 3. Optimize Script

1.  **Read Rules**: Read `OPTIMIZE-SCRIPTS.md` to understand the optimization rules (numbers to text, remove ellipses, etc.).
2.  **Backup**: Rename the current script to preserve it:
    ```bash
    cp public/${PROJECT_NAME}/script.md public/${PROJECT_NAME}/script.original.md
    ```
3.  **Optimize**:
    *   Read `public/${PROJECT_NAME}/script.original.md`.
    *   Rewrite the content applying the optimization rules (write out numbers, fix punctuation, shorten sentences).
    *   **CRITICAL**: Check for "breathless" sentences (Rule 8). Add commas for natural breathing pauses. DO NOT break sentences into fragments with periods - maintain natural flow.
    *   Save the optimized content to `public/${PROJECT_NAME}/script.md`.
    *   *Self-Correction*: Ensure you keep the exact same number of sections and headers.

## 4. Generate Voiceovers

1.  **Run Generator**:
    Note: edge-tts is already installed in the Python virtual environment (.venv in the root folder)
    Execute the Python script to generate voiceovers and calculate durations:
    ```bash
    python generate-voiceovers.py ${PROJECT_NAME}
    ```
    // turbo
2.  **Capture Durations**:
    Look at the output of the command. It will list the duration of each voice segment. Copy these durations; you will need them for the React code.
    *Example output to look for:*
    ```
    Duration: 5.4s
    Duration: 12.1s
    ...
    ```

## 5. Configuration & Code

1.  **Watermark Check**: Unless the user says otherwise, we'll add a watermark.
    *   You will use a Slide component that includes the watermark code (see `CLAUDE.md` "Watermark Implementation").

2.  **Modify `src/Composition.tsx`**:
    *   Read `src/Composition.tsx`.
    *   Create a new set of components for this project (PascalCase the project name, e.g., `AwesomeVideo`).
        *   `const ${ProjectName}Slide: React.FC<{...}> = ...`
        *   `const ${ProjectName}Video: React.FC = () => { ... }`
    *   Inside `${ProjectName}Video`, define `voiceDurations` using the values captured in Step 3.
    *   Ensure file paths point to the correct `public/${PROJECT_NAME}/...` locations.

3.  **Modify `src/Root.tsx`**:
    *   Read `src/Root.tsx`.
    *   Calculate `totalDurationInFrames`:
        *   Sum of all voice durations (in seconds).
        *   Add 10 seconds (for end screen).
        *   Multiply by 30 (FPS) to get frames.
    *   Add a new `<Composition />` entry:
        ```tsx
        <Composition
          id="${ProjectName}"
          component={${ProjectName}Video}
          durationInFrames={1234} // Your calculated frames
          fps={30}
          width={1920}
          height={1080}
        />
        ```

## 6. Verification

1.  **Dev Server**:
    Instruct the user to run:
    ```bash
    npm run dev
    ```
2.  **Review**: Ask the user to check the video in the Remotion preview and confirm if adjustments are needed.