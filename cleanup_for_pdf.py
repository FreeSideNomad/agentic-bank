#!/usr/bin/env python3
"""
Cleanup markdown files for PDF generation
- Remove system reminder blocks
- Clean up special characters
- Format for better PDF rendering
"""

import re
from pathlib import Path

def cleanup_markdown(content):
    """Clean markdown content for PDF generation."""
    
    # Remove system reminder blocks
    content = re.sub(
        r'<system-reminder>.*?</system-reminder>',
        '',
        content,
        flags=re.DOTALL
    )
    
    # Remove empty HTML-style tags
    content = re.sub(r'<[^>]+>\s*</[^>]+>', '', content)
    
    # Clean up multiple consecutive blank lines (more than 2)
    content = re.sub(r'\n{4,}', '\n\n\n', content)
    
    # Fix emoji rendering issues (convert to text descriptions if needed)
    # Keep emojis as-is for now, pandoc handles them
    
    # Clean up code blocks that might have issues
    # Ensure proper fencing
    
    return content.strip() + '\n'

def process_file(file_path):
    """Process a single markdown file."""
    print(f"Processing: {file_path.name}")
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    cleaned = cleanup_markdown(content)
    
    # Write to _clean version
    output_path = file_path.parent / f"{file_path.stem}_clean.md"
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(cleaned)
    
    print(f"  → Created: {output_path.name}")
    return output_path

def main():
    research_dir = Path('/Users/igor/Downloads/research')
    
    # Process all 7 deliverables
    md_files = [
        '01_sources.md',
        '02_user-needs-summary.md',
        '03_workflow-taxonomy.md',
        '04_agentic-mapping.md',
        '05_design-implications.md',
        '06_hypothesis-summary.md',
        '07_summary-report.md'
    ]
    
    cleaned_files = []
    for filename in md_files:
        file_path = research_dir / filename
        if file_path.exists():
            cleaned_path = process_file(file_path)
            cleaned_files.append(cleaned_path)
        else:
            print(f"Warning: {filename} not found")
    
    print(f"\n✓ Cleaned {len(cleaned_files)} files")
    return cleaned_files

if __name__ == '__main__':
    main()
