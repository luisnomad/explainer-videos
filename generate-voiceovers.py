#!/usr/bin/env python3
"""
Generate Spanish voiceovers for video projects using edge-tts.
Converts script.md sections into audio files.

Requirements:
- Python 3.9+
- edge-tts (pip install edge-tts)

Usage:
    python generate-voiceovers.py <project-name> [options]
    
Examples:
    python generate-voiceovers.py pasapalabra
    python generate-voiceovers.py pasapalabra --voice es-ES-ElviraNeural
    python generate-voiceovers.py pasapalabra --format wav
"""

import os
import re
import sys
import asyncio
import argparse
from pathlib import Path

# Configuration defaults
DEFAULT_VOICE = "es-ES-AlvaroNeural"  # Spanish male voice
DEFAULT_FORMAT = "mp3"  # Output format (mp3 or wav)

def patch_torch_for_mps():
    """Patch torch.load to use MPS device for Apple Silicon."""
    map_location = torch.device(DEVICE)
    torch_load_original = torch.load
    
    def patched_torch_load(*args, **kwargs):
        if 'map_location' not in kwargs:
            kwargs['map_location'] = map_location
        return torch_load_original(*args, **kwargs)
    
    torch.load = patched_torch_load

def parse_script(script_path):
    """
    Parse script.md and extract sections.
    
    Returns:
        List of tuples: [(section_number, title, text), ...]
    """
    with open(script_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Split by ## headers
    sections = re.split(r'\n## ', content)
    
    # Handle first section (no \n before first ##)
    if sections[0].startswith('## '):
        sections[0] = sections[0][3:]  # Remove the '## ' prefix
    
    parsed_sections = []
    for i, section in enumerate(sections, start=1):
        if not section.strip():
            continue  # Skip empty sections
            
        lines = section.strip().split('\n', 1)
        title = lines[0].strip()
        text = lines[1].strip() if len(lines) > 1 else ""
        
        if text:
            parsed_sections.append((i, title, text))
    
    return parsed_sections

def clean_markdown(text):
    """
    Remove markdown formatting symbols for TTS.
    Keeps the text readable but removes visual markup.
    
    Args:
        text: Markdown formatted text
    
    Returns:
        Plain text suitable for voice synthesis
    """
    # Remove bold/italic markers
    text = re.sub(r'\*\*\*(.+?)\*\*\*', r'\1', text)  # Bold+italic
    text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)      # Bold
    text = re.sub(r'\*(.+?)\*', r'\1', text)          # Italic
    text = re.sub(r'__(.+?)__', r'\1', text)          # Bold (underscore)
    text = re.sub(r'_(.+?)_', r'\1', text)            # Italic (underscore)
    
    # Remove links but keep text [text](url) -> text
    text = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', text)
    
    # Remove inline code markers
    text = re.sub(r'`([^`]+)`', r'\1', text)
    
    # Remove list markers (bullets and numbers)
    text = re.sub(r'^\s*[-*+]\s+', '', text, flags=re.MULTILINE)
    text = re.sub(r'^\s*\d+\.\s+', '', text, flags=re.MULTILINE)
    
    # Remove blockquote markers
    text = re.sub(r'^\s*>\s+', '', text, flags=re.MULTILINE)
    
    # Clean up extra whitespace
    text = re.sub(r'\n\s*\n', '\n\n', text)  # Multiple blank lines to double
    text = text.strip()
    
    return text

def convert_to_ssml(text):
    """
    Convert text with [en]word[/en] markers to SSML format.
    
    Markers:
    - [en]word[/en] - English pronunciation
    - [en-US]word[/en-US] - US English
    - [en-GB]word[/en-GB] - British English
    
    Args:
        text: Text with optional language markers
    
    Returns:
        SSML formatted text
    """
    # Convert [en]word[/en] to <lang xml:lang="en-US">word</lang>
    text = re.sub(r'\[en\]([^\[]+?)\[/en\]', r'<lang xml:lang="en-US">\1</lang>', text)
    
    # Convert [en-US]word[/en-US] to <lang xml:lang="en-US">word</lang>
    text = re.sub(r'\[en-US\]([^\[]+?)\[/en-US\]', r'<lang xml:lang="en-US">\1</lang>', text)
    
    # Convert [en-GB]word[/en-GB] to <lang xml:lang="en-GB">word</lang>
    text = re.sub(r'\[en-GB\]([^\[]+?)\[/en-GB\]', r'<lang xml:lang="en-GB">\1</lang>', text)
    
    # Check if text contains any SSML tags
    has_ssml = '<lang xml:lang=' in text
    
    # If we have SSML tags, wrap in <speak> tags
    if has_ssml:
        # Escape any existing XML special characters (except our lang tags)
        # This is a simple approach - edge-tts should handle it
        text = f'<speak>{text}</speak>'
    
    return text

