# Chatterbox TTS Installation Summary

## Project Goal
Generate Spanish voiceovers from [public/pasapalabra/script.md](public/pasapalabra/script.md) (9 sections → 1.wav through 9.wav) for a Remotion video project. User specifically wants local/offline TTS solution.

## Environment
- **Hardware**: Apple Silicon Mac (M-series)
- **OS**: macOS Sequoia
- **Python**: 3.11.14 (required for Chatterbox)
- **Location**: `/Volumes/SSD_Storage2TB/Users/luisnomad/Video Projects/pasapalabra/chatterbox`

## Progress ✅

1. **Repository Setup**: Cloned Chatterbox-TTS-Server from GitHub
2. **Python Environment**: Created venv with Python 3.11 at `chatterbox/venv/`
3. **VS Code Issue Fixed**: Excluded chatterbox directory from Pylance analysis (was causing 140% CPU crashes)
4. **MPS Configuration**: Modified [chatterbox/config.yaml](chatterbox/config.yaml) to use `device: mps` for Apple Silicon GPU acceleration
5. **PyTorch Installation**: Successfully installed PyTorch 2.5.1, torchaudio 2.5.1, torchvision 0.20.1
6. **Build Tools**: Installed cmake 4.2.3, protobuf 33.4, protobuf@21 21.12 via Homebrew
7. **Dependencies Installed** (~50 packages): fastapi, uvicorn, librosa, safetensors, soundfile, pydub, audiotsm, praat-parselmouth, python-multipart, requests, aiofiles, PyYAML, watchdog, unidecode, inflect, tqdm, scipy, transformers, gradio, onnxruntime, numpy 1.26.4, and many more

## Critical Blocker ❌

**Unresolvable Protobuf Version Conflict**:
- The `s3tokenizer` module (part of Chatterbox) requires `onnx` package
- `onnx>=1.16.0` requires `protobuf>=4.25` (in 2026)
- Other Chatterbox dependencies (`descript-audiotools`) explicitly require `protobuf<3.20`
- This creates an impossible dependency constraint

**Server Status**: Cannot start - fails with `ModuleNotFoundError: No module named 'onnx'` when importing s3tokenizer

## Issues Encountered During Installation

1. **VS Code Performance**: Pylance analyzer caused 140% CPU usage when analyzing ML dependencies
   - **Solution**: Added `"python.analysis.exclude": ["**/chatterbox/**"]` to `.vscode/settings.json`

2. **Python Version Confusion**: venv initially created with Python 3.14 instead of required 3.11
   - **Solution**: Recreated venv using explicit path `/opt/homebrew/bin/python3.11`

3. **CMake Compatibility**: CMake 4.2.3 incompatible with onnx build requirements (needs CMAKE<3.5 compatibility)
   - **Attempted**: Set `CMAKE_POLICY_VERSION_MINIMUM=3.5` environment variable
   - **Result**: Still failed to compile onnx from source

4. **Protobuf Compiler Missing**: onnx compilation required protoc
   - **Solution**: Installed protobuf 33.4 and protobuf@21 21.12 via Homebrew

5. **Numpy Version Conflicts**: Different packages required numpy 1.25.2 vs 1.26.4
   - **Solution**: Settled on numpy 1.26.4 (required by scipy)

6. **Dependency Resolver Timeout**: pip dependency resolver taking excessive time
   - **Solution**: Used `--no-deps` flag and manually installed transitive dependencies

7. **PyYAML Import Failure**: PyYAML installed but import failing
   - **Solution**: Uninstalled and reinstalled PyYAML

8. **Missing Transitive Dependencies**: ~40 packages not automatically installed (lazy_loader, annotated_doc, httpcore, h11, sniffio, anyio, etc.)
   - **Solution**: Manually identified and installed each missing dependency through repeated server.py startup attempts

9. **Final Blocker - Onnx/Protobuf Conflict**: Unresolvable version constraint
   - `s3tokenizer` → requires `onnx` 
   - `onnx>=1.16.0` → requires `protobuf>=4.25`
   - `descript-audiotools` → requires `protobuf<3.20`
   - **No solution found**: This is a fundamental incompatibility in Chatterbox's 2026 dependency tree

## Alternative Solutions to Consider

1. **edge-tts**: Microsoft Edge TTS
   - ✅ Excellent Spanish voices (Jorge, Monica)
   - ❌ Requires internet connection
   - Command: `edge-tts --voice es-ES-AlvaroNeural --text "..." --write-media output.mp3`

