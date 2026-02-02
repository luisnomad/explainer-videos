#!/bin/bash

# Get durations of all voice MP3 files

VOICE_DIR="public/pasapalabra/voice"

echo "Voice file durations:"
echo ""

for i in {1..9}; do
  file="$VOICE_DIR/$i.mp3"
  if [ -f "$file" ]; then
    duration=$(ffprobe -i "$file" -show_entries format=duration -v quiet -of csv="p=0")
    duration_rounded=$(printf "%.0f" "$duration")
    echo "Slide $i: $duration_rounded seconds"
  fi
done

echo ""
echo "Background music duration:"
bgmusic="public/pasapalabra/background.mp3"
if [ -f "$bgmusic" ]; then
  bg_duration=$(ffprobe -i "$bgmusic" -show_entries format=duration -v quiet -of csv="p=0")
  bg_duration_rounded=$(printf "%.0f" "$bg_duration")
  echo "Background: $bg_duration_rounded seconds"
else
  echo "Background music file not found"
fi
