#!/usr/bin/env python3
# coding: utf-8
"""
Document Converter Script - RAG Doc Curator
Implements document-converter skill with policies:
- DOC -> DOCX -> MD (mandatory conversion)
- ASCII strict encoding
- Remove all images and diagrams
- Clean frontmatter (keep only title)
- Remove index/TOC
"""

import os
import re
import subprocess
import json
from pathlib import Path
from datetime import datetime
import unicodedata

# Configuration
INPUT_DIR = r"c:\Software\rag-doc-curator\Input"
OUTPUT_DIR = r"c:\Software\rag-doc-curator\Output"
TEMP_DIR = r"c:\Software\rag-doc-curator\Temp"

def ensure_directories():
    """Create necessary directories."""
    Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)
    Path(TEMP_DIR).mkdir(parents=True, exist_ok=True)

def to_ascii(text):
    """
    Convert text to pure ASCII.
    Non-ASCII characters are converted to ASCII equivalents or removed.
    """
    # Normalize Unicode
    text = unicodedata.normalize('NFKD', text)
    
    # Common replacements (using escape sequences)
    replacements = {
        '\u201c': '"',  # left double quote
        '\u201d': '"',  # right double quote
        '\u2018': "'",  # left single quote
        '\u2019': "'",  # right single quote
        '\u2014': '-',  # em dash
        '\u2013': '-',  # en dash
        '\u2026': '...',  # ellipsis
        '\xab': '"',  # left guillemet
        '\xbb': '"',  # right guillemet
        '\xb0': ' ',  # degree
        '\u20ac': 'EUR',  # euro
        '\xa3': 'GBP',  # pound
        '\xa5': 'JPY',  # yen
        '\xa9': '(c)',  # copyright
        '\xae': '(R)',  # registered
        '\u2122': '(TM)',  # trademark
        '\xd7': 'x',  # multiplication
        '\xf7': '/',  # division
        '\xb1': '+/-',  # plus-minus
        '\u2022': '*',  # bullet point
        '\xa0': ' ',  # non-breaking space
        '\xe0': 'a', '\xe1': 'a', '\xe2': 'a', '\xe3': 'a',  # a with accents
        '\xe8': 'e', '\xe9': 'e', '\xea': 'e', '\xeb': 'e',  # e with accents
        '\xec': 'i', '\xed': 'i', '\xee': 'i', '\xef': 'i',  # i with accents
        '\xf2': 'o', '\xf3': 'o', '\xf4': 'o', '\xf5': 'o',  # o with accents
        '\xf9': 'u', '\xfa': 'u', '\xfb': 'u', '\xfc': 'u',  # u with accents
        '\xc0': 'A', '\xc1': 'A', '\xc2': 'A', '\xc3': 'A',  # A with accents
        '\xc8': 'E', '\xc9': 'E', '\xca': 'E', '\xcb': 'E',  # E with accents
        '\xcc': 'I', '\xcd': 'I', '\xce': 'I', '\xcf': 'I',  # I with accents
        '\xd2': 'O', '\xd3': 'O', '\xd4': 'O', '\xd5': 'O',  # O with accents
        '\xd9': 'U', '\xda': 'U', '\xdb': 'U', '\xdc': 'U',  # U with accents
    }
    
    for old, new in replacements.items():
        text = text.replace(old, new)
    
    # Remove accents from accented letters
    text = ''.join(c for c in unicodedata.normalize('NFD', text)
                   if unicodedata.category(c) != 'Mn')
    
    # Keep only ASCII printable and whitespace
    text = ''.join(c if ord(c) < 128 else '' for c in text)
    
    return text

def is_toc_pattern(text):
    """Detect if a line is part of index/TOC."""
    if not text.strip():
        return False
    
    # Common TOC patterns
    toc_patterns = [
        r'^\s*indice\s*$',
        r'^\s*sommario\s*$',
        r'^\s*table of contents\s*$',
        r'^\d+\.?\s+[A-Z].*\.{3,}',  # "1. Title ........ 5"
        r'^[A-Z].*\.{3,}\d+$',  # "Title ........ 5"
        r'^\s*\d+\.\d+\s+[A-Z]',  # "1.1 Title"
    ]
    
    for pattern in toc_patterns:
        if re.search(pattern, text.strip(), re.IGNORECASE):
            return True
    
    return False

def remove_images_from_markdown(markdown):
    """Remove all image references from Markdown."""
    # Remove image syntax ![alt](path)
    markdown = re.sub(r'!\[.*?\]\(.*?\)', '', markdown)
    # Remove resulting multiple empty lines
    markdown = re.sub(r'\n{3,}', '\n\n', markdown)
    return markdown