2. **Improved macOS say**: Native macOS TTS with quality enhancements
   - ✅ Completely offline
   - ✅ Spanish voices available (Jorge, Monica, Paulina)
   - ⚠️ Quality lower than Chatterbox
   - Command: `say -v Jorge "..." --output-file=output.aiff && ffmpeg -i output.aiff output.mp3`

3. **Docker Approach**: Run Chatterbox in Docker container
   - ✅ Isolates dependency conflicts
   - ⚠️ Requires Docker Desktop for Mac
   - ⚠️ May have performance overhead

4. **Location Change**: Move installation from external SSD to Desktop
   - User suggested this might resolve macOS security issues with compilation
   - Worth trying if pursuing Chatterbox further

## Files Modified

- [.vscode/settings.json](.vscode/settings.json): ~~Added Python analysis exclusions for chatterbox directory~~ Cleaned up (no longer needed)
- ~~[chatterbox/config.yaml](chatterbox/config.yaml)~~ Removed (failed installation cleaned up)
- [CLAUDE.md](CLAUDE.md): Contains Chatterbox installation documentation (archived for reference)

**Note**: The failed chatterbox-v2 installation directory has been removed (1.6GB freed). We're now using the working installation from the youtube_radio project.

## Installation Commands for Reference

```bash
# Create Python 3.11 venv
cd chatterbox
/opt/homebrew/bin/python3.11 -m venv venv
source venv/bin/activate

# Install PyTorch with specific versions
pip install torch==2.5.1 torchaudio==2.5.1 torchvision==0.20.1

# Install Chatterbox (without dependencies to avoid conflicts)
pip install --no-deps git+https://github.com/devnen/chatterbox-v2.git@master

# Install core dependencies
pip install fastapi 'uvicorn[standard]' librosa safetensors soundfile pydub \
  audiotsm praat-parselmouth python-multipart requests aiofiles PyYAML \
  watchdog unidecode inflect tqdm scipy transformers gradio onnxruntime

# Install additional dependencies without resolver
pip install --no-deps huggingface-hub regex accelerate descript-audiotools \
  gradio-client safehttpx resemble-perth s3tokenizer

# Install transitive dependencies
pip install annotated-doc groovy pillow websockets httpcore h11 sniffio anyio

# Install onnx (THIS IS WHERE IT FAILS)
pip install 'onnx>=1.15.0' --only-binary :all:
# Error: Requires protobuf>=4.25, conflicts with descript-audiotools
```

## ✅ SOLUTION FOUND!

**We found a working Chatterbox installation** in another project:
- Location: `/Volumes/SSD_Storage2TB/Users/luisnomad/Projects/automation/youtube_radio/n8n_env`
- Python: 3.9.6
- PyTorch: 2.6.0
- Chatterbox: Original version from Resemble AI (not chatterbox-v2)
- Key advantage: **No dependency conflicts!** (protobuf 6.31.1 + onnx 1.18.0 work together)

### Implementation

Created reproducible setup for this project:

1. **[CHATTERBOX_SETUP.md](CHATTERBOX_SETUP.md)**: Complete installation guide with:
   - Python 3.9 virtual environment setup
   - Working dependencies list
   - MPS (Apple Silicon GPU) configuration
   - Usage examples and troubleshooting

2. **[chatterbox-requirements.txt](chatterbox-requirements.txt)**: Frozen requirements from working installation (59 packages)

3. **[generate-voiceovers.py](generate-voiceovers.py)**: Automated script that:
   - Parses [public/pasapalabra/script.md](public/pasapalabra/script.md)
   - Generates 9 voiceover WAV files (1.wav through 9.wav)
   - Calculates durations for Remotion composition
   - Outputs ready-to-use `voiceDurations` array

### Next Steps

1. **Quick start** (use existing installation):
   ```bash
   cd "/Volumes/SSD_Storage2TB/Users/luisnomad/Video Projects/pasapalabra"
   source "/Volumes/SSD_Storage2TB/Users/luisnomad/Projects/automation/youtube_radio/n8n_env/bin/activate"
   python generate-voiceovers.py
   ```

2. **For reproducible setup** (new computer/environment):
   ```bash
   python3.9 -m venv chatterbox_env
   source chatterbox_env/bin/activate
   pip install -r chatterbox-requirements.txt
   python generate-voiceovers.py
   ```

3. Update `voiceDurations` array in Remotion composition with actual values
4. Test video render with generated voice files