async def generate_audio_edge_tts(text, output_path, voice):
    """
    Generate audio using edge-tts and save to file.
    Supports SSML for language mixing.
    
    Args:
        text: Text to synthesize (can include SSML)
        output_path: Path to save audio file
        voice: Voice to use (e.g., es-ES-AlvaroNeural)
    """
    import edge_tts
    
    print(f"  Generating audio... ", end='', flush=True)
    
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(str(output_path))
    
    print(f"✓ Saved {output_path.name}")
    return True

def get_audio_duration(audio_path):
    """Get duration of audio file in seconds."""
    import subprocess
    
    cmd = [
        'ffprobe',
        '-v', 'error',
        '-show_entries', 'format=duration',
        '-of', 'default=noprint_wrappers=1:nokey=1',
        str(audio_path)
    ]
    
    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    
    if result.returncode == 0:
        return float(result.stdout.strip())
    return None

async def main_async(project_name, voice, output_format):
    """Main generation process (async)."""
    print("=" * 60)
    print(f"Voiceover Generation: {project_name}")
    print("=" * 60)
    
    # Set up paths
    script_path = Path(f"public/{project_name}/script.md")
    output_dir = Path(f"public/{project_name}/voice")
    
    # Check paths
    if not script_path.exists():
        print(f"✗ Error: Script file not found: {script_path}")
        print(f"\nExpected structure:")
        print(f"  public/")
        print(f"    {project_name}/")
        print(f"      script.md      ← Your script file")
        print(f"      voice/         ← Generated audio files")
        print(f"      slides/        ← Your slide images")
        return
    
    # Create output directory
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"\nProject: {project_name}")
    print(f"Voice: {voice}")
    print(f"Format: {output_format}")
    
    # Parse script
    print(f"\nParsing script: {script_path}")
    sections = parse_script(script_path)
    print(f"✓ Found {len(sections)} sections\n")
    
    # Generate voiceovers
    durations = []
    
    for section_num, title, text in sections:
        print(f"[{section_num}/{len(sections)}] {title[:50]}...")
        
        audio_path = output_dir / f"{section_num}.{output_format}"
        
        # Clean markdown formatting before sending to TTS
        clean_text = clean_markdown(text)
        
        # Convert [en]word[/en] markers to SSML
        ssml_text = convert_to_ssml(clean_text)
        
        # Generate audio
        if await generate_audio_edge_tts(ssml_text, audio_path, voice):
            # Get duration
            duration = get_audio_duration(audio_path)
            if duration:
                durations.append(duration)
                print(f"  Duration: {duration:.2f}s")
        
        print()
    
    # Summary
    print("=" * 60)
    print("Generation Complete!")
    print("=" * 60)
    print(f"\nGenerated {len(durations)} {output_format.upper()} files in: {output_dir}")
    print(f"Total duration: {sum(durations):.2f}s ({sum(durations)/60:.1f} minutes)")
    
    # Output durations array for Remotion
    print("\nDurations for Remotion (in seconds):")
    print("const voiceDurations = [")
    for i, duration in enumerate(durations, start=1):
        print(f"  {duration:.2f},  // {i}.{output_format}")
    print("];")
    
    print("\nNext steps:")
    print("1. Update voiceDurations array in your Remotion composition")
    print("2. Test video render with actual voice files")
    print("3. Adjust timing if needed")

def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Generate Spanish voiceovers from script.md using edge-tts",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s pasapalabra
  %(prog)s pasapalabra --voice es-ES-ElviraNeural
  %(prog)s pasapalabra --format wav

Available Spanish voices:
  es-ES-AlvaroNeural    (Male, default)
  es-ES-ElviraNeural    (Female)
  es-ES-XimenaNeural    (Female)
        """
    )
    
    parser.add_argument(
        'project',
        help='Project name (folder under public/)'
    )
    parser.add_argument(
        '--voice',
        default=DEFAULT_VOICE,
        help=f'Edge-TTS voice to use (default: {DEFAULT_VOICE})'
    )
    parser.add_argument(
        '--format',
        default=DEFAULT_FORMAT,
        choices=['mp3', 'wav'],
        help=f'Output audio format (default: {DEFAULT_FORMAT})'
    )
    parser.add_argument(
        '--list-voices',
        action='store_true',
        help='List all available Spanish voices and exit'
    )
    
    args = parser.parse_args()
    
    # List voices if requested
    if args.list_voices:
        import subprocess
        print("Available Spanish (es-ES) voices:\n")
        subprocess.run(['edge-tts', '--list-voices'])
        return
    
    # Run async main
    asyncio.run(main_async(args.project, args.voice, args.format))

if __name__ == "__main__":
    main()