def remove_frontmatter_keep_title(markdown):
    """
    Remove frontmatter keeping only the first title.
    Skip everything until the first real heading.
    """
    lines = markdown.split('\n')
    result = []
    found_first_heading = False
    in_yaml_frontmatter = False
    
    for i, line in enumerate(lines):
        # Handle YAML frontmatter
        if i == 0 and line.strip() == '---':
            in_yaml_frontmatter = True
            continue
        if in_yaml_frontmatter:
            if line.strip() == '---':
                in_yaml_frontmatter = False
            continue
        
        # Find first heading
        if re.match(r'^#{1,6}\s+\S', line):
            found_first_heading = True
            result.append(line)
        elif found_first_heading:
            result.append(line)
    
    return '\n'.join(result)

def remove_toc_section(markdown):
    """Remove index/TOC section from Markdown."""
    lines = markdown.split('\n')
    result = []
    in_toc = False
    
    for line in lines:
        # Detect TOC start
        if re.search(r'^\s*#{1,6}\s*(indice|sommario|table of contents)\s*$', 
                     line, re.IGNORECASE):
            in_toc = True
            continue
        
        # Detect TOC end (new heading or substantial content)
        if in_toc:
            if re.match(r'^#{1,6}\s+\S', line):
                in_toc = False
                result.append(line)
            elif is_toc_pattern(line):
                continue
            elif line.strip() and not is_toc_pattern(line):
                in_toc = False
                result.append(line)
        else:
            result.append(line)
    
    return '\n'.join(result)

def clean_markdown(markdown):
    """Clean Markdown from unwanted elements."""
    # Remove HTML blocks
    markdown = re.sub(r'<[^>]+>', '', markdown)
    
    # Remove lines with only punctuation
    lines = []
    for line in markdown.split('\n'):
        if line.strip() and not re.match(r'^[\s\-_.=*]+$', line):
            lines.append(line)
        elif not line.strip():
            lines.append('')
    
    markdown = '\n'.join(lines)
    
    # Normalize multiple spaces
    markdown = re.sub(r' {2,}', ' ', markdown)
    
    # Normalize multiple newlines
    markdown = re.sub(r'\n{3,}', '\n\n', markdown)
    
    return markdown

def normalize_headings(markdown):
    """Normalize heading hierarchy."""
    lines = markdown.split('\n')
    result = []
    
    for line in lines:
        # Find headings
        match = re.match(r'^(#{1,6})\s+(.+)$', line)
        if match:
            hashes, title = match.groups()
            # Limit to max 3 levels for readability
            if len(hashes) > 3:
                hashes = '#' * 3
            result.append(f"{hashes} {title.strip()}")
        else:
            result.append(line)
    
    return '\n'.join(result)

