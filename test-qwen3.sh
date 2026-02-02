#!/bin/bash

# Qwen3-TTS Quick Test Script for Mac Mini M4
# This script sets up and tests Qwen3-TTS alongside Edge-TTS

set -e  # Exit on error

PROJECT_ROOT="/Volumes/SSD_Storage2TB/Users/luisnomad/Video Projects/pasapalabra"
TEST_DIR="$PROJECT_ROOT/qwen3-test"

echo "=========================================="
echo "Qwen3-TTS Test Setup for Mac Mini M4"
echo "=========================================="
echo ""

# Step 1: Create test directory
echo "Step 1: Creating test directory..."
mkdir -p "$TEST_DIR"
cd "$TEST_DIR"
echo "✓ Test directory created: $TEST_DIR"
echo ""

# Step 2: Clone repository
if [ ! -d "qwen3-tts-apple-silicon" ]; then
    echo "Step 2: Cloning Qwen3-TTS repository..."
    git clone https://github.com/kapi2800/qwen3-tts-apple-silicon.git
    echo "✓ Repository cloned"
else
    echo "Step 2: Repository already exists, skipping..."
fi
echo ""

# Step 3: Setup Python environment
cd qwen3-tts-apple-silicon
if [ ! -d ".venv" ]; then
    echo "Step 3: Creating Python virtual environment..."
    python3 -m venv .venv
    echo "✓ Virtual environment created"
else
    echo "Step 3: Virtual environment already exists, skipping..."
fi
echo ""

# Step 4: Activate and install dependencies
echo "Step 4: Installing dependencies..."
source .venv/bin/activate
pip install -q --upgrade pip
pip install -r requirements.txt
echo "✓ Dependencies installed"
echo ""

# Step 5: Check ffmpeg
echo "Step 5: Checking ffmpeg installation..."
if command -v ffmpeg &> /dev/null; then
    echo "✓ ffmpeg is installed: $(ffmpeg -version | head -n 1)"
else
    echo "⚠️  ffmpeg not found. Installing via Homebrew..."
    brew install ffmpeg
    echo "✓ ffmpeg installed"
fi
echo ""

# Step 6: Create test audio directory
echo "Step 6: Creating output directory..."
mkdir -p test-outputs
echo "✓ Output directory created: test-outputs/"
echo ""

# Step 7: Download instructions
echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
echo "Next Steps:"
echo ""
echo "1. Download a model from HuggingFace:"
echo "   Lite (Faster, 0.6B): https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit"
echo "   Pro (Best, 1.7B):    https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit"
echo ""
echo "2. Click 'Download' on HuggingFace, place the folder in:"
echo "   $TEST_DIR/qwen3-tts-apple-silicon/models/"
echo ""
echo "3. Run Qwen3-TTS:"
echo "   cd $TEST_DIR/qwen3-tts-apple-silicon"
echo "   source .venv/bin/activate"
echo "   python main.py"
echo ""
echo "4. Test with this Spanish text:"
echo "   'La inteligencia artificial está transformando la manera en que trabajamos y vivimos.'"
echo ""
echo "5. Compare with Edge-TTS:"
echo "   cd $PROJECT_ROOT"
echo "   source .venv/bin/activate"
echo "   edge-tts --voice es-ES-AlvaroNeural --text 'La inteligencia artificial está transformando la manera en que trabajamos y vivimos.' --write-media test-edge-tts.mp3"
echo ""
echo "=========================================="
echo "Environment Details:"
echo "=========================================="
echo "Python: $(python3 --version)"
echo "Test Directory: $TEST_DIR"
echo "Virtual Environment: $TEST_DIR/qwen3-tts-apple-silicon/.venv"
echo ""
echo "Ready to test! 🎤"
