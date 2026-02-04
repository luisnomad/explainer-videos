#!/usr/bin/env python3
"""
Generate YouTube chapters from voice durations and script headers.

Usage:
    python generate-youtube-chapters.py <project_name>

Example:
    python generate-youtube-chapters.py desinformacion

Output:
    Creates public/<project>/youtube-chapters.txt with formatted timestamps
"""

import sys
import re
from pathlib import Path


def format_timestamp(seconds: float) -> str:
    """Convert seconds to YouTube timestamp format (MM:SS or HH:MM:SS)."""
    total_seconds = int(seconds)
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    secs = total_seconds % 60
    
    if hours > 0:
        return f"{hours}:{minutes:02d}:{secs:02d}"
    else:
        return f"{minutes}:{secs:02d}"


def extract_chapter_title(header: str) -> str:
    """
    Extract clean chapter title from markdown header.
    
    Examples:
        "## **1. INTRODUCCIÓN: VIVIMOS EN LA ERA DE LA DESINFORMACIÓN**"
        -> "Introducción: vivimos en la era de la desinformación"
        
        "## Los Secretos de Producción de Pasapalabra"
        -> "Los secretos de producción de Pasapalabra"
    """
    # Remove ## prefix
    title = re.sub(r'^##\s+', '', header)
    
    # Remove markdown bold formatting if present
    title = re.sub(r'^\*\*', '', title)
    title = re.sub(r'\*\*$', '', title)
    title = title.strip()
    
    # Remove leading number and dot (e.g., "1. ")
    title = re.sub(r'^\d+\.\s*', '', title)
    
    # Known acronyms that should stay uppercase
    acronyms = {'IA', 'TTS', 'CTR', 'SEO', 'API', 'URL', 'BOTS'}
    
    # Known proper nouns that should stay capitalized
    proper_nouns = {'Pasapalabra', 'YouTube', 'Hacienda', 'Madrid', 'WhatsApp', 
                    'ChatGPT', 'Claude', 'Perplexity', 'Google'}
    
    # Convert to lowercase first
    words = title.split()
    formatted_words = []
    
    for i, word in enumerate(words):
        word_upper = word.upper()
        
        # First word is always capitalized
        if i == 0:
            formatted_words.append(word.capitalize())
        # Keep known acronyms uppercase
        elif word_upper in acronyms:
            formatted_words.append(word_upper)
        # Keep proper nouns capitalized
        elif word in proper_nouns:
            formatted_words.append(word)
        # Everything else lowercase
        else:
            formatted_words.append(word.lower())
    
    return ' '.join(formatted_words)



def get_voice_durations_from_composition(project: str) -> list[float]:
    """
    Extract voice durations from Composition.tsx.
    Looks for the voiceDurations array in the project's Video component.
    """
    composition_file = Path("src/Composition.tsx")
    
    if not composition_file.exists():
        raise FileNotFoundError(f"Composition file not found: {composition_file}")
    
    with open(composition_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find the project's Video component (e.g., DesinformacionVideo, PasapalabraVideo)
    project_pascal = ''.join(word.capitalize() for word in project.split('-'))
    
    # Find the component section first
    component_pattern = rf'export const {project_pascal}Video.*?(?=export const|\Z)'
    component_match = re.search(component_pattern, content, re.DOTALL)
    
    if not component_match:
        raise ValueError(f"Could not find {project_pascal}Video component in Composition.tsx")
    
    component_content = component_match.group(0)
    
    # Look for voiceDurations - use simpler two-step approach
    # Step 1: Find the line with const voiceDurations
    if 'const voiceDurations' not in component_content:
        raise ValueError(f"Could not find voiceDurations for {project_pascal}Video in Composition.tsx")
    
    # Step 2: Extract the array content
    # Match from "const voiceDurations" to the first closing bracket with a comma after it
    pattern = r'const voiceDurations[^[]*\[(.*?)\]'
    match = re.search(pattern, component_content, re.DOTALL)
    
    if not match:
        raise ValueError(f"Could not parse voiceDurations array for {project_pascal}Video")
    
    durations_text = match.group(1)
    
    # Extract numbers (ignore comments)
    durations = []
    for line in durations_text.split('\n'):
        # Match pattern like "52.06,  // Slide 1"
        num_match = re.search(r'([\d.]+)', line)
        if num_match:
            durations.append(float(num_match.group(1)))
    
    return durations


def parse_script_headers(script_path: Path) -> list[str]:
    """Extract chapter headers from script.md."""
    with open(script_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find all markdown headers (## **...** OR ## ...)
    # Try bold format first (## **...**)
    headers = re.findall(r'^##\s+\*\*.*?\*\*', content, re.MULTILINE)
    
    # If no bold headers found, try regular format (## ...)
    if not headers:
        headers = re.findall(r'^##\s+.+$', content, re.MULTILINE)
    
    return headers


def generate_youtube_chapters(project: str) -> str:
    """Generate YouTube chapters text."""
    project_dir = Path("public") / project
    script_path = project_dir / "script.md"
    
    if not script_path.exists():
        raise FileNotFoundError(f"Script not found: {script_path}")
    
    # Get durations and headers
    durations = get_voice_durations_from_composition(project)
    headers = parse_script_headers(script_path)
    
    if len(durations) != len(headers):
        print(f"Warning: {len(durations)} durations but {len(headers)} headers")
        # Use the minimum to avoid index errors
        count = min(len(durations), len(headers))
        durations = durations[:count]
        headers = headers[:count]
    
    # Generate chapters
    chapters = []
    current_time = 0.0
    
    for i, (duration, header) in enumerate(zip(durations, headers)):
        timestamp = format_timestamp(current_time)
        title = extract_chapter_title(header)
        chapters.append(f"{timestamp} {title}")
        current_time += duration
    
    return '\n'.join(chapters)


def main():
    if len(sys.argv) != 2:
        print("Usage: python generate-youtube-chapters.py <project_name>")
        print("Example: python generate-youtube-chapters.py desinformacion")
        sys.exit(1)
    
    project = sys.argv[1]
    project_dir = Path("public") / project
    
    if not project_dir.exists():
        print(f"Error: Project directory not found: {project_dir}")
        sys.exit(1)
    
    print(f"Generating YouTube chapters for: {project}")
    print("=" * 60)
    
    try:
        chapters_text = generate_youtube_chapters(project)
        
        # Save to file
        output_file = project_dir / "youtube-chapters.txt"
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(chapters_text)
        
        print(f"\n✓ Saved to: {output_file}")
        print("\nYouTube Chapters:")
        print("-" * 60)
        print(chapters_text)
        print("-" * 60)
        print("\n📋 Copy the above text and paste it into your YouTube video description!")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