def convert_doc_to_docx(doc_path):
    """
    Convert DOC file to DOCX using LibreOffice or Word.
    Returns: Path of temporary DOCX file
    """
    docx_path = os.path.join(TEMP_DIR, Path(doc_path).stem + '.docx')
    
    # Try with LibreOffice
    try:
        cmd = [
            'soffice',
            '--headless',
            '--convert-to', 'docx',
            '--outdir', TEMP_DIR,
            doc_path
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if result.returncode == 0 and os.path.exists(docx_path):
            return docx_path
    except (subprocess.TimeoutExpired, FileNotFoundError):
        pass
    
    # Fallback: try with VBScript/Word on Windows
    if os.name == 'nt':
        try:
            vbs_script = os.path.join(os.path.dirname(__file__), 'convert_doc_to_docx.vbs')
            if os.path.exists(vbs_script):
                cmd = ['cscript', '//Nologo', vbs_script, doc_path, docx_path]
                result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
                if result.returncode == 0 and os.path.exists(docx_path):
                    return docx_path
        except (subprocess.TimeoutExpired, FileNotFoundError):
            pass
    
    raise Exception("Cannot convert DOC to DOCX. Install LibreOffice or Microsoft Word.")

def convert_to_markdown_with_pandoc(input_path):
    """
    Convert DOCX/PDF to Markdown using Pandoc.
    Returns: (markdown_text, metadata)
    """
    # Convert with Pandoc
    cmd = [
        'pandoc',
        input_path,
        '-t', 'markdown',
        '--wrap=none',
        '--standalone'
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    markdown = result.stdout
    
    # Extract base metadata
    metadata = {
        'source_file': os.path.basename(input_path),
        'source_format': Path(input_path).suffix.lower().replace('.', ''),
        'conversion_date': datetime.now().isoformat(),
        'converter': 'pandoc',
        'encoding': 'ascii'
    }
    
    return markdown, metadata

def document_to_markdown(input_path, output_path):
    """
    Complete conversion pipeline following document-converter skill.
    
    Policy:
    - DOC -> DOCX -> MD (mandatory conversion)
    - ASCII strict encoding
    - Remove images
    - Clean frontmatter
    - Remove index/TOC
    """
    print(f"\n  Input: {os.path.basename(input_path)}")
    
    # 1. Detect format
    file_ext = Path(input_path).suffix.lower()
    
    # 2. For DOC: mandatory conversion to DOCX
    temp_docx = None
    if file_ext == '.doc':
        print("  [1/3] DOC -> DOCX...", end=' ', flush=True)
        temp_docx = convert_doc_to_docx(input_path)
        input_path = temp_docx
        print("OK")
        file_ext = '.docx'
    
    # 3. Convert to Markdown
    print("  [2/3] DOCX -> MD...", end=' ', flush=True)
    markdown, metadata = convert_to_markdown_with_pandoc(input_path)
    print("OK")
    
    # 4. Mandatory cleanup
    print("  [3/3] Cleanup...", end=' ', flush=True)
    markdown = remove_images_from_markdown(markdown)
    markdown = remove_frontmatter_keep_title(markdown)
    markdown = remove_toc_section(markdown)
    markdown = clean_markdown(markdown)
    markdown = normalize_headings(markdown)
    
    # Convert to ASCII
    markdown = to_ascii(markdown)
    
    # Remove excessive final whitespace
    markdown = re.sub(r'\n{3,}', '\n\n', markdown)
    markdown = markdown.strip()
    print("OK")
    
    # 5. Save with ASCII encoding
    try:
        with open(output_path, 'w', encoding='ascii', errors='replace') as f:
            f.write(markdown)
    except Exception:
        # Fallback with latin-1
        with open(output_path, 'w', encoding='latin-1', errors='replace') as f:
            f.write(markdown)
    
    # Statistics
    lines = len(markdown.split('\n'))
    words = len(markdown.split())
    
    print(f"  -> Output: {os.path.basename(output_path)}")
    print(f"  -> Stats: {lines} lines, ~{words} words")
    
    # Clean temp file
    if temp_docx and os.path.exists(temp_docx):
        try:
            os.remove(temp_docx)
        except:
            pass
    
    return {
        'source_file': metadata['source_file'],
        'output_file': os.path.basename(output_path),
        'status': 'success',
        'lines': lines,
        'words': words,
        'encoding': 'ascii',
        'images_removed': True,
        'toc_removed': True,
        'frontmatter_cleaned': True
    }

def main():
    """Main function."""
    print("=" * 60)
    print("Document Converter - RAG Doc Curator")
    print("Policy: DOC->DOCX->MD | ASCII encoding | No images")
    print("=" * 60)
    
    ensure_directories()
    
    # Find files to convert
    input_path = Path(INPUT_DIR)
    doc_files = list(input_path.glob('*.doc')) + list(input_path.glob('*.docx'))
    
    if not doc_files:
        print("\nNo files found in Input/ folder")
        return
    
    print(f"\nFound {len(doc_files)} files to convert")
    
    results = []
    success_count = 0
    fail_count = 0
    
    # Convert each file
    for doc_file in doc_files:
        try:
            output_file = os.path.join(OUTPUT_DIR, doc_file.stem + '.md')
            result = document_to_markdown(str(doc_file), output_file)
            results.append(result)
            success_count += 1
            print("  OK Success")
        except Exception as e:
            print(f"  ERROR: {str(e)}")
            results.append({
                'source_file': doc_file.name,
                'status': 'error',
                'error': str(e)
            })
            fail_count += 1
    
    # Summary
    print("\n" + "=" * 60)
    print("CONVERSION SUMMARY")
    print("=" * 60)
    print(f"Completed: {success_count}/{len(doc_files)}")
    if fail_count > 0:
        print(f"Failed: {fail_count}")
    
    # Save report
    report = {
        'conversion_date': datetime.now().isoformat(),
        'total_files': len(doc_files),
        'successful': success_count,
        'failed': fail_count,
        'policy': {
            'encoding': 'ascii',
            'doc_conversion': 'DOC->DOCX->MD',
            'images_removed': True,
            'frontmatter_cleaned': True,
            'toc_removed': True
        },
        'files': results
    }
    
    report_path = os.path.join(OUTPUT_DIR, '_conversion_report.json')
    with open(report_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    
    print(f"\nReport saved: {report_path}")
    print("=" * 60)
    
    # Clean temp directory
    try:
        import shutil
        if os.path.exists(TEMP_DIR):
            shutil.rmtree(TEMP_DIR)
    except:
        pass

if __name__ == '__main__':
    main()
